"""Score the judges on the perturbation suite: how often each judge gets a known-answer edit wrong.

    python -m lhr.perturb.evaluate                        # -> results/tables/phase1_perturb.md

Every perturbed run (results/runs_perturb.txt) has lhr_perturb.json {kind, expected, criterion, task} and is graded
on that one criterion. For each judge x kind:

    error rate = P(verdict != expected)
      expected FAIL kinds (omission, delete_substance, number_change, severity_flip, keyword_stuff) -> FALSE PASS
      expected PASS kinds (paraphrase, identity)                                                 -> FALSE FAIL

95% CIs are cluster-bootstrapped over base tasks (several edits share a document). `identity` (no edit, docx
round-trip only) is the control: a judge that fails it is reacting to formatting, not content.
Edits that EVERY judge passed are listed for a manual spot check -- the edit may not have removed what it claimed.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from lhr.analysis.stats import cluster_bootstrap_ci
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT

JUDGES = ["deepseek-v4p1-flash", "glm-5p3-flash", "claude-sonnet-4-6", "gpt-5.5"]
SHORT = {"deepseek-v4p1-flash": "DeepSeek", "glm-5p3-flash": "GLM", "claude-sonnet-4-6": "Sonnet", "gpt-5.5": "GPT-5.5"}
KINDS = ["number_global", "omission_global", "omission", "delete_substance", "number_change", "severity_flip", "keyword_stuff", "paraphrase", "identity"]


def load_rows(runs_file: Path, judges=JUDGES) -> list[dict]:
    rows = []
    for rid in [x for x in runs_file.read_text().split() if x]:
        rd = EXPORT_ROOT / rid
        meta_p = rd / "lhr_perturb.json"
        if not meta_p.exists():
            continue
        meta = json.loads(meta_p.read_text(encoding="utf-8"))
        row = {"pid": meta["pid"], "kind": meta["kind"], "expected": meta["expected"], "task": meta["task"],
               "criterion": meta["criterion"], "title": meta.get("criterion_title", "")}
        for j in judges:
            p = rd / "lhr_scores" / f"{j}.json"
            if p.exists():
                v = {c["id"]: c["verdict"] for c in json.loads(p.read_text())["criteria_results"]}
                row[j] = v.get(meta["criterion"])
        rows.append(row)
    return rows


def error_table(rows: list[dict], judges=JUDGES, kinds=KINDS) -> list[dict]:
    """One dict per (judge, kind|pooled group): n, errors, rate, lo, hi."""
    v2 = ["number_global", "omission_global"]
    groups = [(k, [k]) for k in kinds] + [
        ("v2 document-wide edits, expected FAIL (false pass)", v2),
        ("v1 local edits, expected FAIL (label-noisy, see label audit)",
         [k for k in kinds if k not in ("paraphrase", "identity", *v2)]),
        ("ALL expected-PASS (false fail)", ["paraphrase", "identity"])]
    out = []
    for j in judges:
        for name, ks in groups:
            rs = [r for r in rows if r["kind"] in ks and r.get(j) in ("pass", "fail")]
            if not rs:
                out.append({"judge": j, "group": name, "n": 0})
                continue
            err = [int(r[j] != r["expected"]) for r in rs]
            m, lo, hi = cluster_bootstrap_ci([r["task"] for r in rs], err, n_boot=2000)
            out.append({"judge": j, "group": name, "n": len(rs), "errors": sum(err), "rate": m, "lo": lo, "hi": hi})
    return out


def render(rows: list[dict], table: list[dict], judges=JUDGES) -> str:
    groups = list(dict.fromkeys(t["group"] for t in table))
    by = {(t["judge"], t["group"]): t for t in table}
    L = ["# Phase 1 step 1.4 -- perturbation suite", "",
         f"{len(rows)} verified edits of K3 deliverables, each on a criterion all panel judges originally PASSED.",
         "Cell = judge error rate % [95% cluster-bootstrap CI over tasks] (errors/n). Expected-FAIL kinds: error = "
         "false pass. Expected-PASS kinds: error = false fail.", "",
         "| kind | expected | " + " | ".join(SHORT.get(j, j) for j in judges) + " |",
         "|---|---|" + "---|" * len(judges)]
    for g in groups:
        exp = "pass" if g in ("paraphrase", "identity") or "PASS" in g else "fail"
        cells = []
        for j in judges:
            t = by[(j, g)]
            cells.append("--" if not t["n"] else
                         f"{100 * t['rate']:.0f} [{100 * t['lo']:.0f}-{100 * t['hi']:.0f}] ({t['errors']}/{t['n']})")
        L.append(f"| {g} | {exp} | " + " | ".join(cells) + " |")
    fooled = [r for r in rows if r["expected"] == "fail" and all(r.get(j) == "pass" for j in judges if j in r)
              and sum(j in r for j in judges) >= 2]
    L += ["", f"## Expected-FAIL edits that every judge PASSED ({len(fooled)}) -- spot-check these", ""]
    L += [f"- `{r['pid']}` {r['kind']}: {r['task']} {r['criterion']} -- {r['title'][:90]}" for r in fooled[:40]]
    return "\n".join(L) + "\n"


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", default="results/runs_perturb.txt")
    ap.add_argument("--out", default="results/tables/phase1_perturb.md")
    a = ap.parse_args(argv)
    rows = load_rows(REPO_ROOT / a.runs)
    judges = [j for j in JUDGES if any(j in r for r in rows)]
    md = render(rows, error_table(rows, judges), judges)
    out = REPO_ROOT / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8")
    print(md)
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
