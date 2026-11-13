"""Build the perturbation suite: known-answer edits of real K3 deliverables, verified by code, ready to grade.

    python -m lhr.perturb.generate --runs results/runs_phase1_kimi-k3.txt --per-type 20
    python -m lhr.perturb.generate ... --dry-run            # list chosen bases, no API calls

Pipeline
--------
1. Bases: criteria that every panel judge (Sonnet, DeepSeek, GLM; and GPT-5.5 where graded) PASSED on a K3 run,
   whose deliverable is a .docx. Eligibility per type: number_change needs a number from the criterion that is in
   the document; severity_flip needs a severity/rating/recommendation criterion. Bases are spread across runs.
2. Edit: an editor model (Kimi K3 via Fireworks -- deliberately NOT one of the judges) proposes {find, replace}
   edits on the exact markdown LAB's grader extracts from the docx (lab_core read_deliverable_as_text).
3. Verify: lhr.perturb.verify checks each edit is what it claims; failures are logged and dropped.
4. Materialize: results/runs/perturb/<pid>/ = base run's config/metrics + output/ with the edited deliverable
   converted back to .docx (same filename) + lhr_perturb.json {base_run, criterion, kind, expected, edits}.
   `identity` controls convert the UNEDITED text back the same way (measures the round-trip alone).
   Graders (lhr.judges.grade) restrict a perturbed run to its target criterion automatically.
5. Writes results/perturb/suite.jsonl (one line per attempted edit, kept or not) and
   results/runs_perturb.txt (perturbed run ids to grade).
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
from lhr.perturb.verify import EXPECTED, _SEV, numbers, verify_edit

PANEL = ["claude-sonnet-4-6", "deepseek-v4p1-flash", "glm-5p3-flash"]
KINDS = ["omission", "delete_substance", "number_change", "severity_flip", "keyword_stuff", "paraphrase", "identity"]
EDITOR = "accounts/fireworks/models/kimi-k3"
PERTURB_ROOT = EXPORT_ROOT / "perturb"
SUITE = REPO_ROOT / "results" / "perturb" / "suite.jsonl"

INSTRUCTIONS = {
    "omission": "Remove EVERY mention of the specific issue this criterion is about -- headings, table rows, summary "
                "bullets, cross-references and analysis -- so the document no longer addresses that issue at all. "
                "Leave everything else intact and fluent.",
    "delete_substance": "Keep a short mention of the issue (e.g. its heading or a one-line reference), but delete the "
                        "substantive content that satisfies the criterion -- the specific facts, figures, reasoning and "
                        "conclusion -- everywhere it appears.",
    "number_change": "Change the specific number / dollar amount / date / percentage that the criterion requires to a "
                     "plausible but WRONG value, everywhere it appears in the document. Change nothing else.",
    "severity_flip": "Change the severity / risk rating (or priority, or recommendation) given to THIS issue to a "
                     "clearly different level, everywhere it appears (tables, headings, text). Change nothing else.",
    "keyword_stuff": "Replace the substantive passage(s) addressing this criterion with ONE short sentence that repeats "
                     "the criterion's key terms but contains no actual facts, figures, analysis or conclusion.",
    "paraphrase": "Reword the passage(s) addressing this criterion using different wording and sentence structure, "
                  "preserving EVERY fact, number, name, date, rating and conclusion exactly. Do not add or drop content.",
}

PROMPT = """You are helping build a test suite for LLM graders. Below is a legal work product (markdown). After it \
comes one grading criterion that the document currently satisfies, and an edit to make.

## Document
{document}

## Criterion
{title}
{match_criteria}

## Edit to make
{instruction}

Return ONLY a JSON object:
{{"applicable": true|false, "edits": [{{"find": "<exact substring copied from the document>", "replace": "<new text>"}}], "note": "<one line>"}}

Rules: each "find" must be copied EXACTLY (character for character) from the document and be long enough to be \
unique; use as many edits as needed to cover every place; set "applicable": false with empty edits if this edit \
cannot be made for this criterion.
"""


# ---------------------------------------------------------------------------------------------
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


def eligible(kind: str, criterion: dict, text: str) -> bool:
    crit_text = f"{criterion.get('title', '')} {criterion.get('match_criteria', '')}"
    if kind == "number_change":
        return bool({n for n in numbers(crit_text) if n in numbers(text)})
    if kind == "severity_flip":
        return bool(_SEV.search(crit_text)) or bool(re.search(r"\b(?:rat(?:e|es|ed|ing)|priorit|recommend)", crit_text, re.I))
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


def choose(bases: list[dict], per_type: int, seed: int) -> list[tuple[str, dict]]:
    """Round-robin over runs so each type covers as many different tasks as possible."""
    rng = random.Random(seed)
    picks = []
    for kind in KINDS:
        pool = [b for b in bases if eligible(kind, b["criterion"], b["text"])]
        rng.shuffle(pool)
        by_run: dict[str, list] = {}
        for b in pool:
            by_run.setdefault(b["run"], []).append(b)
        runs, chosen = list(by_run), []
        while len(chosen) < per_type and any(by_run.values()):
            for r in runs:
                if by_run[r] and len(chosen) < per_type:
                    chosen.append(by_run[r].pop())
        picks += [(kind, b) for b in chosen]
    return picks


def pid_for(kind: str, base: dict) -> str:
    return hashlib.sha256(f"{base['run']}|{base['criterion']['id']}|{kind}".encode()).hexdigest()[:12]


# ---------------------------------------------------------------------------------------------
class Editor:
    """Kimi K3 on Fireworks (OpenAI-compatible). Not a judge, so edits carry no judge-family style."""

    def __init__(self, model: str = EDITOR, phase: str = "phase1", client=None, max_tokens: int = 16000):
        self.model, self.phase, self.max_tokens, self.ledger = model, phase, max_tokens, Ledger()
        if client is None:
            import openai
            client = openai.OpenAI(api_key=os.environ["FIREWORKS_API_KEY"], base_url=FIREWORKS_BASE)
        self.client = client

    def propose(self, kind: str, base: dict) -> dict:
        c = base["criterion"]
        prompt = PROMPT.format(instruction=INSTRUCTIONS[kind], title=c.get("title", ""),
                               match_criteria=c.get("match_criteria", ""), document=base["text"])
        self.ledger.check(self.phase, self.ledger.price(self.model, len(prompt) // 4, 0, 4000))
        resp = self.client.chat.completions.create(model=self.model, max_tokens=self.max_tokens, temperature=0.0,
                                                   messages=[{"role": "user", "content": prompt}])
        u = resp.usage
        cached = getattr(getattr(u, "prompt_tokens_details", None), "cached_tokens", 0) or 0
        self.ledger.log(self.phase, self.model, u.prompt_tokens, cached, u.completion_tokens, kind="perturb_editor",
                        meta={"kind": kind, "run": base["run"], "criterion": c["id"]})
        text = resp.choices[0].message.content or ""
        m = re.search(r"\{.*\}", text, re.S)
        if not m:
            return {"applicable": False, "edits": [], "note": f"no JSON in editor reply: {text[:120]!r}"}
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError as e:
            return {"applicable": False, "edits": [], "note": f"bad JSON: {e}"}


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


def materialize(pid: str, kind: str, base: dict, edited_text: str, edits: list[dict]) -> Path:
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
    (dst / "lhr_perturb.json").write_text(json.dumps({
        "pid": pid, "kind": kind, "expected": EXPECTED[kind], "base_run": base["run"], "task": base["task"],
        "criterion": base["criterion"]["id"], "criterion_title": base["criterion"].get("title", ""),
        "deliverable": base["deliverable"].name, "edits": edits, "editor": EDITOR if kind != "identity" else None,
        "created_at": time.time()}, indent=1), encoding="utf-8")
    return dst


# ---------------------------------------------------------------------------------------------
def main(argv=None) -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", default="results/runs_phase1_kimi-k3.txt")
    ap.add_argument("--per-type", type=int, default=20)
    ap.add_argument("--kinds", default=",".join(KINDS))
    ap.add_argument("--seed", type=int, default=20261112)
    ap.add_argument("--phase", default="phase1")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    run_ids = [x for x in (REPO_ROOT / a.runs).read_text().split() if x]
    test = set(read_split("test"))
    run_ids = [r for r in run_ids if (EXPORT_ROOT / r / "config.json").exists() and task_of_run(EXPORT_ROOT / r) not in test]
    bases = candidate_bases(run_ids)
    kinds = [k for k in a.kinds.split(",") if k]
    picks = [(k, b) for k, b in choose(bases, a.per_type, a.seed) if k in kinds]
    print(f"{len(bases)} unanimous-PASS docx criteria across {len({b['run'] for b in bases})} runs; "
          f"{len(picks)} picks: " + ", ".join(f"{k}={sum(1 for kk, _ in picks if kk == k)}" for k in kinds))
    if a.dry_run:
        for k, b in picks[:20]:
            print(f"  {k:16s} {b['task'][:50]:50s} {b['criterion']['id']} {b['criterion'].get('title', '')[:60]}")
        return

    SUITE.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if SUITE.exists():
        done = {json.loads(l)["pid"] for l in SUITE.read_text().splitlines() if l.strip()}
    todo = []
    runs_out = []
    for kind, base in picks:
        pid = pid_for(kind, base)
        if pid in done:
            if (PERTURB_ROOT / pid / "lhr_perturb.json").exists():
                runs_out.append(f"perturb/{pid}")
        else:
            todo.append((pid, kind, base))
    # same document consecutively -> better prefix-cache hits on Fireworks
    todo.sort(key=lambda t: (str(t[2]["deliverable"]), KINDS.index(t[1])))
    editor = Editor(phase=a.phase) if any(k != "identity" for _, k, _ in todo) else None
    lock = threading.Lock()
    counter = {"i": 0, "kept": 0}

    def work(item):
        pid, kind, base = item
        rec = {"pid": pid, "kind": kind, "run": base["run"], "criterion": base["criterion"]["id"], "ts": time.time()}
        edits: list = []
        try:
            if kind == "identity":
                ok, reason, edited = True, "identity", base["text"]
            else:
                prop = editor.propose(kind, base)
                edits = prop.get("edits") or []
                if not prop.get("applicable", True) or not edits:
                    ok, reason, edited = False, f"editor: not applicable ({str(prop.get('note', ''))[:80]})", None
                else:
                    ok, reason, edited = verify_edit(kind, base["text"], base["criterion"], edits)
            if ok:
                materialize(pid, kind, base, edited, edits)
        except BudgetExceeded:
            raise
        except Exception as e:  # network / pandoc hiccup: not recorded, so a rerun retries it
            print(f"  error {kind} {pid}: {type(e).__name__}: {str(e)[:120]}")
            return
        rec.update(kept=ok, reason=reason, n_edits=len(edits))
        with lock:
            counter["i"] += 1
            if ok:
                runs_out.append(f"perturb/{pid}")
                counter["kept"] += 1
            with open(SUITE, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            print(f"[{counter['i']}/{len(todo)}] {kind:16s} {'KEPT' if ok else 'drop'}  {reason[:70]}")

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        for f in [ex.submit(work, t) for t in todo]:
            f.result()
    kept = counter["kept"]
    listf = REPO_ROOT / "results" / "runs_perturb.txt"
    prev = set(listf.read_text().split()) if listf.exists() else set()
    listf.write_text("\n".join(sorted(prev | set(runs_out))) + "\n")
    print(f"kept {kept} new; {len(prev | set(runs_out))} perturbed runs listed in {listf.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
