"""Judge client + cost ledger, with fake transports (no network, no money)."""
import json
from types import SimpleNamespace as NS

import pytest

from lhr.judges.client import (
    CacheOnlyJudge,
    JudgeCache,
    OpenAICompatJudge,
    RecordingJudge,
    collect_batch,
    parse_verdict,
    provider_of,
    submit_batch,
)
from lhr.lab.cost_ledger import BudgetExceeded, Ledger, model_key

COSTS = """
deepseek-v4p1-flash: {input: 0.30, cached_input: null, output: 1.20}
claude-sonnet-4-6:   {input: 3.00, cached_input: 0.30, output: 15.00, batch_discount: 0.5}
gpt-5.5:             {input: 5.00, cached_input: 0.50, output: 30.00, batch_discount: 0.5}
"""


@pytest.fixture
def ledger(tmp_path):
    (tmp_path / "costs.yaml").write_text(COSTS)
    (tmp_path / "budget.yaml").write_text("phase1: 1.0\nphase9: 0.000001\n")
    return Ledger(tmp_path / "ledger.jsonl", tmp_path / "costs.yaml", tmp_path / "budget.yaml")


@pytest.fixture
def cache(tmp_path):
    return JudgeCache(tmp_path / "cache")


# ---------------- ledger ----------------
def test_price_math(ledger):
    # 1M in (400k cached) + 100k out on Sonnet: 0.6M*3 + 0.4M*0.3 + 0.1M*15 = 1.8+0.12+1.5
    assert ledger.price("claude-sonnet-4-6", 1_000_000, 400_000, 100_000) == pytest.approx(3.42)
    assert ledger.price("claude-sonnet-4-6", 1_000_000, 400_000, 100_000, batch=True) == pytest.approx(1.71)
    # unknown cached price -> no discount
    assert ledger.price("accounts/fireworks/models/deepseek-v4p1-flash", 1_000_000, 1_000_000, 0) == pytest.approx(0.30)


def test_cap_and_persistence(ledger, tmp_path):
    ledger.log("phase1", "gpt-5.5", 100_000, 0, 10_000)  # 0.5 + 0.3 = 0.8
    assert ledger.spent("phase1") == pytest.approx(0.8)
    with pytest.raises(BudgetExceeded):
        ledger.check("phase1", 0.3)
    ledger.check("phase1", 0.1)
    again = Ledger(tmp_path / "ledger.jsonl", tmp_path / "costs.yaml", tmp_path / "budget.yaml")
    assert again.spent("phase1") == pytest.approx(0.8)


def test_model_key():
    assert model_key("accounts/fireworks/models/glm-5p3-flash") == "glm-5p3-flash"
    assert provider_of("accounts/fireworks/models/kimi-k3") == "fireworks"
    assert provider_of("claude-sonnet-4-6") == "anthropic" and provider_of("gpt-5.5") == "openai"


def test_parse_verdict():
    assert parse_verdict('```json\n{"reasoning": "ok", "verdict": "PASS"}\n```')["verdict"] == "pass"
    assert parse_verdict('thinking... {"reasoning":"x","verdict":"fail"} done')["verdict"] == "fail"
    with pytest.raises(ValueError):
        parse_verdict('{"verdict": "maybe"}')


# ---------------- realtime judge ----------------
class FakeChat:
    def __init__(self, replies):
        self.replies, self.calls = list(replies), []
        self.chat = NS(completions=NS(create=self._create))

    def _create(self, **kw):
        self.calls.append(kw)
        content, finish = self.replies.pop(0)
        return NS(choices=[NS(message=NS(content=content), finish_reason=finish)],
                  usage=NS(prompt_tokens=6000, completion_tokens=900, prompt_tokens_details=NS(cached_tokens=0)))


def _judge(fake, ledger, cache, **kw):
    return OpenAICompatJudge("accounts/fireworks/models/deepseek-v4p1-flash", client=fake, ledger=ledger,
                             cache=cache, **kw)


def test_realtime_cache_and_ledger(ledger, cache):
    fake = FakeChat([('{"reasoning": "found it", "verdict": "pass"}', "stop")])
    j = _judge(fake, ledger, cache)
    v = {"x": "1"}
    assert j.evaluate("prompt {x}", v)["verdict"] == "pass"
    assert j.evaluate("prompt {x}", v)["verdict"] == "pass"   # cache hit
    assert len(fake.calls) == 1
    lines = ledger.path.read_text().splitlines()
    assert len(lines) == 1 and json.loads(lines[0])["model"] == "deepseek-v4p1-flash"


def test_reasoning_ran_out_retries_with_more_tokens(ledger, cache):
    fake = FakeChat([(None, "length"), ('{"reasoning": "r", "verdict": "fail"}', "stop")])
    j = _judge(fake, ledger, cache, max_tokens=1000)
    assert j.evaluate("p", {})["verdict"] == "fail"
    assert [c["max_tokens"] for c in fake.calls] == [1000, 2000]


def test_budget_blocks_before_network(ledger, cache):
    fake = FakeChat([('{"reasoning": "r", "verdict": "pass"}', "stop")])
    j = _judge(fake, ledger, cache, phase="phase9")
    with pytest.raises(BudgetExceeded):
        j.evaluate("p" * 30000, {})
    assert fake.calls == []


def test_sample_idx_and_variant_change_key(ledger, cache):
    a = _judge(FakeChat([]), ledger, cache).key_for("p")
    b = _judge(FakeChat([]), ledger, cache, sample_idx=1).key_for("p")
    assert a != b


# ---------------- LAB integration: our judges inside lab_core's own score_rubric ----------------
def _fake_run(tmp_path):
    rd = tmp_path / "run"
    (rd / "output").mkdir(parents=True)
    (rd / "output" / "memo.md").write_text("The termination fee is $45 million. Consent is required.")
    crits = [{"id": f"C-00{i}", "title": f"crit {i}", "deliverables": ["memo.md"],
              "match_criteria": f"PASS if criterion {i} holds."} for i in range(1, 4)]
    return rd, crits


def test_plugs_into_lab_score_rubric(tmp_path, ledger, cache):
    score_rubric = pytest.importorskip("lab_core.evaluation.scoring").score_rubric
    rd, crits = _fake_run(tmp_path)
    fake = FakeChat([('{"reasoning": "r", "verdict": "pass"}', "stop")] * 3)
    res = score_rubric(crits, rd, _judge(fake, ledger, cache), "Task title", 1)
    assert [c["verdict"] for c in res.criteria_results] == ["pass"] * 3 and res.score == 1.0
    prompt = fake.calls[0]["messages"][0]["content"]
    assert "$45 million" in prompt and "crit 1" in prompt and "## Criterion" in prompt  # LAB's own template


def test_batch_two_pass_through_score_rubric(tmp_path, ledger, cache):
    score_rubric = pytest.importorskip("lab_core.evaluation.scoring").score_rubric
    rd, crits = _fake_run(tmp_path)
    rec = RecordingJudge("claude-sonnet-4-6", ledger=ledger, cache=cache)
    r1 = score_rubric(crits, rd, rec, "Task title", 1)
    assert {c["verdict"] for c in r1.criteria_results} == {"pending"} and len(rec.pending) == 3
    co = CacheOnlyJudge("claude-sonnet-4-6", ledger=ledger, cache=cache)
    assert {c["verdict"] for c in score_rubric(crits, rd, co, "T", 1).criteria_results} == {"error"}
    for k in rec.pending:  # simulate a collected batch
        cache.put("claude-sonnet-4-6", k, {"reasoning": "r", "verdict": "fail"})
    assert {c["verdict"] for c in score_rubric(crits, rd, co, "Task title", 1).criteria_results} == {"fail"}


# ---------------- batch submit / collect with fake provider clients ----------------
class FakeAnthropic:
    def __init__(self, text='{"reasoning": "r", "verdict": "pass"}'):
        self.created, self.text = None, text
        outer = self
        self.messages = NS(batches=NS(
            create=lambda requests: (setattr(outer, "created", list(requests)) or NS(id="msgbatch_1")),
            retrieve=lambda bid: NS(processing_status="ended"),
            results=lambda bid: [NS(custom_id=r["custom_id"], result=NS(type="succeeded", message=NS(
                content=[NS(type="text", text=outer.text)],
                usage=NS(input_tokens=1000, cache_read_input_tokens=5000, cache_creation_input_tokens=0,
                         output_tokens=300)))) for r in outer.created]))


def test_anthropic_batch_roundtrip(tmp_path, ledger, cache):
    fake = FakeAnthropic()
    prompt = "## Task\nT\n\n## Agent's Output\nlong output\n\n## Criterion\n**c**\n\nPASS if x"
    items = {JudgeCache.key("claude-sonnet-4-6", prompt + str(i)): prompt + str(i) for i in range(2)}
    mpath = submit_batch("claude-sonnet-4-6", items, "phase1", ledger=ledger, client=fake, batch_dir=tmp_path / "b")
    req = fake.created[0]
    assert req["custom_id"] in items and len(req["custom_id"]) == 64
    blocks = req["params"]["messages"][0]["content"]
    assert blocks[0]["cache_control"] == {"type": "ephemeral"} and blocks[1]["text"].startswith("\n## Criterion")
    out = collect_batch(mpath, ledger=ledger, cache=cache, client=fake)
    assert out["ok"] == 2 and out["failed"] == 0
    assert all(cache.get("claude-sonnet-4-6", k)["verdict"] == "pass" for k in items)
    rows = [json.loads(x) for x in ledger.path.read_text().splitlines()]
    assert len(rows) == 2 and rows[0]["batch"] and rows[0]["cached_tokens"] == 5000 and rows[0]["input_tokens"] == 6000
    assert collect_batch(mpath, ledger=ledger, cache=cache, client=fake)["status"] == "collected"
    assert len(ledger.path.read_text().splitlines()) == 2  # idempotent: no double logging


class FakeOpenAI:
    def __init__(self):
        self.uploaded = None
        outer = self

        def files_create(file, purpose):
            outer.uploaded = file[1].getvalue().decode()
            return NS(id="file_in")

        def content(fid):
            lines = []
            for ln in outer.uploaded.splitlines():
                cid = json.loads(ln)["custom_id"]
                lines.append(json.dumps({"custom_id": cid, "error": None, "response": {"status_code": 200, "body": {
                    "output": [{"type": "message", "content": [
                        {"type": "output_text", "text": '{"reasoning": "r", "verdict": "fail"}'}]}],
                    "usage": {"input_tokens": 6000, "input_tokens_details": {"cached_tokens": 4000},
                              "output_tokens": 2500}}}}))
            return NS(text="\n".join(lines))

        self.files = NS(create=files_create, content=content)
        self.batches = NS(create=lambda **kw: NS(id="batch_1"),
                          retrieve=lambda bid: NS(status="completed", output_file_id="file_out"))


def test_openai_batch_roundtrip(tmp_path, ledger, cache):
    fake = FakeOpenAI()
    items = {JudgeCache.key("gpt-5.5", f"p{i}"): f"p{i}" for i in range(3)}
    mpath = submit_batch("gpt-5.5", items, "phase1", ledger=ledger, client=fake, batch_dir=tmp_path / "b",
                         reasoning_effort="low")
    line = json.loads(fake.uploaded.splitlines()[0])
    assert line["url"] == "/v1/responses" and line["body"]["reasoning"] == {"effort": "low"}
    assert line["body"]["text"]["format"]["type"] == "json_schema"
    out = collect_batch(mpath, ledger=ledger, cache=cache, client=fake)
    assert out["ok"] == 3
    usd = sum(json.loads(x)["usd"] for x in ledger.path.read_text().splitlines())
    # per item: (2000*5 + 4000*0.5 + 2500*30)/1e6 * 0.5 = 0.0435
    assert usd == pytest.approx(3 * 0.0435)


def test_batch_budget_check(tmp_path, ledger):
    items = {"k" * 64: "p" * 3_000_000}
    with pytest.raises(BudgetExceeded):
        submit_batch("gpt-5.5", items, "phase1", ledger=ledger, client=FakeOpenAI(), batch_dir=tmp_path / "b")
