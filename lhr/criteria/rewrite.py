"""Direction 1, step D1.2: propose rewrites for the most-disputed LAB criteria, and check they keep their meaning.

    python -m lhr.criteria.rewrite candidates --round 1     # -> data/d1/round1/{candidates.jsonl, runs.txt}
    python -m lhr.criteria.rewrite propose    --round 1     # -> data/d1/round1/rewrites.jsonl   (rewriter LLM)
    python -m lhr.criteria.rewrite check      --round 1     # -> data/d1/round1/meaning.jsonl    (checker LLM)

Rewriter arms (compare rewriter strength on the same candidates): the default arm is Kimi K3 (files above, score tag
r<N>). Another arm writes its own files and score tag, e.g. GPT-6 Astra (OpenAI Responses API):
    python -m lhr.criteria.rewrite propose --round 1 --arm astra --model gpt-6-astra --effort medium
    python -m lhr.criteria.rewrite check   --round 1 --arm astra
    -> data/d1/round1/{rewrites_astra.jsonl, meaning_astra.jsonl}; graded with tag r1astra

Round 1 targets cross-judge disagreement (D1.1 was a no-go on self-agreement): the 35 high-disagreement criteria of
the Phase 1 audit (data/audit/root_causes.tsv) plus every criterion unstable on 2+ answers at T=1
(results/d1/criteria.csv), minus verified rubric errors (fixed and reported separately, not "reworded").
Round N>1 targets the criteria rejected in round N-1, with the guardrail that rejected each one as feedback.

The rewriter sees: the task instruction, the original criterion, every judge's verdict + reasoning on both answers,
the audit's root cause, and the authoring checklist. It must keep the legal requirement and only make the
grading rule unambiguous; anything that needs a legal judgment call is returned as expert_decision and NOT graded.
The checker (a different model family from the rewriter) lists the required elements of old and new text and says
whether any were added or dropped.

Rewriter / checker calls go through Fireworks (OpenAI-compatible) and are logged to the cost ledger, phase d1.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lhr.env import load_env
from lhr.lab.cost_ledger import Ledger
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT, load_task

FIREWORKS_BASE = "https://api.fireworks.ai/inference/v1"
REWRITER = "accounts/fireworks/models/kimi-k3"
CHECKER = "accounts/fireworks/models/deepseek-v4p1-flash"
JUDGES = ["deepseek-v4p1-flash", "glm-5p3-flash", "claude-sonnet-4-6", "gpt-5.5"]
RUN_LISTS = ["results/runs_phase1_kimi-k3.txt", "results/runs_phase1-both_gpt-oss-120b.txt"]
PERTURB_LIST = "results/runs_perturb.txt"
ROOT_CAUSES = REPO_ROOT / "data" / "audit" / "root_causes.tsv"
REWRITES_MD = REPO_ROOT / "data" / "audit" / "rewrites.md"
D1_CRITERIA = REPO_ROOT / "results" / "d1" / "criteria.csv"
PHASE = "d1"

# Verified rubric errors: the fix is a correction (source documents / rule version), not a rewording. Reported apart.
EXCLUDE = {
    ("arbitration-international-dispute-resolution/identify-issues-in-arbitrator-disclosure-statement", "C-035"):
        "verified rubric error: source documents disagree on the figure (xlsx 19.3%/$410k vs profile 13.2%/$280k)",
    ("arbitration-international-dispute-resolution/compare-procedural-timetable-against-institutional-rules", "C-008"):
        "verified rubric error: encodes the wrong ICC Note version (consent vs inform + objection)",
}


def round_dir(r: int) -> Path:
    return REPO_ROOT / "data" / "d1" / f"round{r}"


def arm_file(base: str, arm: str | None, ext: str = "jsonl") -> str:
    """rewrites.jsonl for the default (K3) arm, rewrites_<arm>.jsonl for any other arm."""
    return f"{base}_{arm}.{ext}" if arm else f"{base}.{ext}"


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()] if p.exists() else []


def write_jsonl(p: Path, rows: list[dict]) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def read_run_list(path: str | Path) -> list[str]:
    p = Path(path)
    p = p if p.is_absolute() else REPO_ROOT / p
    return [x for x in p.read_text(encoding="utf-8").split() if x.strip()]


def task_of(run_id: str) -> str:
    return "/".join(run_id.strip("/").split("/")[:-2])


# ---------------------------------------------------------------------------------------------
def first_round_targets() -> list[dict]:
    """35 audit criteria + T=1 criteria unstable on 2+ answers, minus EXCLUDE. One dict per (task, criterion)."""
    out: dict[tuple[str, str], dict] = {}
    with open(ROOT_CAUSES, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out[(r["task"], r["criterion"])] = {"task": r["task"], "id": r["criterion"], "cause": r["cause"],
                                                "note": r.get("note", ""), "sources": ["audit35"]}
    if D1_CRITERIA.exists():
        with open(D1_CRITERIA, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["cond"] == "T1" and int(r["flagged"]) == 1:
                    k = (r["task"], r["criterion"])
                    e = out.setdefault(k, {"task": k[0], "id": k[1], "cause": "", "note": "", "sources": []})
                    e["sources"].append(f"t1_flagged:{r['judge']}")
    excluded = [dict(v, excluded=EXCLUDE[k]) for k, v in out.items() if k in EXCLUDE]
    keep = [v for k, v in sorted(out.items()) if k not in EXCLUDE]
    return keep + [dict(e, skip=True) for e in excluded]


def later_round_targets(r: int, arm: str | None = None) -> list[dict]:
    prev = read_jsonl(round_dir(r - 1) / arm_file("decisions", arm))
    if not prev:
        raise SystemExit(f"no {round_dir(r - 1) / arm_file('decisions', arm)}: "
                         f"run lhr.analysis.rewrite_eval --round {r - 1}{' --arm ' + arm if arm else ''}")
    return [{"task": d["task"], "id": d["id"], "cause": d.get("cause", ""), "note": d.get("note", ""),
             "sources": [f"rejected_r{r - 1}"], "feedback": d["reasons"], "previous_rewrite": d.get("match_criteria")}
            for d in prev if not d["accepted"] and not d.get("resolved") and not d.get("expert_decision")]


def unresolved_targets(r: int, arm: str | None = None) -> list[dict]:
    """Every round-1 target never accepted/resolved in rounds 1..r-1 -- including rewrites flagged as expert
    decisions (asked again to pick the majority reading). Feedback = every earlier failure reason."""
    first = {(c["task"], c["id"]): c for c in read_jsonl(round_dir(1) / "candidates.jsonl")
             if not c.get("skip") and not c.get("excluded")}
    fixed, history, last = set(), {}, {}
    for k in range(1, r):
        for d in read_jsonl(round_dir(k) / arm_file("decisions", arm)):
            key = (d["task"], d["id"])
            if d.get("accepted") or d.get("resolved"):
                fixed.add(key)
            reasons = d.get("reasons") or []
            if d.get("expert_decision"):
                reasons = ["flagged as an expert decision; this time choose the reading most judges applied "
                           "and state it in resolution (it will be reviewed by the rubric author)"]
            history.setdefault(key, []).extend(f"round {k}: {x}" for x in reasons)
            if d.get("match_criteria"):
                last[key] = d["match_criteria"]
    return [{"task": t, "id": i, "cause": c.get("cause", ""), "note": c.get("note", ""),
             "sources": [f"unresolved_after_r{r - 1}"], "feedback": history.get((t, i), []),
             "previous_rewrite": last.get((t, i))}
            for (t, i), c in sorted(first.items()) if (t, i) not in fixed]


def run_list_for(targets: list[dict]) -> list[str]:
    """Base answers (K3 + gpt-oss) of every target task, plus perturbation runs that test a target criterion."""
    tasks = {t["task"] for t in targets if not t.get("skip")}
    keys = {(t["task"], t["id"]) for t in targets if not t.get("skip")}
    runs = [r for lst in RUN_LISTS for r in read_run_list(lst) if task_of(r) in tasks]
    for r in read_run_list(PERTURB_LIST) if (REPO_ROOT / PERTURB_LIST).exists() else []:
        p = EXPORT_ROOT / r / "lhr_perturb.json"
        if p.exists():
            d = json.loads(p.read_text(encoding="utf-8"))
            if (d["task"], d["criterion"]) in keys:
                runs.append(r)
    return runs


def arm_input(d: Path, base: str, arm: str | None, ext: str = "jsonl") -> Path:
    """Per-arm candidates/runs from round 2 on (arms reject different criteria); round 1 is shared."""
    p = d / arm_file(base, arm, ext)
    return p if p.exists() else d / f"{base}.{ext}"


def cmd_candidates(a) -> None:
    if a.round == 1:
        targets = first_round_targets()
    elif getattr(a, "all_unresolved", False):
        targets = unresolved_targets(a.round, a.arm)
    else:
        targets = later_round_targets(a.round, a.arm)
    d = round_dir(a.round)
    arm = a.arm if a.round > 1 else None  # round 1 targets are the same for every arm
    write_jsonl(d / arm_file("candidates", arm), targets)
    runs = run_list_for(targets)
    (d / arm_file("runs", arm, "txt")).write_text("\n".join(runs) + "\n", encoding="utf-8")
    n = sum(not t.get("skip") for t in targets)
    n_pert = sum(r.startswith("perturb/") for r in runs)
    print(f"round {a.round}: {n} criteria to rewrite ({len(targets) - n} excluded), "
          f"{len(runs) - n_pert} answer runs + {n_pert} perturbation runs -> {d.relative_to(REPO_ROOT)}")


# ---------------------------------------------------------------------------------------------
def judge_evidence(task: str, cid: str) -> list[dict]:
    """Every judge's Phase 1 verdict + reasoning on this criterion, for each base answer."""
    out = []
    for r in [x for lst in RUN_LISTS for x in read_run_list(lst) if task_of(x) == task]:
        for j in JUDGES:
            p = EXPORT_ROOT / r / "lhr_scores" / f"{j}.json"
            if not p.exists():
                continue
            for c in json.loads(p.read_text(encoding="utf-8")).get("criteria_results", []):
                if c["id"] == cid and c.get("verdict") in ("pass", "fail"):
                    out.append({"answer": r.split("/")[-2], "judge": j, "verdict": c["verdict"],
                                "reasoning": (c.get("reasoning") or "")[:1500]})
    return out


def vote_tally(evidence: list[dict]) -> str:
    """'kimi-k3: 3 PASS / 1 FAIL; gpt-oss-120b: 0 PASS / 4 FAIL' from the original-criterion verdicts."""
    by: dict[str, list[int]] = {}
    for e in evidence:
        c = by.setdefault(e["answer"], [0, 0])
        c[0 if e["verdict"] == "pass" else 1] += 1
    return "; ".join(f"{a}: {p} PASS / {f} FAIL" for a, (p, f) in sorted(by.items())) or "(none)"


def checklist() -> str:
    t = REWRITES_MD.read_text(encoding="utf-8") if REWRITES_MD.exists() else ""
    m = re.search(r"### Authoring checklist.*?\n(.*)", t, re.S)
    return (m.group(1).strip() if m else "")[:4000]


REWRITE_PROMPT = """You are editing the grading rubric of a legal-AI benchmark. LLM judges grade an agent's work \
product against each criterion and return PASS or FAIL. The criterion below is graded inconsistently: judges agree \
on what the work product says but disagree on what the criterion requires.

Rewrite the criterion so that any careful grader applies it the same way. Rules:
1. Keep the legal requirement: the same issue, the same substance, the same strictness. Do not make it easier or
   harder. Do not add new requirements or drop existing ones.
2. Make the grading rule explicit where judges split: which items are in scope and the FAIL threshold; which details
   are required vs illustrative (with tolerances for figures); whether hedged conclusions count; whether an implicit
   or differently-framed treatment counts; a FAIL-on-omission clause where relevant.
3. Keep LAB's format: a single text starting "PASS if" with a "FAIL if" clause.
4. If the dispute can only be settled by CHOOSING between readings (e.g. whether a figure is required, whether
   "each" means every entry, whether an implicit fix counts): choose the reading that MOST JUDGES APPLIED in the
   evidence below (see the vote tallies and their reasoning), state it in "resolution", and change nothing except
   that disputed point. Do not choose a reading no judge applied.
5. If the choice is a point of LAW the judges' reasoning cannot settle (the rubric author's legal intent), set
   expert_decision=true, explain in expert_note, and still give your best rewrite.

Authoring checklist (from an audit of 35 disputed criteria):
{checklist}

## Task instruction given to the agent
{instruction}

## Criterion {cid}: {title}
{match_criteria}

## Audit root cause
{cause}: {note}

## Judges' verdicts and reasoning on two different agents' work products
Vote tallies on the ORIGINAL criterion (all gradings we have): {tally}
{evidence}
{feedback}
Return ONLY a JSON object:
{{"match_criteria": "PASS if ... FAIL if ...", "title": "<unchanged unless it misstates the requirement>",
  "changed": "<one line: what you clarified>", "required_elements": ["<each thing the work product must contain>"],
  "resolution": {{"picks_side": false, "disputed_point": "", "chosen_reading": "", "basis": "<e.g. 5 of 7 judges>"}},
  "expert_decision": false, "expert_note": ""}}"""

CHECKER_VERSION = 2
CHECK_PROMPT = """Two versions of a grading criterion for a legal work product are below. Graders disagreed on the \
original; the rewrite is meant to make it unambiguous WITHOUT changing what the work product must show, except that it \
may settle the one disputed point below by choosing a reading.

List the substantive elements each version REQUIRES for a PASS (issues to identify, facts or figures to state, \
conclusions to reach). Clarifications of wording, format, location or examples are not new elements.
Then sort every substantive difference into:
  * on the disputed point -- the rewrite picks one reading of the point graders disagreed on (allowed);
  * outside it -- anything else added, dropped, made stricter or looser (not allowed).

## Task instruction
{instruction}

## The disputed point (from an audit of the graders' disagreement)
{disputed}

## Original
{old}

## Rewritten
{new}

## What the rewriter says it chose (may be empty)
{resolution}

Return ONLY a JSON object:
{{"old_elements": ["..."], "new_elements": ["..."], "added": ["required now, not before"],
  "dropped": ["required before, not now"], "stricter_or_looser": "same|stricter|looser|mixed",
  "changes_on_disputed_point": ["..."], "changes_outside_disputed_point": ["..."],
  "chosen_reading": "<if it settles the disputed point: which reading, in one line; else empty>",
  "same_meaning": true, "note": ""}}"""


# Best-of-N rounds: each variant is pushed toward a different strategy so the N rewrites are not near-duplicates.
VARIANT_HINTS = [
    "\n\nThis is attempt {v} of {n}. Make the SMALLEST edit that settles the dispute: keep the original wording "
    "and add one sentence that states the rule for the disputed point.",
    "\n\nThis is attempt {v} of {n}. Restructure the criterion as an explicit checklist: list each required "
    "element, then a FAIL clause naming the near-misses the judges split on.",
    "\n\nThis is attempt {v} of {n}. Anchor the rule in the judges' evidence: write the PASS/FAIL clauses so the "
    "reading most judges applied is the only reading, using concrete counter-examples from their reasoning.",
]


def parse_json(text: str) -> dict:
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S).strip()
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("no JSON object in reply")
    return json.loads(m.group(0))


def is_openai(model: str) -> bool:
    return model.startswith(("gpt-", "o1", "o3", "o4"))


class LLM:
    """Fireworks models via chat.completions; OpenAI models (gpt-*) via the Responses API. Both log to the ledger."""

    def __init__(self, model: str, kind: str, client=None, max_tokens: int = 8000, effort: str | None = "low",
                 phase: str = PHASE):
        self.model, self.kind, self.max_tokens, self.effort, self.ledger = model, kind, max_tokens, effort, Ledger()
        self.phase = phase  # cost-ledger phase (D2 Step 4 reuses this class under d2_filter)
        self.openai = is_openai(model)
        if client is None:
            import openai
            client = openai.OpenAI() if self.openai else \
                openai.OpenAI(api_key=os.environ["FIREWORKS_API_KEY"], base_url=FIREWORKS_BASE)
        self.client = client

    def _ask_openai(self, prompt: str, meta: dict) -> str:
        kw = {"reasoning": {"effort": self.effort}} if self.effort else {}
        resp = self.client.responses.create(model=self.model, input=prompt, max_output_tokens=max(self.max_tokens, 16000),
                                            **kw)
        u = resp.usage
        cached = getattr(getattr(u, "input_tokens_details", None), "cached_tokens", 0) or 0
        self.ledger.log(self.phase, self.model, u.input_tokens, cached, u.output_tokens, kind=self.kind, meta=meta)
        return resp.output_text or ""

    def ask(self, prompt: str, meta: dict, retries: int = 3) -> dict:
        self.ledger.check(self.phase, self.ledger.price(self.model, len(prompt) // 4, 0, 4000 if self.openai else 2500))
        last = None
        for attempt in range(retries):
            if self.openai:
                try:
                    text = self._ask_openai(prompt, meta)
                except Exception as e:  # transient API error, or a bad request we should surface
                    last = e
                    if "model" in str(e).lower() and ("not found" in str(e).lower() or "does not exist" in str(e).lower()):
                        raise
                    time.sleep(2 * (attempt + 1))
                    continue
                try:
                    return parse_json(text)
                except (ValueError, json.JSONDecodeError) as e:
                    last = e
                    continue
            kw = {"extra_body": {"reasoning_effort": self.effort}} if self.effort else {}
            try:
                resp = self.client.chat.completions.create(model=self.model, max_tokens=self.max_tokens,
                                                           temperature=0.2, messages=[{"role": "user",
                                                                                       "content": prompt}], **kw)
            except Exception as e:  # transient API error
                last = e
                time.sleep(2 * (attempt + 1))
                continue
            u = resp.usage
            cached = getattr(getattr(u, "prompt_tokens_details", None), "cached_tokens", 0) or 0
            self.ledger.log(self.phase, self.model, u.prompt_tokens, cached, u.completion_tokens, kind=self.kind, meta=meta)
            text = resp.choices[0].message.content or ""
            try:
                return parse_json(text)
            except (ValueError, json.JSONDecodeError) as e:
                fin = getattr(resp.choices[0], "finish_reason", None)
                last = f"{e} (finish_reason={fin}, reply starts: {text[:200]!r})"
        if self.effort and not self.openai:  # some replies come back empty with reasoning on: one last try without it
            saved, self.effort = self.effort, None
            try:
                return self.ask(prompt, meta, retries=1)
            except RuntimeError as e:
                last = f"{last}; without reasoning_effort: {e}"
            finally:
                self.effort = saved
        raise RuntimeError(f"{self.kind} failed for {meta}: {last}")


def _criterion(task: str, cid: str) -> tuple[dict, dict]:
    t = load_task(task)
    c = next(x for x in t["criteria"] if x["id"] == cid)
    return t, c


def build_rewrite_prompt(target: dict, task: dict, crit: dict, evidence: list[dict]) -> str:
    ev = "\n".join(f"- [{e['answer']}] {e['judge']}: {e['verdict'].upper()} -- {e['reasoning']}" for e in evidence)
    fb = ""
    if target.get("feedback"):
        fb = ("\n## A previous rewrite was REJECTED\n" + (target.get("previous_rewrite") or "") +
              "\nReasons: " + "; ".join(target["feedback"]) + "\nFix these problems.\n")
    return REWRITE_PROMPT.format(checklist=checklist(), instruction=task.get("instructions", "")[:6000],
                                 tally=vote_tally(evidence),
                                 cid=crit["id"], title=crit.get("title", ""), match_criteria=crit.get("match_criteria", ""),
                                 cause=target.get("cause") or "unknown", note=target.get("note") or "",
                                 evidence=ev or "(none)", feedback=fb)


def cmd_propose(a) -> None:
    load_env()
    d = round_dir(a.round)
    targets = [t for t in read_jsonl(arm_input(d, "candidates", a.arm)) if not t.get("skip")]
    out_file = d / arm_file("rewrites", a.arm)
    n = max(1, getattr(a, "n", 1) or 1)
    done = {(r["task"], r["id"], r.get("variant", 1)) for r in read_jsonl(out_file)}
    todo = [(t, v) for t in targets for v in range(1, n + 1) if (t["task"], t["id"], v) not in done]
    llm = LLM(a.model, "rewriter", effort=None if a.effort == "none" else a.effort, max_tokens=a.max_tokens)

    def one(tv: tuple[dict, int]) -> dict | None:
        t, v = tv
        task, crit = _criterion(t["task"], t["id"])
        prompt = build_rewrite_prompt(t, task, crit, judge_evidence(t["task"], t["id"]))
        if n > 1:
            prompt += VARIANT_HINTS[(v - 1) % len(VARIANT_HINTS)].format(v=v, n=n)
        try:
            out = llm.ask(prompt, {"task": t["task"], "criterion": t["id"], "round": a.round, "variant": v})
            if not out.get("match_criteria"):
                raise RuntimeError("reply has no match_criteria")
        except RuntimeError as e:
            print(f"FAILED {t['task'].split('/')[-1][:45]} {t['id']}: {str(e)[:200]} (re-run to retry)")
            return None
        return {"task": t["task"], "id": t["id"], "title": out.get("title") or crit.get("title", ""),
                "match_criteria": out["match_criteria"], "original_match_criteria": crit.get("match_criteria", ""),
                "original_title": crit.get("title", ""), "changed": out.get("changed", ""),
                "required_elements": out.get("required_elements", []),
                "resolution": out.get("resolution") or {},
                "expert_decision": bool(out.get("expert_decision")), "expert_note": out.get("expert_note", ""),
                # expert-decision rewrites are recorded but not graded (grade.py ignores skip=true)
                "skip": bool(out.get("expert_decision")), "rewriter": a.model, "arm": a.arm or "k3",
                "round": a.round, "variant": v}

    rows = read_jsonl(out_file)
    with ThreadPoolExecutor(max_workers=a.parallel) as ex:
        for res in ex.map(one, todo):
            if res is None:
                continue
            rows.append(res)
            write_jsonl(out_file, rows)  # incremental: safe to re-run after a failure
            flag = "  [expert decision: not graded]" if res["expert_decision"] else ""
            vv = f" v{res['variant']}" if n > 1 else ""
            print(f"{res['task'].split('/')[-1][:45]} {res['id']}{vv}: {res['changed'][:90]}{flag}")
    print(f"{len(rows)} rewrites in {out_file.relative_to(REPO_ROOT)} | "
          f"d1 spent ${Ledger().spent(PHASE):.2f}")


def meaning_class(out: dict) -> str:
    """same: nothing substantive changed. resolved: the only substantive change settles the disputed point.
    changed: anything added, dropped or loosened/tightened outside the disputed point."""
    outside = [x for x in out.get("changes_outside_disputed_point") or [] if str(x).strip()]
    on = [x for x in out.get("changes_on_disputed_point") or [] if str(x).strip()]
    plain_same = (bool(out.get("same_meaning")) and not out.get("added") and not out.get("dropped")
                  and out.get("stricter_or_looser", "same") == "same")
    if outside:
        return "changed"
    if plain_same and not on:
        return "same"
    return "resolved" if (on or out.get("chosen_reading")) else ("same" if plain_same else "changed")


def cmd_check(a) -> None:
    load_env()
    d = round_dir(a.round)
    rewrites = read_jsonl(d / arm_file("rewrites", a.arm))
    if not rewrites:
        raise SystemExit(f"no {d / arm_file('rewrites', a.arm)}: run propose first")
    out_file = d / arm_file("meaning", a.arm)
    # failures and checks by an older checker are redone
    keep = [r for r in read_jsonl(out_file) if not r.get("error") and r.get("checker_version") == CHECKER_VERSION]
    done = {(r["task"], r["id"], r.get("variant", 1)) for r in keep}
    cand = {(c["task"], c["id"]): c for c in read_jsonl(arm_input(d, "candidates", a.arm))}
    # the checker's reasoning often runs past 8k tokens on the v2 prompt (then no JSON): give it room
    llm = LLM(a.model, "meaning_check", effort=None if a.effort == "none" else a.effort, max_tokens=a.max_tokens)

    def one(r: dict) -> dict:
        task = load_task(r["task"])
        c = cand.get((r["task"], r["id"]), {})
        disputed = (f"{c.get('cause') or 'unclassified'}: {c.get('note')}" if c.get("note")
                    else "not recorded -- infer it from where the two versions differ")
        res = r.get("resolution") or {}
        try:
            out = llm.ask(CHECK_PROMPT.format(instruction=task.get("instructions", "")[:4000], disputed=disputed,
                                              old=r["original_match_criteria"], new=r["match_criteria"],
                                              resolution=json.dumps(res) if res else "(none)"),
                          {"task": r["task"], "criterion": r["id"], "round": a.round})
        except RuntimeError as e:  # one bad reply must not stop the batch; rewrite_eval treats it as unchecked
            return {"task": r["task"], "id": r["id"], "variant": r.get("variant", 1), "meaning_ok": False,
                    "error": str(e)[:600], "checker": a.model, "checker_version": CHECKER_VERSION}
        cls = meaning_class(out)
        return {"task": r["task"], "id": r["id"], "variant": r.get("variant", 1), "meaning_ok": cls == "same",
                "meaning_class": cls, **out, "disputed_point": disputed, "checker": a.model,
                "checker_version": CHECKER_VERSION}
    rows = keep
    with ThreadPoolExecutor(max_workers=a.parallel) as ex:
        for res in ex.map(one, [r for r in rewrites if (r["task"], r["id"], r.get("variant", 1)) not in done]):
            rows.append(res)
            write_jsonl(out_file, rows)
            status = "CHECK FAILED" if res.get("error") else res["meaning_class"].upper()
            vv = f" v{res['variant']}" if res.get("variant", 1) != 1 or any(x.get("variant", 1) > 1 for x in rewrites) else ""
            print(f"{res['task'].split('/')[-1][:45]} {res['id']}{vv}: {status} "
                  f"{(res.get('error') or res.get('note') or '')[:120]}")
    from collections import Counter
    n = Counter("failed" if r.get("error") else r["meaning_class"] for r in rows)
    print(f"{len(rows)} checked: {n['same']} same meaning, {n['resolved']} resolve the disputed point only, "
          f"{n['changed']} changed beyond it, {n['failed']} failed (re-run to retry) | d1 spent ${Ledger().spent(PHASE):.2f}")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, model, mt in (("candidates", None, 0), ("propose", REWRITER, 8000), ("check", CHECKER, 24000)):
        s = sub.add_parser(name)
        s.add_argument("--round", type=int, default=1)
        s.add_argument("--arm", default=None, help="rewriter arm name for separate files, e.g. astra (default: K3)")
        if name == "candidates":
            s.add_argument("--all-unresolved", action="store_true",
                           help="target every criterion not yet accepted/resolved in ANY earlier round, incl. experts")
        if name == "propose":
            s.add_argument("--n", type=int, default=1, help="rewrites per criterion (best-of-N rounds)")
        if model:
            s.add_argument("--model", default=model)
            s.add_argument("--parallel", type=int, default=4)
            s.add_argument("--effort", default="low", help="reasoning_effort sent to Fireworks; 'none' to omit")
            s.add_argument("--max-tokens", type=int, default=mt, help="output cap incl. reasoning")
    a = ap.parse_args(argv)
    {"candidates": cmd_candidates, "propose": cmd_propose, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    main()
