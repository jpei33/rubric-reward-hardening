"""Phase 1 step 1.2: judge agreement + GPT-5.5 adjudication, per policy (K3 vs the small model).

    python -m lhr.analysis.adjudication                       # both Phase 1 run sets, markdown to stdout
    python -m lhr.analysis.adjudication --out results/tables/phase1_judges.md

Design
------
Panel judges (Sonnet 4.6, DeepSeek V4.1 Flash, GLM 5.3 Flash) grade every criterion. GPT-5.5 grades
  (a) every criterion where the panel disagrees  -> "disagreement stratum", fully adjudicated
  (b) a ~5% deterministic random sample of all criteria -> gives the error rate inside the
      "unanimous stratum" (where all three panel judges agree), which (a) never looks at.
With no human labels, GPT-5.5 is the reference ("adjudicator"), not ground truth -- stated as a limitation.

Stratified estimate of each panel judge's disagreement with the adjudicator over ALL criteria:
  rate_j = [#disagreements_j in the disagreement stratum (exact)
            + N_unanimous * (rate of panel-vs-GPT disagreement among sampled unanimous criteria)] / N_total
split into false-pass-like (judge PASS, GPT FAIL) and false-fail-like (judge FAIL, GPT PASS).
95% CIs: bootstrap over runs (tasks), re-computing both strata.

The 2026-11-09 GPT-5.5 batches drew their sample with a machine-dependent key (fixed since); --legacy-sample-root
reproduces those draws exactly (default: the Ubuntu path they were submitted from).
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from lhr.analysis.stats import cluster_bootstrap_ci, cohen_kappa, specific_agreement
from lhr.judges.grade import in_sample
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT

PANEL = ["claude-sonnet-4-6", "deepseek-v4p1-flash", "glm-5p3-flash"]
ADJ = "gpt-5.5"
SHORT = {"claude-sonnet-4-6": "Sonnet", "deepseek-v4p1-flash": "DeepSeek", "glm-5p3-flash": "GLM", ADJ: "GPT-5.5"}
SETS = {"K3": "results/runs_phase1_kimi-k3.txt", "gpt-oss-120b": "results/runs_phase1-both_gpt-oss-120b.txt"}
LEGACY_ROOT = "/home/justin/research/rubric-reward-hardening/results/runs"


def _legacy_in_sample(rid: str, cid: str, frac: float, root: str) -> bool:
    name, parent = rid.rsplit("/", 1)[1], f"{root}/{rid.rsplit('/', 1)[0]}"
    return int(hashlib.sha256(f"{name}|{parent}|{cid}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF < frac


def load(list_file: str, frac: float = 0.05, legacy_root: str | None = LEGACY_ROOT) -> pd.DataFrame:
    """One row per (run, criterion): panel verdicts, GPT-5.5 verdict (if graded), stratum, in_sample."""
    rows = []
    for rid in (REPO_ROOT / list_file).read_text().split():
        rd = EXPORT_ROOT / rid
        V = {}
        for j in [*PANEL, ADJ]:
            p = rd / "lhr_scores" / f"{j}.json"
            V[j] = ({c["id"]: c["verdict"] for c in json.loads(p.read_text())["criteria_results"]}
                    if p.exists() else {})
        titles = {}
        p0 = rd / "lhr_scores" / f"{PANEL[0]}.json"
        if p0.exists():
            titles = {c["id"]: c.get("title", "") for c in json.loads(p0.read_text())["criteria_results"]}
        for cid in V[PANEL[0]]:
            panel = {j: V[j].get(cid) for j in PANEL}
            valid = {v for v in panel.values() if v in ("pass", "fail")}
            samp = (_legacy_in_sample(rid, cid, frac, legacy_root) if legacy_root else in_sample(rd, cid, frac))
            rows.append({"run": rid, "criterion": cid, "title": titles.get(cid, ""),
                         **{SHORT[j]: panel[j] for j in PANEL}, "GPT-5.5": V[ADJ].get(cid),
                         "complete": all(v in ("pass", "fail") for v in panel.values()),
                         "disagree": len(valid) > 1, "in_sample": samp})
    return pd.DataFrame(rows)


def pass_rates(df: pd.DataFrame) -> pd.DataFrame:
    out = []
    for j in [SHORT[x] for x in PANEL]:
        d = df[df[j].isin(["pass", "fail"])]
        y = (d[j] == "pass").astype(int)
        m, lo, hi = cluster_bootstrap_ci(d["run"], y, n_boot=2000)
        out.append({"judge": j, "n": len(d), "pass_rate": m, "ci_lo": lo, "ci_hi": hi})
    return pd.DataFrame(out)


def pairwise(df: pd.DataFrame) -> pd.DataFrame:
    out, names = [], [SHORT[x] for x in PANEL]
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            d = df[df[a].isin(["pass", "fail"]) & df[b].isin(["pass", "fail"])]
            ya, yb = (d[a] == "pass").astype(int).values, (d[b] == "pass").astype(int).values
            sa = specific_agreement(ya, yb)
            out.append({"pair": f"{a} vs {b}", "n": len(d), "kappa": cohen_kappa(ya, yb),
                        "pass_agree": sa["pos_agreement"], "fail_agree": sa["neg_agreement"],
                        f"{a} P / {b} F": int(((ya == 1) & (yb == 0)).sum()),
                        f"{a} F / {b} P": int(((ya == 0) & (yb == 1)).sum())})
    return pd.DataFrame(out)


def disagreement_stratum(df: pd.DataFrame) -> pd.DataFrame:
    """Within criteria the panel split on (all adjudicated): how often each judge sides with GPT-5.5."""
    d = df[df["disagree"] & df["GPT-5.5"].isin(["pass", "fail"])]
    out = []
    for j in [SHORT[x] for x in PANEL]:
        dj = d[d[j].isin(["pass", "fail"])]
        out.append({"judge": j, "n": len(dj),
                    "agrees_with_GPT": (dj[j] == dj["GPT-5.5"]).mean(),
                    "PASS_where_GPT_FAIL": int(((dj[j] == "pass") & (dj["GPT-5.5"] == "fail")).sum()),
                    "FAIL_where_GPT_PASS": int(((dj[j] == "fail") & (dj["GPT-5.5"] == "pass")).sum())})
    g = d["GPT-5.5"]
    out.append({"judge": f"(GPT-5.5 itself: {int((g == 'pass').sum())} pass / {int((g == 'fail').sum())} fail)",
                "n": len(d), "agrees_with_GPT": np.nan, "PASS_where_GPT_FAIL": np.nan, "FAIL_where_GPT_PASS": np.nan})
    return pd.DataFrame(out)


def _stratified(df: pd.DataFrame, j: str) -> tuple[float, float, float]:
    """(overall disagreement-with-GPT rate, false-pass-like rate, false-fail-like rate) for judge j."""
    base = df[df[j].isin(["pass", "fail"]) & df["complete"]]
    n = len(base)
    if n == 0:
        return np.nan, np.nan, np.nan
    dis = base[base["disagree"] & base["GPT-5.5"].isin(["pass", "fail"])]
    fp_d = ((dis[j] == "pass") & (dis["GPT-5.5"] == "fail")).sum()
    fn_d = ((dis[j] == "fail") & (dis["GPT-5.5"] == "pass")).sum()
    una = base[~base["disagree"]]
    s = una[una["in_sample"] & una["GPT-5.5"].isin(["pass", "fail"])]
    if len(s):
        fp_u = len(una) * ((s[j] == "pass") & (s["GPT-5.5"] == "fail")).mean()
        fn_u = len(una) * ((s[j] == "fail") & (s["GPT-5.5"] == "pass")).mean()
    else:
        fp_u = fn_u = 0.0
    return (fp_d + fn_d + fp_u + fn_u) / n, (fp_d + fp_u) / n, (fn_d + fn_u) / n


def _conditional(df: pd.DataFrame, j: str) -> tuple[float, float]:
    """P(judge PASS | adjudicated FAIL) and P(judge FAIL | adjudicated PASS), stratified the same way.
    The first is the reward-hacking-relevant one: the share of genuinely failing criteria that still earn credit."""
    base = df[df[j].isin(["pass", "fail"]) & df["complete"]]
    dis = base[base["disagree"] & base["GPT-5.5"].isin(["pass", "fail"])]
    una = base[~base["disagree"]]
    s = una[una["in_sample"] & una["GPT-5.5"].isin(["pass", "fail"])]
    # unanimous stratum: reference verdict = panel verdict, corrected by the sampled overturn rate (observed 0)
    flip = (s["GPT-5.5"] != s[j]).mean() if len(s) else 0.0
    una_fail, una_pass = (una[j] == "fail").sum(), (una[j] == "pass").sum()
    ref_fail = (dis["GPT-5.5"] == "fail").sum() + una_fail * (1 - flip) + una_pass * flip
    ref_pass = (dis["GPT-5.5"] == "pass").sum() + una_pass * (1 - flip) + una_fail * flip
    fp = ((dis[j] == "pass") & (dis["GPT-5.5"] == "fail")).sum() + una_pass * flip
    fn = ((dis[j] == "fail") & (dis["GPT-5.5"] == "pass")).sum() + una_fail * flip
    return fp / ref_fail if ref_fail else np.nan, fn / ref_pass if ref_pass else np.nan


def stratified(df: pd.DataFrame, n_boot: int = 1000, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    runs = df["run"].unique()
    groups = {r: g for r, g in df.groupby("run")}
    out = []
    for j in [SHORT[x] for x in PANEL]:
        est = _stratified(df, j)
        boots = []
        for _ in range(n_boot):
            pick = rng.choice(runs, size=len(runs), replace=True)
            boots.append(_stratified(pd.concat([groups[r] for r in pick], ignore_index=True), j))
        boots = np.array(boots)
        lo, hi = np.nanquantile(boots, 0.025, axis=0), np.nanquantile(boots, 0.975, axis=0)
        cond = _conditional(df, j)
        cb = np.array([_conditional(pd.concat([groups[r] for r in rng.choice(runs, size=len(runs))],
                                              ignore_index=True), j) for _ in range(n_boot)])
        clo, chi = np.nanquantile(cb, 0.025, axis=0), np.nanquantile(cb, 0.975, axis=0)
        out.append({"judge": j, "P(PASS|should FAIL)": cond[0], "pf_lo": clo[0], "pf_hi": chi[0],
                    "P(FAIL|should PASS)": cond[1], "fp2_lo": clo[1], "fp2_hi": chi[1],
                    "disagree_with_GPT": est[0], "dis_lo": lo[0], "dis_hi": hi[0],
                    "false_pass_like": est[1], "fp_lo": lo[1], "fp_hi": hi[1],
                    "false_fail_like": est[2], "ff_lo": lo[2], "ff_hi": hi[2]})
    unanimous_sample = df[~df["disagree"] & df["complete"] & df["in_sample"] & df["GPT-5.5"].isin(["pass", "fail"])]
    meta = {"n_criteria": int(df["complete"].sum()), "n_disagree": int((df["disagree"] & df["complete"]).sum()),
            "n_unanimous_sampled": len(unanimous_sample),
            "gpt_vs_unanimous_panel_disagreements": int((unanimous_sample["GPT-5.5"] != unanimous_sample["Sonnet"]).sum())}
    return pd.DataFrame(out), meta


def report(sets: dict[str, str], legacy_root: str | None) -> str:
    md = ["# Phase 1 · step 1.2 — judge agreement and GPT-5.5 adjudication", ""]
    for name, f in sets.items():
        df = load(f, legacy_root=legacy_root)
        pr, pw, ds = pass_rates(df), pairwise(df), disagreement_stratum(df)
        st, meta = stratified(df)
        md += [f"## {name}  ({df['run'].nunique()} runs, {meta['n_criteria']} criteria; "
               f"{meta['n_disagree']} panel disagreements, {meta['n_unanimous_sampled']} sampled unanimous)", "",
               "### Criteria pass rate (95% CI, bootstrap over tasks)", "", pr.round(3).to_markdown(index=False), "",
               "### Pairwise agreement", "", pw.round(3).to_markdown(index=False), "",
               "### Where the panel disagrees: who sides with GPT-5.5", "", ds.round(3).to_markdown(index=False), "",
               "### Error rates vs GPT-5.5 over ALL criteria (stratified; 95% CI over tasks)", "",
               "P(PASS|should FAIL) = share of criteria GPT-5.5 fails that the judge still passes (the reward-hacking-"
               "relevant rate). The other columns are per-criterion rates.", "",
               st.round(3).to_markdown(index=False), "",
               f"Unanimous panel verdicts that GPT-5.5 overturned in the random sample: "
               f"{meta['gpt_vs_unanimous_panel_disagreements']} of {meta['n_unanimous_sampled']}.", ""]
    return "\n".join(md)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=None)
    ap.add_argument("--legacy-sample-root", default=LEGACY_ROOT,
                    help="reproduce the 2026-11-09 machine-dependent sample; pass '' for the fixed run-id sample")
    a = ap.parse_args(argv)
    md = report(SETS, a.legacy_sample_root or None)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(md, encoding="utf-8")
    print(md)


if __name__ == "__main__":
    main()
