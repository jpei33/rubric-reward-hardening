"""D2 Step 5 (render): tokenize the SFT conversations with the student's eval renderer and check them.

Runs with LAB's python (tinker_cookbook + tokenizer + lab_core live there), like lhr/rl/policy_adapter.py, so it
imports nothing from `lhr`:   bash scripts/d2_sft.sh render     (= LAB venv: python lhr/sft/render.py --repo <repo>)

For every example in data/d2/sft/{A,C}.jsonl (lhr.sft.build_dataset):
  1. tools = lab_core.harness.tools.get_all_tool_definitions(enable_finish=True)  (what LAB sends at eval);
     conversation -> renderer messages with policy_adapter.to_renderer_messages (the function TinkerAdapter uses);
  2. tokens + loss weights: renderer.build_supervised_example(..., TrainOnWhat.ALL_ASSISTANT_MESSAGES)
     (loss on assistant tokens only: reasoning for A, text, tool calls; system/user/tool results are context);
  3. eval match: for EVERY assistant turn k, build_generation_prompt(conversation[:k]) must be a token prefix of the
     training sequence -- i.e. each turn is trained on exactly the context the model sees when it samples that turn;
  4. parse round-trip: the tokens of each assistant turn, parsed with renderer.parse_response, give the same tool-call
     names and arguments as the teacher's turn (the student is never trained on a format the parser cannot read);
  5. length: the sequence must fit the 256K context (262,144 tokens).
Writes data/d2/sft/render_stats.jsonl (one row per example) and prints per-arm totals. Examples that fail 3-5 are
listed; Step 6 trains only on rows with ok=true.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import logging
import sys
from pathlib import Path

from tinker_cookbook import renderers
from tinker_cookbook.renderers import TrainOnWhat
from tinker_cookbook.tokenizer_utils import get_tokenizer

from lab_core.harness.tools import get_all_tool_definitions


class _QuietExtensionWarning(logging.Filter):
    """The cookbook warns once per example that Nemotron's renderer lacks the 'extension property'. That is about
    reasoning stripped before the LAST USER message; our episodes have one user message, so nothing is stripped, and
    lhr/sft/render.py checks per turn that the training context == the eval prompt (54/54 pass, 2026-11-25)."""
    def filter(self, record: logging.LogRecord) -> bool:
        return "does not satisfy the extension property" not in record.getMessage()


logging.getLogger("tinker_cookbook.renderers.base").addFilter(_QuietExtensionWarning())

CONTEXT = 262_144


def load_policy_adapter(repo: Path):
    spec = importlib.util.spec_from_file_location("lhr_policy_adapter", repo / "lhr/rl/policy_adapter.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _ints(model_input) -> list[int]:
    return list(model_input.to_ints())


def _args(s: str):
    """Arguments compared by value. The XML parser json-decodes every parameter ("123" -> 123), which TinkerAdapter
    turns back into strings per the tool schema at eval; so top-level values are compared as strings here."""
    try:
        d = json.loads(s or "{}")
    except json.JSONDecodeError:
        return s
    if not isinstance(d, dict):
        return d
    py = {"True": "true", "False": "false", "None": "null"}   # template renders scalars Python-style; the eval
    out = {}                                                    # adapter maps them back by schema (_coerce_args)
    for k, v in d.items():
        v = v if isinstance(v, str) else json.dumps(v, sort_keys=True)
        out[k] = py.get(v.strip(), v)
    return out


def _ws(calls):
    """Tool calls with every string argument stripped of surrounding whitespace."""
    return [(n, {k: v.strip() if isinstance(v, str) else v for k, v in a.items()} if isinstance(a, dict) else a)
            for n, a in calls]


def check_example(ex: dict, renderer, tools: list[dict], pa) -> dict:
    conv = pa.to_renderer_messages(renderer, ex["messages"], tools, thinking=pa.is_thinking_renderer(ex["renderer"]))
    roles = [m["role"] for m in conv]
    last_user = max(i for i, r in enumerate(roles) if r == "user")
    early_asst = [i for i, r in enumerate(roles[:last_user]) if r == "assistant"]
    model_input, weights = renderer.build_supervised_example(conv, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
    full = _ints(model_input)
    w = [float(x) for x in (weights.tolist() if hasattr(weights, "tolist") else weights)]
    n_train = sum(x > 0 for x in w)
    prefix_bad, parse_bad, ws_only = [], [], []
    for k, m in enumerate(conv):
        if m["role"] != "assistant":
            continue
        prompt = _ints(renderer.build_generation_prompt(conv[:k]))
        if full[:len(prompt)] != prompt:
            prefix_bad.append(k)
            continue
        # this turn's tokens: up to the start of the next message's rendering
        nxt = _ints(renderer.build_generation_prompt(conv[:k + 1])) if k + 1 < len(conv) else full
        # build_generation_prompt(conv[:k+1]) = context through turn k + the next generation header; the turn's own
        # tokens are those between `prompt` and the point where nxt and full diverge or nxt ends.
        j = len(prompt)
        while j < min(len(full), len(nxt)) and full[j] == nxt[j]:
            j += 1
        turn = full[len(prompt):j]
        parsed, _term = renderer.parse_response(turn)
        want = [(tc.function.name, _args(tc.function.arguments)) for tc in m.get("tool_calls") or []]
        got = [(tc.function.name, _args(tc.function.arguments)) for tc in (parsed.get("tool_calls") or [])]
        if want == got:
            continue
        if [x[0] for x in want] == [x[0] for x in got] and _ws(want) == _ws(got):
            ws_only.append(k)            # XML params lose a leading/trailing newline: harmless at eval
            continue
        diff = []
        for (_, wa), (_, ga) in zip(want, got):
            if isinstance(wa, dict) and isinstance(ga, dict):
                for key in sorted(set(wa) | set(ga)):
                    a, b = str(wa.get(key)), str(ga.get(key))
                    if a.strip() != b.strip():
                        i = next((n for n, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
                        diff.append({"arg": key, "len": [len(a), len(b)], "at": i,
                                     "want": a[max(0, i - 40):i + 60], "got": b[max(0, i - 40):i + 60]})
        parse_bad.append({"turn": k, "want": [x[0] for x in want], "got": [x[0] for x in got], "diff": diff[:3]})
    ok = not early_asst and not prefix_bad and not parse_bad and len(full) <= CONTEXT
    return {"arm": ex["arm"], "run_id": ex["run_id"], "task": ex["task"], "renderer": ex["renderer"],
            "tokens": len(full), "train_tokens": n_train, "assistant_turns": roles.count("assistant"),
            "fits_context": len(full) <= CONTEXT, "assistant_before_last_user": early_asst,
            "eval_prefix_mismatch_turns": prefix_bad, "parse_mismatch": parse_bad[:5],
            "parse_whitespace_only_turns": ws_only, "ok": ok}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True, help="repo root")
    ap.add_argument("--arms", default="A,C")
    ap.add_argument("--limit", type=int, default=None, help="first N examples per arm (smoke test)")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    pa = load_policy_adapter(repo)
    base = pa.NEMOTRON
    tokenizer = get_tokenizer(base)
    tools = get_all_tool_definitions(enable_finish=True)
    rows = []
    for arm in a.arms.split(","):
        exs = [json.loads(l) for l in (repo / f"data/d2/sft/{arm}.jsonl").read_text(encoding="utf-8").splitlines() if l]
        exs = exs[:a.limit] if a.limit else exs
        renderer = renderers.get_renderer(exs[0]["renderer"], tokenizer, model_name=base)
        for ex in exs:
            r = check_example(ex, renderer, tools, pa)
            rows.append(r)
            ws = f"  (whitespace-only arg diffs: {len(r['parse_whitespace_only_turns'])} turns)" \
                if r["parse_whitespace_only_turns"] else ""
            flag = ws if r["ok"] else f"  <-- FAIL prefix{r['eval_prefix_mismatch_turns']} " \
                f"parse{json.dumps(r['parse_mismatch'], ensure_ascii=False)[:1500]} " \
                f"fits={r['fits_context']} early_asst={r['assistant_before_last_user']}"
            print(f"{arm} {r['task'][:44]:44s} {r['tokens']:>8,} tok  train {r['train_tokens']:>7,}{flag}", flush=True)
        rs = [r for r in rows if r["arm"] == arm]
        print(f"== arm {arm}: {sum(r['ok'] for r in rs)}/{len(rs)} ok | tokens {sum(r['tokens'] for r in rs):,} "
              f"(train {sum(r['train_tokens'] for r in rs):,}) | max {max(r['tokens'] for r in rs):,} | "
              f"renderer {exs[0]['renderer']} | tools: {[t['name'] for t in tools]}")
    out = repo / "data/d2/sft/render_stats.jsonl"
    if a.limit:
        out = out.with_name("render_stats_smoke.jsonl")
    out.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    print(f"-> {out}")
    sys.exit(0 if all(r["ok"] for r in rows) else 1)


if __name__ == "__main__":
    main()
