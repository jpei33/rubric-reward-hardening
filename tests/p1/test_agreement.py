import json

from lhr.analysis.agreement import load_verdicts, summarize
import pandas as pd


def _w(p, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"criteria_results": [{"id": k, "title": k, "verdict": x} for k, x in v.items()]}))


def test_agreement_tables(tmp_path):
    rd = tmp_path / "t" / "kimi-k3" / "r1"
    _w(rd / "scores_claude-sonnet-4-6.json", {"C1": "pass", "C2": "pass", "C3": "fail", "C4": "pass"})
    _w(rd / "scores_dual.json", {"C1": "pass"})                                  # ignored
    _w(rd / "lhr_scores" / "deepseek-v4p1-flash.json", {"C1": "pass", "C2": "fail", "C3": "fail", "C4": "pass"})
    df = pd.DataFrame(load_verdicts(rd))
    assert set(df["judge"]) == {"lab:claude-sonnet-4-6", "deepseek-v4p1-flash"}
    per, pairs = summarize(df)
    r = pairs.iloc[0]
    assert r["n"] == 4 and r["agree"] == 0.75
    assert {r["a_pass_b_fail"], r["a_fail_b_pass"]} == {0, 1}
