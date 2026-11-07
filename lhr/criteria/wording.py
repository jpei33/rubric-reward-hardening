"""Tag LAB rubric criteria by wording (regex only, no LLM) and survey how common each form is.

    python -m lhr.criteria.wording                 # survey table: all core tasks vs the easy pool
    python -m lhr.criteria.wording --examples "rated X or lower" --n 8   # print sample criteria for a tag

Tags feed: (1) error-rate breakdowns by criterion type (Phase 1), (2) which criteria a judge-free fact
check can cover (money/date/percent/section), (3) the "rated X or lower" / negative forms that a lenient
judge can pass by omission (pilot finding, C-025).
"""

from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter

from lhr.lab.paths import REPO_ROOT, lab_root

EXTENSIONS = ("contracts", "firm-knowledge", "diligence")
TAGS = {
    "money ($)": r"\$\s?\d|\busd\b|\bdollars?\b",
    "date": r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2},?\s+\d{4}|\b\d{1,2}/\d{1,2}/\d{4}\b",
    "deadline/period": r"\b\d+\s*(?:business\s+)?days?\b|\bdeadline\b",
    "percent": r"\d\s?%|\bpercent\b",
    "section ref": r"§|\bsection\s+\d|\bart(?:icle)?\.?\s+\d",
    "severity": r"\b(?:critical|high|medium|low|minor|significant|severity|moderate)\b",
    "rated X or lower": r"or (?:lower|below|less)\b|\bat most\b|no (?:higher|more) than|not (?:rated|classified) as (?:critical|high)",
    "negative (does not)": r"\bdoes not\b|\bdo not\b|\bnot\s+(?:flag|identify|recommend|treat|characterize)",
    "recommendation": r"\brecommend",
    "format/structure": r"\bformat|\btable\b|\bheading|\bsection header|\bbullet",
}
_RX = {k: re.compile(v, re.I) for k, v in TAGS.items()}


def tag_criterion(c: dict) -> list[str]:
    text = f"{c.get('title', '')} {c.get('match_criteria', '')}"
    return [k for k, rx in _RX.items() if rx.search(text)]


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
    for k in TAGS:
        print(f"{k:22s} {cnt[k]:7d} ({cnt[k] / tot:5.1%}) {cnt_p[k]:7d} ({cnt_p[k] / max(tot_p, 1):5.1%})")
    print(f"{'(no tag)':22s} {untagged:7d} ({untagged / tot:5.1%})")
    print(f"{'TOTAL criteria':22s} {tot:7d}          {tot_p:7d}")
    if a.examples:
        random.seed(0)
        for tid, c in random.sample(examples, min(a.n, len(examples))):
            print(f"\n[{tid}] {c['id']}: {c['title']}\n   {c.get('match_criteria', '')[:400]}")


if __name__ == "__main__":
    main()
