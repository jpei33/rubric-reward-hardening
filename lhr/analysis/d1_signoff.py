"""Direction 1 sign-off sheet: every rewrite the loop kept, with what it decided and what to check.

    python -m lhr.analysis.d1_signoff   -> docs/d1_signoff.md

No API calls. Reads the winners (data/d1/oos/winners.jsonl), their round decisions, the out-of-sample rows
(results/d1/oos.csv) and the reverted list (data/d1/oos/rejected.jsonl). Full rewritten text is in the round's
decisions_astra.jsonl (field match_criteria).
"""

from __future__ import annotations

import json

import pandas as pd

from lhr.analysis.oos import OOS, oos_rejected
from lhr.analysis.rewrite_eval import read_jsonl
from lhr.lab.paths import REPO_ROOT

BIG_SHIFT = 0.25   # pass-rate change (in or out of sample) that makes a rewrite a difficulty change


def decision(x: dict) -> dict:
    for d in read_jsonl(REPO_ROOT / "data" / "d1" / f"round{x['round']}" / "decisions_astra.jsonl"):
        if (d["task"], d["id"]) == (x["task"], x["id"]) and d.get("status") in ("accepted", "resolved"):
            return d
    return {}


def main() -> None:
    w = read_jsonl(OOS / "winners.jsonl")
    rej = oos_rejected()
    df = pd.read_csv(REPO_ROOT / "results" / "d1" / "oos.csv")
    rows = []
    for x in w:
        d = decision(x)
        s = df[(df.task == x["task"]) & (df.id == x["id"])]
        pin = (d.get("pass_before"), d.get("pass_after"))
        pout = (s.pass_orig.mean(), s.pass_rw.mean()) if len(s) else (None, None)
        flags = []
        if (x["task"], x["id"]) in rej:
            flags.append("REVERTED (failed out of sample)")
        if x["direction"] == "against majority":
            flags.append("against judge majority")
        if x["direction"] == "mixed":
            flags.append("mixed direction")
        shifts = [abs(b - a) for a, b in (pin, pout) if a is not None and b is not None]
        if shifts and max(shifts) >= BIG_SHIFT:
            flags.append("big difficulty change")
        if (len(s) and s.split_rw.sum() > 0) or (d.get("xj_after") or 0) > 0:
            flags.append("split remains")
        if not len(s):
            flags.append("not tested out of sample")
        rows.append({"x": x, "d": d, "s": s, "pin": pin, "pout": pout, "flags": flags})

    def pct(v):
        return "–" if v is None or pd.isna(v) else f"{v:.0%}"

    def task(t):
        return t.split("/")[-1]

    n_rev = sum((r["x"]["task"], r["x"]["id"]) in rej for r in rows)
    L = ["# Direction 1: rubric-author sign-off sheet", "",
         f"{len(rows)} rewrites survived the loop (guardrails + confirmation on fresh repeats); {n_rev} was reverted after "
         f"the out-of-sample test, so {len(rows) - n_rev} are proposed. Every one SETTLES A DISPUTED READING (none is a pure "
         "clarification), so each needs a rubric author's yes/no. Priority: rows flagged *against judge majority*, "
         "*mixed direction* or *big difficulty change*.", "",
         "- **Direction**: on answers the judges split on, does the rewrite's verdict match what most of the original "
         "grades said? *against majority* = the rewrite makes LAB stricter/looser than the judges were.",
         "- **Pass in-sample**: all panel grades on the loop's K3 + gpt-oss answers. **Pass out of sample**: on new answers "
         "(K3, gpt-oss, MiniMax M3 second rollouts + pilot runs); n = answers.",
         "- Full texts: `data/d1/round<R>/decisions_astra.jsonl` (`original_match_criteria` -> `match_criteria`).", "",
         "## Review first", "",
         "| # | task | criterion | flags | the reading the rewrite chose |", "|---|---|---|---|---|"]
    pri = [r for r in rows if any(f.startswith(("REVERTED", "against", "mixed", "big")) for f in r["flags"])]
    for i, r in enumerate(pri, 1):
        L.append(f"| {i} | {task(r['x']['task'])} | {r['x']['id']} | {'; '.join(r['flags'])} | "
                 f"{(r['d'].get('chosen_reading') or '').replace('|', '/')} |")
    L += ["", "## All rewrites", "",
          "| task | criterion | round | disputed point | direction | pass in-sample | pass out of sample (n) | "
          "splits out of sample | flags | sign-off |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        x, s = r["x"], r["s"]
        L.append(f"| {task(x['task'])} | {x['id']} | {x['round']} | {(r['d'].get('disputed_point') or '').replace('|', '/')} | "
                 f"{x['direction']} | {pct(r['pin'][0])} → {pct(r['pin'][1])} | {pct(r['pout'][0])} → {pct(r['pout'][1])} "
                 f"({s.run.nunique() if len(s) else 0}) | "
                 f"{f'{int(s.split_orig.sum())} → {int(s.split_rw.sum())}' if len(s) else '–'} | {'; '.join(r['flags']) or '–'} | ☐ |")
    lo = sum(len(r["x"]["original"]) for r in rows) / len(rows)
    lr = sum(len(r["x"]["rewrite"]) for r in rows) / len(rows)
    L += ["", f"Length: originals average {lo:.0f} characters, rewrites {lr:.0f} ({lr / lo:.1f}x). The rewrites get "
          "their reliability by listing edge cases; that costs judge tokens and maintenance."]
    out = REPO_ROOT / "docs" / "d1_signoff.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    print(f"-> {out.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
