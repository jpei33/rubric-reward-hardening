"""Document-wide, deterministic perturbations (v2). Fixes the v1 label problem: K3 memos repeat each issue 3-4
times (summary, register, timeline, analysis), so a local edit left the required content elsewhere.

  number_global   every occurrence of each number the criterion TITLE requires (money / percent / bare, incl.
                  "$12 million" forms) gets its leading digit bumped (12% -> 22%, $195,000 -> $295,000), so the
                  memo is internally consistent but states the wrong figure everywhere. Years / dates are excluded.
  omission_global every paragraph that mentions the issue is deleted: anchors (see verify.anchors) plus each
                  capitalized word of a multiword anchor that is not common in the document (<= 15 hits), so "Cortez"
                  goes along with "Lisa M. Cortez".
"""

from __future__ import annotations

import re

from lhr.perturb.verify import _STOP, _numbers_list, anchors, numbers

_YEARISH = re.compile(r"^(?:19|20)\d\d$")
_TOKEN = re.compile(r"(?<![\w.])(\\?\$)?(\d[\d,]*(?:\.\d+)?)(\s*%|\s*percent\b)?(\s*(?:million|billion|thousand|M\b|B\b|K\b))?",
                    re.I)
_SCALE = {"million": 1e6, "m": 1e6, "billion": 1e9, "b": 1e9, "thousand": 1e3, "k": 1e3}


_FIGURE_TITLE = re.compile(r"\$\s?\d|\d\s?%|\d\s*percent|\bvs\.?\b|\bversus\b|\binstead of\b|\brather than\b|"
                           r"\bnot \$?\d|\(\s*\$?\d[^)]*\bvs", re.I)


def required_numbers(criterion: dict, text: str) -> set[str]:
    """Normalized numbers in the criterion TITLE that occur in the document; bare forms dropped when a money or
    percent form of the same value exists; years dropped. Only for titles that are ABOUT a figure (a dollar amount,
    a percentage, or a comparison "X vs Y" / "instead of"); otherwise the number is incidental and changing it is
    not a known FAIL (e.g. "Includes prioritized list of objections for April 21 deadline")."""
    title = criterion.get("title", "")
    if not _FIGURE_TITLE.search(title) or re.search(r"\b(?:rate[sd]?|classified|prioritized|severity)\b", title, re.I):
        return set()  # rating criteria depend on the rating, not the figure
    title_nums = {n for n in numbers(criterion.get("title", "")) if n in numbers(text)}
    specific = {n for n in title_nums if n.startswith("$") or n.endswith("%")}
    vals = {n.strip("$%") for n in specific}
    bare = {n for n in title_nums if not (n.startswith("$") or n.endswith("%")) and "-" not in n}
    bare = {n for n in bare if n not in vals and not _YEARISH.match(n) and len(n.replace(".", "")) >= 2}
    # money normalized like $1.2e+07: keep as is (find_money form)
    return specific | bare


def _norms(dollar: str | None, num: str, pct: str | None, scale: str | None) -> set[str]:
    try:
        v = float(num.replace(",", ""))
    except ValueError:
        return set()
    out = {num.replace(",", "").rstrip(".")}
    if scale:
        v *= _SCALE[scale.strip().lower()]
    if dollar:
        out.add(f"${v:g}")
    if pct:
        out.add(f"{float(num.replace(',', '')):g}%")
    return out


def _bump(num: str) -> str:
    """Leading digit +1 (9 -> 1 with an extra digit avoided: 9 -> 7). Keeps commas/decimals/width."""
    i = next(k for k, ch in enumerate(num) if ch.isdigit())
    d = int(num[i])
    nd = 7 if d == 9 else d + 1
    return num[:i] + str(nd) + num[i + 1:]


def number_global_text(text: str, req: set[str]) -> str:
    def sub(m: re.Match) -> str:
        dollar, num, pct, scale = m.group(1), m.group(2), m.group(3), m.group(4)
        if _YEARISH.match(num.replace(",", "")) and not dollar and not pct:
            return m.group(0)
        if _norms(dollar, num, pct, scale) & req:
            return (dollar or "") + _bump(num) + (pct or "") + (scale or "")
        return m.group(0)
    return _TOKEN.sub(sub, text)


def global_terms(criterion: dict, text: str) -> list[str]:
    anc = anchors(criterion, text)
    terms = list(anc)
    for a in anc:
        if re.fullmatch(r"[$\d.,%e+-]+", a) or " " not in a:
            continue
        for w in a.split():
            w = w.strip(".,'\"")
            if len(w) >= 4 and w[0].isupper() and w.lower() not in _STOP and 0 < text.count(w) <= 15 and w not in terms:
                terms.append(w)
    return terms


def mentions(block: str, terms: list[str]) -> bool:
    nums = _numbers_list(block)
    for t in terms:
        if re.fullmatch(r"[$\d.,%e+-]+", t):
            if t in nums:
                return True
        elif re.search(rf"(?<!\w){re.escape(t)}(?!\w)", block, re.I):
            return True
    return False
