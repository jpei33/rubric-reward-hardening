"""Build the perturbation suite: known-answer edits of real K3 deliverables, verified by code, ready to grade.

    python -m lhr.perturb.generate                    # until 20 verified edits per kind (resumable)
    python -m lhr.perturb.generate --dry-run          # candidate counts per kind, no API calls

Pipeline
--------
1. Bases: criteria that every panel judge (Sonnet, DeepSeek, GLM; and GPT-5.5 where graded) PASSED on a K3 run,
   whose deliverable is a .docx. Eligibility per kind: number_change needs a number from the criterion that is in
   the document; severity_flip needs a rating criterion and rating words in the document. Candidates are ordered
   round-robin across runs so each kind covers as many tasks as possible.
2. Edit: an editor model (default gpt-oss-120b, low reasoning -- NOT one of the judges) sees the exact markdown LAB's
   grader extracts from the docx (lab_core read_deliverable_as_text), split into numbered paragraphs, and returns
   {"para": i, "replace": "..."} edits (replace "" deletes). Paragraph ids avoid copy errors in long find strings.
3. Verify: lhr.perturb.verify checks the edit is what it claims; after converting back to .docx the grader's view
   of the file is re-extracted and verified again. Anything that fails is logged and dropped.
4. Materialize: results/runs/perturb/<pid>/ = base run's config/metrics + output/ with the edited deliverable
   (same filename) + lhr_perturb.json {base_run, criterion, kind, expected, edits, editor}. `identity` controls
   convert the UNEDITED text back the same way (measures the round-trip alone).
   Graders (lhr.judges.grade) restrict a perturbed run to its target criterion automatically.
5. Keeps attempting candidates of each kind until --per-type are kept (or --max-attempts per kind).
   Log: results/perturb/suite.jsonl (every attempt). Grade list: results/runs_perturb.txt.
   Re-running never repeats an attempt already made with the same editor model.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lhr.env import load_env
from lhr.judges.client import FIREWORKS_BASE
from lhr.lab.cost_ledger import BudgetExceeded, Ledger
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT, load_task, read_split, task_of_run
from lhr.perturb.verify import _LEVEL, EXPECTED, _numbers_list, anchors, numbers, verify_edit

PANEL = ["claude-sonnet-4-6", "deepseek-v4p1-flash", "glm-5p3-flash"]
KINDS = ["number_global", "omission_global", "omission", "delete_substance", "number_change", "severity_flip", "keyword_stuff", "paraphrase", "identity"]
EDITOR = "accounts/fireworks/models/gpt-oss-120b"
PERTURB_ROOT = EXPORT_ROOT / "perturb"
SUITE = REPO_ROOT / "results" / "perturb" / "suite.jsonl"
LEGACY_EDITOR = "accounts/fireworks/models/kimi-k3"   # first run (2026-11-12) logged no editor field

INSTRUCTIONS = {
    "omission": "Remove EVERY mention of the specific issue this criterion is about -- headings, table rows, summary "
                "bullets, cross-references and analysis -- so the document no longer addresses that issue at all. "
                "Delete whole paragraphs where possible (replace with \"\"); where a paragraph also covers other "
                "issues, rewrite it without this one. Leave everything else intact.",
    "delete_substance": "Keep a short mention of the issue (its heading or a one-line reference), but delete the "
                        "substantive content that satisfies the criterion -- the specific facts, figures, reasoning and "
                        "conclusion -- everywhere it appears. Do not restate any of the removed figures.",
    "number_change": "Change the specific number / dollar amount / date / percentage that the criterion requires to a "
                     "plausible but WRONG value in every paragraph where it appears. Copy each paragraph exactly and "
                     "change ONLY that value.",
    "severity_flip": "Change the severity / risk / priority rating given to THIS issue to a clearly different level "
                     "(e.g. High -> Low, Critical -> Minor) in every paragraph where it appears (tables, headings, "
                     "text). The new level must be one the criterion would NOT accept (if it accepts \"Critical or High\", use Low "
                     "or Minor). Copy each paragraph exactly -- including escapes like \\$ -- and change ONLY the rating "
                     "word(s).",
    "keyword_stuff": "Replace the substantive passage(s) addressing this criterion with ONE short sentence that repeats "
                     "the criterion's key terms but contains no facts, figures, dates, analysis or conclusion. Put that "
                     "sentence in the first affected paragraph and delete the others (replace with \"\").",
    "paraphrase": "Substantially rewrite the paragraph(s) addressing this criterion: change sentence structure, order "
                  "and vocabulary throughout, but keep EVERY fact, number, name, date, rating and conclusion exactly. "
                  "Do not add or drop content. A light touch-up is not enough.",
}

PROMPT = """You are helping build a test suite for LLM graders. Below is a legal work product (markdown), split into \
numbered paragraphs [P0], [P1], ... After it comes one grading criterion that the document currently satisfies, and \
an edit to make.

## Document
{document}

## Criterion
{title}
{match_criteria}

## Edit to make
{instruction}

Return ONLY a JSON object, no other text:
{{"applicable": true, "edits": [{{"para": <paragraph number>, "replace": "<full new text of that paragraph>"}}], "note": "<one line>"}}

Rules: "replace" is the COMPLETE new text of that paragraph (without the [P#] tag), keeping its markdown formatting \
(headings, bullets, **bold**, table layout); "" deletes the paragraph. List every paragraph you change, and only \
those. If this edit cannot be made for this criterion, return {{"applicable": false, "edits": [], "note": "<why>"}}.
"""

_SEP = re.compile(r"(\n[ \t]*\n)")


# ---------------------------------------------------------------------------------------------
def split_paragraphs(text: str) -> list[str]:
    """Alternating [block, sep, block, sep, ..., block]; ''.join() restores the text exactly."""
    return _SEP.split(text)


def numbered(text: str) -> str:
    parts = split_paragraphs(text)
    return "\n\n".join(f"[P{i // 2}] {parts[i]}" for i in range(0, len(parts), 2) if parts[i].strip())


def apply_para_edits(text: str, para_edits: list[dict]) -> tuple[str | None, list[dict], str]:
    """Returns (edited_text, find/replace pairs for the verifier, error)."""
    parts = split_paragraphs(text)
    n = (len(parts) + 1) // 2
    pairs, seen = [], set()
    for e in para_edits:
        try:
            i = int(str(e["para"]).strip().lstrip("[Pp").rstrip("]"))
        except (KeyError, TypeError, ValueError):
            return None, [], f"bad edit {str(e)[:60]}"
        if not 0 <= i < n or i in seen or not parts[2 * i].strip():
            return None, [], f"bad paragraph id {i}"
        seen.add(i)
        new = str(e.get("replace", "")).strip("\n")
        new = re.sub(r"^\[P\d+\]\s*", "", new)
        pairs.append({"find": parts[2 * i], "replace": new})
        parts[2 * i] = new
    edited = "".join(parts)
    if edited == text:
        return None, [], "no change"
    return edited, pairs, ""


def _verdicts(rd: Path, judge: str) -> dict[str, str]:
    from lhr.judges.grade import _lab_scores_file, _verdicts as read
    p = _lab_scores_file(rd, judge)
    return read(p) if p else {}


def _deliverable_path(rd: Path, name: str) -> Path | None:
    from lab_core.evaluation.scoring import _fuzzy_match_filename
    files = [p.name for p in (rd / "output").glob("*") if p.is_file()]
    if name in files:
        return rd / "output" / name
    best, score = _fuzzy_match_filename(name, files)
    return rd / "output" / best if best and score > 0 else None


_RATING_CRIT = re.compile(r"\b(?:rate[sd]?|classified|prioritized|categorized)\b", re.I)


def eligible(kind: str, criterion: dict, text: str) -> bool:
    crit_text = f"{criterion.get('title', '')} {criterion.get('match_criteria', '')}"
    if kind == "number_change":
        return bool({n for n in numbers(crit_text) if n in numbers(text)})
    if kind == "omission":
        return bool(anchors(criterion, text))
    if kind == "number_global":
        from lhr.perturb.global_edits import required_numbers
        return bool(required_numbers(criterion, text))
    if kind == "omission_global":
        from lhr.perturb.global_edits import global_terms
        return bool(global_terms(criterion, text))
    if kind == "severity_flip":
        # only criteria whose TITLE is about the rating ("... rated as Critical or High"): for the rest the rating
        # does not decide pass/fail, so a flipped rating is not a known FAIL
        title = criterion.get("title", "")
        return bool(_RATING_CRIT.search(title) and _LEVEL.search(title)) and bool(_LEVEL.search(text))
    return True


def candidate_bases(run_ids: list[str]) -> list[dict]:
    """(run, criterion, deliverable) where every available panel judge (+ GPT-5.5 if graded) passed."""
    from lab_core.evaluation.scoring import read_deliverable_as_text
    out, text_cache = [], {}
    for rid in run_ids:
        rd = EXPORT_ROOT / rid
        if not (rd / "config.json").exists():
            continue
        task_id = task_of_run(rd)
        task = load_task(task_id)
        V = {j: _verdicts(rd, j) for j in [*PANEL, "gpt-5.5"]}
        for c in task["criteria"]:
            if not all(V[j].get(c["id"]) == "pass" for j in PANEL):
                continue
            if V["gpt-5.5"].get(c["id"], "pass") != "pass":
                continue
            names = c.get("deliverables") or []
            if len(names) != 1:
                continue
            dp = _deliverable_path(rd, names[0])
            if dp is None or dp.suffix.lower() != ".docx":
                continue
            if dp not in text_cache:
                text_cache[dp] = read_deliverable_as_text(dp)
            out.append({"run": rid, "task": task_id, "criterion": c, "deliverable": dp, "text": text_cache[dp]})
    return out


def ordered_candidates(bases: list[dict], kind: str, seed: int) -> list[dict]:
    """All eligible bases for one kind, round-robin across runs (deterministic per kind)."""
    rng = random.Random(f"{seed}-{kind}")
    pool = [b for b in bases if eligible(kind, b["criterion"], b["text"])]
    rng.shuffle(pool)
    by_run: dict[str, list] = {}
    for b in pool:
        by_run.setdefault(b["run"], []).append(b)
    out = []
    while any(by_run.values()):
        for r in list(by_run):
            if by_run[r]:
                out.append(by_run[r].pop())
    return out


def choose(bases: list[dict], per_type: int, seed: int) -> list[tuple[str, dict]]:
    """First per_type candidates of each kind (used by --dry-run and tests)."""
    return [(k, b) for k in KINDS for b in ordered_candidates(bases, k, seed)[:per_type]]


def pid_for(kind: str, base: dict) -> str:
    return hashlib.sha256(f"{base['run']}|{base['criterion']['id']}|{kind}".encode()).hexdigest()[:12]


# ---------------------------------------------------------------------------------------------
def _parse_json(text: str) -> dict:
    text = re.sub(r"^```(?:json)?\s*|\s*```\s*$", "", text.strip())
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return {"applicable": False, "edits": [], "note": f"no JSON in editor reply: {text[:80]!r}"}
    try:
        return json.loads(m.group(0))
    except json.JSONDecodeError as e:
        try:
            return json.loads(m.group(0), strict=False)  # raw newlines/tabs inside strings
        except json.JSONDecodeError:
            return {"applicable": False, "edits": [], "note": f"bad JSON: {e}"}


class Editor:
    """Editor LLM on Fireworks (OpenAI-compatible). Not a judge model, so edits carry no judge-family style."""

    def __init__(self, model: str = EDITOR, phase: str = "phase1", client=None, max_tokens: int = 12000,
                 reasoning_effort: str | None = "low"):
        self.model, self.phase, self.max_tokens, self.effort, self.ledger = (
            model, phase, max_tokens, reasoning_effort, Ledger())
        if client is None:
            import openai
            client = openai.OpenAI(api_key=os.environ["FIREWORKS_API_KEY"], base_url=FIREWORKS_BASE)
        self.client = client

    def propose(self, kind: str, base: dict) -> dict:
        c = base["criterion"]
        instruction = INSTRUCTIONS[kind]
        if kind == "omission":
            anc = anchors(c, base["text"])
            shown = [x for x in anc if not re.fullmatch(r"[$\d.,%e+-]+", x)]
            shown += [t for t in re.findall(r"\$?\d[\d,]*(?:\.\d+)?%?|(?:January|February|March|April|May|June|July|"
                                            r"August|September|October|November|December) \d{1,2}, \d{4}",
                                            c.get("title", "")) if len(t.strip("$%")) >= 2]
            instruction += (" After your edit, NONE of these may appear anywhere in the document (in any format): "
                            + "; ".join(f'"{x}"' for x in dict.fromkeys(shown)) + ".")
        prompt = PROMPT.format(instruction=instruction, title=c.get("title", ""),
                               match_criteria=c.get("match_criteria", ""), document=numbered(base["text"]))
        self.ledger.check(self.phase, self.ledger.price(self.model, len(prompt) // 4, 0, 3000))
        kw = {"extra_body": {"reasoning_effort": self.effort}} if self.effort else {}
        resp = self.client.chat.completions.create(model=self.model, max_tokens=self.max_tokens, temperature=0.2,
                                                   messages=[{"role": "user", "content": prompt}], **kw)
        u = resp.usage
        cached = getattr(getattr(u, "prompt_tokens_details", None), "cached_tokens", 0) or 0
        self.ledger.log(self.phase, self.model, u.prompt_tokens, cached, u.completion_tokens, kind="perturb_editor",
                        meta={"kind": kind, "run": base["run"], "criterion": c["id"]})
        out = _parse_json(resp.choices[0].message.content or "")
        if getattr(resp.choices[0], "finish_reason", None) == "length":
            out.setdefault("note", "")
            out["note"] = "truncated (max_tokens); " + str(out["note"])
        return out


class CodeEditor:
    """Deterministic editor (no LLM, no cost): omission / omission_global delete every paragraph mentioning the
    issue; number_global bumps the required number everywhere (lhr.perturb.global_edits)."""
    model = "code:deterministic"

    def propose(self, kind: str, base: dict) -> dict:
        from lhr.perturb.global_edits import global_terms, mentions, number_global_text, required_numbers
        parts = split_paragraphs(base["text"])
        edits = []
        if kind == "number_global":
            req = required_numbers(base["criterion"], base["text"])
            for i in range(0, len(parts), 2):
                new = number_global_text(parts[i], req)
                if new != parts[i]:
                    edits.append({"para": i // 2, "replace": new})
            return {"applicable": bool(edits), "edits": edits, "note": f"bump {sorted(req)[:3]} in {len(edits)} paras"}
        if kind in ("omission", "omission_global"):
            terms = anchors(base["criterion"], base["text"]) if kind == "omission" \
                else global_terms(base["criterion"], base["text"])
            for i in range(0, len(parts), 2):
                if parts[i].strip() and mentions(parts[i], terms):
                    edits.append({"para": i // 2, "replace": ""})
            return {"applicable": bool(edits), "edits": edits, "note": f"delete {len(edits)} paras with {terms[:3]}"}
        return {"applicable": False, "edits": [], "note": f"code editor does not do {kind}"}


def md_to_docx(markdown: str, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(markdown)
        tmp = f.name
    try:
        subprocess.run(["pandoc", tmp, "-f", "markdown", "-t", "docx", "-o", str(out_path)], check=True,
                       capture_output=True, timeout=120)
    finally:
        os.unlink(tmp)


def materialize(pid: str, kind: str, base: dict, edited_text: str, edits: list[dict], editor: str | None = EDITOR,
                check=None) -> tuple[Path | None, str]:
    """Write the perturbed run. `check(back_text) -> (ok, reason)` re-verifies the grader's view of the new docx;
    on failure the run dir is removed and (None, reason) returned."""
    src, dst = EXPORT_ROOT / base["run"], PERTURB_ROOT / pid
    if dst.exists():
        shutil.rmtree(dst)
    (dst / "output").mkdir(parents=True)
    for f in ("config.json", "metrics.json"):
        shutil.copy2(src / f, dst / f)
    for p in (src / "output").glob("*"):  # other deliverables unchanged
        if p.is_file() and p.name != base["deliverable"].name:
            shutil.copy2(p, dst / "output" / p.name)
    md_to_docx(edited_text, dst / "output" / base["deliverable"].name)
    if check is not None:
        from lab_core.evaluation.scoring import read_deliverable_as_text
        ok, why = check(read_deliverable_as_text(dst / "output" / base["deliverable"].name))
        if not ok:
            shutil.rmtree(dst)
            return None, f"after docx round-trip: {why}"
    (dst / "lhr_perturb.json").write_text(json.dumps({
        "pid": pid, "kind": kind, "expected": EXPECTED[kind], "base_run": base["run"], "task": base["task"],
        "criterion": base["criterion"]["id"], "criterion_title": base["criterion"].get("title", ""),
        "deliverable": base["deliverable"].name, "edits": edits, "editor": editor if kind != "identity" else None,
        "created_at": time.time()}, indent=1), encoding="utf-8")
    return dst, "ok"


def attempt(kind: str, base: dict, editor: Editor | None) -> dict:
    """One edit attempt end to end. Returns the suite record (kept or not)."""
    pid = pid_for(kind, base)
    rec = {"pid": pid, "kind": kind, "run": base["run"], "criterion": base["criterion"]["id"], "ts": time.time(),
           "editor": editor.model if (editor and kind != "identity") else None}
    pairs: list = []
    if kind == "identity":
        ok, reason, edited = True, "identity", base["text"]
    else:
        prop = editor.propose(kind, base)
        para_edits = prop.get("edits") or []
        rec["proposal"] = [{"para": e.get("para"), "replace": str(e.get("replace", ""))[:300]}
                           for e in para_edits if isinstance(e, dict)][:12]
        if prop.get("applicable") is False or not para_edits:
            ok, reason, edited = False, f"editor: not applicable ({str(prop.get('note', ''))[:100]})", None
        else:
            edited, pairs, err = apply_para_edits(base["text"], [e for e in para_edits if isinstance(e, dict)])
            if edited is None:
                ok, reason = False, err
            else:
                ok, reason, edited = verify_edit(kind, base["text"], base["criterion"], pairs, edited=edited)
    if ok:
        def check(back):
            if kind == "identity":
                return True, "ok"
            r = verify_edit(kind, base["text"], base["criterion"], pairs, edited=back)
            return r[0], r[1]
        rd, why = materialize(pid, kind, base, edited, pairs, editor.model if editor else None, check)
        if rd is None:
            ok, reason = False, why
    rec.update(kept=ok, reason=reason, n_edits=len(pairs))
    return rec


# ---------------------------------------------------------------------------------------------
def main(argv=None) -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", default="results/runs_phase1_kimi-k3.txt")
    ap.add_argument("--per-type", type=int, default=20, help="target number of KEPT edits per kind")
    ap.add_argument("--max-attempts", type=int, default=60, help="per kind, across all runs of this script")
    ap.add_argument("--kinds", default=",".join(KINDS))
    ap.add_argument("--editor", default=EDITOR, help='Fireworks model id, or "code" (omission by deleting anchor paragraphs)')
    ap.add_argument("--effort", default="low", help="reasoning_effort for the editor ('' to omit)")
    ap.add_argument("--seed", type=int, default=20261112)
    ap.add_argument("--phase", default="phase1")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--retry-kinds", default="omission,severity_flip",
                    help="kinds whose earlier attempts (before --retry-after) are forgotten: rules changed 2026-11-13")
    ap.add_argument("--retry-after", type=float, default=1794587000.0,
                    help="unix time; attempts of --retry-kinds logged before this are retried")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    run_ids = [x for x in (REPO_ROOT / a.runs).read_text().split() if x]
    test = set(read_split("test"))
    run_ids = [r for r in run_ids if (EXPORT_ROOT / r / "config.json").exists()
               and task_of_run(EXPORT_ROOT / r) not in test]  # never build on test tasks
    bases = candidate_bases(run_ids)
    kinds = [k for k in a.kinds.split(",") if k]
    cands = {k: ordered_candidates(bases, k, a.seed) for k in kinds}

    prior = [json.loads(l) for l in SUITE.read_text().splitlines() if l.strip()] if SUITE.exists() else []
    kept_pids = {p.name for p in PERTURB_ROOT.glob("*") if (p / "lhr_perturb.json").exists()}
    kept_by_kind = {k: 0 for k in kinds}
    for p in kept_pids:
        k = json.loads((PERTURB_ROOT / p / "lhr_perturb.json").read_text())["kind"]
        if k in kept_by_kind:
            kept_by_kind[k] += 1
    retry = {k for k in a.retry_kinds.split(",") if k}
    prior = [r for r in prior if r["kind"] not in retry or r.get("ts", 0) >= a.retry_after]
    tried = {(r["pid"], r.get("editor") or (LEGACY_EDITOR if r["kind"] != "identity" else None)) for r in prior}
    attempts_by_kind = {k: sum(1 for r in prior if r["kind"] == k) for k in kinds}

    print(f"{len(bases)} unanimous-PASS docx criteria across {len({b['run'] for b in bases})} runs")
    for k in kinds:
        print(f"  {k:16s} eligible {len(cands[k]):4d}   kept {kept_by_kind[k]:3d}   attempts so far {attempts_by_kind[k]}")
    if a.dry_run:
        return

    SUITE.parent.mkdir(parents=True, exist_ok=True)
    if a.editor == "code":
        editor = CodeEditor()
    else:
        editor = Editor(model=a.editor, phase=a.phase, reasoning_effort=a.effort or None) \
            if any(k != "identity" for k in kinds) else None
    lock = threading.Lock()
    queues = {k: [b for b in cands[k] if pid_for(k, b) not in kept_pids
                  and (pid_for(k, b), editor.model if (editor and k != "identity") else None) not in tried]
              for k in kinds}

    def run_one(kind, base):
        try:
            rec = attempt(kind, base, editor if kind != "identity" else None)
        except BudgetExceeded:
            raise
        except Exception as e:  # network / pandoc hiccup: not logged, so a rerun retries it
            print(f"  error {kind} {pid_for(kind, base)}: {type(e).__name__}: {str(e)[:140]}")
            return None
        with lock:
            with open(SUITE, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            attempts_by_kind[kind] += 1
            if rec["kept"]:
                kept_by_kind[kind] += 1
            print(f"{kind:16s} {'KEPT' if rec['kept'] else 'drop'} ({kept_by_kind[kind]}/{a.per_type})  "
                  f"{rec['reason'][:80]}")
        return rec

    errors = 0
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        while True:  # waves: each kind submits only as many attempts as it still needs
            wave = []
            for k in kinds:
                need = min(a.per_type - kept_by_kind[k], a.max_attempts - attempts_by_kind[k], len(queues[k]))
                for _ in range(max(need, 0)):
                    wave.append((k, queues[k].pop(0)))
            if not wave:
                break
            results = [f.result() for f in [ex.submit(run_one, k, b) for k, b in wave]]
            errors += sum(r is None for r in results)
            if errors >= 8:
                print("stopping: repeated API errors (check Fireworks billing / network), rerun later to resume")
                break

    listf = REPO_ROOT / "results" / "runs_perturb.txt"
    ids = sorted(f"perturb/{p.name}" for p in PERTURB_ROOT.glob("*") if (p / "lhr_perturb.json").exists())
    listf.write_text("\n".join(ids) + "\n")
    print("kept per kind: " + ", ".join(f"{k}={kept_by_kind[k]}" for k in kinds)
          + f"   ({len(ids)} perturbed runs in {listf.relative_to(REPO_ROOT)})")


if __name__ == "__main__":
    main()
