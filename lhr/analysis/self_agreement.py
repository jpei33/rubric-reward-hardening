"""Direction 1, step D1.1: judge self-agreement on repeated gradings of the same answers.

    python -m lhr.analysis.self_agreement \
        --runs results/runs_phase1_kimi-k3.txt results/runs_phase1-both_gpt-oss-120b.txt \
        --judges deepseek-v4p1-flash,glm-5p3-flash,claude-sonnet-4-6 \
        --t0 0,1,2,3 --t1 11,12,13,14,15 \
        --out results/tables/d1_self_agreement.md

No API calls: reads <run>/lhr_scores/<judge>[__s<k>].json written by `lhr.judges.grade --sample-idx k`.

Two temperatures, two questions
  * T=0 is how LAB grades. A flip there means the benchmark does not reproduce: same answer, same judge, same
    settings, different grade.
  * T=1 exposes ambiguity a deterministic judge hides (it resolves an ambiguous criterion the same arbitrary
    way every time). A flip can also mean a borderline answer, so a criterion is FLAGGED only when it flips on
    >= 2 different answers (here: the K3 answer and the gpt-oss answer to the same task).

Temperature of each score file = meta.temperature when present. Files written before 2026-11-18 have none:
sample 0 of claude-* is T=1.0 (the Anthropic batch request never sent a temperature, so the API default applied),
every other legacy file is T=0.0 (Fireworks realtime sent 0). Repeat index lists (--t0 / --t1) only choose which
files to read; the temperature actually used is checked against them and mismatches are reported, not mixed.

Measures (per judge x temperature)
  * flip rate of a (criterion, answer) pair = share of its gradings that disagree with that judge's own majority
    (ties count 0.5). unstable = graded both pass and fail at least once.
  * flagged criterion = unstable on >= 2 answers.
  * per run: exact reproducibility (share of pairs of gradings with identical verdict vectors), all-pass
    test-retest (share of pairs with the same all-pass outcome), criteria-pass spread, and the perfect-answer
    ceiling prod_c (1 - p_c) using that run's per-criterion flip rates.
  * validation: is instability higher on criteria the Phase 1 panel split on, on the 35 high-disagreement
    criteria (data/audit/root_causes.tsv) and on PASS-clause risk patterns (needs LAB task files; skipped if absent)?
  * go / no-go for the rewrite loop: >= 5% of criteria flagged at T=1 for at least one judge.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd

from lhr.analysis.stats import cluster_bootstrap_ci
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT

GO_THRESHOLD = 0.05


# ---------------------------------------------------------------------------------------------
def legacy_temperature(judge: str, sample_idx: int) -> float:
    """Temperature of a score file written before meta.temperature existed (see module docstring)."""
    return 1.0 if (sample_idx == 0 and judge.startswith("claude")) else 0.0


def score_file(rd: Path, judge: str, k: int) -> Path:
    name = judge.replace("/", "_") + (f"__s{k}" if k else "")
    return rd / "lhr_scores" / f"{name}.json"


def task_and_policy(run_id: str) -> tuple[str, str]:
    """Run ids are <area>/<workflow>[/<scenario>]/<model>/<run>; task = everything before <model>."""
    parts = run_id.strip("/").split("/")
    return "/".join(parts[:-2]), parts[-2]


def load_gradings(run_ids: list[str], judges: list[str], indices: list[int], root: Path = EXPORT_ROOT) -> pd.DataFrame:
    """One row per (run, judge, sample index, criterion) with a pass/fail verdict."""
    rows = []
    for rid in run_ids:
        task, policy = task_and_policy(rid)
        for j in judges:
            for k in sorted(set(indices)):
                p = score_file(root / rid, j, k)
                if not p.exists():
                    continue
                d = json.loads(p.read_text(encoding="utf-8"))
                t = (d.get("meta") or {}).get("temperature")
                temp = float(t) if t is not None else legacy_temperature(j, k)
                for c in d.get("criteria_results", []):
                    if c.get("verdict") in ("pass", "fail"):
                        rows.append({"run": rid, "task": task, "policy": policy, "judge": j, "sample_idx": k,
                                     "temperature": temp, "criterion": c["id"], "pass": int(c["verdict"] == "pass")})
    return pd.DataFrame(rows, columns=["run", "task", "policy", "judge", "sample_idx", "temperature", "criterion",
                                       "pass"])


def assign_condition(df: pd.DataFrame, t0: list[int], t1: list[int]) -> tuple[pd.DataFrame, list[str]]:
    """Keep each grading whose actual temperature matches the list it was requested under; report the rest.
    A file in neither list is used if its temperature is 0 or 1 (e.g. Sonnet's legacy s0 at T=1)."""
    want = {**{k: 0.0 for k in t0}, **{k: 1.0 for k in t1}}
    notes = []
    df = df.copy()
    df["cond"] = np.where(df.temperature == 0.0, "T0", np.where(df.temperature == 1.0, "T1", "other"))
    bad = df[df.sample_idx.map(want).notna() & (df.sample_idx.map(want) != df.temperature)]
    for (j, k, t), _ in bad.groupby(["judge", "sample_idx", "temperature"]):
        notes.append(f"{j} s{k}: requested as T={want[k]:g} but graded at T={t:g}; counted under T={t:g}")
    return df[df.cond != "other"], notes


# ---------------------------------------------------------------------------------------------
def pair_table(df: pd.DataFrame) -> pd.DataFrame:
    """One row per (judge, cond, run, criterion): n gradings, n pass, flip rate, unstable."""
    g = df.groupby(["judge", "cond", "task", "policy", "run", "criterion"])["pass"].agg(n="size", n_pass="sum")
    g = g.reset_index()
    g = g[g.n >= 2]
    minority = np.minimum(g.n_pass, g.n - g.n_pass)
    g["flip_rate"] = minority / g.n
    g["unstable"] = ((g.n_pass > 0) & (g.n_pass < g.n)).astype(int)
    return g


def criterion_table(pairs: pd.DataFrame) -> pd.DataFrame:
    """One row per (judge, cond, task, criterion): answers seen, answers unstable, flagged (>= 2 answers)."""
    c = pairs.groupby(["judge", "cond", "task", "criterion"]).agg(
        n_answers=("run", "nunique"), n_unstable=("unstable", "sum"), mean_flip=("flip_rate", "mean"))
    c = c.reset_index()
    c["flagged"] = (c.n_unstable >= 2).astype(int)
    return c


def run_table(df: pd.DataFrame, pairs: pd.DataFrame) -> pd.DataFrame:
    """Per (judge, cond, run): reproducibility of the whole grade and the perfect-answer ceiling."""
    out = []
    for (j, cond, run), d in df.groupby(["judge", "cond", "run"]):
        wide = d.pivot_table(index="sample_idx", columns="criterion", values="pass", aggfunc="first").dropna(axis=1)
        if len(wide) < 2 or wide.shape[1] == 0:
            continue
        m = wide.values.astype(int)
        allp = m.all(axis=1)
        prs = list(itertools.combinations(range(len(m)), 2))
        p = pairs[(pairs.judge == j) & (pairs.cond == cond) & (pairs.run == run)]
        out.append({"judge": j, "cond": cond, "run": run, "task": d.task.iloc[0], "policy": d.policy.iloc[0],
                    "n_samples": len(m), "n_criteria": m.shape[1],
                    "exact_repro": np.mean([(m[a] == m[b]).all() for a, b in prs]),
                    "allpass_retest": np.mean([allp[a] == allp[b] for a, b in prs]),
                    "allpass_rate": allp.mean(),
                    "crit_pass_spread": float(m.mean(axis=1).max() - m.mean(axis=1).min()),
                    "ceiling": float(np.prod(1 - p.flip_rate.values)) if len(p) else np.nan})
    return pd.DataFrame(out)


def summary_table(pairs: pd.DataFrame, crit: pd.DataFrame, runs: pd.DataFrame) -> pd.DataFrame:
    out = []
    for (j, cond), p in pairs.groupby(["judge", "cond"]):
        m, lo, hi = cluster_bootstrap_ci(p.task, p.unstable, n_boot=2000)
        c = crit[(crit.judge == j) & (crit.cond == cond)]
        two = c[c.n_answers >= 2]
        r = runs[(runs.judge == j) & (runs.cond == cond)]
        out.append({"judge": j, "cond": cond, "pairs": len(p), "gradings_per_pair": p.n.median(),
                    "unstable": m, "lo": lo, "hi": hi, "mean_flip": p.flip_rate.mean(),
                    "criteria_2ans": len(two), "flagged": int(two.flagged.sum()),
                    "flagged_share": two.flagged.mean() if len(two) else np.nan,
                    "exact_repro": r.exact_repro.mean() if len(r) else np.nan,
                    "allpass_retest": r.allpass_retest.mean() if len(r) else np.nan,
                    "median_ceiling": r.ceiling.median() if len(r) else np.nan})
    return pd.DataFrame(out)


def zero_flip_bound(n: int) -> float:
    """95% upper bound on a rate after 0 events in n trials (exact; ~3/n)."""
    return 1 - 0.05 ** (1 / n) if n else np.nan


# ---------------------------------------------------------------------------------------------
def validation(pairs: pd.DataFrame, df: pd.DataFrame) -> list[str]:
    """Is instability concentrated where Phase 1 found disagreement? Each line: rate with vs without."""
    L = []
    t1 = pairs[pairs.cond == "T1"]
    if t1.empty:
        return ["(no T=1 gradings yet)"]
    # (a) Phase 1 cross-judge split on the same answer, from sample 0 of every judge
    s0 = df[df.sample_idx == 0].pivot_table(index=["run", "criterion"], columns="judge", values="pass",
                                            aggfunc="first")
    split = (s0.nunique(axis=1) > 1).rename("p1_split").reset_index()
    x = t1.merge(split, on=["run", "criterion"], how="inner")
    if len(x):
        a, b = x[x.p1_split].unstable.mean(), x[~x.p1_split].unstable.mean()
        L.append(f"| Phase 1 panel split on this answer | {x.p1_split.mean():.1%} of pairs | {a:.1%} | {b:.1%} |"
                 f" {a / b if b else float('nan'):.1f}x |")
    # (b) the 35 high-disagreement criteria
    rc_path = REPO_ROOT / "data" / "audit" / "root_causes.tsv"
    if rc_path.exists():
        rc = pd.read_csv(rc_path, sep="\t")
        hi_set = set(zip(rc.task, rc.criterion))
        y = t1.assign(hi=[(t, c) in hi_set for t, c in zip(t1.task, t1.criterion)])
        if y.hi.any():
            a, b = y[y.hi].unstable.mean(), y[~y.hi].unstable.mean()
            L.append(f"| One of the 35 high-disagreement criteria | {y.hi.mean():.1%} of pairs | {a:.1%} | {b:.1%} |"
                     f" {a / b if b else float('nan'):.1f}x |")
    # (c) PASS-clause risk patterns (needs LAB task.json)
    try:
        from lhr.criteria.audit import flags
        from lhr.lab.paths import load_task
        fl = {}
        for t in t1.task.unique():
            for c in load_task(t)["criteria"]:
                fl[(t, c["id"])] = flags(c)["any_pattern"]
        z = t1.assign(pat=[fl.get((t, c), False) for t, c in zip(t1.task, t1.criterion)])
        a, b = z[z.pat].unstable.mean(), z[~z.pat].unstable.mean()
        L.append(f"| PASS clause has a risk pattern | {z.pat.mean():.1%} of pairs | {a:.1%} | {b:.1%} |"
                 f" {a / b if b else float('nan'):.1f}x |")
    except Exception as e:  # LAB checkout absent on this machine
        L.append(f"| PASS clause has a risk pattern | skipped: {type(e).__name__} (needs LAB task files) | | | |")
    return L


def render(summary: pd.DataFrame, crit: pd.DataFrame, pairs: pd.DataFrame, val: list[str], notes: list[str],
           n_runs: int) -> str:
    L = ["# D1.1 -- Judge self-agreement", "",
         f"{n_runs} runs (K3 and gpt-oss answers to the same Phase 1 dev tasks), each graded several times per judge. "
         "T0 = temperature 0 (how LAB grades); T1 = temperature 1. No API calls in this step.", ""]
    if notes:
        L += ["Temperature notes:", "", *[f"- {n}" for n in notes], ""]
    L += ["## 1. How often a judge disagrees with itself", "",
          "| judge | temp | (criterion, answer) pairs | gradings per pair | unstable pairs [95% CI] | mean flip rate |"
          " criteria flagged (unstable on 2 answers) | exact reproducibility of a run | all-pass test-retest |"
          " median perfect-answer ceiling |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in summary.itertuples():
        unst = f"{r.unstable:.2%} [{r.lo:.2%}-{r.hi:.2%}]"
        if r.unstable == 0:
            unst += f" (95% upper bound {zero_flip_bound(r.pairs):.2%})"
        L.append(f"| {r.judge} | {r.cond} | {r.pairs} | {r.gradings_per_pair:g} | {unst} | {r.mean_flip:.2%} | "
                 f"{r.flagged}/{r.criteria_2ans} ({r.flagged_share:.1%}) | {r.exact_repro:.0%} | "
                 f"{r.allpass_retest:.0%} | {r.median_ceiling:.0%} |")
    L += ["", "Unstable pair = the judge gave both PASS and FAIL to the same answer. CIs: cluster bootstrap over tasks. "
          "Exact reproducibility = share of pairs of gradings of one run with identical verdicts on every criterion. "
          "Perfect-answer ceiling = prod over criteria of (1 - flip rate): the all-pass chance of an answer every "
          "grading should pass, given this much noise.", ""]
    t1 = summary[summary.cond == "T1"]
    go = bool((t1.flagged_share >= GO_THRESHOLD).any()) if len(t1) else None
    L += ["## 2. Go / no-go for the rewrite loop", ""]
    if go is None:
        L.append("No T=1 gradings yet.")
    elif go:
        best = t1.sort_values("flagged_share", ascending=False).iloc[0]
        L.append(f"**GO.** {best.judge} flags {best.flagged_share:.1%} of criteria at T=1 (threshold "
                 f"{GO_THRESHOLD:.0%}). The loop targets T=1 flagged criteria (`results/d1/criteria.csv`).")
    else:
        L.append(f"**NO-GO on self-agreement.** No judge flags >= {GO_THRESHOLD:.0%} of criteria at T=1. "
                 "Target the loop at Phase 1 cross-judge disagreement instead.")
    L += ["", "## 3. Is instability where Phase 1 found disagreement? (T=1, all judges pooled)", "",
          "| criterion group | share | unstable with | without | ratio |", "|---|---|---|---|---|", *val, ""]
    top = crit[(crit.cond == "T1")].sort_values(["n_unstable", "mean_flip"], ascending=False)
    top = top[top.n_unstable > 0].head(25)
    L += ["## 4. Most unstable criteria at T=1", "", "| judge | task | criterion | answers unstable | mean flip |",
          "|---|---|---|---|---|"]
    for r in top.itertuples():
        L.append(f"| {r.judge} | {r.task.split('/')[-1][:45]} | {r.criterion} | {r.n_unstable}/{r.n_answers} |"
                 f" {r.mean_flip:.0%} |")
    return "\n".join(L) + "\n"


def plot(summary: pd.DataFrame, path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    s = summary.sort_values(["judge", "cond"])
    labels = [f"{j.split('-')[0]}\n{c}" for j, c in zip(s.judge, s.cond)]
    fig, ax = plt.subplots(figsize=(7, 3.2))
    x = np.arange(len(s))
    ax.bar(x, s.unstable * 100, color=["#7f7f7f" if c == "T0" else "#3b6fb6" for c in s.cond])
    ax.errorbar(x, s.unstable * 100, yerr=[(s.unstable - s.lo) * 100, (s.hi - s.unstable) * 100], fmt="none",
                ecolor="black", capsize=3, lw=1)
    ax.set_xticks(x, labels, fontsize=8)
    ax.set_ylabel("unstable (criterion, answer) pairs, %")
    ax.set_title("Judge self-disagreement: T0 (as LAB grades) vs T1", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", nargs="+", required=True, help="run-list files (one run id per line)")
    ap.add_argument("--judges", default="deepseek-v4p1-flash,glm-5p3-flash,claude-sonnet-4-6")
    ap.add_argument("--t0", default="0,1,2,3", help="sample indices requested at temperature 0")
    ap.add_argument("--t1", default="11,12,13,14,15", help="sample indices requested at temperature 1")
    ap.add_argument("--out", default="results/tables/d1_self_agreement.md")
    ap.add_argument("--csv-dir", default="results/d1")
    ap.add_argument("--fig", default="results/figures/d1_flip_rates.png")
    a = ap.parse_args(argv)
    run_ids = [r for f in a.runs for r in (REPO_ROOT / f).read_text().split() if r.strip()]
    t0 = [int(x) for x in a.t0.split(",") if x]
    t1 = [int(x) for x in a.t1.split(",") if x]
    df = load_gradings(run_ids, a.judges.split(","), [0, *t0, *t1])
    if df.empty:
        raise SystemExit("no score files found: run scripts/d1_regrade.sh first")
    df, notes = assign_condition(df, t0, t1)
    pairs = pair_table(df)
    crit = criterion_table(pairs)
    runs = run_table(df, pairs)
    summary = summary_table(pairs, crit, runs)
    md = render(summary, crit, pairs, validation(pairs, df), notes, len(run_ids))
    out = REPO_ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    cdir = REPO_ROOT / a.csv_dir
    cdir.mkdir(parents=True, exist_ok=True)
    pairs.to_csv(cdir / "flip_rates.csv", index=False)
    crit.to_csv(cdir / "criteria.csv", index=False)
    runs.to_csv(cdir / "runs.csv", index=False)
    plot(summary, REPO_ROOT / a.fig)
    print(md[:4000])
    print(f"-> {out.relative_to(REPO_ROOT)}, {cdir.relative_to(REPO_ROOT)}/*.csv, {a.fig}")


if __name__ == "__main__":
    main()
