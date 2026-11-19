"""LAB rubric audit: which criteria are graded unreliably, why, and how common those patterns are in all of LAB.

    python -m lhr.criteria.audit                   # -> results/tables/phase1_rubric_audit.md

Inputs (no API calls):
  * step 1.2 verdicts: 3 panel judges on every criterion of K3 + gpt-oss runs (20 dev-pool tasks), GPT-5.5 on all
    panel disagreements + a 5% random sample (lhr.analysis.adjudication.load)
  * data/audit/root_causes.tsv: root cause of each high-disagreement criterion, labeled by reading the criterion
    and all four judges' reasoning (author labels, not legal-expert labels)
  * data/audit/rewrites.md: proposed rewrites + authoring checklist

Measures
  1. Unreliability per criterion = panel disagreements (0-2, one per policy run) + GPT-5.5 overturns of the panel
     majority. "High-disagreement" = score >= 2.
  2. Regex detectors on the PASS clause for the patterns the root causes point to; disagreement rate with and
     without each pattern (95% CI, cluster bootstrap over tasks).
  3. Prevalence of each pattern across all LAB core criteria (extensions excluded).
"""

from __future__ import annotations

import argparse
import re
from collections import Counter

import pandas as pd

from lhr.analysis.adjudication import SETS, load
from lhr.analysis.stats import cluster_bootstrap_ci
from lhr.criteria.wording import iter_criteria, split_clauses, structure
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT, load_task, task_of_run

DETECTORS = {
    "multi_element": (r"\b(?:both|all of|each of|as well as|and also|in addition)\b|\(\s*(?:[1-9]|[ivx]+|[a-d])\s*\)",
                      "bundles several required elements ('both', '(a)...(b)', 'as well as')"),
    "quantifier": (r"\b(?:each|every|all)\s+(?:\w+\s+){0,3}?(?:entr(?:y|ies)|discrepanc\w*|deviation\w*|finding\w*|"
                   r"issues?\b|defects?|items?\b|rows?\b|recitations?|gaps?\b|instances?|provisions?)"
                   r"|\bat least (?:\d+|one|two|three|four|five|six|seven|eight|nine|ten)\b",
                   "coverage quantifier ('each entry', 'every', 'at least N')"),
    "strong_conclusion": (r"\b(?:likely|unlikely|unenforceable|void|invalid|unavailable|not permitted|prohibited|"
                          r"severely|insufficient|infeasible)\b",
                          "requires a strength of conclusion ('likely', 'void', 'insufficient')"),
    "relational": (r"\bin (?:the )?context of\b|\bconnect\w*\b|\b(?:impact|consequence|implication)s?\b|"
                   r"\bcross-(?:document|reference)\w*|\btension\b|\bcontrast\w*|\bcompar\w+",
                   "relational requirement ('impact', 'in the context of', 'contrast', 'cross-document')"),
}
_DX = {k: re.compile(v[0], re.I) for k, v in DETECTORS.items()}
CAUSES = {
    "scope": "Scope / quantifier: which items 'each' or 'at least N' covers; whether wrong items count",
    "specificity": "Required specificity: are the PASS clause's figures/details required or illustrative",
    "strength": "Claim strength: hedged vs definite conclusions; near-miss terms (consult vs consent)",
    "adjacent": "Adjacent / implicit coverage: issue handled under another framing, implicitly, or inside a broader item",
    "vacuous": "Vacuous pass: the issue was missed, but the FAIL clause only covers a wrong rating",
}


def flags(c: dict) -> dict:
    p, _ = split_clauses(c.get("match_criteria", ""))
    out = {k: bool(rx.search(p)) for k, rx in _DX.items()}
    out["any_pattern"] = any(out.values())
    s = structure(c)
    out["exposed_or_silent"] = s["exposed"] or s["passes_if_silent"]
    return out


def load_verdicts() -> pd.DataFrame:
    parts = []
    for name, f in SETS.items():
        d = load(f)
        d["policy"] = name
        parts.append(d)
    df = pd.concat(parts, ignore_index=True)
    df["task"] = [task_of_run(EXPORT_ROOT / r) for r in df.run]
    maj = (df[["Sonnet", "DeepSeek", "GLM"]] == "pass").sum(axis=1).ge(2).map({True: "pass", False: "fail"})
    df["overturn"] = df["GPT-5.5"].notna() & (df["GPT-5.5"] != maj)
    crit = {(t, c["id"]): c for t in df.task.unique() for c in load_task(t)["criteria"]}
    F = pd.DataFrame([{"task": t, "criterion": i, **flags(c)} for (t, i), c in crit.items()])
    return df.merge(F, on=["task", "criterion"])


def detector_table(df: pd.DataFrame) -> list[dict]:
    rows = []
    for k in [*DETECTORS, "any_pattern"]:
        s, o = df[df[k]], df[~df[k]]
        m, lo, hi = cluster_bootstrap_ci(s.task, s.disagree.astype(int), n_boot=2000)
        rows.append({"pattern": k, "share": len(s) / len(df), "n": len(s), "dis": m, "lo": lo, "hi": hi,
                     "rest": o.disagree.mean(), "rr": m / o.disagree.mean()})
    return rows


def prevalence() -> tuple[int, dict]:
    n, cnt = 0, Counter()
    for _, c in iter_criteria():
        n += 1
        for k, v in flags(c).items():
            cnt[k] += v
    return n, cnt


def render(df: pd.DataFrame, det: list[dict], n_lab: int, prev: Counter, rc: pd.DataFrame) -> str:
    g = df.groupby(["task", "criterion"]).agg(dis=("disagree", "sum"), ov=("overturn", "sum"),
                                              any_pattern=("any_pattern", "first"))
    g["score"] = g.dis + g.ov
    high = g[g.score >= 2]
    n_crit, n_tasks = len(g), df.task.nunique()
    L = ["# Phase 1 -- LAB rubric audit", "",
         f"Data: {len(df)} graded (criterion, answer) pairs = {n_crit} criteria from {n_tasks} LAB tasks, each graded on "
         f"a Kimi K3 and a gpt-oss-120b answer by Sonnet 4.6, DeepSeek V4.1 Flash and GLM 5.3 Flash; GPT-5.5 on every "
         f"panel disagreement plus a 5% random sample. No API calls in this step.", "",
         "## 1. How often the rubric, not the answer, decides the grade", "",
         f"- Panel disagreement on {df.disagree.mean():.1%} of pairs; {(g.dis > 0).mean():.0%} of criteria split the "
         f"judges at least once; {int((g.dis == 2).sum())} split them on **both** answers.",
         f"- {int(g.ov.sum())} panel-majority verdicts overturned by GPT-5.5.",
         f"- **{len(high)} high-disagreement criteria** (disagreements + overturns >= 2). Reading every judge's "
         f"reasoning on all {len(high)}: in almost every case the judges describe the memo the same way and differ on "
         f"how to read the criterion (the exceptions: one judge checked a detail the others did not, e.g. whether "
         f"cited ICC 'Rule 12' exists). Root causes:", "",
         "| root cause | criteria | example |", "|---|---|---|"]
    for cause, desc in CAUSES.items():
        sub = rc[rc.cause == cause]
        ex = sub.iloc[0]["note"] if len(sub) else ""
        L.append(f"| {desc} | {len(sub)} | {ex} |")
    L += ["", f"Labels: data/audit/root_causes.tsv (author-read, not legal-expert labels; one cause per criterion).", "",
          "## 2. Wording patterns that predict disagreement", "",
          "Regex detectors on the PASS clause, built from the root causes above. Disagreement rate on criteria with "
          "vs without the pattern (95% CI, cluster bootstrap over tasks; n = graded pairs).", "",
          "| pattern | what it matches | share of pairs | disagreement with | without | ratio |",
          "|---|---|---|---|---|---|"]
    for r in det:
        what = DETECTORS[r["pattern"]][1] if r["pattern"] in DETECTORS else "any of the above"
        L.append(f"| {r['pattern']} | {what} | {r['share']:.0%} (n={r['n']}) | {r['dis']:.1%} [{r['lo']:.1%}-"
                 f"{r['hi']:.1%}] | {r['rest']:.1%} | {r['rr']:.1f}x |")
    hp = high.any_pattern.mean()
    share_dis = df[df.any_pattern].disagree.sum() / df.disagree.sum()
    L += ["", f"Criteria with a pattern are {df.any_pattern.mean():.0%} of graded pairs but produce "
          f"**{share_dis:.0%} of all panel disagreements**; {hp:.0%} of the {len(high)} high-disagreement criteria carry "
          f"at least one pattern (vs {g.any_pattern.mean():.0%} of all {n_crit} criteria). The detectors were built "
          f"from these same criteria, so this is in-sample: the LAB-wide shares below say where to look, not a "
          f"validated predictor.", "",
          "## 3. How common the patterns are across all of LAB", "",
          f"All {n_lab} criteria of LAB's core tasks (contracts / firm-knowledge / diligence extensions excluded):", "",
          "| pattern | criteria | share |", "|---|---|---|"]
    for k in [*DETECTORS, "any_pattern", "exposed_or_silent"]:
        L.append(f"| {k} | {prev[k]} | {prev[k] / n_lab:.1%} |")
    L += ["", "`exposed_or_silent`: a low-rating or negative PASS with no FAIL-on-omission clause (step 1.1 tags), "
          "the shape of the vacuous-pass cause.", "",
          "## 4. The high-disagreement criteria", "", "| task | criterion | cause | what the judges split on |",
          "|---|---|---|---|"]
    for _, r in rc.iterrows():
        L.append(f"| {r.task.split('/')[-1][:45]} | {r.criterion} | {r.cause} | {r.note} |")
    L += ["", (REPO_ROOT / "data" / "audit" / "rewrites.md").read_text(encoding="utf-8")]
    return "\n".join(L) + "\n"


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="results/tables/phase1_rubric_audit.md")
    a = ap.parse_args(argv)
    df = load_verdicts()
    rc = pd.read_csv(REPO_ROOT / "data" / "audit" / "root_causes.tsv", sep="\t")
    n_lab, prev = prevalence()
    md = render(df, detector_table(df), n_lab, prev, rc)
    out = REPO_ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    print(md[:3000])
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
