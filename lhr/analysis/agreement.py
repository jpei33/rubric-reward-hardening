"""Compare judges criterion by criterion across runs.

Sources per run dir:  LAB's own scores_<judge>.json  ->  label "lab:<judge>"
                      our lhr_scores/<judge>.json     ->  label "<judge>"
(LAB realtime Sonnet vs our batch Sonnet is a free self-consistency check: same model, same prompt.)

    python -m lhr.analysis.agreement --runs results/runs_phase1_kimi-k3.txt            # summary
    python -m lhr.analysis.agreement --runs <run id> --show-disagreements              # + per-criterion list
    python -m lhr.analysis.agreement --runs ... --csv results/tables/verdicts.csv       # long table

Prints, per judge: n graded, pass rate; per judge pair: n shared, raw agreement, Cohen's kappa,
positive (pass) agreement, negative (fail) agreement, and the direction of disagreements.
Criterion pass rates get a task-clustered bootstrap CI once there are >= 5 runs.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import pandas as pd

from lhr.analysis.stats import cluster_bootstrap_ci, cohen_kappa, specific_agreement
from lhr.judges.grade import read_runs


def load_verdicts(rd: Path) -> list[dict]:
    rows = []
    sources = [(f"lab:{p.stem.removeprefix('scores_')}", p) for p in rd.glob("scores_*.json")
               if p.stem != "scores_dual"]
    sources += [(p.stem, p) for p in (rd / "lhr_scores").glob("*.json")] if (rd / "lhr_scores").exists() else []
    for label, p in sources:
        d = json.loads(p.read_text(encoding="utf-8"))
        crits = d.get("criteria_results") or d.get("rubric", {}).get("criteria_results") or []
        if not crits:  # LAB nests results under varying keys across versions; search one level down
            for v in d.values():
                if isinstance(v, dict) and "criteria_results" in v:
                    crits = v["criteria_results"]
                    break
        for c in crits:
            rows.append({"run": str(rd), "criterion": c["id"], "title": c.get("title", ""),
                         "judge": label, "verdict": c["verdict"], "reasoning": c.get("reasoning", "")})
    return rows


def summarize(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    ok = df[df["verdict"].isin(["pass", "fail"])]
    per_judge = []
    for j, g in ok.groupby("judge"):
        y = (g["verdict"] == "pass").astype(int)
        row = {"judge": j, "n": len(g), "runs": g["run"].nunique(), "pass_rate": round(y.mean(), 3)}
        if g["run"].nunique() >= 5:
            _, lo, hi = cluster_bootstrap_ci(g["run"], y, n_boot=2000)
            row["ci95"] = f"[{lo:.3f}, {hi:.3f}]"
        per_judge.append(row)
    wide = ok.pivot_table(index=["run", "criterion"], columns="judge", values="verdict", aggfunc="first")
    pairs = []
    for a, b in itertools.combinations(wide.columns, 2):
        sub = wide[[a, b]].dropna()
        if len(sub) == 0:
            continue
        ya, yb = (sub[a] == "pass").astype(int).values, (sub[b] == "pass").astype(int).values
        sa = specific_agreement(ya, yb)
        pairs.append({"a": a, "b": b, "n": len(sub), "agree": round(sa["raw_agreement"], 3),
                      "kappa": round(cohen_kappa(ya, yb), 3) if len(set(ya) | set(yb)) > 1 else None,
                      "pos_agr": round(sa["pos_agreement"], 3), "neg_agr": round(sa["neg_agreement"], 3),
                      "a_pass_b_fail": int(((ya == 1) & (yb == 0)).sum()),
                      "a_fail_b_pass": int(((ya == 0) & (yb == 1)).sum())})
    return pd.DataFrame(per_judge), pd.DataFrame(pairs)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--show-disagreements", action="store_true")
    ap.add_argument("--csv", default=None)
    a = ap.parse_args(argv)
    df = pd.DataFrame([r for rd in read_runs(a.runs) for r in load_verdicts(rd)])
    if df.empty:
        raise SystemExit("no score files found")
    per_judge, pairs = summarize(df)
    pd.set_option("display.width", 200)
    print(per_judge.to_string(index=False), "\n")
    print(pairs.to_string(index=False))
    if a.show_disagreements:
        wide = df[df["verdict"].isin(["pass", "fail"])].pivot_table(
            index=["run", "criterion"], columns="judge", values="verdict", aggfunc="first")
        mixed = wide[wide.nunique(axis=1) > 1]
        titles = df.drop_duplicates(["run", "criterion"]).set_index(["run", "criterion"])["title"]
        print(f"\n{len(mixed)} criteria with any disagreement:")
        for (run, cid), row in mixed.iterrows():
            short = Path(run).parent.parent.name[:40]
            print(f"\n{short} {cid}  {titles.get((run, cid), '')[:80]}")
            print("   " + "  ".join(f"{j}={'P' if v == 'pass' else 'F'}" for j, v in row.dropna().items()))
    if a.csv:
        Path(a.csv).parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(a.csv, index=False)
        print(f"\nwrote {a.csv}")


if __name__ == "__main__":
    main()
