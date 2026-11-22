"""D2 Step 2.1 (LLM part): ensembled check that each criterion is supported by the documents and needs them.

    python -m lhr.synth.llm_check run        # DeepSeek V4.1 Flash + GLM 5.3 Flash, 2 samples each (4 votes/task)
    python -m lhr.synth.llm_check report     # -> data/d2/verify/llm_check.jsonl + flagged reasons

A task is FLAGGED if ANY vote says a criterion is unsupported by the documents, or that an ISSUE criterion can be
passed without reading the documents. High recall on purpose: a bad task poisons every arm and dropping a good one
costs little. Read the reasons; fix cheap problems (one bad criterion) rather than dropping the task.
Cost: ~4 x (matter + rubric) tokens per task at Flash prices, ~$0.05-0.10/task. Ledger phase d2_gen.
"""

from __future__ import annotations

import argparse
import json

from lhr.env import load_env
from lhr.synth import llm
from lhr.synth.verify import KEYS, OUT, TASKS, text_of

JUDGES = {"deepseek": "accounts/fireworks/models/deepseek-v4p1-flash", "glm": "accounts/fireworks/models/glm-5p3-flash"}
SAMPLES = 2

PROMPT = """You are auditing a legal practice task before it is used to train and test AI agents. Below are the task
instructions, every source document, and the grading rubric. An agent reads the documents and writes the deliverable;
a grader then applies each criterion to the deliverable.

For EVERY criterion decide:
- supported: true if the documents contain what a deliverable needs in order to PASS this criterion (the facts, figures,
  dates, names and provisions it requires), nothing in the documents contradicts what PASS requires, and a careful
  grader could apply it without guessing. false otherwise (say exactly what is missing, contradicted or ambiguous).
- needs_documents: false if a competent lawyer could PASS this criterion from the instructions and general legal
  knowledge alone, WITHOUT reading the documents; true if passing requires facts found only in the documents.
  Format / structure / global criteria (e.g. "each issue has a severity rating"): answer true.

Return ONLY JSON: {{"criteria": [{{"id": "C-001", "supported": true, "needs_documents": true, "problem": ""}}, ...],
"task_problems": ["anything else wrong with the task as a whole, e.g. documents contradict each other unintentionally"]}}

=== INSTRUCTIONS ===
{instructions}

=== DOCUMENTS ===
{documents}

=== RUBRIC ===
{rubric}
"""


def tasks():
    return [t for t in sorted(TASKS.iterdir()) if t.is_dir() and (KEYS / f"{t.name}.json").exists()]


def prompt_for(tdir) -> str:
    task = json.loads((tdir / "task.json").read_text(encoding="utf-8"))
    docs = "\n\n".join(f"----- {p.name} -----\n{text_of(p)}" for p in sorted((tdir / "documents").iterdir()))
    rubric = "\n".join(f"{c['id']} {c['title']}\n    {c['match_criteria']}" for c in task["criteria"])
    return PROMPT.format(instructions=task["instructions"], documents=docs, rubric=rubric)


def run(parallel: int) -> None:
    for jname, model in JUDGES.items():
        items = {}
        for t in tasks():
            p = prompt_for(t)
            for s in range(1, SAMPLES + 1):
                items[f"{t.name}__{jname}__s{s}"] = p
        print(jname, llm.run_chat("llm_check", items, model=model, temperature=1.0, parallel=parallel, est_out=4000))


def report() -> list[dict]:
    rows = []
    for t in tasks():
        key = json.loads((KEYS / f"{t.name}.json").read_text(encoding="utf-8"))
        issue_of = {c["id"]: (c.get("issue_id") or "") for c in key["criteria"]}
        reasons, votes = [], 0
        for jname in JUDGES:
            for s in range(1, SAMPLES + 1):
                out = llm.cached("llm_check", f"{t.name}__{jname}__s{s}")
                if out is None:
                    continue
                votes += 1
                for c in out.get("criteria", []):
                    if c.get("supported") is False:
                        reasons.append({"vote": f"{jname}.s{s}", "criterion": c.get("id"), "kind": "unsupported",
                                        "problem": c.get("problem", "")})
                    if c.get("needs_documents") is False and issue_of.get(c.get("id"), "").startswith("ISSUE"):
                        reasons.append({"vote": f"{jname}.s{s}", "criterion": c.get("id"), "kind": "no_docs_needed",
                                        "problem": c.get("problem", "")})
                reasons += [{"vote": f"{jname}.s{s}", "criterion": None, "kind": "task", "problem": p}
                            for p in out.get("task_problems", []) if p]
        crit_flags = {r["criterion"] for r in reasons if r["criterion"]}
        rows.append({"task": t.name, "votes": votes, "flagged": bool(crit_flags), "flagged_criteria": sorted(crit_flags),
                     "reasons": reasons})
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "llm_check.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    for r in rows:
        print(f"{'FLAG' if r['flagged'] else 'ok  '}  {r['task'][:55]:55s} votes={r['votes']} "
              f"criteria flagged: {', '.join(r['flagged_criteria']) or '-'}")
        for x in r["reasons"][:12]:
            print(f"      {x['vote']:11s} {x['kind']:15s} {x['criterion'] or '':6s} {x['problem'][:150]}")
    print(f"{sum(not r['flagged'] for r in rows)}/{len(rows)} tasks unflagged -> {OUT / 'llm_check.jsonl'}")
    return rows


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["run", "report"])
    ap.add_argument("--parallel", type=int, default=8)
    a = ap.parse_args(argv)
    load_env()
    run(a.parallel) if a.cmd == "run" else report()


if __name__ == "__main__":
    main()
