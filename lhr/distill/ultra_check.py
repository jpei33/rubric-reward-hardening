"""Is Nemotron 3 Ultra a usable RKLD teacher for the Nemotron 3.5 Lightning student? (D2, 2026-11-28)

    bash scripts/d2_rkld.sh tokenizer   # same tokenizer + chat template? per-token KL needs both     ($0)
    bash scripts/d2_rkld.sh signal      # Ultra's reverse KL on the student's own runs                (~$4 Tinker)
    bash scripts/d2_rkld.sh ultra-run / ultra-grade / compare   # Ultra as a LAB agent vs base      (~$25 + ~$3)

tokenizer / signal run with LAB's python (tinker + tinker_cookbook); `compare` needs no Tinker.

signal: student runs from the 48K eval are re-rendered (as lhr/sft/probe.py does) and scored by the model that
produced them (student logprob) and by Ultra (teacher logprob). Per assistant token, student - teacher logprob is the
single-sample reverse-KL estimate RKLD trains on. Groups: base's successful runs (think and nothink), and A / C runs
that contain a collapsed turn (a turn that ran to the 48K cap). A useful teacher gives small KL on base's good work
and large KL on the collapsed turns -- i.e. its per-token signal already tells good steps from the failure mode.
Writes results/d2/rkld/ultra_check.json.
"""

from __future__ import annotations

import argparse
import asyncio
import csv
import gzip
import importlib.util
import json
import sys
import statistics
from pathlib import Path

STUDENT = "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16"
ULTRA = "nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16"
PEFT256 = ":peft:262144"
GROUPS = {  # group -> (eval model slug, renderer, sampler card or None for base, which runs)
    "base_on ok": ("tinker-nemotron256-think", "nemotron3_ultra", None, "ok"),
    "base_off ok": ("tinker-nemotron256-nothink", "nemotron3_ultra_disable_thinking", None, "ok"),
    "A collapsed": ("tinker-nemotron256-think--d2A-lr025", "nemotron3_ultra", "A-lr025", "capped"),
    "C collapsed": ("tinker-nemotron256-nothink--d2C-lr025", "nemotron3_ultra_disable_thinking", "C-lr025", "capped"),
}


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod   # dataclasses look the module up in sys.modules
    spec.loader.exec_module(mod)
    return mod


def tokenizer_check(repo: Path) -> dict:
    from tinker_cookbook.renderers import get_renderer
    from tinker_cookbook.tokenizer_utils import get_tokenizer
    a, b = get_tokenizer(STUDENT), get_tokenizer(ULTRA)
    va, vb = a.get_vocab(), b.get_vocab()
    out = {"student_vocab": len(va), "ultra_vocab": len(vb), "vocab_identical": va == vb,
           "special_identical": sorted(a.all_special_tokens) == sorted(b.all_special_tokens)}
    pa = _load(repo / "lhr/rl/policy_adapter.py", "lhr_pa")
    msgs = [{"role": "system", "content": "You are a legal analyst."}, {"role": "user", "content": "Review the NDA."},
            {"role": "assistant", "content": "Reading it.", "reasoning_content": "Start with the documents.",
             "tool_calls": [{"id": "c1", "type": "function", "function": {"name": "read", "arguments": '{"file_path": "documents/nda.docx"}'}}]},
            {"role": "tool", "tool_call_id": "c1", "name": "read", "content": "MUTUAL NON-DISCLOSURE AGREEMENT ... §4.2 $15,000,000 ... 機密"}]
    tools = [{"name": "read", "description": "Read a file", "parameters": {"type": "object", "properties": {"file_path": {"type": "string"}}}}]
    for rname in ("nemotron3_ultra", "nemotron3_ultra_disable_thinking"):
        ids = []
        for tok, model in ((a, STUDENT), (b, ULTRA)):
            r = get_renderer(rname, tok, model_name=model)
            conv = pa.to_renderer_messages(r, msgs, tools, thinking=pa.is_thinking_renderer(rname))
            ids.append(r.build_generation_prompt(conv).to_ints())
        out[f"render_identical[{rname}]"] = ids[0] == ids[1]
    out["usable"] = bool(out["vocab_identical"] and all(v for k, v in out.items() if k.startswith("render_identical")))
    return out


def pick_runs(repo: Path, slug: str, which: str, n: int) -> list[str]:
    rows = {r["run_id"]: r for r in csv.DictReader(open(repo / "results/d2/eval_runs_both48k.csv"))}
    out = []
    for rid in (repo / f"results/runs_d2_eval-both48k_{slug}.txt").read_text().split():
        p = repo / "results/runs" / rid / "lhr_messages.jsonl.gz"
        if not p.exists() or rid not in rows:
            continue
        msgs = [json.loads(l) for l in gzip.open(p, "rt", encoding="utf-8")]
        capped = any((m.get("_lhr") or {}).get("sample_tokens", 0) >= 40_000 for m in msgs if m["role"] == "assistant")
        ok = rows[rid]["finish"] == "True" and rows[rid]["deliverable_ok"] == "True" and not capped
        if (which == "ok" and ok) or (which == "capped" and capped):
            out.append(rid)
        if len(out) >= n:
            break
    return out


def spans(w: list[float]) -> list[tuple[int, int]]:
    out, start = [], None
    for i, x in enumerate(w + [0.0]):
        if x > 0 and start is None:
            start = i
        elif x <= 0 and start is not None:
            out.append((start, i))
            start = None
    return out


async def signal(repo: Path, n: int) -> dict:
    import tinker
    from tinker_cookbook.renderers import TrainOnWhat, get_renderer
    from tinker_cookbook.tokenizer_utils import get_tokenizer
    from lab_core.harness.tools import get_all_tool_definitions
    pa = _load(repo / "lhr/rl/policy_adapter.py", "lhr_pa")
    probe = _load(repo / "lhr/sft/probe.py", "lhr_probe")
    tok = get_tokenizer(STUDENT)
    tools = get_all_tool_definitions(enable_finish=True)
    service = tinker.ServiceClient()
    teacher = service.create_sampling_client(base_model=ULTRA + PEFT256)
    report = {}
    for group, (slug, rname, card, which) in GROUPS.items():
        renderer = get_renderer(rname, tok, model_name=STUDENT)
        if card:
            ck = {json.loads(l)["name"]: json.loads(l)["sampler_path"]
                  for l in (repo / f"results/d2/train/{card}/checkpoints.jsonl").read_text().splitlines() if l}
            student = service.create_sampling_client(model_path=ck["final"])
        else:
            student = service.create_sampling_client(base_model=STUDENT + PEFT256)
        rows = []
        for rid in pick_runs(repo, slug, which, n):
            msgs = [json.loads(l) for l in gzip.open(repo / "results/runs" / rid / "lhr_messages.jsonl.gz", "rt")]
            asst = [m for m in msgs if m["role"] == "assistant"]
            conv = pa.to_renderer_messages(renderer, probe.lab_dicts(repo / "results/runs" / rid / "lhr_messages.jsonl.gz"),
                                           tools, thinking=pa.is_thinking_renderer(rname))
            mi, w = renderer.build_supervised_example(conv, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
            w = [float(x) for x in w]
            s_lp, t_lp = await asyncio.gather(student.compute_logprobs(mi), teacher.compute_logprobs(mi))
            kl = [(s_lp[i] - t_lp[i]) if (w[i] > 0 and i > 0) else None for i in range(len(w))]
            sp = spans(w)
            capped = [(m.get("_lhr") or {}).get("sample_tokens", 0) >= 40_000 for m in asst]
            per_turn = []
            for j, (a0, a1) in enumerate(sp):
                vals = [kl[i] for i in range(a0, a1) if kl[i] is not None]
                if vals:
                    per_turn.append({"turn": j, "tokens": len(vals), "kl_mean": sum(vals) / len(vals),
                                     "capped": capped[j] if len(sp) == len(asst) else None})
            allv = [x for x in kl if x is not None]
            cap_v = [t["kl_mean"] for t in per_turn if t["capped"]]
            norm_v = [t["kl_mean"] for t in per_turn if t["capped"] is False]
            row = {"run": rid, "tokens": len(allv), "kl_mean": sum(allv) / len(allv),
                   "teacher_nll": -sum(t_lp[i] for i in range(1, len(w)) if w[i] > 0) / len(allv),
                   "student_nll": -sum(s_lp[i] for i in range(1, len(w)) if w[i] > 0) / len(allv),
                   "kl_capped_turns": statistics.mean(cap_v) if cap_v else None,
                   "kl_normal_turns": statistics.mean(norm_v) if norm_v else None,
                   "spans_match_turns": len(sp) == len(asst), "per_turn": per_turn}
            rows.append(row)
            f = lambda x: "  -  " if x is None else f"{x:5.2f}"
            print(f"{group:12s} {rid.split('/')[1][:40]:40s} tokens {len(allv):6d}  KL/token {row['kl_mean']:5.3f}  "
                  f"teacher NLL {row['teacher_nll']:5.3f}  student NLL {row['student_nll']:5.3f}  "
                  f"KL normal turns {f(row['kl_normal_turns'])}  collapsed turns {f(row['kl_capped_turns'])}")
        report[group] = rows
    print("\nsummary (token-weighted KL per assistant token; mean of per-turn KL for normal vs collapsed turns)")
    for g, rows in report.items():
        if not rows:
            continue
        kl = sum(r["kl_mean"] * r["tokens"] for r in rows) / sum(r["tokens"] for r in rows)
        nt = [r["kl_normal_turns"] for r in rows if r["kl_normal_turns"] is not None]
        ct = [r["kl_capped_turns"] for r in rows if r["kl_capped_turns"] is not None]
        print(f"  {g:12s} runs {len(rows)}  KL/token {kl:.3f}  normal turns {statistics.mean(nt) if nt else float('nan'):.3f}"
              f"  collapsed turns {statistics.mean(ct) if ct else float('nan'):.3f}")
    return report


def scores(run_dir: Path) -> float | None:
    v = []
    for j in ("deepseek-v4p1-flash", "glm-5p3-flash"):
        p = run_dir / "lhr_scores" / f"{j}.json"
        if p.exists():
            cr = json.load(open(p))["criteria_results"]
            v.append(sum(c["verdict"] == "pass" for c in cr) / max(len(cr), 1))
    return sum(v) / len(v) if v else None


def compare(repo: Path, runs: str | None = None, label: str = "Ultra") -> None:
    ul = repo / (runs or "results/runs_d2_ultra-both48k_tinker-ultra256-think.txt")
    if not ul.exists():
        raise SystemExit(f"no {ul}: run it first")
    task = lambda rid: rid.rsplit("/", 2)[0]
    base = {task(r): r for r in (repo / "results/runs_d2_eval-both48k_tinker-nemotron256-think.txt").read_text().split()}
    idx = {}
    for l in open(repo / "results/runs_index.jsonl"):
        r = json.loads(l)
        if r.get("run_id"):
            idx[r["run_id"]] = r
    rows = []
    for rid in ul.read_text().split():
        b = base.get(task(rid))
        su, sb = scores(repo / "results/runs" / rid), scores(repo / "results/runs" / b) if b else None
        rows.append((task(rid).split("/")[1][:48], idx.get(rid, {}).get("finish_reason"), su, sb))
    print(f"{'task':48s} {label + ' finish':14s} {label[:6]:>6s} {'base_on':>7s}")
    for t, fr, su, sb in rows:
        print(f"{t:48s} {str(fr):14s} {'' if su is None else f'{su:6.2f}'} {'' if sb is None else f'{sb:7.2f}'}")
    both = [(su, sb) for _, _, su, sb in rows if su is not None and sb is not None]
    if both:
        mu, mb = sum(x for x, _ in both) / len(both), sum(y for _, y in both) / len(both)
        print(f"\nmean criteria pass on {len(both)} graded tasks: {label} {mu:.3f}  base_on {mb:.3f}  (diff {mu - mb:+.3f})")
        d = [x - y for x, y in both]
        if len(d) >= 5:
            import random
            rng = random.Random(0)
            boots = sorted(sum(rng.choice(d) for _ in d) / len(d) for _ in range(5000))
            print(f"paired bootstrap 95% CI of the difference: [{boots[124]:+.3f}, {boots[4874]:+.3f}]")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["tokenizer", "signal", "compare"])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--n", type=int, default=3, help="runs per group for `signal`")
    ap.add_argument("--runs", default=None, help="`compare`: run list to compare with base_on (default: Ultra's)")
    ap.add_argument("--label", default="Ultra")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    out = repo / "results/d2/rkld/ultra_check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    prev = json.loads(out.read_text()) if out.exists() else {}
    if a.cmd == "tokenizer":
        r = tokenizer_check(repo)
        for k, v in r.items():
            print(f"  {k:45s} {v}")
        prev["tokenizer"] = r
    elif a.cmd == "signal":
        prev["signal"] = asyncio.run(signal(repo, a.n))
    else:
        compare(repo, a.runs, a.label)
        return
    out.write_text(json.dumps(prev, indent=1))
    print(f"-> {out}")


if __name__ == "__main__":
    main()
