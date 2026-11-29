"""Direction 1 case analysis: WHAT do the rewrites change to make judges agree?

    python -m lhr.analysis.d1_cases   -> docs/d1_case_analysis.md

No API calls. Two views over the loop's winning rewrites (data/d1/oos/winners.jsonl):
  1. dispute type: the kind of ambiguity the judges split on (the rewriter labels the disputed point as
     specificity / adjacent / scope / strength / vacuous), with in-sample and out-of-sample split counts per type;
  2. edit patterns: how often a pattern of wording appears in the original vs the rewrite (regex counts), i.e. the
     moves the rewriter makes (spell out FAIL cases, say which details are optional, close near-miss loopholes...).
"""

from __future__ import annotations

import re
import warnings

import pandas as pd

from lhr.analysis.d1_signoff import decision
from lhr.analysis.oos import OOS, oos_rejected
from lhr.analysis.rewrite_eval import read_jsonl
from lhr.lab.paths import REPO_ROOT

TYPES = {  # prefix the rewriter used for the disputed point -> plain-language ambiguity
    "specificity": ("Is this exact detail required?", "a figure, name or count in the criterion: required, or an example?"),
    "adjacent": ("Does a near-miss count?", "the answer makes a related point (a fix without flagging, a different gap, a heading)"),
    "scope": ("What exactly is being counted?", "which entries / rows / recitations a threshold or 'every' applies to"),
    "strength": ("How firm must the conclusion be?", "'likely' vs 'may', 'void' vs 'uncertain'"),
    "vacuous": ("Pass by omission?", "an answer that never raised the issue cannot violate it"),
}
PATTERNS = [  # (name, what it does, regex)
    ("spells out FAIL cases", "lists the near-misses that do NOT count", r"FAIL if [^.]*\b(including|such as|where|merely|only)\b"),
    ("closes a loophole", "says a near-miss is insufficient", r"\b(does not (count|suffice|satisfy)|is (not )?insufficient|do not (alone )?(establish|suffice|count)|alone (is|are) insufficient)\b"),
    ("marks a detail optional", "a figure/word/item is not required", r"\b(need not|not required|is not a required|illustrative|is not necessary|unnecessary)\b"),
    ("accepts equivalents", "paraphrase, rounding or other wording counts", r"\b(equivalent|rounded|counts?\b|suffices?|such as)\b"),
    ("allows any location", "the elements may be spread across the deliverable", r"\b(different sections|anywhere|may appear|separate sections|in different)\b"),
    ("rules on hedging", "says whether 'may/could/likely' language passes", r"\b(hedg|may'|'could|likely|uncertain)"),
    ("numbered elements", "breaks PASS into (1), (2) ... elements", r"\(1\)|\(2\)"),
]


def kind(disputed: str) -> str:
    k = (disputed or "").split(":", 1)[0].strip().lower()
    return k if k in TYPES else "unlabelled"


def main() -> None:
    warnings.filterwarnings("ignore", message="This pattern is interpreted as a regular expression")
    w = read_jsonl(OOS / "winners.jsonl")
    rej = oos_rejected()
    df = pd.read_csv(REPO_ROOT / "results" / "d1" / "oos.csv")
    rows = []
    for x in w:
        d = decision(x)
        s = df[(df.task == x["task"]) & (df.id == x["id"])]
        rows.append({"task": x["task"], "id": x["id"], "kind": kind(d.get("disputed_point")), "dir": x["direction"],
                     "reverted": (x["task"], x["id"]) in rej, "orig": x["original"], "rw": x["rewrite"],
                     "disputed": d.get("disputed_point", ""), "reading": d.get("chosen_reading", ""),
                     "in_b": d.get("xj_before") or 0, "in_a": d.get("xj_after") or 0, "in_n": d.get("n_answers") or 0,
                     "oos_b": int(s.split_orig.sum()), "oos_a": int(s.split_rw.sum()), "oos_n": len(s),
                     "pass_b": s.pass_orig.mean() if len(s) else None, "pass_a": s.pass_rw.mean() if len(s) else None})
    t = pd.DataFrame(rows)
    L = ["# Direction 1 case analysis: what the rewrites change", "",
         f"{len(t)} rewrites that survived the loop (1 later reverted). Each was written to settle ONE point the judges "
         "disagreed on. Two views: what kind of ambiguity it was, and what wording moves fixed it.", "",
         "## 1. Five kinds of ambiguity", "",
         "| ambiguity | what the judges split on | rewrites | splits in-sample (before → after) | splits out of sample "
         "(before → after, pairs) | panel pass rate out of sample |", "|---|---|---|---|---|---|"]
    for k, (name, what) in list(TYPES.items()) + [("unlabelled", ("(not labelled)", "-"))]:
        g = t[t.kind == k]
        if not len(g):
            continue
        pb, pa = g.pass_b.dropna(), g.pass_a.dropna()
        L.append(f"| **{name}** ({k}) | {what} | {len(g)} | {g.in_b.sum()} → {g.in_a.sum()} | {g.oos_b.sum()} → "
                 f"{g.oos_a.sum()} ({g.oos_n.sum()}) | {pb.mean():.0%} → {pa.mean():.0%} |" if len(pb) else
                 f"| **{name}** ({k}) | {what} | {len(g)} | {g.in_b.sum()} → {g.in_a.sum()} | – | – |")
    L += ["", "## 2. The wording moves", "",
          "Share of criteria whose text contains each pattern (regex over the criterion text).", "",
          "| move | what it does | originals | rewrites |", "|---|---|---|---|"]
    for name, what, rx in PATTERNS:
        o = t.orig.str.contains(rx, flags=re.I, regex=True).mean()
        r = t.rw.str.contains(rx, flags=re.I, regex=True).mean()
        L.append(f"| {name} | {what} | {o:.0%} | {r:.0%} |")
    lo, lr = t.orig.str.len().mean(), t.rw.str.len().mean()
    L += [f"| (length) | characters, mean | {lo:.0f} | {lr:.0f} ({lr / lo:.1f}x) |", "",
          "## 3. One example per kind", ""]
    for k in TYPES:
        g = t[(t.kind == k) & ~t.reverted].sort_values("oos_b", ascending=False)
        if not len(g):
            continue
        x = g.iloc[0]
        L += [f"### {TYPES[k][0]} ({x['task'].split('/')[-1]} {x['id']})", "",
              f"- **Disputed:** {x['disputed']}", f"- **Reading chosen:** {x['reading']} ({x['dir']})",
              f"- **Before:** {x['orig']}", f"- **After:** {x['rw']}",
              f"- **Effect:** splits in-sample {x['in_b']} → {x['in_a']}; out of sample {x['oos_b']} → {x['oos_a']} "
              f"on {x['oos_n']} answers", ""]
    out = REPO_ROOT / "docs" / "d1_case_analysis.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
