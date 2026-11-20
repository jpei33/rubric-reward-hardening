"""Direction 1, step D1.2: the hill-climb curve of the rewrite loop, per rewriter arm.

    python -m lhr.analysis.rewrite_loop_summary                       # arms k3 and astra, every round found
    python -m lhr.analysis.rewrite_loop_summary --arms k3,astra
      -> results/tables/d1_rewrite_curve.md, results/d1/rewrite_curve.csv, results/figures/d1_rewrite_curve.png

No API calls. State after round k (round 0 = original LAB rubric): every targeted criterion carries its latest
ACCEPTED rewrite from rounds <= k (graded under that round's tag), otherwise its original text (original grades).
Rejected rewrites never enter the curve -- the loop only keeps what passed every guardrail. Each arm gets two lines:
"accepted" (pure clarifications) and "accepted+resolved" (also the rewrites that settle the disputed point by choosing
a reading -- what the rubric would look like if the author signed off on every resolution).

Stats, computed over (criterion, answer) pairs on the K3 + gpt-oss answers:
  accepted        criteria with an accepted rewrite so far
  inter-judge     share of pairs where DeepSeek s0 / GLM s0 / Sonnet s0 do not all agree
  self T=0        share of (pair, judge) with >= 3 T=0 gradings that flip (DeepSeek, GLM; s0-s3) -- as LAB grades
  self T=1        share of (pair, judge) with >= 4 T=1 gradings that flip (DeepSeek, GLM; s11-s15)
  pass K3 / oss   share of PASS over all those grades, per answer -- difficulty and discrimination must not drift
Two scopes: "targeted" (the round-1 candidates, minus verified rubric errors) and "rubric" (every criterion of the
targeted tasks: the benchmark-level effect, diluted by the criteria nobody touched).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from lhr.analysis.rewrite_eval import J3, OPEN, T0_IDX, T1_IDX, _file_verdicts, read_jsonl, verdict
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT

D1 = REPO_ROOT / "data" / "d1"


def arm_suffix(arm: str) -> str:
    return "" if arm in ("k3", "", None) else f"_{arm}"


def arm_tag(arm: str, r: int) -> str:
    return f"r{r}" + ("" if arm in ("k3", "", None) else arm)


def rounds_done(arm: str, d1: Path) -> list[int]:
    out = []
    r = 1
    while (d1 / f"round{r}" / f"decisions{arm_suffix(arm)}.jsonl").exists():
        out.append(r)
        r += 1
    return out


def accepted_by_round(arm: str, d1: Path, upto: int, with_resolved: bool = False) -> dict[tuple[str, str], str]:
    """(task, criterion) -> score tag of its latest kept rewrite. A winner that FAILED confirmation on fresh
    repeats, or that was reverted after the out-of-sample test (data/d1/oos/rejected.jsonl), is dropped (falls
    back to an earlier kept rewrite or the original)."""
    acc: dict[tuple[str, str], str] = {}
    reverted = {(x["task"], x["id"]) for x in read_jsonl(d1 / "oos" / "rejected.jsonl")}  # failed out of sample
    for r in range(1, upto + 1):
        for x in read_jsonl(d1 / f"round{r}" / f"decisions{arm_suffix(arm)}.jsonl"):
            if x.get("confirmed") is False or (x["task"], x["id"]) in reverted:
                continue
            if x.get("accepted") or (with_resolved and x.get("resolved")):
                acc[(x["task"], x["id"])] = x.get("tag") or arm_tag(arm, r)  # later supersedes earlier
    return acc


def pair_stats(root: Path, run: str, cid: str, tag: str | None) -> dict:
    j3 = [verdict(root, run, j, cid, tag, 0) for j in J3]
    t0 = [[verdict(root, run, j, cid, tag, k) for k in T0_IDX] for j in OPEN]
    t1 = [[verdict(root, run, j, cid, tag, k) for k in T1_IDX] for j in OPEN]
    t0 = [[v for v in vs if v] for vs in t0]
    t1 = [[v for v in vs if v] for vs in t1]
    t0 = [vs for vs in t0 if len(vs) >= 3]
    t1 = [vs for vs in t1 if len(vs) >= 4]
    allv = [v for v in j3 if v] + [v for vs in t0 + t1 for v in vs]
    return {"xj": (int(len(set(j3)) > 1) if all(j3) else None),
            "t0_u": sum(len(set(vs)) > 1 for vs in t0), "t0_n": len(t0),
            "t1_u": sum(len(set(vs)) > 1 for vs in t1), "t1_n": len(t1),
            "n_pass": sum(v == "pass" for v in allv), "n_all": len(allv)}


def base_runs(d1: Path) -> dict[str, list[str]]:
    """task -> base answer runs, from round 1's run list (perturbation runs excluded)."""
    runs = [x for x in (d1 / "round1" / "runs.txt").read_text(encoding="utf-8").split()
            if x.strip() and not x.startswith("perturb/")]
    out: dict[str, list[str]] = {}
    for r in runs:
        out.setdefault("/".join(r.split("/")[:-2]), []).append(r)
    return out


def task_criteria(root: Path, runs: list[str]) -> list[str]:
    """Every criterion id graded on these answers (from DeepSeek's Phase 1 scores)."""
    ids: set[str] = set()
    for r in runs:
        ids |= set(_file_verdicts(str(root / r / "lhr_scores" / "deepseek-v4p1-flash.json")))
    return sorted(ids)


def curve(arms: list[str], root: Path = EXPORT_ROOT, d1: Path = D1) -> pd.DataFrame:
    by_task = base_runs(d1)
    targeted = {(c["task"], c["id"]) for c in read_jsonl(d1 / "round1" / "candidates.jsonl")
                if not c.get("skip") and not c.get("excluded")}
    excluded = {(c["task"], c["id"]) for c in read_jsonl(d1 / "round1" / "candidates.jsonl") if c.get("excluded")}
    rubric = [(t, c) for t, runs in by_task.items() for c in task_criteria(root, runs) if (t, c) not in excluded]
    rows = []
    for arm in arms:
        done = rounds_done(arm, d1)
        for k, with_res in [(k, w) for k in [0, *done] for w in (False, True)]:
            acc = accepted_by_round(arm, d1, k, with_res)
            for scope, keys in (("targeted", sorted(targeted)), ("rubric", rubric)):
                tot = {"xj": 0, "xj_n": 0, "t0_u": 0, "t0_n": 0, "t1_u": 0, "t1_n": 0}
                pas = {}
                for t, c in keys:
                    tag = acc.get((t, c))
                    for run in by_task.get(t, []):
                        s = pair_stats(root, run, c, tag)
                        if s["xj"] is not None:
                            tot["xj"] += s["xj"]
                            tot["xj_n"] += 1
                        for f in ("t0_u", "t0_n", "t1_u", "t1_n"):
                            tot[f] += s[f]
                        pol = run.split("/")[-2]
                        a, b = pas.get(pol, (0, 0))
                        pas[pol] = (a + s["n_pass"], b + s["n_all"])
                row = {"arm": arm, "set": "accepted+resolved" if with_res else "accepted", "round": k,
                       "scope": scope, "criteria": len(keys),
                       "accepted": sum(1 for x in keys if x in acc),
                       "inter_judge": tot["xj"] / tot["xj_n"] if tot["xj_n"] else np.nan,
                       "self_t0": tot["t0_u"] / tot["t0_n"] if tot["t0_n"] else np.nan,
                       "self_t1": tot["t1_u"] / tot["t1_n"] if tot["t1_n"] else np.nan,
                       "pairs": tot["xj_n"], "t0_n": tot["t0_n"], "t1_n": tot["t1_n"]}
                for pol, (a, b) in sorted(pas.items()):
                    row[f"pass_{pol}"] = a / b if b else np.nan
                rows.append(row)
    return pd.DataFrame(rows)


def render(df: pd.DataFrame) -> str:
    L = ["# D1.2 -- rewrite loop hill-climb", "",
         "State after each round = latest accepted rewrite per criterion, else the original (round 0 = LAB as is). "
         "Rates over (criterion, answer) pairs on the K3 and gpt-oss answers; self-disagreement over (pair, judge).", ""]
    pcols = [c for c in df.columns if c.startswith("pass_")]
    for scope, title in (("targeted", "Targeted criteria"), ("rubric", "Every criterion of the targeted tasks")):
        s = df[df.scope == scope]
        if s.empty:
            continue
        L += [f"## {title} ({int(s.criteria.iloc[0])} criteria)", "",
              "| arm | set | round | rewrites in use | inter-judge | self T=0 | self T=1 | " + " | ".join(pcols) + " |",
              "|---|---|---|---|---|---|---|" + "---|" * len(pcols)]
        for r in s.to_dict("records"):
            L.append(f"| {r['arm']} | {r['set']} | {r['round']} | {r['accepted']} | {r['inter_judge']:.1%} | {r['self_t0']:.1%} | "
                     f"{r['self_t1']:.1%} | " + " | ".join(f"{r[c]:.0%}" for c in pcols) + " |")
        L.append("")
    L += ["Pass-rate columns are guardrails, not targets: they should stay roughly flat. A climb that moves them a lot "
          "changed what the benchmark measures.", ""]
    return "\n".join(L)


def plot(df: pd.DataFrame, path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    stats = [("accepted", "accepted rewrites", False), ("inter_judge", "inter-judge disagreement", True),
             ("self_t0", "self-disagreement, T=0", True), ("self_t1", "self-disagreement, T=1", True)]
    scopes = [s for s in ("targeted", "rubric") if (df.scope == s).any()]
    fig, axes = plt.subplots(len(scopes), len(stats), figsize=(13, 3.1 * len(scopes)), squeeze=False)
    colors = {"k3": "#7f7f7f", "astra": "#3b6fb6"}
    for i, scope in enumerate(scopes):
        for j, (col, name, pct) in enumerate(stats):
            ax = axes[i][j]
            for (arm, st), s in df[df.scope == scope].groupby(["arm", "set"]):
                y = s[col] * (100 if pct else 1)
                ax.plot(s["round"], y, marker="o", label=f"{arm} {st}", color=colors.get(arm),
                        linestyle="--" if st != "accepted" else "-")
            ax.set_title(f"{name}\n({scope})", fontsize=9)
            ax.set_xlabel("round")
            if pct:
                ax.set_ylabel("%")
            ax.set_xticks(sorted(df["round"].unique()))
            ax.spines[["top", "right"]].set_visible(False)
    axes[0][0].legend(fontsize=8)
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arms", default="k3,astra", help="comma list; k3 = the default arm")
    a = ap.parse_args(argv)
    arms = [x for x in a.arms.split(",") if x and (x == "k3" or (D1 / "round1" / f"rewrites_{x}.jsonl").exists())]
    df = curve(arms)
    out_csv = REPO_ROOT / "results" / "d1" / "rewrite_curve.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    md = render(df)
    out_md = REPO_ROOT / "results" / "tables" / "d1_rewrite_curve.md"
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text(md, encoding="utf-8")
    plot(df, REPO_ROOT / "results" / "figures" / "d1_rewrite_curve.png")
    print(md)
    print(f"-> {out_md.relative_to(REPO_ROOT)}, {out_csv.relative_to(REPO_ROOT)}, results/figures/d1_rewrite_curve.png")


if __name__ == "__main__":
    main()
