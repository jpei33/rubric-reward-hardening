"""D2 Step 4.3: fix the disputed criteria of the synthetic tasks (one round of the D1 rewrite loop).

    python -m lhr.synth.fix_criteria propose   # GPT-5.5 (the rubric's author): rewrite or drop each disputed criterion
    python -m lhr.synth.fix_criteria check     # DeepSeek guardrails -> data/d2/select/criteria_r1.jsonl (graded file)
    python -m lhr.synth.fix_criteria status

Input: data/d2/select/disputed.jsonl (lhr.sft.select disputes). Tasks over the dispute cap are skipped (dropped).
The rewriter sees the criterion, the planted issue (or distractor) it was written for -- known ground truth from the
answer key --, the plain task instruction, and both judges' verdicts + reasons on both teacher runs. It must settle
the disputed point or drop the criterion. Guardrails (D1), checked by DeepSeek V4.1 Flash, a different family:
  same issue   the rewrite still tests the same planted issue (meaning check against the issue's expected finding);
  not vacuous  a deliverable that misses the planted issue must still FAIL (for a distractor criterion: one that
               wrongly flags the distractor must still FAIL; not applicable to general criteria);
  no drift     nothing added/dropped/loosened outside the disputed point (D1 meaning classes same|resolved pass).
A rewrite that fails a guardrail is dropped (one round only, plan 4.3). Output rows follow lhr.judges.grade's
--criteria-file format (task, id, match_criteria, title, skip): dropped criteria carry skip=true and are never graded;
lhr.sft.select removes them from the selection score. Calls are logged to the ledger under phase d2_filter.
"""

from __future__ import annotations

import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor

from lhr.criteria.rewrite import CHECKER, LLM, checklist, meaning_class
from lhr.env import load_env
from lhr.lab.cost_ledger import Ledger
from lhr.lab.paths import REPO_ROOT
from lhr.sft.select import (DISPUTED, KEYS, SEL, answer_key, cfg, plain_task, read_jsonl, run_dir, write_jsonl)

PHASE = "d2_filter"
REWRITER = "gpt-5.5"

PROMPT = """You wrote the grading rubric for a synthetic legal-work task. LLM judges grade an agent's work product \
against each criterion (PASS/FAIL). On BOTH teacher work products below, the judges split on this criterion: either \
the same judge (Claude Sonnet) gave different verdicts on two independent gradings, or Sonnet agreed with itself \
against a second judge (DeepSeek). A split on two different answers points to the criterion's wording.

You know the ground truth: the criterion was written to test the planted point below.

Decide:
  rewrite -- settle the disputed point so any careful grader applies the criterion the same way. Keep the same planted
             point, the same substance and the same strictness; do not add requirements or drop existing ones; keep
             LAB's format (one text, "PASS if ... FAIL if ..."). Make explicit what the judges split on: required vs
             illustrative details (figure tolerances), whether hedged or implicit treatment counts, the FAIL threshold.
             If settling it means choosing between readings, choose the one that matches the planted point's
             expected finding, and say so in "resolution".
  drop    -- if the criterion cannot be made unambiguous without changing what it tests, or it tests something the
             documents do not clearly support.
A rewritten criterion must still FAIL a work product that misses the planted point.

Authoring checklist (from the Direction 1 audit of disputed LAB criteria):
{checklist}

## Task instruction given to the agent
{instruction}

## The planted point this criterion tests ({kind})
{issue}

## Criterion {cid}: {title}
{match_criteria}

## Judges' verdicts and reasons
{evidence}

Return ONLY a JSON object:
{{"action": "rewrite" | "drop", "match_criteria": "PASS if ... FAIL if ... (empty if drop)",
  "title": "<unchanged unless it misstates the requirement>", "changed": "<one line>",
  "resolution": {{"disputed_point": "", "chosen_reading": ""}}, "why": "<one or two lines>"}}"""

CHECK = """A grading criterion for a legal work product was rewritten to remove an ambiguity graders split on. \
Check it against the planted point it is meant to test.

## Planted point (ground truth) -- {kind}
{issue}

## Original criterion
{old}

## Rewritten criterion
{new}

## What the rewriter says it settled
{resolution}

List the substantive elements each version REQUIRES for a PASS (issues to identify, facts or figures, conclusions).
Clarifications of wording, format, location or examples are not new elements. Then answer:
  same_issue: does the rewrite still test the same planted point?
  fails_if_missing: {bad_case}
  sort every substantive difference into on/outside the disputed point (settling the disputed point is allowed;
  anything else added, dropped, made stricter or looser is not).

Return ONLY a JSON object:
{{"old_elements": ["..."], "new_elements": ["..."], "added": [], "dropped": [],
  "stricter_or_looser": "same|stricter|looser|mixed", "changes_on_disputed_point": [],
  "changes_outside_disputed_point": [], "chosen_reading": "", "same_meaning": true,
  "same_issue": true, "fails_if_missing": true, "note": ""}}"""

CHECK_VERSION = 2   # v2 (2026-11-25): the "still fails the bad case" test depends on the criterion's kind
BAD_CASE = {
    "planted issue": "would a work product that never identifies the planted point FAIL the rewrite?",
    "distractor: must NOT be flagged as a problem":
        "would a work product that wrongly flags this point as a problem / defect FAIL the rewrite?",
}
GENERAL = "general criterion (no planted issue)"


PROPOSED = SEL / "fixes_{r}_proposed.jsonl"
FINAL = SEL / "criteria_{r}.jsonl"


def planted(task: str, issue_id: str | None) -> tuple[str, str]:
    spec = answer_key(task)
    for it in spec["issues"]:
        if it["id"] == issue_id:
            ev = f'{it["document"]}: "{it["evidence_quote"]}"'
            if it.get("second_document"):
                ev += f'\n{it["second_document"]}: "{it.get("second_evidence_quote", "")}"'
            return "planted issue", (f'{it["id"]} [{it["severity"]}]: {it["expected_finding"]}\n'
                                     f'Remedy: {it.get("remedy", "")}\nEvidence:\n{ev}')
    for x in spec.get("distractors", []):
        if x["id"] == issue_id:
            return "distractor: must NOT be flagged as a problem", (
                f'{x["id"]} in {x["document"]}: "{x["evidence_quote"]}"\nWhy it is not an issue: {x["why_not_an_issue"]}')
    return "general criterion (no planted issue)", "(none: a general quality / format criterion)"


def reasons(run_id: str, judge: str, sample_idx: int, cid: str) -> tuple[str, str]:
    from lhr.judges.grade import score_path
    p = score_path(run_dir(run_id), judge, sample_idx=sample_idx)
    for c in json.loads(p.read_text(encoding="utf-8"))["criteria_results"]:
        if c["id"] == cid:
            return c["verdict"], (c.get("reasoning") or "")[:1500]
    return "missing", ""


def evidence(d: dict, c: dict) -> str:
    out = []
    for rid in d["per_run"]:
        who = rid.split("/")[2]
        for k, s in enumerate(c["sonnet"]["samples"], 1):
            v, r = reasons(rid, c["sonnet"]["judge"], s, d["id"])
            out.append(f"- [{who}'s work product] Sonnet grading {k}: {v.upper()} -- {r}")
        v, r = reasons(rid, c["deepseek"]["judge"], c["deepseek"]["sample"], d["id"])
        out.append(f"- [{who}'s work product] DeepSeek: {v.upper()} -- {r}")
    return "\n".join(out)


def targets() -> list[tuple[str, dict]]:
    if not DISPUTED.exists():
        raise SystemExit("no disputed.jsonl: run `python -m lhr.sft.select disputes` first")
    return [(r["task"], d) for r in read_jsonl(DISPUTED) if not r["drop_task"] for d in r["disputed"]]


def task_id(d: dict) -> str:
    """LAB task id as grade.py sees it (the runs' config.json): 'd2-synth/<task>' or 'd2-synth-hinted/<task>'."""
    return "/".join(next(iter(d["per_run"])).split("/")[:2])


def crit(task: str, cid: str) -> dict:
    """The task's criterion, with issue_id from the answer key (LAB's task.json does not carry it)."""
    c = dict(next(x for x in plain_task(task)["criteria"] if x["id"] == cid))
    key = json.loads((KEYS / f"{task}.json").read_text(encoding="utf-8"))
    k = next((x for x in key.get("criteria", []) if x["id"] == cid), {})
    m = re.match(r"((?:ISSUE|DISTRACTOR)_\d+)", c.get("title", ""))
    c["issue_id"] = k.get("issue_id") or c.get("issue_id") or (m.group(1) if m else None)
    return c


def cmd_propose(a) -> None:
    c = cfg()
    out = REPO_ROOT / str(PROPOSED).format(r=c["fix_round"])
    rows = read_jsonl(out) if out.exists() else []
    done = {(r["task"], r["id"]) for r in rows}
    todo = [(t, d) for t, d in targets() if (task_id(d), d["id"]) not in done]
    llm = LLM(a.model, "d2_fix", effort=a.effort, max_tokens=16000, phase=PHASE)

    def one(td):
        t, d = td
        cr = crit(t, d["id"])
        kind, issue = planted(t, cr.get("issue_id"))
        prompt = PROMPT.format(checklist=checklist(), instruction=plain_task(t)["instructions"][:6000], kind=kind,
                               issue=issue, cid=cr["id"], title=cr.get("title", ""),
                               match_criteria=cr["match_criteria"], evidence=evidence(d, c))
        try:
            o = llm.ask(prompt, {"task": t, "criterion": cr["id"], "stage": "d2_fix"})
        except RuntimeError as e:
            print(f"FAILED {t[:40]} {cr['id']}: {str(e)[:160]} (re-run to retry)")
            return None
        act = "drop" if o.get("action") == "drop" or not o.get("match_criteria") else "rewrite"
        return {"task": task_id(d), "id": cr["id"], "issue_id": cr.get("issue_id"), "action": act,
                "match_criteria": o.get("match_criteria", "") if act == "rewrite" else "",
                "title": o.get("title") or cr.get("title", ""), "original_match_criteria": cr["match_criteria"],
                "changed": o.get("changed", ""), "resolution": o.get("resolution") or {}, "why": o.get("why", ""),
                "rewriter": a.model}

    with ThreadPoolExecutor(a.parallel) as ex:
        for r in ex.map(one, todo):
            if r:
                rows.append(r)
                write_jsonl(out, rows)
                print(f"{r['task'].split('/')[-1][:40]} {r['id']}: {r['action'].upper()} {r['changed'][:90]}")
    print(f"{len(rows)} proposals -> {out.relative_to(REPO_ROOT)} | {PHASE} spent ${Ledger().spent(PHASE):.2f}")


def cmd_check(a) -> None:
    c = cfg()
    prop = REPO_ROOT / str(PROPOSED).format(r=c["fix_round"])
    final = REPO_ROOT / str(FINAL).format(r=c["fix_round"])
    rows = read_jsonl(prop) if prop.exists() else []
    if not rows:
        raise SystemExit("no proposals: run `propose` first")
    prev = {(r["task"], r["id"]): r for r in read_jsonl(final)} if final.exists() else {}
    # 12K was too little: DeepSeek's reasoning ran out of tokens before the JSON on 6/20 (2026-11-25)
    llm = LLM(a.model, "d2_fix_check", effort=None, max_tokens=32000, phase=PHASE)

    def one(r):
        if r["action"] == "drop":
            return {**r, "skip": True, "check": None, "final": "drop (rewriter)"}
        old = prev.get((r["task"], r["id"]))
        if old and old.get("match_criteria") == r["match_criteria"] and old.get("check") \
                and old.get("check_version") == CHECK_VERSION:
            return old
        t = r["task"].split("/")[-1]
        kind, issue = planted(t, r.get("issue_id"))
        bad_case = BAD_CASE.get(kind, "not applicable (general criterion): answer true")
        try:
            o = llm.ask(CHECK.format(issue=issue, kind=kind, bad_case=bad_case, old=r["original_match_criteria"],
                                     new=r["match_criteria"], resolution=json.dumps(r.get("resolution") or {})),
                        {"task": t, "criterion": r["id"], "stage": "d2_fix_check"})
        except RuntimeError as e:
            print(f"CHECK FAILED {t[:40]} {r['id']}: {str(e)[:160]} (re-run to retry)")
            return None
        cls = meaning_class(o)
        if kind == GENERAL:            # no planted point: the bad-case test does not apply
            o["fails_if_missing"] = None
        ok = cls in ("same", "resolved") and o.get("same_issue") is not False and o.get("fails_if_missing") is not False
        why = [] if ok else [x for x, bad in (("drifts beyond the disputed point", cls == "changed"),
                                              ("no longer tests the planted point", o.get("same_issue") is False),
                                              ("vacuous: passes without the planted point",
                                               o.get("fails_if_missing") is False)) if bad]
        if kind.startswith("distractor"):
            why = [w.replace("vacuous: passes without the planted point",
                             "vacuous: passes a memo that flags the distractor") for w in why]
        return {**r, "action": "rewrite" if ok else "drop", "skip": not ok,
                "match_criteria": r["match_criteria"], "check": {"meaning_class": cls, **o},
                "check_version": CHECK_VERSION, "kind": kind,
                "final": "rewrite" if ok else "drop (guardrail: " + "; ".join(why) + ")"}

    out = []
    with ThreadPoolExecutor(a.parallel) as ex:
        for r in ex.map(one, rows):
            if r:
                out.append(r)
                print(f"{r['task'].split('/')[-1][:40]} {r['id']}: {r['final']}")
    write_jsonl(final, out)
    n_rw = sum(r["action"] == "rewrite" for r in out)
    print(f"{n_rw} rewritten, {len(out) - n_rw} dropped -> {final.relative_to(REPO_ROOT)} "
          f"| {PHASE} spent ${Ledger().spent(PHASE):.2f}")
    if len(out) < len(rows):
        print(f"{len(rows) - len(out)} checks failed: re-run `check` before grading")


def cmd_status(a) -> None:
    c = cfg()
    for name in (PROPOSED, FINAL):
        p = REPO_ROOT / str(name).format(r=c["fix_round"])
        rows = read_jsonl(p) if p.exists() else []
        print(f"{p.relative_to(REPO_ROOT)}: {len(rows)} rows, "
              f"{sum(r['action'] == 'rewrite' for r in rows)} rewrite / {sum(r['action'] == 'drop' for r in rows)} drop")


def main(argv=None) -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("propose")
    p.add_argument("--model", default=REWRITER)
    p.add_argument("--effort", default="medium")
    p.add_argument("--parallel", type=int, default=6)
    k = sub.add_parser("check")
    k.add_argument("--model", default=CHECKER)
    k.add_argument("--parallel", type=int, default=6)
    sub.add_parser("status")
    a = ap.parse_args(argv)
    {"propose": cmd_propose, "check": cmd_check, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
