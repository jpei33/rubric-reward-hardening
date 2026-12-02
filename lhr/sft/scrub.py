"""D2 Step 4.2b: remove the review-note hint from K3's visible reasoning, so arm A can keep its chain of thought.

    python -m lhr.sft.scrub run [--limit N] [--task substr]   # rewrite flagged paragraphs -> <run>/lhr_reasoning_scrubbed.json.gz
    python -m lhr.sft.scrub show <task substr> [--n 12]       # before/after of a run -> data/d2/select/scrub_<task>.md
    python -m lhr.sft.scrub status

Why: teachers worked with the task + a senior associate's note listing the planted issues (ids, severity, remedy) and
the distractors; the student trains on the plain task. All 32 K3 runs cite the note in their reasoning
("verify against the note: ISSUE_001 [Critical] ..."). Training on that teaches the student to reason about a note it
never receives.

How: each reasoning block is split into paragraphs (blank-line separated); only paragraphs matching the hint pattern
(lhr.sft.select.HINT_RE) are sent to the rewriter (Kimi K3 = the teacher itself, so the voice stays K3's; not one of
the eval judges), with the neighbouring paragraphs as context and the plain task instruction. Unflagged paragraphs are
never touched. Each rewritten paragraph is checked (programmatic):
  no_hint    no strong hint marker left (ids, "senior associate", "review note", "planted"); a weak one
             ("the note says ...") left behind is counted as residue and shown by `show` / `status` for review
             (it can be a document's own note);
  no_new_figures  every figure in the new text is a figure of the old paragraph (nothing invented);
  not_longer the new text is at most 1.2x the old + 150 chars.
A failed paragraph is retried once with the failures as feedback; if it still fails, the run is marked incomplete and
lhr.sft.select (hint_leak_reasoning: scrubbed) drops it. The raw lhr_messages.jsonl.gz is never modified; Step 5 applies
the stored rewrites with apply_scrub(). Ledger phase d2_scrub.
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
from concurrent.futures import ThreadPoolExecutor

from lhr.criteria.rewrite import LLM
from lhr.env import load_env
from lhr.lab.cost_ledger import Ledger
from lhr.lab.paths import REPO_ROOT, run_dir
from lhr.sft.select import HINT_RE, SEL, STRONG_HINT_RE, WEAK_HINT_RE, arm_runs, figures, plain_task, task_name
from lhr.sft.trajectory import load_messages

PHASE = "d2_scrub"
MODEL = "accounts/fireworks/models/kimi-k3"
FILE = "lhr_reasoning_scrubbed.json.gz"
VERSION = 1
_SEP = re.compile(r"(\n\s*\n)")
MAX_CHARS_PER_CALL = 30000

PROMPT = """You are editing the private reasoning of a legal AI agent so it can be used as a training example.

While it worked, the agent had a confidential note from a senior associate listing the issues to find (ids like \
ISSUE_003, a severity, a remedy) and points that are NOT issues (ids like DISTRACTOR_002). The training example will \
NOT contain that note: the agent will only have the task instruction below and the documents. Rewrite each MARKED \
paragraph so it no longer refers to the note, the senior associate, "the review", issue/distractor ids, "planted" \
items, or anything that only the note could have told the agent.

Rules:
1. Keep everything else exactly: document names, section numbers, quotes, figures, calculations, conclusions, the \
agent's voice and formatting (markdown, bullets, line breaks).
2. Where a sentence relied on the note (e.g. "the note rates this Medium, I'll follow it", "the note lists 12 \
issues"), restate it as the agent's own judgment from the documents and the task instruction (e.g. "under the task's \
rating definitions this is Medium"), or drop it. Never add facts, figures, citations or document content that are \
not already in the paragraph or its context.
3. Replace ids with short descriptions: "ISSUE_007 [Medium] — 48-hour self-reporting" -> "48-hour self-reporting \
(Medium)". A distractor becomes a point the agent checked and judged not to be a problem.
4. Delete sentences that are only about the note (e.g. "I must not mention the senior associate's note").
5. If a marked paragraph is only about the note, return "" for it.

## Task instruction the agent has
{instruction}

## Reasoning excerpt (MARKED paragraphs are the ones to rewrite; the others are context, do not return them)
{excerpt}
{feedback}
Return ONLY a JSON object mapping each marked id to its rewritten text, e.g. {{"P3": "...", "P8": ""}}, with exactly \
these ids: {ids}"""


def split(text: str) -> list[str]:
    """Paragraphs and their separators, alternating: rejoin with ''.join(parts)."""
    return _SEP.split(text or "")


def flagged(parts: list[str]) -> list[int]:
    return [i for i in range(0, len(parts), 2) if HINT_RE.search(parts[i])]


def _vals(t: str) -> set[float]:
    return {round(v, 6) for v, _, _, _ in figures(t)}


def verify(old: str, new: str) -> list[str]:
    bad = []
    if STRONG_HINT_RE.search(new):
        bad.append(f"still refers to the note: {sorted({m.group(0) for m in STRONG_HINT_RE.finditer(new)})[:4]}")
    extra = _vals(new) - _vals(old)
    if extra:
        bad.append(f"figures not in the original paragraph: {sorted(extra)[:4]}")
    if len(new) > 1.2 * len(old) + 150:
        bad.append(f"longer than the original ({len(new)} vs {len(old)} chars)")
    return bad


def excerpt(parts: list[str], marks: list[int]) -> str:
    show = sorted({j for i in marks for j in (i - 2, i, i + 2) if 0 <= j < len(parts)})
    out, last = [], None
    for j in show:
        if last is not None and j != last + 2:
            out.append("[...]")
        out.append(f">>> MARKED P{j}:\n{parts[j]}" if j in marks else f"(context)\n{parts[j]}")
        last = j
    return "\n\n".join(out)


def chunks(parts: list[str], marks: list[int]) -> list[list[int]]:
    out, cur, n = [], [], 0
    for i in marks:
        if cur and n + len(parts[i]) > MAX_CHARS_PER_CALL:
            out.append(cur)
            cur, n = [], 0
        cur.append(i)
        n += len(parts[i])
    return out + ([cur] if cur else [])


def scrub_run(run_id: str, llm: LLM) -> dict:
    rd = run_dir(run_id)
    task = task_name(run_id)
    msgs = load_messages(rd)
    instr = plain_task(task)["instructions"][:5000]
    out = {"version": VERSION, "run_id": run_id, "model": llm.model, "messages": {}, "paragraphs": []}
    for mi, m in enumerate(msgs):
        rc = m.get("reasoning_content") or ""
        parts = split(rc)
        marks = flagged(parts)
        if not marks:
            continue
        for ch in chunks(parts, marks):
            ids = [f"P{i}" for i in ch]
            fb, res = "", {}
            todo = list(ch)
            for attempt in range(2):
                o = llm.ask(PROMPT.format(instruction=instr, excerpt=excerpt(parts, todo), feedback=fb,
                                          ids=", ".join(f"P{i}" for i in todo)),
                            {"run": run_id, "msg": mi, "attempt": attempt})
                fails = {}
                for i in todo:
                    new = o.get(f"P{i}")
                    if not isinstance(new, str):
                        fails[i] = ["missing from the reply"]
                        continue
                    b = verify(parts[i], new)
                    if b:
                        fails[i] = b
                    res[i] = (new, b)
                todo = list(fails)
                if not todo:
                    break
                fb = "\n## Your previous rewrite of these paragraphs was REJECTED -- fix:\n" + "\n".join(
                    f"- P{i}: {'; '.join(v)}" for i, v in fails.items())
            for i in ch:
                new, b = res.get(i, (None, ["missing from the reply"]))
                ok = new is not None and not b
                out["paragraphs"].append({"msg": mi, "para": i, "ok": ok, "why": b, "old": parts[i],
                                          "new": new if new is not None else parts[i],
                                          "weak_residue": WEAK_HINT_RE.findall(new or "")})
                if ok:
                    parts[i] = new
        out["messages"][str(mi)] = re.sub(r"\n{3,}", "\n\n", "".join(parts)).strip()
    out["n_flagged"] = len(out["paragraphs"])
    out["n_failed"] = sum(not p["ok"] for p in out["paragraphs"])
    out["n_weak_residue"] = sum(len(p["weak_residue"]) for p in out["paragraphs"])
    out["complete"] = out["n_failed"] == 0
    with gzip.open(rd / FILE, "wt", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    return out


def load_scrub(rd) -> dict | None:
    p = run_dir(rd) / FILE if isinstance(rd, str) else rd / FILE
    if not p.exists():
        return None
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return json.load(f)


def apply_scrub(messages: list[dict], scrub: dict) -> list[dict]:
    """Messages with the scrubbed reasoning swapped in (copies; the input list is not modified)."""
    out = []
    for i, m in enumerate(messages):
        new = scrub["messages"].get(str(i))
        out.append({**m, "reasoning_content": new} if new is not None else m)
    return out


def reasoning_runs(limit: int | None, task: str | None) -> list[str]:
    rids = [rid for arm, rid in arm_runs() if arm == "A"]     # arm A = K3, the only teacher with visible reasoning
    rids = [r for r in rids if not task or task in r]
    return rids[:limit] if limit else rids


def cmd_run(a) -> None:
    load_env()
    llm = LLM(a.model, "d2_scrub", effort=a.effort, max_tokens=24000, phase=PHASE)
    todo = []
    for rid in reasoning_runs(a.limit, a.task):
        s = load_scrub(rid)
        if s and s.get("complete") and s.get("version") == VERSION and not a.force:
            continue
        todo.append(rid)

    def one(rid):
        try:
            return scrub_run(rid, llm)
        except RuntimeError as e:
            print(f"FAILED {rid}: {str(e)[:200]} (re-run to retry)")
            return None
    with ThreadPoolExecutor(a.parallel) as ex:
        for r in ex.map(one, todo):
            if r:
                print(f"{task_name(r['run_id'])[:44]:44s} {r['n_flagged']:4d} paragraphs rewritten, "
                      f"{r['n_failed']} failed {'' if r['complete'] else '-> INCOMPLETE (run dropped unless re-run)'}")
    print(f"{PHASE} spent ${Ledger().spent(PHASE):.2f}")


def cmd_show(a) -> None:
    rid = next(r for r in reasoning_runs(None, a.task))
    s = load_scrub(rid)
    if not s:
        raise SystemExit(f"no scrub for {rid}: run `scrub run --task {a.task}` first")
    lines = [f"# Scrubbed reasoning: {task_name(rid)}", "",
             f"{s['n_flagged']} paragraphs rewritten, {s['n_failed']} failed, {s.get('n_weak_residue', 0)} weak "
             f"'the note' residues left (check they are a document's note, not the hint). "
             f"Showing {min(a.n, s['n_flagged'])}, residues first.", ""]
    s["paragraphs"].sort(key=lambda p: (not p.get("weak_residue"), p["ok"]))
    for p in s["paragraphs"][:a.n]:
        lines += [f"## message {p['msg']}, paragraph {p['para']} {'' if p['ok'] else '(FAILED: ' + '; '.join(p['why']) + ')'}",
                  "", "**Before**", "", "> " + p["old"].replace("\n", "\n> "), "", "**After**", "",
                  "> " + (p["new"] or "(deleted)").replace("\n", "\n> "), ""]
        if p.get("weak_residue"):
            lines += [f"_weak residue left: {p['weak_residue']}_", ""]
    out = SEL / f"scrub_{task_name(rid)}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"-> {out.relative_to(REPO_ROOT)}")


def cmd_status(a) -> None:
    n = done = failed = weak = 0
    for rid in reasoning_runs(None, None):
        s = load_scrub(rid)
        n += 1
        weak += (s or {}).get("n_weak_residue", 0)
        done += bool(s and s.get("complete"))
        failed += bool(s and not s.get("complete"))
    print(f"{n} K3 runs: {done} scrubbed, {failed} incomplete, {n - done - failed} not started, "
          f"{weak} weak 'the note' residues to eyeball | "
          f"{PHASE} spent ${Ledger().spent(PHASE):.2f}")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--limit", type=int, default=None)
    r.add_argument("--task", default=None, help="only runs whose id contains this")
    r.add_argument("--model", default=MODEL)
    r.add_argument("--effort", default="low")
    r.add_argument("--parallel", type=int, default=4)
    r.add_argument("--force", action="store_true")
    s = sub.add_parser("show")
    s.add_argument("task")
    s.add_argument("--n", type=int, default=12)
    sub.add_parser("status")
    a = ap.parse_args(argv)
    {"run": cmd_run, "show": cmd_show, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
