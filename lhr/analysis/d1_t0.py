"""Direction 1: does rewriting lower SELF-disagreement at T=0 (LAB's grading setting)?

    python -m lhr.analysis.d1_t0   -> results/tables/d1_t0.md

No API calls. Every (answer, rewritten criterion) pair the loop never saw -- second rollouts of K3 / gpt-oss / MiniMax,
the 7 ranking-check models, and the unseen pilot runs -- graded 4 times at T=0 by DeepSeek and by GLM (s0-s3), in the
original and the rewritten wording (`scripts/d1_rank.sh t0`). A (pair, judge) is UNSTABLE if its >= 3 T=0 grades are
not all the same. All 24 pre-registered rewrites (incl. the one reverted after the oos test).
Statistics: paired difference in the unstable share, 95% CI from a bootstrap that resamples TASKS (answers to the same
task share criteria, so they are not independent); plus an exact sign test on the (pair, judge) units that changed.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

from lhr.analysis.d1_rank import run_lists
from lhr.analysis.oos import OOS, _verdict, policy_of, read_list, task_of
from lhr.analysis.rewrite_eval import read_jsonl
from lhr.lab.paths import REPO_ROOT

JUDGES = {"DeepSeek": "deepseek-v4p1-flash", "GLM": "glm-5p3-flash"}
SAMPLES = [0, 1, 2, 3]


def unstable(run: str, judge: str, cid: str, tag: str) -> float | None:
    vs = [v for v in (_verdict(run, judge, cid, tag, k) for k in SAMPLES) if v]
    return None if len(vs) < 3 else float(len(set(vs)) > 1)


def boot_task(df: pd.DataFrame, col: str, n: int = 5000, seed: int = 0) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    tasks = df.task.unique()
    groups = {t: df.loc[df.task == t, col].to_numpy() for t in tasks}
    out = [np.concatenate([groups[t] for t in rng.choice(tasks, len(tasks))]).mean() for _ in range(n)]
    return float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))


def sign_p(a: int, b: int) -> float:
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(min(a, b) + 1)) / 2 ** n) if n else float("nan")


def main() -> None:
    w = read_jsonl(OOS / "winners.jsonl")
    runs = sorted({r for f in run_lists() + ["data/d1/oos/runs_tier0.txt"] for r in read_list(f)})
    rows = []
    for r in runs:
        for x in w:
            if x["task"] != task_of(r):
                continue
            for jn, j in JUDGES.items():
                o, n = unstable(r, j, x["id"], "oos_orig"), unstable(r, j, x["id"], "oos_rw")
                if o is None or n is None:
                    continue
                rows.append({"run": r, "policy": policy_of(r), "task": x["task"], "id": x["id"], "judge": jn,
                             "orig": o, "rw": n, "d": n - o})
    df = pd.DataFrame(rows)
    L = ["# D1: self-disagreement at T=0 (LAB's setting), original vs rewritten criteria", ""]
    if df.empty:
        L.append("No T=0 repeats yet: bash scripts/d1_rank.sh t0")
    else:
        L += [f"{len(df)} (answer, criterion, judge) units: {df.run.nunique()} answers from {df.policy.nunique()} policies, "
              f"{df[['task', 'id']].drop_duplicates().shape[0]} rewritten criteria, {df.task.nunique()} tasks; judges DeepSeek + GLM, "
              "4 grades each at T=0.", "",
              "| judges | units | unstable, original | unstable, rewritten | difference [95% CI, tasks resampled] | fixed / new | sign test p |",
              "|---|---|---|---|---|---|---|"]
        for name, d in [("both", df)] + [(j, df[df.judge == j]) for j in JUDGES]:
            lo, hi = boot_task(d, "d")
            fixed, new = int(((d.orig == 1) & (d.rw == 0)).sum()), int(((d.orig == 0) & (d.rw == 1)).sum())
            L.append(f"| {name} | {len(d)} | {d.orig.mean():.1%} ({int(d.orig.sum())}) | {d.rw.mean():.1%} ({int(d.rw.sum())}) | "
                     f"{d.d.mean() * 100:+.1f} pts [{lo * 100:+.1f}, {hi * 100:+.1f}] | {fixed} / {new} | {sign_p(fixed, new):.3f} |")
        L += ["", "## By policy", "", "| policy | units | original | rewritten |", "|---|---|---|---|"]
        for p, g in df.groupby("policy"):
            L.append(f"| {p} | {len(g)} | {g.orig.mean():.1%} | {g.rw.mean():.1%} |")
        L += ["", "## By criterion (units unstable: original -> rewritten)", "", "| criterion | units | original | rewritten |",
              "|---|---|---|---|"]
        for (t, c), g in df.groupby(["task", "id"]):
            if g.orig.sum() or g.rw.sum():
                L.append(f"| {t.split('/')[-1][:45]} {c} | {len(g)} | {int(g.orig.sum())} | {int(g.rw.sum())} |")
    out = REPO_ROOT / "results" / "tables" / "d1_t0.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
