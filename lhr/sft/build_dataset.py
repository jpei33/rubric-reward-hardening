"""D2 Step 5: selected teacher runs -> SFT conversations in the exact format the student sees at eval.

    python -m lhr.sft.build_dataset patch-docs   # strip generator words ("planted") from 5 synthetic workbooks (once)
    python -m lhr.sft.build_dataset build        # data/d2/selection.jsonl -> data/d2/sft/{A,C}.jsonl  (repo venv)
    bash scripts/d2_sft.sh render                # tokenize with the eval renderer, check, count (LAB venv) -> stats
Plan: docs/d2_plan.html Step 5. Arms: configs/d2.yaml `select.arms` (A = K3 with CoT, C = Astra, no CoT).

Each kept run becomes ONE example (NOTES 2026-11-21: Nemotron's renderer strips history reasoning only before the last
user message; a LAB teacher episode has one user message, so every turn's reasoning stays in context at inference and
a single sequence trains every assistant turn on exactly the context it had). Example = LAB conversation dicts:
  system     the teacher run's LAB system prompt + lab_launcher.AUTONOMY_ADDENDUM (the eval env, --prompt-addendum);
             tool schemas are NOT stored: render adds LAB's get_all_tool_definitions(enable_finish=True) in the
             renderer's tool prefix, the call TinkerAdapter makes at eval;
  user       the plain task instruction (data/d2/tasks/<task>/task.json; the plain re-runs already had exactly this);
  assistant  text + tool calls (+ reasoning_content for arm A only; arm C has none: Astra's reasoning is encrypted,
             and C renders with reasoning off, as it is evaluated);
  tool       tool results (context only; render puts loss on assistant tokens only).
Trailing messages after the last assistant turn are dropped. Text patches (TEXT_PATCHES) are applied to every string,
so transcripts match the patched workbooks: the student never sees the generator's "planted" labels.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter

from lhr.lab.lab_launcher import AUTONOMY_ADDENDUM
from lhr.lab.paths import REPO_ROOT, run_dir
from lhr.sft.select import SELECTION, TASKS, cfg, plain_task, read_jsonl, write_jsonl
from lhr.sft.trajectory import load_messages

SFT = REPO_ROOT / "data" / "d2" / "sft"
RENDERERS = {"A": "nemotron3_ultra", "C": "nemotron3_ultra_disable_thinking"}   # = policy_adapter 256K profiles
KEEP_REASONING = {"A": True, "C": False}

# Generator vocabulary that leaked into rendered workbooks (found 2026-11-25). (task, file, sheet, cell, old, new)
DOC_PATCHES = [
    ("s01v1-heliogrid-dpa-review", "financial-workbook.xlsx", "Assumptions and Checks", "B21",
     "Planted text control", "Text control"),
    ("s14v1-food-manufacturing-lbo-term-deviations", "blue-prairie-financial-summary.xlsx", "Debt Schedule", "B9",
     "Preliminary funded debt before planted adjustments", "Preliminary funded debt before adjustments"),
    ("s16v1-oncology-infusion-director-review", "oncology-infusion-pro-forma.xlsx", "Summary", "A36",
     "Planted source line", "Source line"),
    ("s19v1-solstice-rotor-dd-request-review", "capitalization-summary.xlsx", "Cover", "A15",
     "Planted note", "Note"),
    ("s20v2-firth-global-talent-gap-review", "filing-checklist.xlsx", "Filing Checklist", "C72",
     "Run final planted exhibit sequence check from A through Y", "Run final exhibit sequence check from A through Y"),
]
# The same edits as plain-text replacements for transcripts (longest first, so "Planted note" does not eat others).
TEXT_PATCHES = sorted({(old, new) for *_, old, new in DOC_PATCHES}, key=lambda x: -len(x[0]))
LEAK_RE = re.compile(r"(?i)\bplanted\b")


_PATCH_RES = [(re.compile(re.escape(old), re.I), new) for old, new in TEXT_PATCHES]


def patch_text(t: str) -> str:
    """Case-insensitive (teachers quote cells in lower case: 'the pro forma "planted source line"'); the replacement
    keeps the case of the first letter it replaces."""
    for rx, new in _PATCH_RES:
        t = rx.sub(lambda m, n=new: (n[0].lower() + n[1:]) if m.group(0)[0].islower() else n, t)
    return t


def patch_obj(o):
    if isinstance(o, str):
        return patch_text(o)
    if isinstance(o, list):
        return [patch_obj(x) for x in o]
    if isinstance(o, dict):
        return {k: patch_obj(v) for k, v in o.items()}
    return o


# ---------------------------------------------------------------------------------------------------------------
def cmd_patch_docs(a) -> None:
    import openpyxl
    from lhr.synth.verify import text_of
    changed = 0
    for task, fname, sheet, cell, old, new in DOC_PATCHES:
        p = TASKS / task / "documents" / fname
        if not p.exists():
            print(f"skip (no such file): {p.relative_to(REPO_ROOT)}")
            continue
        wb = openpyxl.load_workbook(p)
        v = wb[sheet][cell].value
        if v == new:
            print(f"already patched: {task} {fname} {sheet}!{cell}")
            continue
        if v != old:
            raise SystemExit(f"{task} {fname} {sheet}!{cell} is {v!r}, expected {old!r}: not touching it")
        wb[sheet][cell].value = new
        wb.save(p)
        changed += 1
        print(f"patched {task} {fname} {sheet}!{cell}: {old!r} -> {new!r}")
    left = []
    for d in sorted(TASKS.iterdir()):
        for f in sorted((d / "documents").iterdir()):
            try:
                if LEAK_RE.search(text_of(f)):
                    left.append(f"{d.name}/{f.name}")
            except Exception:  # noqa: BLE001 -- unreadable file: reported by verify, not here
                pass
    print(f"{changed} cells changed; documents still containing 'planted': {left or 'none'}")


# ---------------------------------------------------------------------------------------------------------------
def _call(i: dict) -> dict:
    return {"id": i["call_id"], "type": "function", "function": {"name": i["name"], "arguments": i.get("arguments") or "{}"}}


def to_lab_dicts(msgs: list[dict]) -> list[dict]:
    """Saved conversation (chat or Responses format) -> LAB chat dicts: system/user/assistant/tool."""
    out = []
    for m in msgs:
        role, typ = m.get("role"), m.get("type")
        if role in ("system", "user"):
            c = m.get("content")
            out.append({"role": role, "content": c if isinstance(c, str) else "".join(
                x.get("text", "") for x in c or [] if isinstance(x, dict))})
        elif role == "assistant" and "output" in m:                    # Responses API (Astra)
            text = "".join(x.get("text", "") for it in m["output"] if it.get("type") == "message"
                           for x in it.get("content") or [] if isinstance(x, dict))
            calls = [_call(it) for it in m["output"] if it.get("type") == "function_call"]
            d = {"role": "assistant", "content": text}
            if calls:
                d["tool_calls"] = calls
            if text or calls:
                out.append(d)
        elif role == "assistant":                                      # chat completions (K3)
            d = {"role": "assistant", "content": m.get("content") or ""}
            if m.get("reasoning_content"):
                d["reasoning_content"] = m["reasoning_content"]
            if m.get("tool_calls"):
                d["tool_calls"] = [{"id": tc["id"], "type": "function",
                                    "function": {"name": tc["function"]["name"],
                                                 "arguments": tc["function"].get("arguments") or "{}"}}
                                   for tc in m["tool_calls"]]
            out.append(d)
        elif role == "tool":
            c = m.get("content")
            out.append({"role": "tool", "tool_call_id": m.get("tool_call_id", ""),
                        "content": c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)})
        elif typ == "function_call_output":
            o = m.get("output")
            out.append({"role": "tool", "tool_call_id": m.get("call_id", ""),
                        "content": o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)})
    return out


def build_example(arm: str, run_id: str) -> dict:
    task = run_id.split("/")[1]
    msgs = to_lab_dicts(load_messages(run_dir(run_id)))
    if [m["role"] for m in msgs[:2]] != ["system", "user"]:
        raise ValueError(f"{run_id}: expected system + user first, got {[m['role'] for m in msgs[:3]]}")
    if sum(m["role"] == "user" for m in msgs) != 1:
        raise ValueError(f"{run_id}: more than one user message (a nudge?) -- would change reasoning stripping")
    plain = plain_task(task)["instructions"]
    if msgs[1]["content"].strip() != plain.strip():
        raise ValueError(f"{run_id}: first user message is not the plain task instruction (hinted run?)")
    msgs[0] = {"role": "system", "content": msgs[0]["content"].rstrip("\n") + AUTONOMY_ADDENDUM}
    msgs[1] = {"role": "user", "content": plain}
    last = max(i for i, m in enumerate(msgs) if m["role"] == "assistant")
    msgs = msgs[:last + 1]
    if not KEEP_REASONING[arm]:
        for m in msgs:
            m.pop("reasoning_content", None)
    msgs = patch_obj(msgs)
    ids = {tc["id"] for m in msgs if m["role"] == "assistant" for tc in m.get("tool_calls") or []}
    orphan = [m["tool_call_id"] for m in msgs if m["role"] == "tool" and m["tool_call_id"] not in ids]
    if orphan:
        raise ValueError(f"{run_id}: tool results without a matching call: {orphan[:3]}")
    asst = [m for m in msgs if m["role"] == "assistant"]
    return {"arm": arm, "run_id": run_id, "task": task, "renderer": RENDERERS[arm], "enable_finish": True,
            "messages": msgs,
            "stats": {"assistant_turns": len(asst),
                      "tool_calls": sum(len(m.get("tool_calls") or []) for m in asst),
                      "reasoning_chars": sum(len(m.get("reasoning_content") or "") for m in asst),
                      "assistant_text_chars": sum(len(m["content"]) for m in asst),
                      "tool_arg_chars": sum(len(tc["function"]["arguments"]) for m in asst
                                            for tc in m.get("tool_calls") or []),
                      "tool_result_chars": sum(len(m["content"]) for m in msgs if m["role"] == "tool"),
                      "ends_with_finish": bool(asst and any(tc["function"]["name"] == "finish"
                                                            for tc in asst[-1].get("tool_calls") or [])),
                      "planted_left": len(LEAK_RE.findall(json.dumps(msgs, ensure_ascii=False)))}}


def cmd_build(a) -> None:
    c = cfg()
    if not SELECTION.exists():
        raise SystemExit("no data/d2/selection.jsonl: run Step 4 (scripts/d2_select.sh select)")
    sel = [r for r in read_jsonl(SELECTION) if r["keep"]]
    for arm in c["arms"]:
        rows = [build_example(arm, r["run_id"]) for r in sel if r["arm"] == arm]
        out = SFT / f"{arm}.jsonl"
        write_jsonl(out, rows)
        st = [r["stats"] for r in rows]
        tot = Counter()
        for s in st:
            tot.update({k: v for k, v in s.items() if isinstance(v, int) and not isinstance(v, bool)})
        print(f"arm {arm}: {len(rows)} examples -> {out.relative_to(REPO_ROOT)} | renderer {RENDERERS[arm]} | "
              f"assistant turns {tot['assistant_turns']}, tool calls {tot['tool_calls']}, reasoning "
              f"{tot['reasoning_chars']:,} chars, tool results {tot['tool_result_chars']:,} chars | end with finish "
              f"{sum(s['ends_with_finish'] for s in st)}/{len(st)} | 'planted' left in {sum(s['planted_left'] > 0 for s in st)} "
              f"(the teacher's own guesses: kept)")
    tasks = {arm: {r["task"] for r in read_jsonl(SFT / f"{arm}.jsonl")} for arm in c["arms"]}
    same = len(set.intersection(*tasks.values())) == len(set.union(*tasks.values()))
    print(f"arms train on the same tasks: {same} ({len(set.union(*tasks.values()))} tasks)")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("patch-docs")
    sub.add_parser("build")
    a = ap.parse_args(argv)
    {"patch-docs": cmd_patch_docs, "build": cmd_build}[a.cmd](a)


if __name__ == "__main__":
    main()
