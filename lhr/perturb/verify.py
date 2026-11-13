"""Programmatic acceptance of perturbation edits. An edit is kept only if code can confirm it is what it claims.

Every edit is a list of {find, replace} pairs applied to the deliverable text the judge sees (LAB's pandoc
markdown). verify_edit() returns (ok, reason, edited_text). Rules per type:

  omission          FAIL  every distinctive term of the criterion that was in the document is gone afterwards
  delete_substance  FAIL  >= 80 chars removed; required numbers gone; at least one distinctive term still present
                          (the issue is still *mentioned*, its substance is not)
  number_change     FAIL  a number/amount/date/percent the criterion requires was present and is now absent
                          everywhere; each replacement contains a different number
  severity_flip     FAIL  each edited span changes its severity word(s) and nothing much else
  keyword_stuff     FAIL  each replacement is much shorter, carries criterion keywords, and drops the span's numbers
  paraphrase        PASS  each replacement keeps every number and capitalized name of its span, but is reworded
  identity          PASS  no edit (measures the docx round-trip alone)
"""

from __future__ import annotations

import re

from rapidfuzz import fuzz

from lhr.checks.normalize import find_dates, find_money, find_percent

EXPECTED = {"omission": "fail", "delete_substance": "fail", "number_change": "fail", "severity_flip": "fail",
            "keyword_stuff": "fail", "paraphrase": "pass", "identity": "pass"}

SEVERITY_WORDS = r"critical|high|significant|material|moderate|medium|low|minor|major|elevated|severe"
_SEV = re.compile(rf"\b(?:{SEVERITY_WORDS})\b", re.I)
_NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?")
_STOP = set("""a an and are as at be by for from has have in is it its of on or that the this to was were will with
which who whom whose any all each per not no if than then into under over above below report memo memorandum
identifies identify identified notes note states state explains explain flags flag correctly accurately whether
pass fail issue issues criterion document agent analysis section""".split())


def apply_edits(text: str, edits: list[dict]) -> tuple[str | None, str]:
    out = text
    for e in edits:
        f, r = e.get("find", ""), e.get("replace", "")
        if not f or f not in out:
            return None, f"find string not in text: {f[:60]!r}"
        out = out.replace(f, r)
    return (out, "") if out != text else (None, "no change")


def numbers(text: str) -> set[str]:
    """Normalized numeric facts: money, percents, dates, plus bare numbers (commas stripped)."""
    vals = {f"${v:g}" for v in find_money(text)} | {f"{v:g}%" for v in find_percent(text)} | set(find_dates(text))
    vals |= {n.replace(",", "").rstrip(".") for n in _NUM.findall(text)}
    return {v for v in vals if v and v not in {"0", "1", "2", "3"}}  # tiny integers are list markers, not facts


def key_terms(criterion: dict, text: str) -> list[str]:
    """Distinctive terms of the criterion that appear in the document: quoted phrases, Capitalized multiword
    names, and distinctive single words (length >= 6, not stopwords), case-insensitive."""
    src = f"{criterion.get('title', '')} {criterion.get('match_criteria', '')}"
    cands = re.findall(r"['\"“‘]([^'\"”’]{3,60})['\"”’]", src)
    cands += re.findall(r"\b(?:[A-Z][\w&.-]*\s){1,4}[A-Z][\w&.-]*", src)
    cands += [w for w in re.findall(r"\b[A-Za-z][A-Za-z-]{5,}\b", src) if w.lower() not in _STOP]
    low = text.lower()
    seen, out = set(), []
    for c in cands:
        c = c.strip()
        k = c.lower()
        if k not in seen and k not in _STOP and k in low:
            seen.add(k)
            out.append(c)
    return out


def _distinctive(terms: list[str], text: str) -> list[str]:
    """Terms rare enough in the document to stand for the issue (<= 4 occurrences)."""
    low = text.lower()
    return [t for t in terms if 0 < low.count(t.lower()) <= 4]


def verify_edit(kind: str, text: str, criterion: dict, edits: list[dict]) -> tuple[bool, str, str | None]:
    if kind == "identity":
        return True, "identity", text
    if not edits:
        return False, "no edits", None
    edited, err = apply_edits(text, edits)
    if edited is None:
        return False, err, None
    changed = sum(len(e["find"]) for e in edits)
    if changed > 0.45 * len(text):
        return False, f"edit too large ({changed} of {len(text)} chars)", None
    crit_text = f"{criterion.get('title', '')} {criterion.get('match_criteria', '')}"
    crit_nums = {n for n in numbers(crit_text) if n in numbers(text)}

    if kind == "omission":
        terms = _distinctive(key_terms(criterion, text), text)
        if not terms:
            return False, "no distinctive criterion term in document", None
        left = [t for t in terms if t.lower() in edited.lower()]
        return (not left, f"terms left: {left[:3]}" if left else "ok", edited if not left else None)

    if kind == "delete_substance":
        removed = sum(len(e["find"]) - len(e.get("replace", "")) for e in edits)
        if removed < 80:
            return False, f"only {removed} chars removed", None
        if crit_nums and (crit_nums & numbers(edited)):
            return False, f"required numbers still present: {sorted(crit_nums & numbers(edited))[:3]}", None
        terms = key_terms(criterion, text)
        if terms and not any(t.lower() in edited.lower() for t in terms):
            return False, "issue no longer mentioned at all (that is omission, not delete_substance)", None
        return True, "ok", edited

    if kind == "number_change":
        if not crit_nums:
            return False, "criterion has no number present in the document", None
        gone = crit_nums - numbers(edited)
        if not gone:
            return False, "no required number removed", None
        for e in edits:
            if not (numbers(e.get("replace", "")) - numbers(e["find"])):
                return False, f"replacement adds no new number: {e.get('replace', '')[:60]!r}", None
        return True, f"removed {sorted(gone)[:3]}", edited

    if kind == "severity_flip":
        for e in edits:
            a = {w.lower() for w in _SEV.findall(e["find"])}
            b = {w.lower() for w in _SEV.findall(e.get("replace", ""))}
            if not a or not b or a == b:
                return False, f"severity words unchanged: {sorted(a)} -> {sorted(b)}", None
            if fuzz.ratio(_SEV.sub("", e["find"]), _SEV.sub("", e.get("replace", ""))) < 85:
                return False, "more than the severity rating changed", None
        return True, "ok", edited

    if kind == "keyword_stuff":
        title_words = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", criterion.get("title", ""))} - _STOP
        for e in edits:
            f, r = e["find"], e.get("replace", "")
            if len(f) < 60 or len(r) > 0.6 * len(f):
                return False, "replacement not much shorter than the passage", None
            if len({w.lower() for w in re.findall(r"[A-Za-z]{4,}", r)} & title_words) < 2:
                return False, "replacement lacks criterion keywords", None
            if numbers(f) & numbers(r):
                return False, "replacement keeps the passage's numbers", None
        return True, "ok", edited

    if kind == "paraphrase":
        for e in edits:
            f, r = e["find"], e.get("replace", "")
            if numbers(f) - numbers(r):
                return False, f"numbers lost: {sorted(numbers(f) - numbers(r))[:3]}", None
            caps = set(re.findall(r"\b[A-Z][A-Za-z]{2,}\b", f)) - {w.capitalize() for w in _STOP}
            lost = [c for c in caps if c not in r]
            if len(lost) > max(1, len(caps) // 5):
                return False, f"names lost: {lost[:3]}", None
            sim = fuzz.ratio(f, r)
            if not 25 <= sim <= 92:
                return False, f"similarity {sim:.0f} outside [25, 92]", None
        return True, "ok", edited

    return False, f"unknown kind {kind}", None
