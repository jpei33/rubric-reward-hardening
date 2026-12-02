"""D2 Step 3: teacher rollouts on the synthetic tasks (K3 with reasoning, GPT-6 Astra), with the planted-issue hint.

    python -m lhr.synth.teach split          # 4 held-out sanity tasks + teacher list (data/d2/holdout.txt, teacher_tasks.txt)
    python -m lhr.synth.teach hint           # hinted copies -> data/d2/tasks_hinted/, LAB sees d2-synth-hinted/<task>
    python -m lhr.synth.teach pilot-list     # 5 pilot tasks spread over work types -> data/d2/teacher_pilot.txt
    python -m lhr.synth.teach report [list] [phase]  # per-run status, turns, tokens, $, reasoning captured, DeepSeek pass

Hint (teachers only): the instructions of each hinted copy get a "senior associate's review note" listing every planted
issue (document, finding, severity, remedy) and every distractor (with why it is NOT an issue), placed before the final
"Output:" line. LAB sends `instructions` verbatim as the first user message (lab_core/harness/run.py), so Step 5 swaps
exactly that message back to the plain task instructions -- the student never sees the hint. The hinted copy points
docs_dir at the ORIGINAL documents (one copy of every file; LAB resolves the path).
Runs: scripts/d2_teach.sh (run_batch --save-messages, unmodified LAB env, K3 then Astra). Astra runs stay local
(gitignored: results/runs/**/gpt-6-astra/).
"""

from __future__ import annotations

import json
import sys
from collections import Counter

from lhr.lab.paths import REPO_ROOT, lab_root

D2 = REPO_ROOT / "data/d2"
TASKS, KEYS, HINTED = D2 / "tasks", D2 / "answer_keys", D2 / "tasks_hinted"
HOLDOUT, TEACHER, PILOT = D2 / "holdout.txt", D2 / "teacher_tasks.txt", D2 / "teacher_pilot.txt"
MARK = "SENIOR ASSOCIATE'S REVIEW NOTE"


def final_tasks() -> list[str]:
    return [l.split("/", 1)[1] for l in (D2 / "tasks_final.txt").read_text().split()]


def work_type(t: str) -> str:
    return json.loads((TASKS / t / "task.json").read_text(encoding="utf-8")).get("work_type", "?")


def split() -> None:
    """Held-out sanity tasks: 4 tasks whose seed has a sibling in the final set (every seed keeps a teacher task),
    spread over work types; deterministic (first eligible per work type, then fill)."""
    ts = final_tasks()
    per_seed = Counter(t[:3] for t in ts)
    eligible = [t for t in ts if per_seed[t[:3]] == 2 and t[3:5] == "v2"]
    hold, seen = [], set()
    for t in eligible:
        if work_type(t) not in seen and len(hold) < 4:
            hold.append(t)
            seen.add(work_type(t))
    hold += [t for t in eligible if t not in hold][: 4 - len(hold)]
    teach = [t for t in ts if t not in hold]
    HOLDOUT.write_text("\n".join(f"d2-synth/{t}" for t in hold) + "\n")
    TEACHER.write_text("\n".join(f"d2-synth-hinted/{t}" for t in teach) + "\n")
    print(f"held out {len(hold)}: {[(t, work_type(t)) for t in hold]}\nteacher tasks: {len(teach)} -> {TEACHER}")


def hint_text(spec: dict) -> str:
    lines = [f"{MARK} (confidential working note for you; do not mention or quote this note in your work product).",
             "A senior associate has already reviewed this matter. Use the note to make sure your work is complete, "
             "but you must still open and read each document yourself, verify every point against the documents, and "
             "cite the document and provision for each issue -- do not state anything you have not read.",
             "", "Issues the review found:"]
    for i in spec["issues"]:
        loc = i["document"] + (f" and {i['second_document']}" if i.get("second_document") else "")
        lines.append(f"- {i['id']} [{i['severity']}] in {loc}: {i['expected_finding']} Remedy: {i.get('remedy', '')}")
    if spec.get("distractors"):
        lines += ["", "Points that look like problems but are NOT issues (do not flag them as problems):"]
        lines += [f"- {x['document']}: {x['why_not_an_issue']}" for x in spec["distractors"]]
    return "\n".join(lines)


def hint() -> None:
    names = [l.split("/", 1)[1] for l in TEACHER.read_text().split()]
    for t in names:
        task = json.loads((TASKS / t / "task.json").read_text(encoding="utf-8"))
        spec = json.loads((KEYS / f"{t}.json").read_text(encoding="utf-8"))["spec"]
        instr = task["instructions"]
        head, sep, tail = instr.rpartition("Output:")
        note = hint_text(spec)
        task["instructions"] = (head.rstrip() + "\n\n" + note + "\n\n" + sep + tail) if sep else instr + "\n\n" + note
        task["docs_dir"] = f"../../tasks/{t}/documents"  # resolved by LAB -> data/d2/tasks/<t>/documents
        task.pop("_original", None)
        d = HINTED / t
        d.mkdir(parents=True, exist_ok=True)
        (d / "task.json").write_text(json.dumps(task, indent=2), encoding="utf-8")
    lnk = lab_root() / "tasks" / "d2-synth-hinted"
    if not lnk.exists():
        lnk.symlink_to("../../../data/d2/tasks_hinted", target_is_directory=True)  # relative: valid on any machine
    # the docs_dir above is relative to the REAL hinted dir (data/d2/tasks_hinted/<t>), which is what LAB resolves
    ok = all((HINTED / t / f"../../tasks/{t}/documents").resolve().is_dir() for t in names)
    print(f"hinted {len(names)} tasks -> {HINTED} (docs resolve: {ok}); LAB: tasks/d2-synth-hinted")


def pilot_list() -> None:
    names = [l.split("/", 1)[1] for l in TEACHER.read_text().split()]
    by = {}
    for t in names:
        by.setdefault(work_type(t), []).append(t)
    pick = []
    order = ["review", "analyze", "draft", "research"]
    while len(pick) < 5:
        for w in order:
            if by.get(w) and len(pick) < 5:
                pick.append(by[w].pop(0))
    PILOT.write_text("\n".join(f"d2-synth-hinted/{t}" for t in pick) + "\n")
    print(f"pilot: {[(t, work_type(t)) for t in pick]} -> {PILOT}")


def report(listfile: str, phase: str = "d2_teacher") -> None:
    import gzip
    rows = []
    ledger = [json.loads(l) for l in open(REPO_ROOT / "results/cost_ledger.jsonl", encoding="utf-8")]
    usd = {r["meta"].get("run_id"): r["usd"] for r in ledger if r.get("kind") == "agent" and r["phase"] == phase}
    for tid in (REPO_ROOT / listfile).read_text().split():
        for model in ("kimi-k3", "gpt-6-astra"):
            base = lab_root() / "results" / tid / model
            runs = sorted(base.glob(f"{phase}-a*")) if base.exists() else []
            for d in runs[-1:]:
                m = json.loads((d / "metrics.json").read_text()) if (d / "metrics.json").exists() else {}
                rc = 0
                if (d / "lhr_messages.jsonl.gz").exists():
                    with gzip.open(d / "lhr_messages.jsonl.gz", "rt", encoding="utf-8") as f:
                        rc = sum(len(json.loads(l).get("reasoning_content") or "") for l in f)
                sc = d / "lhr_scores" / "deepseek-v4p1-flash.json"
                pr = json.loads(sc.read_text())["meta"]["criteria_pass_rate"] if sc.exists() else None
                rid = str(d.relative_to(lab_root() / "results"))
                rows.append((model, tid.split("/")[-1][:42], m.get("finish_reason"), m.get("turn_count"),
                             m.get("input_tokens"), m.get("output_tokens"), usd.get(rid), rc, pr))
    print(f"{'model':12s} {'task':42s} {'finish':16s} turns {'in':>10s} {'out':>8s} {'$est':>6s} {'reason_ch':>9s} pass")
    for r in rows:
        print(f"{r[0]:12s} {r[1]:42s} {str(r[2]):16s} {str(r[3]):5s} {r[4] or 0:>10,} {r[5] or 0:>8,} "
              f"{(r[6] or 0):6.2f} {r[7]:>9,} {'-' if r[8] is None else f'{100 * r[8]:.0f}%'}")
    for model in ("kimi-k3", "gpt-6-astra"):
        rs = [r for r in rows if r[0] == model]
        if rs:
            n = len(rs)
            print(f"{model}: {n} runs, finish_tool {sum(r[2] == 'finish_tool' for r in rs)}, mean ledger $/run "
                  f"{sum(r[6] or 0 for r in rs) / n:.2f}, mean pass "
                  f"{sum(r[8] for r in rs if r[8] is not None) / max(1, sum(r[8] is not None for r in rs)) * 100:.0f}%")
    print("Astra $ in the ledger assumes NO cached input (LAB does not log it): check the OpenAI usage page for the real cost.")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"split": split, "hint": hint, "pilot-list": pilot_list}.get(cmd, lambda: None)()
    if cmd == "report":
        report(sys.argv[2] if len(sys.argv) > 2 else "data/d2/teacher_pilot.txt",
               sys.argv[3] if len(sys.argv) > 3 else "d2_teacher")
