"""D1: how much of the criteria-vs-task gap is real misses vs the judge? (10 models x 14 tasks, original criteria)

Per (model, task) answer: criteria failed by the panel majority, whether every failing criterion was split between
judges, and the task score each judge alone would give. No API calls. -> results/tables/d1_nearmiss.md

  python -m lhr.analysis.d1_nearmiss
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from lhr.analysis.d1_rank import JUDGES, _verdicts, majority, run_lists
from lhr.analysis.oos import read_list
from lhr.lab.paths import REPO_ROOT


def table() -> pd.DataFrame:
    rows = []
    for r in sorted({x for f in run_lists() for x in read_list(f)}):
        b = {k: _verdicts(r, j) for k, j in JUDGES.items()}
        if not all(b.values()):
            continue
        ids = set.intersection(*[set(v) for v in b.values()])
        fails = [c for c in ids if majority([b[k].get(c) for k in JUDGES]) == "fail"]
        split = sum(len({b[k].get(c) for k in JUDGES}) > 1 for c in fails)
        row = {"run": r, "n": len(ids), "n_fail": len(fails), "n_fail_split": split}
        for k in JUDGES:
            row[f"pass_{k}"] = all(b[k].get(c) == "pass" for c in ids)
        rg = _verdicts(r, "deepseek-v4p1-flash__s1")
        row["pass_DeepSeek regrade"] = all(rg.get(c) == "pass" for c in ids) if rg else np.nan
        rows.append(row)
    d = pd.DataFrame(rows)
    d["cp"] = 1 - d.n_fail / d.n
    return d


def main() -> None:
    d = table()
    s = d[d.cp >= 0.9]
    f = d[d.n_fail > 0]
    J = list(JUDGES)
    L = ["# D1: criteria pass rate vs task score -- real misses or the judge?", "",
         f"{len(d)} answers (10 models x 14 LAB tasks), original criteria, panel majority unless stated.", "",
         f"- Tasks passed (panel): {(d.n_fail == 0).sum()}/{len(d)}. Failed answers miss a median of "
         f"{int(f.n_fail.median())} criteria; {(f.n_fail == 1).sum()} miss exactly 1, {(f.n_fail == 2).sum()} exactly 2.",
         f"- Failed answers whose every failing criterion is split between judges: {((f.n_fail_split == f.n_fail)).sum()}.",
         f"- Strong answers (>= 90% of criteria, n = {len(s)}, mean {s.cp.mean():.1%}): {(s.n_fail == 0).sum()} pass, "
         f"{(s.n_fail == 1).sum()} miss by 1, {(s.n_fail == 2).sum()} by 2.", "",
         "| grader | task score, all answers | task score, strong answers |", "|---|---|---|"]
    for k in J + ["DeepSeek regrade"]:
        L.append(f"| {k} | {int(d[f'pass_{k}'].sum())}/{len(d)} ({d[f'pass_{k}'].mean():.1%}) | "
                 f"{int(s[f'pass_{k}'].sum())}/{len(s)} ({s[f'pass_{k}'].mean():.1%}) |")
    x = d.dropna(subset=["pass_DeepSeek regrade"])
    L += ["", f"Same-judge re-grade (DeepSeek, T=0) flips {int((x['pass_DeepSeek'] != x['pass_DeepSeek regrade'].astype(bool)).sum())}"
          f"/{len(x)} task verdicts; judge choice changes {int((d[[f'pass_{k}' for k in J]].nunique(axis=1) > 1).sum())}/{len(d)}."]
    (REPO_ROOT / "results" / "tables" / "d1_nearmiss.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    d.to_csv(REPO_ROOT / "results" / "d1" / "nearmiss.csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
