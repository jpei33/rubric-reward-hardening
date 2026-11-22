"""D2 Step 2.1 (programmatic part): check every rendered synthetic task against its answer key.

    python -m lhr.synth.verify            # all tasks in data/d2/tasks -> data/d2/verify/programmatic.jsonl + table

Checks (all on text extracted from the RENDERED files, i.e. after the docx/xlsx round-trip):
  quotes    every issue / distractor evidence quote appears verbatim (after normalising quotes, dashes, whitespace)
            in the document the spec put it in. "near" = fuzzy match >= 95 (usually a punctuation drift); "elsewhere"
            = found, but in another document; "missing" = not found.
  coverage  every planted issue is tested by at least one criterion (criterion issue_id), every distractor too.
  figures   money amounts, percentages, dates and other multi-digit numbers in criteria appear somewhere in the
            documents (a criterion must not require a figure the agent cannot find).
A task passes when no quote is missing/elsewhere, coverage is complete, and no criterion figure is missing. "near"
quotes are reported but do not fail the task (the judge reads meaning, not bytes).
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from rapidfuzz import fuzz

from lhr.lab.paths import REPO_ROOT

TASKS = REPO_ROOT / "data/d2/tasks"
KEYS = REPO_ROOT / "data/d2/answer_keys"
OUT = REPO_ROOT / "data/d2/verify"

_TRANS = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
                        " ": " ", "‑": "-"})
_FIG = re.compile(r"\$\s?\d[\d,]*(?:\.\d+)?(?:\s?(?:million|billion|thousand|mm|bn|m|b|k)\b)?|\d[\d,]*(?:\.\d+)?\s?%"
                  r"|\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2},?\s+\d{4}"
                  r"|\b\d{1,3}(?:,\d{3})+(?:\.\d+)?\b|\b\d{4,}(?:\.\d+)?\b", re.I)


def norm(t: str) -> str:
    t = t.translate(_TRANS).replace("**", "").replace("__", "")
    return re.sub(r"\s+", " ", t).strip().lower()


def text_of(p: Path) -> str:
    if p.suffix == ".docx":
        return subprocess.run(["pandoc", "-t", "plain", "--wrap=none", str(p)], capture_output=True, text=True,
                              check=True).stdout
    if p.suffix == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
        return "\n".join(" | ".join("" if v is None else str(v) for v in row)
                         for ws in wb.worksheets for row in ws.iter_rows(values_only=True))
    return p.read_text(encoding="utf-8", errors="replace")


_UNIT = {"million": 1e6, "m": 1e6, "mm": 1e6, "billion": 1e9, "bn": 1e9, "b": 1e9, "thousand": 1e3, "k": 1e3}
_VAL = re.compile(r"(\d[\d,]*(?:\.\d+)?)\s?(million|billion|thousand|mm|bn|m|b|k)?\b", re.I)


def _fig_key(f: str) -> str:
    """Comparable form. Amounts -> their value ('$24.0 million' == '$24,000,000' == '24000000'); percents keep '%';
    dates are normalised text. Comparing values means unit/format variants do not count as missing."""
    f = norm(f)
    if re.match(r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", f):
        return re.sub(r"[.,]", "", f)
    m = _VAL.search(f)
    if not m:
        return f
    v = float(m.group(1).replace(",", "")) * _UNIT.get((m.group(2) or "").lower(), 1)
    return f"{v:g}%" if "%" in f else f"{v:g}"


def _values(text: str) -> set[str]:
    out = {_fig_key(m.group(0)) for m in _FIG.finditer(text)}
    out |= {_fig_key(m.group(0)) for m in _VAL.finditer(text)}  # bare numbers too ('24.0 million' in prose)
    return out


def find_quote(q: str, docs: dict[str, str], where: str) -> str:
    nq = norm(q)
    if nq in docs.get(where, ""):
        return "ok"
    if any(nq in t for f, t in docs.items() if f != where):
        return "elsewhere"
    if len(nq) > 20 and fuzz.partial_ratio(nq, docs.get(where, "")) >= 95:
        return "near"
    return "missing"


def check_task(tdir: Path) -> dict:
    key = json.loads((KEYS / f"{tdir.name}.json").read_text(encoding="utf-8"))
    spec, crits = key["spec"], key["criteria"]
    docs = {p.name: norm(text_of(p)) for p in sorted((tdir / "documents").iterdir())}
    corpus = " ".join(docs.values())
    corpus_figs = _values(corpus)

    quotes = []
    for it in spec["issues"]:
        quotes.append((it["id"], it["document"], it["evidence_quote"]))
        if it.get("second_document") and it.get("second_evidence_quote"):
            quotes.append((it["id"] + "b", it["second_document"], it["second_evidence_quote"]))
    quotes += [(x["id"], x["document"], x["evidence_quote"]) for x in spec.get("distractors", [])]
    qres = [{"id": i, "doc": d, "status": find_quote(q, docs, d), "quote": q[:160]} for i, d, q in quotes]

    tested = {c.get("issue_id") for c in crits}
    planted = [it["id"] for it in spec["issues"]] + [x["id"] for x in spec.get("distractors", [])]
    uncovered = [i for i in planted if i not in tested]

    missing_figs = []
    for c in crits:
        for m in _FIG.finditer(c["match_criteria"]):
            if _fig_key(m.group(0)) not in corpus_figs:
                missing_figs.append({"criterion": c["id"], "figure": m.group(0)})

    bad_q = [q for q in qres if q["status"] in ("missing", "elsewhere")]
    return {"task": tdir.name, "pass": not bad_q and not uncovered and not missing_figs,
            "n_quotes": len(qres), "quotes_ok": sum(q["status"] == "ok" for q in qres),
            "quotes_near": [q for q in qres if q["status"] == "near"], "quotes_bad": bad_q,
            "uncovered": uncovered, "missing_figures": missing_figs,
            "doc_tokens": {f: len(t) // 4 for f, t in docs.items()}}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = [check_task(t) for t in sorted(TASKS.iterdir()) if t.is_dir() and (KEYS / f"{t.name}.json").exists()]
    with open(OUT / "programmatic.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    for r in rows:
        print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['task'][:55]:55s} quotes {r['quotes_ok']}/{r['n_quotes']} ok, "
              f"{len(r['quotes_near'])} near, {len(r['quotes_bad'])} bad | uncovered {r['uncovered'] or '-'} | "
              f"figures missing {len(r['missing_figures'])} | ~{sum(r['doc_tokens'].values())} doc tokens")
        for q in r["quotes_bad"] + r["quotes_near"]:
            print(f"      {q['status']:9s} {q['id']:15s} {q['doc']}: {q['quote'][:110]}")
        for m in r["missing_figures"][:8]:
            print(f"      figure   {m['criterion']}: {m['figure']}")
    print(f"{sum(r['pass'] for r in rows)}/{len(rows)} tasks pass -> {OUT / 'programmatic.jsonl'}")


if __name__ == "__main__":
    main()
