"""Minimal JSON-in/JSON-out LLM runner for D2 generation stages (OpenAI Responses API).

Every output is cached at data/d2/gen/<stage>/<key>.json, so stages are resumable and a key is never paid for twice.
realtime: parallel calls now (pilot). batch: one Batch API job per stage (half price, usually < 1 h); `collect` later.
Cost goes to the ledger (phase d2_gen by default) from the usage each response reports.
"""

from __future__ import annotations

import io
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from lhr.lab.cost_ledger import Ledger
from lhr.lab.paths import REPO_ROOT

GEN_DIR = REPO_ROOT / "data" / "d2" / "gen"


def out_path(stage: str, key: str) -> Path:
    return GEN_DIR / stage / f"{key}.json"


def cached(stage: str, key: str) -> dict | None:
    p = out_path(stage, key)
    return json.loads(p.read_text(encoding="utf-8"))["output"] if p.exists() else None


def _body(model: str, prompt: str, effort: str | None, max_tokens: int) -> dict:
    b = {"model": model, "input": prompt, "max_output_tokens": max_tokens, "text": {"format": {"type": "json_object"}}}
    if effort:
        b["reasoning"] = {"effort": effort}
    return b


def _save(stage: str, key: str, text: str, usage: tuple[int, int, int], model: str, ledger: Ledger, phase: str,
          batch: bool) -> bool:
    ledger.log(phase, model, *usage, kind="generate", batch=batch, meta={"stage": stage, "key": key})
    try:
        out = json.loads(text)
    except json.JSONDecodeError:
        p = out_path(stage, key).with_suffix(".bad.txt")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return False
    p = out_path(stage, key)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"key": key, "model": model, "usage": usage, "output": out}, indent=1), encoding="utf-8")
    return True


def run_realtime(stage: str, items: dict[str, str], *, model: str, effort: str | None, max_tokens: int = 64000,
                 phase: str = "d2_gen", parallel: int = 8, est_out: int = 20000) -> dict:
    import openai
    todo = {k: p for k, p in items.items() if cached(stage, k) is None}
    ledger = Ledger()
    ledger.check(phase, sum(ledger.price(model, len(p) // 4, 0, est_out) for p in todo.values()))
    client = openai.OpenAI()

    def one(k, p):
        for attempt in range(4):
            try:
                r = client.responses.create(**_body(model, p, effort, max_tokens))
                break
            except (openai.RateLimitError, openai.APITimeoutError, openai.InternalServerError):
                time.sleep(20 * (attempt + 1))
        else:
            return k, False
        u = r.usage
        cached_in = getattr(getattr(u, "input_tokens_details", None), "cached_tokens", 0) or 0
        return k, _save(stage, k, r.output_text, (u.input_tokens, cached_in, u.output_tokens), model, ledger, phase, False)

    ok = 0
    with ThreadPoolExecutor(parallel) as pool:
        for f in as_completed([pool.submit(one, k, p) for k, p in todo.items()]):
            k, good = f.result()
            ok += good
            print(f"  {stage} {k}: {'ok' if good else 'FAILED'}", flush=True)
    return {"submitted": len(todo), "ok": ok, "skipped_cached": len(items) - len(todo)}


def submit_batch(stage: str, items: dict[str, str], *, model: str, effort: str | None, max_tokens: int = 64000,
                 phase: str = "d2_gen", est_out: int = 20000) -> Path | None:
    import openai
    todo = {k: p for k, p in items.items() if cached(stage, k) is None}
    if not todo:
        print(f"{stage}: everything cached")
        return None
    ledger = Ledger()
    ledger.check(phase, sum(ledger.price(model, len(p) // 4, 0, est_out, batch=True) for p in todo.values()))
    client = openai.OpenAI()
    lines = [json.dumps({"custom_id": k, "method": "POST", "url": "/v1/responses",
                         "body": _body(model, p, effort, max_tokens)}) for k, p in todo.items()]
    f = client.files.create(file=(f"d2_{stage}.jsonl", io.BytesIO("\n".join(lines).encode())), purpose="batch")
    b = client.batches.create(completion_window="24h", endpoint="/v1/responses", input_file_id=f.id)
    m = GEN_DIR / "batches" / f"{stage}-{b.id}.json"
    m.parent.mkdir(parents=True, exist_ok=True)
    m.write_text(json.dumps({"batch_id": b.id, "stage": stage, "model": model, "phase": phase, "keys": list(todo),
                             "submitted_at": time.time(), "collected": False}, indent=1), encoding="utf-8")
    print(f"{stage}: submitted {len(todo)} requests as batch {b.id} -> {m.relative_to(REPO_ROOT)}")
    return m


def collect_batches() -> None:
    import openai
    client, ledger = openai.OpenAI(), Ledger()
    for m in sorted((GEN_DIR / "batches").glob("*.json")) if (GEN_DIR / "batches").exists() else []:
        man = json.loads(m.read_text(encoding="utf-8"))
        if man["collected"]:
            continue
        b = client.batches.retrieve(man["batch_id"])
        if b.status not in ("completed", "failed", "expired", "cancelled"):
            print(f"{m.name}: {b.status} ({b.request_counts.completed}/{b.request_counts.total})")
            continue
        ok = bad = 0
        if b.output_file_id:
            for line in client.files.content(b.output_file_id).text.splitlines():
                rec = json.loads(line)
                body = (rec.get("response") or {}).get("body") or {}
                text = body.get("output_text") or "".join(c.get("text", "") for it in body.get("output", [])
                                                          for c in (it.get("content") or []) if c.get("type") == "output_text")
                u = body.get("usage") or {}
                if rec.get("error") or not text:
                    bad += 1
                    continue
                good = _save(man["stage"], rec["custom_id"], text,
                             (u.get("input_tokens", 0), (u.get("input_tokens_details") or {}).get("cached_tokens", 0),
                              u.get("output_tokens", 0)), man["model"], ledger, man["phase"], True)
                ok, bad = ok + good, bad + (not good)
        man.update(collected=True, status=b.status, ok=ok, failed=bad)
        m.write_text(json.dumps(man, indent=1), encoding="utf-8")
        print(f"{m.name}: {b.status}, {ok} ok, {bad} failed")


# ---- open models on Fireworks (chat completions), for verification votes and fidelity discriminators ------------
FIREWORKS = "https://api.fireworks.ai/inference/v1"


def parse_json(text: str) -> dict:
    """Reasoning models sometimes wrap JSON in prose or ```json fences: take the outermost {...}."""
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1].rsplit("```", 1)[0]
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j < i:
        raise json.JSONDecodeError("no JSON object", t, 0)
    return json.loads(t[i:j + 1])


def run_chat(stage: str, items: dict[str, str], *, model: str, temperature: float = 1.0, max_tokens: int = 24000,
             phase: str = "d2_gen", parallel: int = 8, est_out: int = 3000) -> dict:
    """items {key: prompt}; key should encode model + sample so repeats are distinct cache entries."""
    import os

    import openai
    todo = {k: p for k, p in items.items() if cached(stage, k) is None}
    ledger = Ledger()
    ledger.check(phase, sum(ledger.price(model, len(p) // 4, 0, est_out) for p in todo.values()))
    client = openai.OpenAI(api_key=os.environ["FIREWORKS_API_KEY"], base_url=FIREWORKS)

    def one(k, p):
        mt = max_tokens
        for attempt in range(4):
            try:
                r = client.chat.completions.create(model=model, temperature=temperature, max_tokens=mt,
                                                   messages=[{"role": "user", "content": p}])
            except Exception:  # noqa: BLE001 -- transient Fireworks errors
                time.sleep(10 * (attempt + 1))
                continue
            u = r.usage
            ledger.log(phase, model, u.prompt_tokens, 0, u.completion_tokens, kind="verify", meta={"stage": stage, "key": k})
            text = r.choices[0].message.content or ""
            if not text.strip() and r.choices[0].finish_reason == "length":
                mt *= 2
                continue
            try:
                out = parse_json(text)
            except json.JSONDecodeError:
                continue
            path = out_path(stage, k)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"key": k, "model": model, "output": out}, indent=1), encoding="utf-8")
            return k, True
        return k, False

    ok = 0
    with ThreadPoolExecutor(parallel) as pool:
        for f in as_completed([pool.submit(one, k, p) for k, p in todo.items()]):
            k, good = f.result()
            ok += good
            if not good:
                print(f"  {stage} {k}: FAILED", flush=True)
    return {"submitted": len(todo), "ok": ok, "skipped_cached": len(items) - len(todo)}
