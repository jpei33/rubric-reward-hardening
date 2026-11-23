"""D2 Step 2.3: repair flagged rubric criteria instead of dropping whole tasks (same idea as D1's rewrites).

    python -m lhr.synth.repair plan        # which tasks drop / repair / are clean -> data/d2/verify/repair_plan.json
    python -m lhr.synth.repair run         # GPT-5.5, one request per task to repair (~$0.25 each, realtime)
    python -m lhr.synth.repair apply       # write repaired task.json + answer keys (originals kept)
    python -m lhr.synth.llm_check run --round 1 && python -m lhr.synth.llm_check report --round 1
    python -m lhr.synth.repair finalize    # -> data/d2/tasks_final.txt (the tasks the teachers will run)

Plan rules (from the round-0 checks):
  drop    a planted evidence quote is missing from the rendered documents, or >= 5 criteria flagged by 2+ of 4 votes
  repair  any criterion flagged by any vote, or any criterion figure the programmatic check could not find
  clean   nothing flagged
Repair: GPT-5.5 (the rubric's author) sees the instructions, the documents, the answer key, the whole rubric and, per
flagged criterion, every reviewer complaint. For each flagged criterion it decides rewrite / drop / keep (keep = the
reviewer was wrong; say why). It may add ONE thing to the instructions: a severity scale, when the rubric grades
severity and the instructions give none. It must not touch documents or unflagged criteria.
Finalize (after the round-1 re-check of repaired tasks): a criterion still flagged by 2+ of 4 votes is removed; a task
that would lose more than 3 criteria that way, or keeps fewer than 20, is dropped.
"""

from __future__ import annotations

import argparse
import collections
import json

from lhr.env import load_env
from lhr.lab.paths import REPO_ROOT
from lhr.synth import llm
from lhr.synth.verify import KEYS, OUT, TASKS, text_of

MODEL, EFFORT = "gpt-5.5", "medium"
PLAN = OUT / "repair_plan.json"
FINAL = REPO_ROOT / "data/d2/tasks_final.txt"

PROMPT = """You wrote the grading rubric for the legal practice task below. Independent reviewers (two LLMs, two samples
each) flagged some criteria as unfair to grade from the documents. Repair them.

For EACH flagged criterion choose one action:
- "rewrite": fix the wording so a careful grader can apply it from the documents alone. Typical fixes: allow an
  adjacent severity ("High or Critical") where the documents support more than one rating; identify a request/clause
  by its content as well as its number when numbering in the documents is ambiguous; state the inputs of a computed
  figure and a tolerance; drop a requirement that depends on outside knowledge the documents do not provide. The
  rewrite must still test the SAME planted issue and must still FAIL a deliverable that misses it. Follow the
  checklist: say what is required vs illustrative, whether hedged conclusions count, and keep a FAIL-on-omission clause.
- "drop": the criterion cannot be made fair (e.g. it hinges on a document error that cannot be worked around).
- "keep": the reviewers were wrong; explain briefly.
You may also return "severity_scale": one short paragraph to append to the instructions defining Critical / High /
Medium / Low -- ONLY if the rubric grades severity and the instructions give no scale; else null.
Do not change documents, unflagged criteria, or anything else in the instructions.

Return ONLY JSON: {{"severity_scale": str or null,
 "decisions": [{{"id": "C-0xx", "action": "rewrite|drop|keep", "title": str (rewrite only, may be unchanged),
                 "match_criteria": str (rewrite only), "reason": str}}]}}

=== INSTRUCTIONS ===
{instructions}

=== ANSWER KEY (planted issues and distractors) ===
{key}

=== FULL RUBRIC ===
{rubric}

=== FLAGGED CRITERIA AND REVIEWER COMPLAINTS ===
{flags}

=== DOCUMENTS ===
{documents}
"""


def _load(name: str) -> dict:
    return {json.loads(l)["task"]: json.loads(l) for l in open(OUT / name, encoding="utf-8")}


def votes_by_criterion(r: dict) -> dict[str, dict]:
    out: dict[str, dict] = collections.defaultdict(lambda: {"votes": set(), "problems": []})
    for x in r["reasons"]:
        if x["criterion"]:
            out[x["criterion"]]["votes"].add(x["vote"])
            out[x["criterion"]]["problems"].append(f"[{x['vote']} {x['kind']}] {x['problem']}")
    return out


def plan() -> dict:
    L, P = _load("llm_check.jsonl"), _load("programmatic.jsonl")
    out = {"drop": {}, "repair": {}, "clean": []}
    for t in sorted(L):
        vc = votes_by_criterion(L[t])
        strong = [c for c, v in vc.items() if len(v["votes"]) >= 2]
        figs = collections.defaultdict(list)
        for m in P[t]["missing_figures"]:
            figs[m["criterion"]].append(m["figure"])
        why = (["planted quote missing: " + ", ".join(q["id"] for q in P[t]["quotes_bad"])] if P[t]["quotes_bad"] else [])
        why += [f"{len(strong)} criteria flagged by 2+ votes"] if len(strong) >= 5 else []
        if why:
            out["drop"][t] = why
            continue
        flagged = {c: {"votes": len(v["votes"]), "problems": v["problems"]} for c, v in vc.items()}
        for c, f in figs.items():
            flagged.setdefault(c, {"votes": 0, "problems": []})["problems"].append(
                f"[programmatic] figure(s) {', '.join(f)} not found in any document (fine only if computable from them)")
        if flagged:
            out["repair"][t] = flagged
        else:
            out["clean"].append(t)
    PLAN.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"drop {len(out['drop'])} | repair {len(out['repair'])} "
          f"({sum(len(v) for v in out['repair'].values())} criteria) | clean {len(out['clean'])} -> {PLAN}")
    for t, w in out["drop"].items():
        print(f"  drop {t[:55]:55s} {'; '.join(w)}")
    return out


def run(parallel: int) -> None:
    p = json.loads(PLAN.read_text(encoding="utf-8"))
    items = {}
    for t, flagged in p["repair"].items():
        tdir = TASKS / t
        task = json.loads((tdir / "task.json").read_text(encoding="utf-8"))
        key = json.loads((KEYS / f"{t}.json").read_text(encoding="utf-8"))["spec"]
        answer = {"issues": key["issues"], "distractors": key.get("distractors", []), "key_facts": key.get("key_facts", [])}
        items[t] = PROMPT.format(
            instructions=task["instructions"], key=json.dumps(answer, indent=1),
            rubric="\n".join(f"{c['id']} {c['title']}\n    {c['match_criteria']}" for c in task["criteria"]),
            flags="\n".join(f"{c} (flagged by {f['votes']} of 4 votes):\n  " + "\n  ".join(f["problems"])
                            for c, f in sorted(flagged.items())),
            documents="\n\n".join(f"----- {d.name} -----\n{text_of(d)}" for d in sorted((tdir / "documents").iterdir())))
    print(llm.run_realtime("repair", items, model=MODEL, effort=EFFORT, parallel=parallel, est_out=12000))


def apply() -> None:
    p = json.loads(PLAN.read_text(encoding="utf-8"))
    tally, log = collections.Counter(), []
    for t, flagged in p["repair"].items():
        out = llm.cached("repair", t)
        if out is None:
            print(f"  {t}: no repair output (run `repair run` again)")
            continue
        tf, kf = TASKS / t / "task.json", KEYS / f"{t}.json"
        task, key = json.loads(tf.read_text(encoding="utf-8")), json.loads(kf.read_text(encoding="utf-8"))
        key.setdefault("criteria_original", key["criteria"])
        task.setdefault("_original", {"instructions": task["instructions"], "criteria": task["criteria"]})
        base_task, base_key = task["_original"], {c["id"]: c for c in key["criteria_original"]}
        dec = {d["id"]: d for d in out.get("decisions", []) if d.get("id") in flagged}
        crits, kcrits = [], []
        for c in base_task["criteria"]:
            d = dec.get(c["id"])
            act = d["action"] if d else "keep"
            tally[act] += 1 if c["id"] in flagged else 0
            if act == "drop":
                continue
            c2, k2 = dict(c), dict(base_key.get(c["id"], c))
            if act == "rewrite" and d.get("match_criteria"):
                c2["title"] = k2["title"] = d.get("title") or c["title"]
                c2["match_criteria"] = k2["match_criteria"] = d["match_criteria"]
            crits.append(c2)
            kcrits.append(k2)
        instr = base_task["instructions"]
        scale = out.get("severity_scale")
        if scale:
            head, sep, tail = instr.rpartition("Output:")  # keep the "Output: `x.docx`" line last
            instr = (head.rstrip() + "\n\n" + scale.strip() + "\n\n" + sep + tail) if sep else instr + "\n\n" + scale
            tally["severity_scale"] += 1
        task["instructions"], task["criteria"], key["criteria"] = instr, crits, kcrits
        missing = [c for c in flagged if c not in dec]
        tf.write_text(json.dumps(task, indent=2), encoding="utf-8")
        kf.write_text(json.dumps(key, indent=1), encoding="utf-8")
        log.append({"task": t, "flagged": len(flagged), "decisions": {k: d["action"] for k, d in dec.items()},
                    "no_decision": missing, "severity_scale": bool(scale), "criteria_after": len(crits)})
    with open(OUT / "repair.jsonl", "w", encoding="utf-8") as f:
        for r in log:
            f.write(json.dumps(r) + "\n")
    print(f"applied to {len(log)} tasks: {dict(tally)} -> {OUT / 'repair.jsonl'}")
    for r in log:
        if r["no_decision"]:
            print(f"  {r['task'][:50]}: no decision for {r['no_decision']} (kept as is)")


def finalize() -> None:
    p = json.loads(PLAN.read_text(encoding="utf-8"))
    r1 = _load("llm_check_r1.jsonl") if (OUT / "llm_check_r1.jsonl").exists() else {}
    final, dropped = list(p["clean"]), dict(p["drop"])
    for t in p["repair"]:
        if t not in r1:
            dropped[t] = ["not re-checked after repair"]
            continue
        still = [c for c, v in votes_by_criterion(r1[t]).items() if len(v["votes"]) >= 2]
        tf = TASKS / t / "task.json"
        task = json.loads(tf.read_text(encoding="utf-8"))
        if len(still) > 3 or len(task["criteria"]) - len(still) < 20:
            dropped[t] = [f"{len(still)} criteria still flagged by 2+ votes after repair"]
            continue
        if still:
            task["criteria"] = [c for c in task["criteria"] if c["id"] not in still]
            tf.write_text(json.dumps(task, indent=2), encoding="utf-8")
            kf = KEYS / f"{t}.json"
            key = json.loads(kf.read_text(encoding="utf-8"))
            key["criteria"] = [c for c in key["criteria"] if c["id"] not in still]
            key["removed_after_recheck"] = still
            kf.write_text(json.dumps(key, indent=1), encoding="utf-8")
        final.append(t)
    FINAL.write_text("\n".join(f"d2-synth/{t}" for t in sorted(final)) + "\n", encoding="utf-8")
    (OUT / "dropped.json").write_text(json.dumps(dropped, indent=1), encoding="utf-8")
    print(f"{len(final)} tasks final -> {FINAL} | {len(dropped)} dropped -> {OUT / 'dropped.json'}")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["plan", "run", "apply", "finalize"])
    ap.add_argument("--parallel", type=int, default=8)
    a = ap.parse_args(argv)
    load_env()
    {"plan": plan, "run": lambda: run(a.parallel), "apply": apply, "finalize": finalize}[a.cmd]()


if __name__ == "__main__":
    main()
