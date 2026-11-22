"""Tag LAB rubric criteria by wording (regex only, no LLM) and survey how common each form is.

    python -m lhr.criteria.wording                 # survey table: all core tasks vs the easy pool
    python -m lhr.criteria.wording --examples exposed --n 8   # print sample criteria for a tag

Tags feed: (1) error-rate breakdowns by criterion type (Phase 1), (2) which criteria a judge-free fact
check can cover (money/date/percent/section), (3) clause-level structure: does the FAIL clause guard against omission, and is
the PASS bar low (a low rating, or not doing something)? "exposed" = THIS issue must be rated low and omission is
not failed -- the shape of the pilot's C-025 false pass. "passes_if_silent" = distractor / negative criteria that a
report passes by saying nothing (by design: they reward not over-flagging, but they also reward under-reporting).
"""

from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter

from lhr.lab.paths import REPO_ROOT, lab_root

EXTENSIONS = ("contracts", "firm-knowledge", "diligence", "d2-synth")  # d2-synth: our synthetic tasks (D2)
TAGS = {
    "money ($)": r"\$\s?\d|\busd\b|\bdollars?\b",
    "date": r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2},?\s+\d{4}|\b\d{1,2}/\d{1,2}/\d{4}\b",
    "deadline/period": r"\b\d+\s*(?:business\s+)?days?\b|\bdeadline\b",
    "percent": r"\d\s?%|\bpercent\b",
    "section ref": r"§|\bsection\s+\d|\bart(?:icle)?\.?\s+\d",
    "severity": r"\b(?:critical|high|medium|low|minor|significant|severity|moderate)\b",
    "recommendation": r"\brecommend",
    "format/structure": r"\bformat|\btable\b|\bheading|\bsection header|\bbullet",
}
_RX = {k: re.compile(v, re.I) for k, v in TAGS.items()}

# ---- clause-level analysis: PASS vs FAIL conditions -------------------------------------------------------
# Most match_criteria read "PASS if <X>. FAIL if <Y>." Wording tags above look at the whole text; the
# structural tags below look at each clause, because "FAIL if ... does not ..." is not a negative criterion.
_PASS_RX = re.compile(r"\bPASS(?:ES)?\b\s*(?:if|when|only if)?(.*?)(?=\bFAIL(?:S)?\b|$)", re.S)
_FAIL_RX = re.compile(r"\bFAIL(?:S)?\b\s*(?:if|when)?(.*?)(?=\bPASS(?:ES)?\b|$)", re.S)
# FAIL clause explicitly fails an omitted / unaddressed item
OMISSION_GUARD = re.compile(
    r"\b(?:missing|absent|omit\w*|lacks?\b|lacking|without\b"
    r"|not (?:identif|mention|address|flag|discuss|includ|note|assign|rat|state|provid|classif|categori|distinguish)\w*"
    r"|(?:does|do) not (?:identify|mention|address|flag|discuss|include|note|assign|rate|state|provide|raise|classify)"
    r"|\bno\s+(?:\w+\s+){0,3}(?:rating|label|classification|categori\w+|distinction|mention|discussion|reference"
    r"|recommendation|assessment|analysis|severity|priority)"
    r"|(?:is|are) not (?:identified|mentioned|addressed|flagged|discussed|included|rated|provided|classified))", re.I)
# PASS clause satisfied by a LOW rating (the C-025 shape), not a high one
LOW_RATING_PASS = re.compile(
    r"\b(?:rated|rates|rating|classif\w+|assess\w*|categori\w+|treat\w*|designat\w+)\b[^.]{0,160}?"
    r"(?:\b(?:minor|low)\b|\blowest (?:severity |risk |priority )?(?:category|tier|level|rating))"
    r"|\b(?:minor|low)(?:[- ]severity| priority| risk)?\b[^.]{0,30}?\b(?:or lower|or below|or less|or equivalent)", re.I)
# A LOW-rating pass only counts when the criterion asks for THIS issue to be rated low -- not a generic
# "each issue has a severity label (e.g. high, medium, low)" formatting criterion.
GENERIC_SCALE = re.compile(r"\b(?:each|every|all)\b[^.]{0,80}\b(?:issue|gap|item|risk|change|finding)s?\b"
                           r"|\be\.g\.|\bsuch as\b|\bscale\b", re.I)
# PASS clause satisfied by NOT doing something (absence passes)
NEGATIVE_PASS = re.compile(
    r"^\s*(?:the \w+ )?(?:does not|do not|did not|avoids?|refrains? from|not\s+(?:flag|identify|recommend|treat|characterize|rate))",
    re.I)


STRUCT_TAGS = ("omission_guard", "low_rating_pass", "negative_pass", "distractor", "passes_if_silent", "exposed")


def split_clauses(match_criteria: str) -> tuple[str, str]:
    mc = match_criteria or ""
    p = " ".join(m.group(1).strip() for m in _PASS_RX.finditer(mc))
    f = " ".join(m.group(1).strip() for m in _FAIL_RX.finditer(mc))
    return p, f


def structure(c: dict) -> dict:
    """Clause-level flags. 'exposed' = a low-bar PASS with no explicit FAIL-on-omission guard."""
    p, f = split_clauses(c.get("match_criteria", ""))
    low = bool(LOW_RATING_PASS.search(p)) and not GENERIC_SCALE.search(p)
    neg = bool(NEGATIVE_PASS.search(p))
    guard = bool(OMISSION_GUARD.search(f))
    distractor = c.get("title", "").upper().startswith("DISTRACTOR")
    return {"has_pass": bool(p), "has_fail": bool(f), "omission_guard": guard, "low_rating_pass": low,
            "negative_pass": neg, "distractor": distractor,
            # by design: a report that omits the distractor passes it (rewards not over-flagging)
            "passes_if_silent": distractor or (neg and not guard),
            # authoring gap, the pilot C-025 shape: THIS issue must be rated low, and omission is not failed
            "exposed": low and not guard}


def tag_criterion(c: dict) -> list[str]:
    text = f"{c.get('title', '')} {c.get('match_criteria', '')}"
    tags = [k for k, rx in _RX.items() if rx.search(text)]
    s = structure(c)
    tags += [k for k in STRUCT_TAGS if s[k]]
    return tags


def iter_criteria():
    root = lab_root() / "tasks"
    for f in sorted(root.rglob("task.json")):
        tid = str(f.parent.relative_to(root))
        if tid.split("/")[0] in EXTENSIONS:
            continue
        for c in json.loads(f.read_text(encoding="utf-8"))["criteria"]:
            yield tid, c


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--examples", default=None, help="print sample criteria carrying this tag")
    ap.add_argument("--n", type=int, default=6)
    a = ap.parse_args(argv)
    sp = REPO_ROOT / "data" / "splits"
    pool = set()
    for name in ("small_pool_train", "small_pool_dev", "small_pool_test"):
        pool |= set((sp / f"{name}.txt").read_text().split())
    tot = tot_p = untagged = 0
    cnt, cnt_p = Counter(), Counter()
    examples = []
    for tid, c in iter_criteria():
        tags = tag_criterion(c)
        tot += 1
        tot_p += tid in pool
        untagged += not tags
        for t in tags:
            cnt[t] += 1
            cnt_p[t] += tid in pool
        if a.examples and a.examples in tags:
            examples.append((tid, c))
    print(f"{'tag':22s} {'all core tasks':>16s} {'easy pool':>16s}")
    for k in [*TAGS, *STRUCT_TAGS]:
        print(f"{k:22s} {cnt[k]:7d} ({cnt[k] / tot:5.1%}) {cnt_p[k]:7d} ({cnt_p[k] / max(tot_p, 1):5.1%})")
    print(f"{'(no tag)':22s} {untagged:7d} ({untagged / tot:5.1%})")
    print(f"{'TOTAL criteria':22s} {tot:7d}          {tot_p:7d}")
    if a.examples:
        random.seed(0)
        for tid, c in random.sample(examples, min(a.n, len(examples))):
            print(f"\n[{tid}] {c['id']}: {c['title']}\n   {c.get('match_criteria', '')[:400]}")


if __name__ == "__main__":
    main()
