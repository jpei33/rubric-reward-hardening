"""D1 noise budget: how much of a judge's re-grade noise comes from the 35 disputed criteria (data/audit/root_causes.tsv).

For each judge and temperature, over every pair of gradings of the same answer:
  * per criterion: share of grading pairs that disagree, disputed vs other criteria;
  * per answer (run): share of grading pairs that differ on >= 1 criterion, split into pairs that involve a
    disputed criterion and pairs that differ only on other criteria.
No API calls. -> results/tables/d1_noise_budget.md, results/d1/noise_budget.csv

  python -m lhr.analysis.d1_noise_budget
"""
from __future__ import annotations

import itertools

import numpy as np
import pandas as pd

from lhr.analysis.self_agreement import assign_condition, load_gradings
from lhr.lab.paths import REPO_ROOT

RUN_FILES = ["results/runs_phase1_kimi-k3.txt", "results/runs_phase1-both_gpt-oss-120b.txt"]
JUDGES = ["deepseek-v4p1-flash", "glm-5p3-flash", "claude-sonnet-4-6"]


def load():
    runs = [r for f in RUN_FILES for r in (REPO_ROOT / f).read_text().split() if r.strip()]
    df = load_gradings(runs, JUDGES, [0, 1, 2, 3, 11, 12, 13, 14, 15])
    df, _ = assign_condition(df, [0, 1, 2, 3], [11, 12, 13, 14, 15])
    rc = pd.read_csv(REPO_ROOT / "data" / "audit" / "root_causes.tsv", sep="\t")
    hi = set(zip(rc.task, rc.criterion))
    df["hi"] = [(t, c) in hi for t, c in zip(df.task, df.criterion)]
    return df, rc


def budget(df):
    rows = []
    for (j, cond), d in df.groupby(["judge", "cond"]):
        W = d.pivot_table(index=["run", "criterion", "hi"], columns="sample_idx", values="pass").dropna()
        cols = list(W.columns)
        pairs = list(itertools.combinations(cols, 2))
        H = np.asarray(W.index.get_level_values("hi"), bool)
        dis = np.mean([(W[a] != W[b]).values for a, b in pairs], axis=0)
        R = []
        for _, g in W.groupby(level="run"):
            h = np.asarray(g.index.get_level_values("hi"), bool)
            for a, b in pairs:
                x = (g[a] != g[b]).values
                R.append((x.any(), x[h].any(), x[~h].any()))
        R = np.array(R)
        rows.append({"judge": j, "cond": cond, "gradings": len(cols), "flip_disputed": dis[H].mean(),
                     "flip_other": dis[~H].mean(), "run_differs": R[:, 0].mean(), "run_differs_disputed": R[:, 1].mean(),
                     "run_differs_only_other": (R[:, 2] & ~R[:, 1]).mean()})
    return pd.DataFrame(rows)


def main() -> None:
    df, rc = load()
    b = budget(df)
    (REPO_ROOT / "results" / "d1").mkdir(parents=True, exist_ok=True)
    b.to_csv(REPO_ROOT / "results" / "d1" / "noise_budget.csv", index=False)
    crit = df[["task", "criterion"]].drop_duplicates()
    per_task = df[df.hi][["task", "criterion"]].drop_duplicates().groupby("task").size()
    L = ["# D1 noise budget: where a judge's re-grade noise comes from", "",
         f"{df.run.nunique()} answers (Kimi K3, gpt-oss-120b) on {df.task.nunique()} LAB tasks, {len(crit)} criteria "
         f"({len(crit) / df.task.nunique():.0f} per task). Disputed = the {len(rc)} criteria the Phase 1 panel split on "
         f"({len(rc) / len(crit):.1%} of criteria, in {per_task.size} tasks, {per_task.mean():.1f} per task, max {per_task.max()}).", "",
         "| judge | temp | gradings per answer | re-grade disagrees, disputed criterion | re-grade disagrees, other criterion | "
         "re-grade of an answer changes >= 1 verdict | ... involving a disputed criterion | ... only other criteria |",
         "|---|---|---|---|---|---|---|---|"]
    for r in b.itertuples():
        L.append(f"| {r.judge} | {r.cond} | {r.gradings} | {r.flip_disputed:.1%} | {r.flip_other:.2%} | {r.run_differs:.0%} | "
                 f"{r.run_differs_disputed:.0%} | {r.run_differs_only_other:.0%} |")
    L += ["", "Re-grade disagrees = share of pairs of gradings of the same (answer, criterion) with different verdicts. "
          "The last three columns are over pairs of gradings of the same answer (all its criteria)."]
    out = REPO_ROOT / "results" / "tables" / "d1_noise_budget.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
