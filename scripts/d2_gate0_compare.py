"""Gate 0 content check: DeepSeek criteria pass on the 5 Gate 0 tasks, Nemotron (Tinker, 256K) vs the Phase 1
baselines on the same tasks (gpt-oss-120b, same env variant "both"; Kimi K3, unmodified LAB).
    uv run python scripts/d2_gate0_compare.py [judge]   (default deepseek-v4p1-flash; run d2_gate0.sh grade first)
"""
import json
import sys
from pathlib import Path

from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT, lab_root

judge = sys.argv[1] if len(sys.argv) > 1 else "deepseek-v4p1-flash"
tasks = (REPO_ROOT / "data/d2/gate0_tasks.txt").read_text().split()
models = [("tinker-nemotron256-think", "d2_smoke-both-a1"), ("tinker-nemotron256-nothink", "d2_smoke-both-a1"),
          ("gpt-oss-120b", "phase1-both-a1"), ("kimi-k3", "phase1-a1")]


def rate(task, model, run):
    for root in (lab_root() / "results", EXPORT_ROOT):
        f = Path(root) / task / model / run / "lhr_scores" / f"{judge}.json"
        if f.exists():
            m = json.loads(f.read_text())["meta"]
            return m["criteria_pass_rate"], m["n_criteria"]
    return None, None


print(f"criteria pass ({judge})".ljust(52) + "".join(f"{m[0].replace('tinker-', ''):>20s}" for m in models))
cols = {m[0]: [] for m in models}
for t in tasks:
    cells = []
    for model, run in models:
        r, n = rate(t, model, run)
        cols[model].append(r)
        cells.append(f"{'-' if r is None else f'{100 * r:.1f}%'}".rjust(20))
    print(t.split("/")[1][:50].ljust(52) + "".join(cells))
print("mean over graded tasks (n)".ljust(52), end="")
for m in cols:
    v = [x for x in cols[m] if x is not None]
    print((f"{100 * sum(v) / len(v):.1f}% ({len(v)})" if v else "-").rjust(20), end="")
print()
