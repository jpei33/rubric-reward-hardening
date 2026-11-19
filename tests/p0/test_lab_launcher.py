"""The env-variant launcher, exercised against LAB's real agent loop with a scripted fake model (no network)."""
from types import SimpleNamespace as NS

import pytest

al = pytest.importorskip("lab_core.harness.agent_loop")
from lab_core.harness.adapters.base import ModelResponse, ToolCall  # noqa: E402

from lhr.lab import lab_launcher as L  # noqa: E402


class FakeAdapter:
    """Replays scripted replies: 'text:<...>' = no tool call; 'tool:<name>' = one tool call."""

    def __init__(self, script):
        self.script, self.calls = list(script), []

    def make_system_message(self, c):
        return {"role": "system", "content": c}

    def make_user_message(self, c):
        return {"role": "user", "content": c}

    def make_tool_result_messages(self, results):
        return [{"role": "tool", "tool_call_id": i, "content": r} for i, r in results]

    def chat(self, messages, tools):
        self.calls.append([m.get("content") for m in messages])
        kind, val = self.script.pop(0).split(":", 1)
        if kind == "text":
            return ModelResponse(message={"role": "assistant", "content": val}, text=val, input_tokens=10, output_tokens=2)
        return ModelResponse(message={"role": "assistant", "content": ""}, input_tokens=10, output_tokens=2,
                             tool_calls=[ToolCall(id=f"c{len(self.calls)}", name=val, arguments={})])


class FakeExec:
    def __init__(self):
        self.finished = False

    def execute(self, name, args):
        if name == "finish":
            self.finished = True
        return "ok"

    def get_metrics(self):
        return {}


@pytest.fixture
def patched(monkeypatch):
    orig = al.run_agent
    yield monkeypatch
    al.run_agent = orig


def _run(script, tmp_path, **env):
    for k, v in env.items():
        import os
        os.environ[k] = v
    try:
        settings = L.install()
        ad, ex = FakeAdapter(script), FakeExec()
        res = al.run_agent(ad, "SYS", "TASK", ex, tools=[], max_turns=10, transcript_path=str(tmp_path / "transcript.jsonl"))
        return settings, ad, res
    finally:
        import os
        for k in env:
            os.environ.pop(k, None)


def test_default_lab_behaviour_stops_on_text(tmp_path, patched):
    s, ad, res = _run(["tool:read", "text:Let me check the workspace."], tmp_path)
    assert res["finish_reason"] == "no_tool_calls" and len(ad.calls) == 2


def test_nudge_continues_then_finishes(tmp_path, patched):
    import json
    s, ad, res = _run(["tool:read", "text:Let me check the workspace.", "tool:write", "tool:finish"], tmp_path,
                      LHR_NUDGE="2")
    assert res["finish_reason"] == "finish_tool"
    env = json.loads((tmp_path / "lhr_env.json").read_text())
    assert env["nudges_used"] == 1 and env["nudges"][0]["kind"] == "continue"
    assert L.NUDGE_CONTINUE in ad.calls[2]                      # nudge is in the history the model saw
    assert res["output_tokens"] == 2 * 4                        # tokens of the nudged reply are counted


def test_nudge_budget_exhausts_then_lab_stops(tmp_path, patched):
    import json
    s, ad, res = _run(["text:a", "text:b", "text:c"], tmp_path, LHR_NUDGE="2")
    assert res["finish_reason"] == "no_tool_calls"
    assert json.loads((tmp_path / "lhr_env.json").read_text())["nudges_used"] == 2


def test_malformed_tool_call_gets_format_nudge(tmp_path, patched):
    import json
    s, ad, res = _run(["text:Let me look</parameter>\n</function>\n</tool_call>", "tool:finish"], tmp_path, LHR_NUDGE="1")
    assert json.loads((tmp_path / "lhr_env.json").read_text())["nudges"][0]["kind"] == "format"
    assert L.NUDGE_FORMAT in ad.calls[1]


def test_prompt_addendum(tmp_path, patched):
    s, ad, res = _run(["tool:finish"], tmp_path, LHR_PROMPT_ADDENDUM="1")
    assert ad.calls[0][0].startswith("SYS") and "Working autonomously" in ad.calls[0][0]


def test_classify_stop():
    assert L.classify_stop("I'll read the file now.") == "continue"
    assert L.classify_stop('{"name": "read", "arguments": {}}') == "format"
