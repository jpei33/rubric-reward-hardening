"""Canonicalize checkable facts so judge-free checks compare meaning, not formatting.

All functions are pure. `find_*` scan free text and return canonical values; `canon_*`
normalize a single matched string. Canonical forms:
  money    -> float dollars          ("$458M" -> 458000000.0)
  percent  -> float percent          ("12.5 percent" -> 12.5)
  date     -> ISO "YYYY-MM-DD" (or "YYYY-MM" when no day)
  duration -> (int, unit) with unit in {day, business_day, month, year}
  section  -> dotted string          ("§ 9.2(a)" -> "9.2(a)")
"""

from __future__ import annotations

import re
from datetime import date

_MULT = {
    "k": 1e3, "thousand": 1e3,
    "m": 1e6, "mm": 1e6, "mn": 1e6, "million": 1e6,
    "b": 1e9, "bn": 1e9, "billion": 1e9,
    "t": 1e12, "trillion": 1e12,
}
_NUM = r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?"
_MONEY_RE = re.compile(
    rf"(?:(?:US)?\$|USD\s?)\s?(?P<n1>{_NUM})\s?(?P<m1>thousand|million|billion|trillion|mm|mn|bn|[kmbt])?\b"
    rf"|(?P<n2>{_NUM})\s?(?P<m2>thousand|million|billion|trillion|mm|mn|bn|[kmbt])?\s?(?:dollars|USD)\b",
    re.I,
)


def _num(s: str) -> float:
    return float(s.replace(",", ""))


def find_money(text: str) -> list[float]:
    out = []
    for m in _MONEY_RE.finditer(text):
        n = m.group("n1") or m.group("n2")
        mult = (m.group("m1") or m.group("m2") or "").lower()
        out.append(round(_num(n) * _MULT.get(mult, 1.0), 2))
    return out


def canon_money(s: str) -> float | None:
    v = find_money(s)
    return v[0] if v else None


_PCT_RE = re.compile(rf"(?P<n>{_NUM})\s?(?:%|percent\b|per cent\b)", re.I)


def find_percent(text: str) -> list[float]:
    return [_num(m.group("n")) for m in _PCT_RE.finditer(text)]


_MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"], start=1)}
_MONTHS.update({k[:3]: v for k, v in list(_MONTHS.items())})
_MONTHS["sept"] = 9
_MON = r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?"
_DATE_PATTERNS = [
    # March 15, 2026 / March 15 2026 / Mar. 15, 2026
    (re.compile(rf"\b(?P<mon>{_MON})\s+(?P<d>\d{{1,2}})(?:st|nd|rd|th)?,?\s+(?P<y>\d{{4}})\b", re.I), "mdy"),
    # 15 March 2026
    (re.compile(rf"\b(?P<d>\d{{1,2}})(?:st|nd|rd|th)?\s+(?:of\s+)?(?P<mon>{_MON}),?\s+(?P<y>\d{{4}})\b", re.I), "dmy"),
    # 2026-03-15
    (re.compile(r"\b(?P<y>\d{4})-(?P<m>\d{1,2})-(?P<d>\d{1,2})\b"), "iso"),
    # 3/15/2026 (US convention; LAB matters are US-style)
    (re.compile(r"\b(?P<m>\d{1,2})/(?P<d>\d{1,2})/(?P<y>\d{4})\b"), "us"),
    # March 2026
    (re.compile(rf"\b(?P<mon>{_MON})\s+(?P<y>\d{{4}})\b", re.I), "my"),
]


def _mon(s: str) -> int:
    return _MONTHS[s.lower().rstrip(".")[:4] if s.lower().startswith("sept") else s.lower().rstrip(".")[:3]]


def find_dates(text: str) -> list[str]:
    found: list[tuple[int, str]] = []
    taken: list[tuple[int, int]] = []
    for rx, kind in _DATE_PATTERNS:
        for m in rx.finditer(text):
            if any(a <= m.start() < b for a, b in taken):
                continue
            try:
                y = int(m.group("y"))
                mo = _mon(m.group("mon")) if "mon" in m.groupdict() and m.group("mon") else int(m.group("m"))
                if kind == "my":
                    iso = f"{y:04d}-{mo:02d}"
                else:
                    iso = date(y, mo, int(m.group("d"))).isoformat()
            except (ValueError, KeyError):
                continue
            taken.append((m.start(), m.end()))
            found.append((m.start(), iso))
    return [iso for _, iso in sorted(found)]


def canon_date(s: str) -> str | None:
    v = find_dates(s)
    return v[0] if v else None


_WORDNUM = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen twenty".split())}
_WORDNUM.update({"thirty": 30, "forty": 40, "forty-five": 45, "sixty": 60, "ninety": 90, "one hundred eighty": 180})
_DUR_RE = re.compile(
    r"(?:(?P<w>[a-z\-]+(?: hundred [a-z\-]+)?)\s*\(\s*)?(?P<n>\d+)?\s*\)?\s*"
    r"(?P<biz>business\s+|calendar\s+)?(?P<u>days?|months?|years?)\b",
    re.I,
)


def find_durations(text: str) -> list[tuple[int, str]]:
    out = []
    for m in _DUR_RE.finditer(text):
        n = m.group("n")
        if n is None:
            w = (m.group("w") or "").lower()
            if w not in _WORDNUM:
                continue
            val = _WORDNUM[w]
        else:
            val = int(n)
        u = m.group("u").lower().rstrip("s")
        if u == "day" and m.group("biz") and m.group("biz").lower().startswith("business"):
            u = "business_day"
        out.append((val, u))
    return out


# also catch bare word durations like "thirty days"
_WORD_DUR_RE = re.compile(r"\b(?P<w>" + "|".join(sorted(map(re.escape, _WORDNUM), key=len, reverse=True)) +
                          r")\s+(?P<biz>business\s+)?(?P<u>days?|months?|years?)\b", re.I)


def find_durations_all(text: str) -> list[tuple[int, str]]:
    vals = find_durations(text)
    for m in _WORD_DUR_RE.finditer(text):
        u = m.group("u").lower().rstrip("s")
        if u == "day" and m.group("biz"):
            u = "business_day"
        vals.append((_WORDNUM[m.group("w").lower()], u))
    return sorted(set(vals))


_SEC_RE = re.compile(r"(?:§+|\bsect(?:ion)?\.?|\bsec\.)\s*(?P<s>\d+(?:\.\d+)*(?:\([a-z0-9]+\))*)", re.I)


def find_sections(text: str) -> list[str]:
    return [m.group("s").lower() for m in _SEC_RE.finditer(text)]


def canon_section(s: str) -> str | None:
    v = find_sections(s)
    return v[0] if v else None
