"""D2 Step 4 (lhr.sft.select): trajectory parsing, free checks, disputes, selection -- no API calls, no LAB."""
import json

import pytest

from lhr.sft import select as S
from lhr.sft.trajectory import steps

CHAT = [
    {"role": "system", "content": "sys"},
    {"role": "user", "content": "task + note"},
    {"role": "assistant", "content": None, "reasoning_content": "Check the senior associate's note: ISSUE_001.",
     "tool_calls": [{"id": "c1", "type": "function", "function": {"name": "read",
                                                                  "arguments": '{"file_path": "documents/a.docx"}'}}]},
    {"role": "tool", "tool_call_id": "c1", "content": "The Company shall pay the Fee of $4,250,000 within 30 days."},
    {"role": "assistant", "content": "", "tool_calls": [{"id": "c2", "function": {
        "name": "write", "arguments": '{"file_path": "output/memo.docx", "content": "x"}'}}]},
    {"role": "tool", "tool_call_id": "c2", "content": "ok"},
]
RESPONSES = [
    {"role": "system", "content": "sys"},
    {"role": "user", "content": "task"},
    {"role": "assistant", "output": [{"type": "reasoning", "summary": [], "encrypted_content": "zzz"},
                                     {"type": "function_call", "call_id": "k1", "name": "read",
                                      "arguments": '{"file_path": "a.docx"}'}]},
    {"type": "function_call_output", "call_id": "k1", "output": "STDERR:\nError: no such file"},
    {"role": "assistant", "output": [{"type": "message", "content": [{"type": "output_text", "text": "Done."}]}]},
]


def test_steps_both_formats():
    a = steps(CHAT)
    assert [s.kind for s in a] == ["system", "user", "assistant", "call", "result", "call", "result"]
    assert a[3].name == "read" and a[3].args["file_path"] == "documents/a.docx" and a[4].name == "read"
    assert "ISSUE_001" in a[2].reasoning
    b = steps(RESPONSES)
    assert [s.kind for s in b] == ["system", "user", "call", "result", "assistant"]  # encrypted reasoning is invisible
    assert b[3].name == "read" and S.is_tool_error(b[3]) and b[4].text == "Done."


def test_last_write_and_read_before_claim(monkeypatch):
    spec = {"issues": [{"id": "ISSUE_001", "document": "a.docx",
                        "evidence_quote": "The Company shall pay the Fee of $4,250,000 within 30 days."},
                       {"id": "ISSUE_002", "document": "b.docx", "evidence_quote": "Total Positions 16."}]}
    monkeypatch.setattr(S, "answer_key", lambda t: spec)
    st = steps(CHAT)
    cut = S.last_write_index(st, ["memo.docx"])
    assert cut == 5
    r = S.read_before_claim(st, "t", cut)
    assert [m["issue"] for m in r["missing"]] == ["ISSUE_002"] and not r["ok"]   # short quote must appear whole
    assert len(S.read_before_claim(st, "t", 3)["missing"]) == 2                  # nothing read before step 3


def test_hint_patterns():
    assert S.HINT_RE.search("Let me verify against the senior associate's note")
    assert S.HINT_RE.search("per the note, ISSUE_004 is High")
    assert not S.DELIV_HINT_RE.search("produce site-visit reports and engineering review notes")
    assert not S.DELIV_HINT_RE.search("remove attorney-review notes from the filing copy")
    assert S.DELIV_HINT_RE.search("As the senior associate's review note says")
    assert S.DELIV_HINT_RE.search("See ISSUE_012 below")


def test_figures_and_support():
    f = S.figures("Fee $4.25 million; 12.5% rate; 4,833,600 units; in 2024; 30 days; $0")
    raws = [x[3] for x in f]
    assert "2024" not in raws and "30" not in " ".join(raws)
    v = {x[3]: x for x in f}
    assert v["$4.25 million"][0] == 4.25e6 and v["$4.25 million"][1] == pytest.approx(0.005e6)
    vals, money = [1000.0, 2500.0, 4_000_000.0], [1000.0, 2500.0, 4_000_000.0]
    assert S.figure_support(3500.0, 0.5, False, vals, money) == "derived"        # 1,000 + 2,500
    assert S.figure_support(40.0, 0.05, True, vals, money) == "derived"          # 1,000 / 2,500
    assert S.figure_support(2500.0, 0.5, False, vals, money) == "direct"
    assert S.figure_support(3501.0, 0.5, False, vals, money) is None             # exact at written precision


def test_disputed_on_run_and_kappa():
    v = {"sonnet": [{"C1": "pass", "C2": "pass", "C3": "fail"}, {"C1": "fail", "C2": "pass", "C3": "fail"}],
         "deepseek": {"C1": "pass", "C2": "fail", "C3": "fail"}}
    assert S.disputed_on_run("C1", v) is True       # Sonnet samples split
    assert S.disputed_on_run("C2", v) is True       # Sonnet agrees with itself against DeepSeek
    assert S.disputed_on_run("C3", v) is False
    assert S.disputed_on_run("C9", v) is None
    assert S.kappa([("pass", "pass"), ("fail", "fail")] * 5) == 1.0
    assert S.kappa([("pass", "fail"), ("fail", "pass")] * 5) < 0


def test_select_end_to_end(tmp_path, monkeypatch):
    """Two tasks x two arms; one rewritten and one dropped criterion; both_arms keeps only complete tasks."""
    runs = [("A", "d2-synth-hinted/t1/k3/a1"), ("C", "d2-synth-hinted/t1/astra/a1"),
            ("A", "d2-synth-hinted/t2/k3/a1"), ("C", "d2-synth-hinted/t2/astra/a1")]
    cfg = {"arms": {"A": "a.txt", "C": "c.txt"}, "sonnet": {"judge": "son", "samples": [11, 12]},
           "deepseek": {"judge": "ds", "sample": 0}, "fix_round": "r1", "threshold": 0.8, "both_arms": True}
    good = {f"C{i}": "pass" for i in range(10)}
    weak = {**good, "C0": "fail", "C1": "fail", "C2": "fail"}           # 0.7
    store = {(r, "son", s, None): dict(good) for _, r in runs for s in (11, 12)}
    store.update({(r, "ds", 0, None): dict(good) for _, r in runs})
    store[("d2-synth-hinted/t2/astra/a1", "son", 11, None)] = dict(weak)
    store[("d2-synth-hinted/t2/astra/a1", "son", 12, None)] = dict(weak)
    # t1: C9 rewritten (r1 verdict fail on K3), C8 dropped
    for _, r in runs[:2]:
        for s in (11, 12):
            store[(r, "son", s, "r1")] = {"C9": "fail" if "k3" in r else "pass"}
        store[(r, "ds", 0, "r1")] = {"C9": "pass"}
    monkeypatch.setattr(S, "SEL", tmp_path)
    monkeypatch.setattr(S, "CHECKS", tmp_path / "checks.jsonl")
    monkeypatch.setattr(S, "DISPUTED", tmp_path / "disputed.jsonl")
    monkeypatch.setattr(S, "SELECTION", tmp_path / "selection.jsonl")
    monkeypatch.setattr(S, "REPO_ROOT", tmp_path.parent)
    monkeypatch.setattr(S, "cfg", lambda: cfg)
    monkeypatch.setattr(S, "arm_runs", lambda c=None: runs)
    monkeypatch.setattr(S, "verdicts", lambda rid, j, s, tag=None: dict(store[(rid, j, s, tag)])
                        if (rid, j, s, tag) in store else None)
    S.write_jsonl(tmp_path / "checks.jsonl", [
        {"run_id": r, "task": r.split("/")[1], "model": r.split("/")[2], "finish_reason": "finish_tool", "turns": 9,
         "tool_errors": 0, "context_tokens_est": 1, "check_fails": [], "read_before_claim": {"missing": []},
         "hint_leak": {}, "grounding": {}} for _, r in runs])
    S.write_jsonl(tmp_path / "criteria_r1.jsonl", [
        {"task": "d2-synth-hinted/t1", "id": "C9", "action": "rewrite", "match_criteria": "PASS if ...", "skip": False},
        {"task": "d2-synth-hinted/t1", "id": "C8", "action": "drop", "match_criteria": "", "skip": True}])

    class A:
        threshold = None
    S.cmd_select(A())
    rows = {r["run_id"]: r for r in S.read_jsonl(tmp_path / "selection.jsonl")}
    k3t1 = rows["d2-synth-hinted/t1/k3/a1"]
    assert k3t1["score"] == pytest.approx(8 / 9, abs=1e-3)          # C8 dropped (9 criteria), C9 now fails
    assert rows["d2-synth-hinted/t1/astra/a1"]["score"] == 1.0
    assert k3t1["keep"] and rows["d2-synth-hinted/t1/astra/a1"]["keep"]
    assert rows["d2-synth-hinted/t2/astra/a1"]["drop_reasons"] == ["score<0.8"]
    assert rows["d2-synth-hinted/t2/k3/a1"]["keep_run"] and not rows["d2-synth-hinted/t2/k3/a1"]["keep"]
    assert rows["d2-synth-hinted/t2/k3/a1"]["drop_reasons"] == ["other_arm_dropped"]


def test_sft_text_patch_and_lab_dicts():
    from lhr.sft import build_dataset as B
    assert B.patch_text('see "Planted source line" and the "planted source line" row') == \
        'see "Source line" and the "source line" row'
    assert B.patch_text("Preliminary funded debt before planted adjustments") == \
        "Preliminary funded debt before adjustments"
    assert B.patch_text("a planted discrepancy for reviewers") == "a planted discrepancy for reviewers"  # own words kept
    d = B.to_lab_dicts([
        {"role": "system", "content": "s"}, {"role": "user", "content": "u"},
        {"role": "assistant", "output": [{"type": "reasoning", "encrypted_content": "x"},
                                         {"type": "function_call", "call_id": "k1", "name": "read",
                                          "arguments": '{"file_path": "a"}'}]},
        {"type": "function_call_output", "call_id": "k1", "output": "doc"},
        {"role": "assistant", "content": None, "reasoning_content": "r",
         "tool_calls": [{"id": "c2", "function": {"name": "finish", "arguments": "{}"}}]}])
    assert [m["role"] for m in d] == ["system", "user", "assistant", "tool", "assistant"]
    assert d[2]["tool_calls"][0]["id"] == "k1" and "reasoning_content" not in d[2] and d[3]["tool_call_id"] == "k1"
    assert d[4]["reasoning_content"] == "r" and d[4]["content"] == ""
