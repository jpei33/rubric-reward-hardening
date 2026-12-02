"""lhr.sft.scrub: paragraph split, guards, retry, apply -- with a fake LLM (no API calls)."""
import json
import re

from lhr.sft import scrub as X

REASON = ("I read the DPA.\n\nLet me verify against the senior associate's note: ISSUE_001 [Critical] privilege "
          "waiver in § 5.3 ($18.6 million).\n\nThe workbook shows $24.0 million.\n\nThe note rates ISSUE_007 Medium; "
          "I'll follow the note.")
MSGS = [{"role": "system", "content": "s"}, {"role": "user", "content": "u"},
        {"role": "assistant", "content": "", "reasoning_content": REASON, "tool_calls": []}]


class FakeLLM:
    model = "fake"

    def __init__(self, replies):
        self.replies, self.prompts = list(replies), []

    def ask(self, prompt, meta):
        self.prompts.append(prompt)
        return self.replies.pop(0)


def test_split_and_flag():
    parts = X.split(REASON)
    assert "".join(parts) == REASON
    assert X.flagged(parts) == [2, 6]                       # the two hint paragraphs, not "I read" / workbook
    assert not X.flagged(X.split("Under the Note Purchase Agreement the Note bears 8%."))   # defined term


def test_verify_guards():
    old = "ISSUE_001 [Critical]: privilege waiver ($18.6 million)."
    assert X.verify(old, "Privilege waiver ($18.6 million), Critical.") == []
    assert any("still refers" in b for b in X.verify(old, "ISSUE_001: privilege waiver ($18.6 million)."))
    assert any("figures not in" in b for b in X.verify(old, "Privilege waiver ($19.2 million)."))
    assert any("longer" in b for b in X.verify(old, old + " x" * 200))


def test_scrub_run_retries_and_applies(tmp_path, monkeypatch):
    monkeypatch.setattr(X, "run_dir", lambda rid: tmp_path)
    monkeypatch.setattr(X, "load_messages", lambda rd: MSGS)
    monkeypatch.setattr(X, "plain_task", lambda t: {"instructions": "Review the DPA."})
    llm = FakeLLM([
        {"P2": "Checking ISSUE_001: privilege waiver in § 5.3 ($18.6 million), Critical.",      # still leaks
         "P6": "Under the task's rating definitions the 48-hour reporting point is Medium."},
        {"P2": "Checking the privilege waiver in § 5.3 ($18.6 million): Critical."},              # retry fixes it
    ])
    out = X.scrub_run("d2-synth-hinted/t1/kimi-k3/a1", llm)
    assert out["complete"] and out["n_flagged"] == 2 and len(llm.prompts) == 2
    assert "REJECTED" in llm.prompts[1] and "P6" not in llm.prompts[1].split("ids:")[-1]
    new = X.apply_scrub(MSGS, out)[2]["reasoning_content"]
    assert "I read the DPA." in new and "The workbook shows $24.0 million." in new     # untouched paragraphs
    assert not re.search(r"ISSUE_|senior associate|the note", new)
    assert MSGS[2]["reasoning_content"] == REASON                                      # input not modified
    assert X.load_scrub(tmp_path)["complete"]


def test_scrub_run_incomplete_when_retry_fails(tmp_path, monkeypatch):
    monkeypatch.setattr(X, "run_dir", lambda rid: tmp_path)
    monkeypatch.setattr(X, "load_messages", lambda rd: MSGS)
    monkeypatch.setattr(X, "plain_task", lambda t: {"instructions": "x"})
    bad = {"P2": "per the senior associate, ISSUE_001", "P6": ""}
    out = X.scrub_run("d2-synth-hinted/t1/kimi-k3/a1", FakeLLM([bad, {"P2": "still ISSUE_001"}]))
    assert not out["complete"] and out["n_failed"] == 1
    p2 = next(p for p in out["paragraphs"] if p["para"] == 2)
    assert p2["new"] == "still ISSUE_001" and json.dumps(out)
    assert "senior associate" in X.apply_scrub(MSGS, out)[2]["reasoning_content"]     # failed paragraph kept as-is
