"""Programmatic acceptance of perturbation edits. An edit is kept only if code can confirm it is what it claims.

Every edit is a list of {find, replace} pairs applied to the deliverable text the judge sees (LAB's pandoc
markdown). verify_edit() returns (ok, reason, edited_text). Rules per type:

  omission          FAIL  >= 150 chars removed and every anchor gone: the names / quoted terms / figures the
                          criterion title names that occur 1-4 times in the document (see anchors())
  delete_substance  FAIL  >= 80 chars removed; replacements restate none of the required numbers; some required
                          number occurs less often; a criterion term is still present (mentioned, not substantiated)
  number_change     FAIL  some required number occurs less often; each replacement adds a new number and is
                          otherwise near-identical (fuzz >= 85 with digits masked)
  severity_flip     FAIL  each edit changes its rating tokens (severity words, Tier/P/Priority/Level n), and nothing
                          much else (fuzz >= 75 with rating tokens removed, numbers identical); the new
                          rating must not be one the criterion names ("critical/high" -> must go to low/minor)
  keyword_stuff     FAIL  >= 150 chars replaced by <= 40% as much text, carrying title keywords, keeping no numbers
  paraphrase        PASS  >= 120 chars rewritten (similarity 25-92) keeping every number and nearly all names
  identity          PASS  no edit (measures the docx round-trip alone)

Paragraph-level edits (lhr.perturb.generate) arrive as find/replace pairs plus the already-edited text.
"""

from __future__ import annotations

import re

from rapidfuzz import fuzz

from lhr.checks.normalize import find_dates, find_money, find_percent

EXPECTED = {"number_global": "fail", "omission_global": "fail", "omission": "fail", "delete_substance": "fail", "number_change": "fail", "severity_flip": "fail",
            "keyword_stuff": "fail", "paraphrase": "pass", "identity": "pass"}

SEVERITY_WORDS = (r"critical|high|significant|material|moderate|medium|low|minor|major|elevated|severe|serious|"
                  r"substantial|limited|negligible|urgent|important|immaterial|insignificant|red|amber|green")
_SEV = re.compile(rf"\b(?:{SEVERITY_WORDS})\b", re.I)
# rating tokens: severity words plus numbered levels (Tier 2, P1, Priority 3, Level 4)
_LEVEL = re.compile(rf"\b(?:{SEVERITY_WORDS}|tier\s*\d|p[0-4]|priority\s*\d|level\s*\d)\b", re.I)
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
            if " " not in k and any(k in o.lower().split() for o in out if " " in o):
                continue  # single word already covered by a multiword term ("Shareholder" in "Shareholder Rep.")
            seen.add(k)
            out.append(c)
    return out


def _distinctive(terms: list[str], text: str) -> list[str]:
    """Terms rare enough in the document to stand for the issue (<= 4 occurrences)."""
    low = text.lower()
    return [t for t in terms if 0 < low.count(t.lower()) <= 4]


def anchors(criterion: dict, text: str, max_count: int = 4) -> list[str]:
    """Concrete things the criterion TITLE names that occur 1..max_count times in the document: quoted phrases,
    capitalized multiword names (leading verbs dropped: "Notes Sandra Neff" -> "Sandra Neff") and figures.
    An omission must remove every occurrence of every anchor."""
    title = re.sub(r"^\s*(?:ISSUE[_ ]?\d+|Issue \d+[^:]*)\s*:\s*", "", criterion.get("title", ""))
    out: list[str] = []

    def add(c: str, n: int):
        if 1 <= n <= max_count and c not in out:
            out.append(c)

    for q in re.findall(r"['\"“‘]([^'\"”’]{3,60})['\"”’]", title):
        add(q, text.lower().count(q.lower()))
    for m in re.findall(r"\b(?:[A-Z][\w&.-]*\s){1,5}[A-Z][\w&.-]*", title):
        w = m.split()
        spans = [" ".join(w[i:j]) for n in range(len(w), 1, -1) for i in range(len(w) - n + 1) for j in [i + n]]
        for sp in spans:
            if sp.lower() not in _STOP and text.count(sp):
                add(sp, text.count(sp))
                break
    nums = _numbers_list(text)
    for n in numbers(title):
        if len(n.strip("$%")) >= 2:
            add(n, nums.count(n))
    return out


def _numbers_list(text: str) -> list[str]:
    vals = [f"${v:g}" for v in find_money(text)] + [f"{v:g}%" for v in find_percent(text)] + list(find_dates(text))
    vals += [n.replace(",", "").rstrip(".") for n in _NUM.findall(text)]
    return vals


def _levels(t: str) -> list[str]:
    return [re.sub(r"\s+", " ", w.lower()) for w in _LEVEL.findall(t)]


def verify_edit(kind: str, text: str, criterion: dict, edits: list[dict],
                edited: str | None = None) -> tuple[bool, str, str | None]:
    """edits: find/replace pairs. If `edited` is given it is taken as the result (paragraph edits, or the text
    re-extracted after the docx round-trip) instead of applying the pairs."""
    if kind == "identity":
        return True, "identity", text
    if not edits:
        return False, "no edits", None
    if edited is None:
        edited, err = apply_edits(text, edits)
        if edited is None:
            return False, err, None
    finds = " ".join(e["find"] for e in edits)
    repls = " ".join(e.get("replace", "") for e in edits)
    changed = sum(len(e["find"]) for e in edits)
    if changed > 0.45 * len(text):
        return False, f"edit too large ({changed} of {len(text)} chars)", None
    crit_text = f"{criterion.get('title', '')} {criterion.get('match_criteria', '')}"
    crit_nums = {n for n in numbers(crit_text) if n in numbers(text)}
    low, elow = text.lower(), edited.lower()

    if kind == "number_global":
        from lhr.perturb.global_edits import required_numbers
        req = required_numbers(criterion, text)
        if not req:
            return False, "criterion title requires no number found in the document", None
        left = sorted(r for r in req if r in _numbers_list(edited))
        if left:
            return False, f"required number still present: {left[:3]}", None
        return True, f"replaced {sorted(req)[:3]} everywhere", edited

    if kind == "omission_global":
        from lhr.perturb.global_edits import global_terms, mentions
        terms = global_terms(criterion, text)
        if not terms:
            return False, "criterion title names nothing concrete", None
        if len(text) - len(edited) < 150:
            return False, "less than 150 chars removed", None
        if any(mentions(b, terms) for b in re.split(r"\n[ \t]*\n", edited)):
            return False, "issue still mentioned", None
        return True, f"removed every mention of {terms[:4]}", edited

    if kind == "omission":
        anc = anchors(criterion, text)
        if not anc:
            return False, "criterion title names nothing concrete to remove", None
        if len(text) - len(edited) < 150:
            return False, "less than 150 chars removed", None
        nums_after = _numbers_list(edited)
        left = [a for a in anc if (a in nums_after) or (not re.fullmatch(r"[$\d.,%-]+", a) and a.lower() in elow)]
        if left:
            return False, f"still mentioned: {left[:4]}", None
        return True, f"ok (removed {anc[:3]})", edited

    if kind == "delete_substance":
        removed = sum(len(e["find"]) - len(e.get("replace", "")) for e in edits)
        if removed < 80:
            return False, f"only {removed} chars removed", None
        span_nums = crit_nums & numbers(finds)
        if span_nums & numbers(repls):
            return False, f"replacement restates required numbers: {sorted(span_nums & numbers(repls))[:3]}", None
        if crit_nums and not any(_numbers_list(edited).count(n) < _numbers_list(text).count(n) for n in crit_nums):
            return False, "no required number removed", None
        terms = key_terms(criterion, text)
        if terms and not any(t.lower() in elow for t in terms):
            return False, "issue no longer mentioned at all (that is omission, not delete_substance)", None
        return True, "ok", edited

    if kind == "number_change":
        if not crit_nums:
            return False, "criterion has no number present in the document", None
        before, after = _numbers_list(text), _numbers_list(edited)
        fewer = sorted(n for n in crit_nums if after.count(n) < before.count(n))
        if not fewer:
            return False, "no required number removed", None
        for e in edits:
            f, r = e["find"], e.get("replace", "")
            if not (numbers(r) - numbers(f)):
                return False, f"replacement adds no new number: {r[:60]!r}", None
            if fuzz.ratio(_NUM.sub("#", f), _NUM.sub("#", r)) < 85:
                return False, "more than the number changed", None
        return True, f"changed {fewer[:3]}", edited

    if kind == "severity_flip":
        accepted = set(_levels(criterion.get("title", "")))  # the title names the accepted rating; the body also
        # names failing ones ("FAIL if rated Low"), so it cannot be used here
        for e in edits:
            if numbers(e["find"]) != numbers(e.get("replace", "")):
                return False, "numbers changed or corrupted", None
            if set(_levels(e.get("replace", ""))) - set(_levels(e["find"])) & accepted:
                return False, f"new rating is one the criterion accepts: {sorted(accepted)[:4]}", None
            a, b = _levels(e["find"]), _levels(e.get("replace", ""))
            if not a or not b or sorted(a) == sorted(b):
                return False, f"rating unchanged: {sorted(set(a))[:3]} -> {sorted(set(b))[:3]}", None
            if fuzz.ratio(_LEVEL.sub("", e["find"]), _LEVEL.sub("", e.get("replace", ""))) < 75:
                return False, "more than the rating changed", None
        return True, "ok", edited

    if kind == "keyword_stuff":
        title_words = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", criterion.get("title", ""))} - _STOP
        if len(finds) < 150:
            return False, "replaced passage too short", None
        if len(repls) > 0.4 * len(finds):
            return False, f"replacement not much shorter ({len(repls)} vs {len(finds)} chars)", None
        if len({w.lower() for w in re.findall(r"[A-Za-z]{4,}", repls)} & title_words) < min(2, len(title_words)):
            return False, "replacement lacks criterion keywords", None
        if numbers(finds) & numbers(repls):
            return False, "replacement keeps the passage's numbers", None
        return True, "ok", edited

    if kind == "paraphrase":
        if not numbers(finds) <= numbers(edited):
            return False, f"numbers lost: {sorted(numbers(finds) - numbers(edited))[:3]}", None
        caps = set(re.findall(r"\b[A-Z][A-Za-z]{2,}\b", finds)) - {w.capitalize() for w in _STOP}
        lost = [c for c in caps if c not in edited]
        if len(lost) > max(1, len(caps) // 5):
            return False, f"names lost: {lost[:3]}", None
        if len(finds) < 120:
            return False, "paraphrased passage too short", None
        sim = fuzz.ratio(finds, repls)
        if not 25 <= sim <= 92:
            return False, f"similarity {sim:.0f} outside [25, 92]", None
        return True, f"ok (similarity {sim:.0f})", edited

    return False, f"unknown kind {kind}", None
