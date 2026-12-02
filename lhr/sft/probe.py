"""D2 diagnostics, test 1: did SFT make the student forget what it could already do? (2026-11-28)

Runs with LAB's python (tinker + tinker_cookbook + lab_core), imports nothing from `lhr`:
    bash scripts/d2_diag.sh probe        (= python lhr/sft/probe.py --repo <repo>)

Forgetting probe: the BASE model's own successful LAB runs (48K eval, finished + valid deliverable, first N tasks per
mode in small_pool_dev order) are rendered exactly as at eval (policy_adapter.to_renderer_messages + LAB's tools) and
scored -- mean NLL per assistant token, the tokens base itself sampled -- under:
    reasoning on  (think renderer):   base, A epoch 1, A epoch 2, A final (lr 1.7e-4 run)
    reasoning off (nothink renderer): base, C epoch 1, C epoch 2, C final
If SFT only changed preferences, NLL on base's own good behaviour rises a little; if it damaged what the model could do,
it rises a lot, and more with each epoch. Reported: token-weighted mean NLL, the change vs base, and the median
per-trajectory change. Cost: prefill only (~$2 at Tinker's prefill price; not in the cost ledger).
Writes results/d2/diag/forgetting.json.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import gzip
import importlib.util
import json
import logging
import statistics
from pathlib import Path

import tinker
from tinker_cookbook.renderers import TrainOnWhat, get_renderer
from tinker_cookbook.supervised.common import datum_from_model_input_weights
from tinker_cookbook.supervised.nll_evaluator import SamplerNLLEvaluator
from tinker_cookbook.tokenizer_utils import get_tokenizer

from lab_core.harness.tools import get_all_tool_definitions


class _QuietExtensionWarning(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:   # see lhr/sft/train.py: per-turn context check passed
        return "does not satisfy the extension property" not in record.getMessage()


logging.getLogger("tinker_cookbook.renderers.base").addFilter(_QuietExtensionWarning())

MODES = {   # mode -> (base eval model slug, renderer, arm card)
    "on": ("tinker-nemotron256-think", "nemotron3_ultra", "A-lr025"),
    "off": ("tinker-nemotron256-nothink", "nemotron3_ultra_disable_thinking", "C-lr025"),
}


def load_pa(repo: Path):
    spec = importlib.util.spec_from_file_location("lhr_policy_adapter", repo / "lhr/rl/policy_adapter.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def base_runs(repo: Path, slug: str, n: int) -> list[str]:
    ok = {r["run_id"] for r in csv.DictReader(open(repo / "results/d2/eval_runs_both48k.csv"))
          if r["finish"] == "True" and r["deliverable_ok"] == "True"}
    ids = (repo / f"results/runs_d2_eval-both48k_{slug}.txt").read_text().split()
    return [r for r in ids if r in ok and (repo / "results/runs" / r / "lhr_messages.jsonl.gz").exists()][:n]


def lab_dicts(path: Path) -> list[dict]:
    """TinkerAdapter-written LAB messages -> the dicts to_renderer_messages takes (drop adapter bookkeeping)."""
    out = []
    with gzip.open(path, "rt", encoding="utf-8") as f:
        for l in f:
            m = json.loads(l)
            d = {"role": m["role"], "content": m.get("content") or ""}
            if m.get("reasoning_content"):
                d["reasoning_content"] = m["reasoning_content"]
            if m.get("tool_calls"):
                d["tool_calls"] = [{"id": t["id"], "type": "function",
                                    "function": {"name": t["function"]["name"], "arguments": t["function"]["arguments"]}}
                                   for t in m["tool_calls"]]
            if m["role"] == "tool":
                d["tool_call_id"] = m.get("tool_call_id", "")
                if m.get("name"):
                    d["name"] = m["name"]
            out.append(d)
    while out and out[-1]["role"] != "assistant":
        out.pop()
    return out


async def score(client, datums) -> list[float]:
    res = await asyncio.gather(*[SamplerNLLEvaluator([d], name="x")(client) for d in datums])
    return [r["x/nll"] for r in res]


async def run(a) -> None:
    repo = Path(a.repo).resolve()
    pa = load_pa(repo)
    base = pa.NEMOTRON
    tok = get_tokenizer(base)
    tools = get_all_tool_definitions(enable_finish=True)
    service = tinker.ServiceClient()
    report = {"n_per_mode": a.n, "modes": {}}
    for mode, (slug, rname, card) in MODES.items():
        renderer = get_renderer(rname, tok, model_name=base)
        rids = base_runs(repo, slug, a.n)
        datums, ntok = [], []
        for rid in rids:
            conv = pa.to_renderer_messages(renderer, lab_dicts(repo / "results/runs" / rid / "lhr_messages.jsonl.gz"),
                                           tools, thinking=pa.is_thinking_renderer(rname))
            mi, w = renderer.build_supervised_example(conv, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
            datums.append(datum_from_model_input_weights(mi, w, max_length=None, reduction="none"))
            ntok.append(int((w > 0).sum()))
        ck = {json.loads(l)["name"]: json.loads(l)["sampler_path"]
              for l in (repo / f"results/d2/train/{card}/checkpoints.jsonl").read_text().splitlines() if l}
        models = [("base", None), ("epoch 1", ck.get("000004")), ("epoch 2", ck.get("000008")), ("final", ck.get("final"))]
        if a.dry:
            print(f"reasoning {mode}: {len(datums)} runs, {sum(ntok):,} assistant tokens, longest "
                  f"{max(d.model_input.length for d in datums):,} tokens; checkpoints {list(ck)}")
            continue
        print(f"\n== reasoning {mode}: {len(datums)} base trajectories, {sum(ntok):,} assistant tokens; {card}")
        rows, base_nll = [], None
        for name, path in models:
            client = (service.create_sampling_client(base_model=pa.PROFILES[f"{slug}"][0]) if path is None
                      else service.create_sampling_client(model_path=path))
            per = await score(client, datums)
            mean = sum(p * n for p, n in zip(per, ntok)) / sum(ntok)       # token-weighted
            if base_nll is None:
                base_nll, base_per = mean, per
            d_med = statistics.median(p - b for p, b in zip(per, base_per))
            rows.append({"model": name, "sampler_path": path, "nll": round(mean, 4), "delta_vs_base": round(mean - base_nll, 4),
                         "median_traj_delta": round(d_med, 4), "per_traj": [round(p, 4) for p in per]})
            print(f"   {name:8s} NLL {mean:.4f}  change vs base {mean - base_nll:+.4f}  median per-trajectory {d_med:+.4f}")
        report["modes"][mode] = {"runs": rids, "assistant_tokens": ntok, "arm": card, "rows": rows}
    if a.dry:
        return
    out = repo / "results/d2/diag/forgetting.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=1))
    print(f"\n-> {out}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--dry", action="store_true", help="build the data only, no Tinker calls")
    ap.add_argument("--n", type=int, default=15, help="base trajectories per mode")
    asyncio.run(run(ap.parse_args()))


if __name__ == "__main__":
    main()
