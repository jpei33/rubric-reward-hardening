"""LLM judges that plug into LAB's own grading pipeline, with caching, cost logging and batch pricing.

Verified against harvey-labs @ 81d6a31: ``lab_core.evaluation.scoring.score_rubric(criteria, run_dir, judge,
task_desc, parallel)`` only calls ``judge.evaluate_from_file(prompt_name="rubric_criterion", variables=...)``
and reads ``result["verdict"]`` / ``result["reasoning"]``. Any object with that method works, so we reuse
LAB's deliverable matching, docx->text conversion and per-criterion loop unchanged and only swap the judge.

Judges here
-----------
OpenAICompatJudge   realtime, any OpenAI-compatible endpoint (Fireworks open judges; later vLLM).
RecordingJudge      batch pass 1: records each prompt not yet in cache, returns verdict "pending".
CacheOnlyJudge      batch pass 2: answers from cache only (after a batch was collected).
submit_batch / collect_batch   Anthropic Message Batches and OpenAI Batch (/v1/responses), 50% off.

Every judge result is cached on disk under results/judge_cache/, keyed by
sha256(model, sample_idx, temperature, params, prompt). Every API call is logged to the cost ledger,
and a BudgetExceeded is raised *before* any call or batch that would cross the phase cap.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
from pathlib import Path

from lhr.lab.cost_ledger import Ledger, model_key

REPO_ROOT = Path(__file__).resolve().parents[2]
OUR_PROMPTS = Path(__file__).parent / "prompts"
FIREWORKS_BASE = "https://api.fireworks.ai/inference/v1"
CRITERION_SPLIT = "\n## Criterion\n"  # LAB template: [task + agent output] | [criterion]; prefix is cacheable

# Same schema LAB's judge requests (lab_core/evaluation/judge.py::_VERDICT_SCHEMA).
VERDICT_SCHEMA = {
    "type": "object",
    "properties": {"reasoning": {"type": "string"}, "verdict": {"type": "string", "enum": ["pass", "fail"]}},
    "required": ["reasoning", "verdict"],
    "additionalProperties": False,
}


# ---------------------------------------------------------------------------------------------
# prompts, parsing, cache
# ---------------------------------------------------------------------------------------------
def load_template(prompt_name: str) -> str:
    """'rubric_criterion' -> LAB's own template (exact parity); other names -> lhr/judges/prompts/<name>.txt."""
    if prompt_name == "rubric_criterion":
        try:
            from lab_core.evaluation.judge import PROMPTS_DIR
            return (PROMPTS_DIR / "rubric_criterion.txt").read_text(encoding="utf-8")
        except ImportError:
            text = (OUR_PROMPTS / "lab_default.txt").read_text(encoding="utf-8")
            return text.split("\n", 1)[1] if text.startswith("# Verbatim") else text
    return (OUR_PROMPTS / f"{prompt_name}.txt").read_text(encoding="utf-8")


def parse_verdict(text: str) -> dict:
    """Extract {reasoning, verdict} from model text (fenced or bare JSON). Raises ValueError if absent."""
    candidates = []
    m = re.search(r"```(?:json)?\s*\n?(.*?)\n?```", text or "", re.DOTALL)
    if m:
        candidates.append(m.group(1).strip())
    for i, ch in enumerate(text or ""):
        if ch == "{":
            depth = 0
            for j in range(i, len(text)):
                depth += (text[j] == "{") - (text[j] == "}")
                if depth == 0:
                    candidates.append(text[i:j + 1])
                    break
    for c in candidates:
        try:
            d = json.loads(c)
        except json.JSONDecodeError:
            continue
        if isinstance(d, dict) and str(d.get("verdict", "")).lower() in ("pass", "fail"):
            return {"reasoning": str(d.get("reasoning", "")), "verdict": str(d["verdict"]).lower()}
    raise ValueError(f"no verdict JSON in judge response: {(text or '')[:200]!r}")


class JudgeCache:
    def __init__(self, root: str | Path | None = None):
        self.root = Path(root) if root else REPO_ROOT / "results" / "judge_cache"

    @staticmethod
    def key(model: str, prompt: str, temperature: float = 0.0, sample_idx: int = 0, params: str = "") -> str:
        raw = json.dumps([model_key(model), sample_idx, temperature, params, prompt], ensure_ascii=False)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def _path(self, model: str, key: str) -> Path:
        return self.root / model_key(model).replace("/", "_") / key[:2] / f"{key}.json"

    def get(self, model: str, key: str) -> dict | None:
        p = self._path(model, key)
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None

    def put(self, model: str, key: str, record: dict) -> None:
        p = self._path(model, key)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
        tmp.replace(p)


def provider_of(model: str) -> str:
    m = model_key(model) if not model.startswith("accounts/") else model
    if model.startswith("accounts/") or model.startswith("fireworks/"):
        return "fireworks"
    if m.startswith("claude"):
        return "anthropic"
    if m.startswith(("gpt", "o1", "o3", "o4", "o5")):
        return "openai"
    raise ValueError(f"unknown judge provider for {model!r}")


# ---------------------------------------------------------------------------------------------
# judges
# ---------------------------------------------------------------------------------------------
class _JudgeBase:
    """Shared plumbing: template loading, cache key, LAB's duck-typed interface."""

    def __init__(self, model: str, phase: str = "phase1", temperature: float = 0.0, sample_idx: int = 0,
                 params: str = "", variant: str = "rubric_criterion", cache: JudgeCache | None = None,
                 ledger: Ledger | None = None):
        self.model, self.phase, self.temperature, self.sample_idx, self.params, self.variant = (
            model, phase, temperature, sample_idx, params, variant)
        self.cache = cache or JudgeCache()
        self.ledger = ledger or Ledger()

    def key_for(self, prompt: str) -> str:
        return JudgeCache.key(self.model, prompt, self.temperature, self.sample_idx, self.params)

    # LAB calls this one
    def evaluate_from_file(self, prompt_name: str, variables: dict) -> dict:
        # LAB always asks for "rubric_criterion"; a non-default variant swaps in our own template.
        name = self.variant if self.variant != "rubric_criterion" else prompt_name
        return self.evaluate(load_template(name), variables)

    def evaluate(self, prompt_template: str, variables: dict, temperature: float | None = None) -> dict:
        prompt = prompt_template.format(**variables)
        key = self.key_for(prompt)
        hit = self.cache.get(self.model, key)
        if hit is not None:
            return {"reasoning": hit["reasoning"], "verdict": hit["verdict"]}
        return self._miss(prompt, key)

    def _miss(self, prompt: str, key: str) -> dict:  # pragma: no cover - abstract
        raise NotImplementedError


class OpenAICompatJudge(_JudgeBase):
    """Realtime judge over an OpenAI-compatible chat endpoint (default: Fireworks serverless).

    Reasoning models (DeepSeek V4.1 Flash, GLM 5.3 Flash) spend output tokens thinking before the JSON,
    so max_tokens must leave room; an empty answer with finish_reason=length is retried with 2x tokens.
    """

    def __init__(self, model: str, base_url: str = FIREWORKS_BASE, api_key_env: str = "FIREWORKS_API_KEY",
                 max_tokens: int = 8192, reasoning_effort: str | None = None, est_output_tokens: int = 2000,
                 client=None, retries: int = 3, **kw):
        params = f"max_tokens={max_tokens};effort={reasoning_effort}"
        super().__init__(model, params=kw.pop("params", params), **kw)
        self.max_tokens, self.reasoning_effort, self.est_output_tokens, self.retries = (
            max_tokens, reasoning_effort, est_output_tokens, retries)
        if client is None:
            import openai
            client = openai.OpenAI(api_key=os.environ[api_key_env], base_url=base_url)
        self.client = client

    def _miss(self, prompt: str, key: str) -> dict:
        est = self.ledger.price(self.model, input_tokens=len(prompt) // 3, output_tokens=self.est_output_tokens)
        self.ledger.check(self.phase, est)
        max_tokens, last_err = self.max_tokens, None
        for attempt in range(self.retries):
            kwargs = {"model": self.model, "max_tokens": max_tokens, "temperature": self.temperature,
                      "messages": [{"role": "user", "content": prompt}]}
            if self.reasoning_effort:
                kwargs["extra_body"] = {"reasoning_effort": self.reasoning_effort}
            try:
                resp = self.client.chat.completions.create(**kwargs)
            except Exception as e:  # transient API errors: back off and retry
                last_err = e
                time.sleep(min(2 ** attempt, 20))
                continue
            u = getattr(resp, "usage", None)
            in_tok = getattr(u, "prompt_tokens", 0) or 0
            out_tok = getattr(u, "completion_tokens", 0) or 0
            details = getattr(u, "prompt_tokens_details", None)
            cached = (getattr(details, "cached_tokens", 0) or 0) if details else 0
            self.ledger.log(self.phase, self.model, in_tok, cached, out_tok, kind="judge",
                            meta={"key": key, "attempt": attempt})
            choice = resp.choices[0]
            text = choice.message.content or ""
            if not text.strip() and choice.finish_reason == "length":
                max_tokens *= 2  # ran out while reasoning
                last_err = ValueError("empty content, finish_reason=length")
                continue
            try:
                result = parse_verdict(text)
            except ValueError as e:
                last_err = e
                continue
            self.cache.put(self.model, key, {**result, "model": model_key(self.model), "ts": time.time(),
                                             "usage": {"in": in_tok, "cached": cached, "out": out_tok}})
            return result
        raise ValueError(f"judge {self.model} failed after {self.retries} attempts: {last_err}")


class RecordingJudge(_JudgeBase):
    """Batch pass 1. Cache hits are answered; misses are recorded in self.pending and answered 'pending'."""

    def __init__(self, model: str, **kw):
        super().__init__(model, **kw)
        self.pending: dict[str, str] = {}

    def _miss(self, prompt: str, key: str) -> dict:
        self.pending[key] = prompt
        return {"reasoning": "pending batch", "verdict": "pending"}


class CacheOnlyJudge(_JudgeBase):
    """Batch pass 2. Raises on a miss, which LAB's score_rubric records as verdict 'error'."""

    def _miss(self, prompt: str, key: str) -> dict:
        raise KeyError(f"not graded yet (no cache entry {key[:12]} for {model_key(self.model)})")


# ---------------------------------------------------------------------------------------------
# batch APIs
# ---------------------------------------------------------------------------------------------
BATCH_DIR = REPO_ROOT / "results" / "batches"


def _anthropic_request(key: str, model: str, prompt: str, max_tokens: int, temperature: float | None = None) -> dict:
    if CRITERION_SPLIT in prompt:  # cache the shared [task + deliverable] prefix across criteria of one run
        head, tail = prompt.split(CRITERION_SPLIT, 1)
        content = [{"type": "text", "text": head, "cache_control": {"type": "ephemeral"}},
                   {"type": "text", "text": CRITERION_SPLIT + tail}]
    else:
        content = prompt
    params = {
        "model": model, "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": content}],
        "output_config": {"format": {"type": "json_schema", "schema": VERDICT_SCHEMA}},
    }
    # Sonnet 4.6 rejects `temperature` ("Extra inputs are not permitted", 2026-11-18), so submit_batch never passes it:
    # Sonnet always grades at Anthropic's default sampling (as in Phase 1, and as LAB's own judge calls it).
    # Record such gradings with --temperature 1 so score files and cache keys say what actually ran.
    if temperature is not None:
        params["temperature"] = temperature
    return {"custom_id": key, "params": params}


def _openai_line(key: str, model: str, prompt: str, max_tokens: int, reasoning_effort: str | None) -> dict:
    body = {"model": model, "input": prompt, "max_output_tokens": max_tokens,
            "text": {"format": {"type": "json_schema", "name": "verdict", "schema": VERDICT_SCHEMA, "strict": True}}}
    if reasoning_effort:
        body["reasoning"] = {"effort": reasoning_effort}
    return {"custom_id": key, "method": "POST", "url": "/v1/responses", "body": body}


def prov_hint(model: str) -> str:
    try:
        return provider_of(model)
    except ValueError:
        return "?"


def submit_batch(model: str, items: dict[str, str], phase: str, *, max_tokens: int = 16000,
                 reasoning_effort: str | None = None, est_output_tokens: int | None = None, params: str = "",
                 sample_idx: int = 0, temperature: float = 0.0, meta: dict | None = None,
                 ledger: Ledger | None = None, client=None, batch_dir: Path | None = None,
                 est_cache_share: float = 0.0) -> Path:
    """Submit {cache_key: prompt} as one provider batch. Returns the manifest path (used by collect_batch).
    est_cache_share: share of input tokens the pre-submit budget estimate prices at the cached rate (default 0 =
    no caching assumed). Past Sonnet batches with the shared [task + deliverable] prefix cached 84% of input
    (phase1 + d1 ledgers, 2026-11-25)."""
    if not items:
        raise ValueError("nothing to submit")
    ledger = ledger or Ledger()
    prov = provider_of(model)
    est_out = est_output_tokens if est_output_tokens is not None else (400 if prov_hint(model) == "anthropic" else 2500)
    est = sum(ledger.price(model, len(p) // 4, int(len(p) // 4 * est_cache_share), est_out, batch=True)
              for p in items.values())
    ledger.check(phase, est)
    if prov == "anthropic":
        import anthropic
        client = client or anthropic.Anthropic()
        b = client.messages.batches.create(
            requests=[_anthropic_request(k, model, p, max_tokens) for k, p in items.items()])
        batch_id = b.id
    elif prov == "openai":
        import io

        import openai
        client = client or openai.OpenAI()
        buf = io.BytesIO("\n".join(json.dumps(_openai_line(k, model, p, max_tokens, reasoning_effort))
                                   for k, p in items.items()).encode("utf-8"))
        f = client.files.create(file=("judge_batch.jsonl", buf), purpose="batch")
        b = client.batches.create(completion_window="24h", endpoint="/v1/responses", input_file_id=f.id)
        batch_id = b.id
    else:
        raise ValueError(f"batch not supported for provider {prov} (use OpenAICompatJudge)")
    batch_dir = batch_dir or BATCH_DIR
    batch_dir.mkdir(parents=True, exist_ok=True)
    manifest = {"batch_id": batch_id, "provider": prov, "model": model, "phase": phase, "n": len(items),
                "est_usd": round(est, 4), "params": params, "sample_idx": sample_idx, "temperature": temperature,
                "keys": list(items), "submitted_at": time.time(), "collected": False, "meta": meta or {}}
    path = batch_dir / f"{prov}-{batch_id}.json"
    path.write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    return path


def _iter_anthropic_results(client, batch_id):
    for r in client.messages.batches.results(batch_id):
        res = r.result
        if getattr(res, "type", "") != "succeeded":
            detail = getattr(getattr(getattr(res, "error", None), "error", None), "message", None) or getattr(res, "error", "")
            yield r.custom_id, None, None, f"{getattr(res, 'type', 'unknown')}: {detail}"
            continue
        msg = res.message
        text = next((blk.text for blk in msg.content if getattr(blk, "type", "") == "text"), "")
        u = msg.usage
        cached = (u.cache_read_input_tokens or 0)
        total_in = (u.input_tokens or 0) + cached + (u.cache_creation_input_tokens or 0)
        yield r.custom_id, text, (total_in, cached, u.output_tokens or 0), None


def _iter_openai_results(client, batch):
    if not batch.output_file_id:
        return
    raw = client.files.content(batch.output_file_id)
    text_all = raw.text if hasattr(raw, "text") else raw.read().decode("utf-8")
    for line in text_all.splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        resp = (rec.get("response") or {})
        body = resp.get("body") or {}
        if resp.get("status_code") != 200 or rec.get("error"):
            yield rec["custom_id"], None, None, str(rec.get("error") or resp.get("status_code"))
            continue
        text = body.get("output_text") or ""
        if not text:
            for item in body.get("output", []):
                for c in item.get("content", []) or []:
                    if c.get("type") == "output_text":
                        text += c.get("text", "")
        u = body.get("usage") or {}
        cached = ((u.get("input_tokens_details") or {}).get("cached_tokens") or 0)
        yield rec["custom_id"], text, (u.get("input_tokens", 0), cached, u.get("output_tokens", 0)), None


def collect_batch(manifest_path: str | Path, *, ledger: Ledger | None = None, cache: JudgeCache | None = None,
                  client=None) -> dict:
    """Poll a submitted batch; when finished, cache every verdict and log its cost (once). Idempotent."""
    path = Path(manifest_path)
    m = json.loads(path.read_text(encoding="utf-8"))
    if m.get("collected"):
        return {"status": "collected", **{k: m.get(k) for k in ("n", "ok", "failed")}}
    ledger, cache = ledger or Ledger(), cache or JudgeCache()
    if m["provider"] == "anthropic":
        import anthropic
        client = client or anthropic.Anthropic()
        b = client.messages.batches.retrieve(m["batch_id"])
        if b.processing_status != "ended":
            return {"status": b.processing_status}
        results = _iter_anthropic_results(client, m["batch_id"])
    else:
        import openai
        client = client or openai.OpenAI()
        b = client.batches.retrieve(m["batch_id"])
        if b.status not in ("completed", "failed", "expired", "cancelled"):
            return {"status": b.status}
        results = _iter_openai_results(client, b)
    ok = failed = 0
    errors = []
    for key, text, usage, err in results:
        if err is None and usage is not None:
            if cache.get(m["model"], key) is None:  # log cost only the first time we see a result
                ledger.log(m["phase"], m["model"], *usage, kind="judge", batch=True,
                           meta={"key": key, "batch_id": m["batch_id"]})
            try:
                result = parse_verdict(text)
            except ValueError as e:
                err = str(e)
            else:
                cache.put(m["model"], key, {**result, "model": model_key(m["model"]), "ts": time.time(),
                                            "batch_id": m["batch_id"],
                                            "usage": {"in": usage[0], "cached": usage[1], "out": usage[2]}})
                ok += 1
                continue
        failed += 1
        errors.append({"key": key, "error": err})
    m.update(collected=True, ok=ok, failed=failed, errors=errors[:50], collected_at=time.time())
    path.write_text(json.dumps(m, indent=1), encoding="utf-8")
    return {"status": "collected", "n": m["n"], "ok": ok, "failed": failed}
