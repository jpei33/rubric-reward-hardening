import json

import pytest

from lhr.analysis import self_agreement as sa

TASK = "area/wf"


def _write(root, run, judge, k, verdicts, temperature="absent"):
    name = judge + (f"__s{k}" if k else "")
    p = root / run / "lhr_scores" / f"{name}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    d = {"criteria_results": [{"id": c, "verdict": v} for c, v in verdicts.items()]}
    if temperature != "absent":
        d["meta"] = {"temperature": temperature}
    p.write_text(json.dumps(d))


@pytest.fixture
def tree(tmp_path):
    k3, oss = f"{TASK}/kimi-k3/r1", f"{TASK}/gpt-oss-120b/r1"
    j = "deepseek-v4p1-flash"
    # legacy s0 (no meta) = T0 for a Fireworks judge
    for run in (k3, oss):
        _write(tmp_path, run, j, 0, {"C1": "pass", "C2": "pass", "C3": "fail"})
        for k in (1, 2, 3):  # T0 repeats: perfectly stable
            _write(tmp_path, run, j, k, {"C1": "pass", "C2": "pass", "C3": "fail"}, 0.0)
    # T1: C2 flips on both answers (flagged), C3 flips on one answer only (borderline, not flagged)
    t1 = {
        k3: [("pass", "pass", "fail"), ("pass", "fail", "fail"), ("pass", "pass", "pass"), ("pass", "fail", "fail")],
        oss: [("pass", "pass", "fail"), ("pass", "fail", "fail"), ("pass", "pass", "fail"), ("pass", "pass", "fail")],
    }
    for run, seq in t1.items():
        for k, (a, b, c) in zip((11, 12, 13, 14), seq):
            _write(tmp_path, run, j, k, {"C1": a, "C2": b, "C3": c}, 1.0)
    # Sonnet legacy s0 (batch never sent temperature -> T1) plus T0 repeats
    for run in (k3, oss):
        _write(tmp_path, run, "claude-sonnet-4-6", 0, {"C1": "pass", "C2": "fail", "C3": "fail"})
        _write(tmp_path, run, "claude-sonnet-4-6", 1, {"C1": "pass", "C2": "pass", "C3": "fail"}, 0.0)
    return tmp_path, [k3, oss]


def _all(tree):
    root, runs = tree
    df = sa.load_gradings(runs, ["deepseek-v4p1-flash", "claude-sonnet-4-6"], [0, 1, 2, 3, 11, 12, 13, 14], root)
    df, notes = sa.assign_condition(df, [0, 1, 2, 3], [11, 12, 13, 14])
    pairs = sa.pair_table(df)
    return df, notes, pairs, sa.criterion_table(pairs)


def test_legacy_temperatures(tree):
    df, notes, _, _ = _all(tree)
    s0 = df[df.sample_idx == 0].groupby("judge").temperature.first()
    assert s0["deepseek-v4p1-flash"] == 0.0 and s0["claude-sonnet-4-6"] == 1.0
    assert any("claude-sonnet-4-6 s0" in n and "T=1" in n for n in notes)


def test_flip_rates_and_flags(tree):
    _, _, pairs, crit = _all(tree)
    ds = pairs[pairs.judge == "deepseek-v4p1-flash"]
    assert ds[ds.cond == "T0"].unstable.sum() == 0
    t1 = ds[ds.cond == "T1"].set_index(["policy", "criterion"])
    assert t1.loc[("kimi-k3", "C2"), "flip_rate"] == 0.5          # 2 pass / 2 fail -> tie
    assert t1.loc[("gpt-oss-120b", "C2"), "flip_rate"] == 0.25
    assert t1.loc[("kimi-k3", "C3"), "unstable"] == 1 and t1.loc[("gpt-oss-120b", "C3"), "unstable"] == 0
    c = crit[(crit.judge == "deepseek-v4p1-flash") & (crit.cond == "T1")].set_index("criterion")
    assert c.loc["C2", "flagged"] == 1 and c.loc["C3", "flagged"] == 0 and c.loc["C1", "flagged"] == 0
    # Sonnet: one grading per condition -> no pairs
    assert pairs[pairs.judge == "claude-sonnet-4-6"].empty


def test_run_metrics_and_render(tree):
    df, notes, pairs, crit = _all(tree)
    runs = sa.run_table(df, pairs)
    r0 = runs[(runs.cond == "T0") & (runs.judge == "deepseek-v4p1-flash")]
    assert (r0.exact_repro == 1).all() and (r0.ceiling == 1).all()
    r1 = runs[(runs.cond == "T1") & (runs.policy == "kimi-k3")].iloc[0]
    assert r1.exact_repro < 1 and 0 < r1.ceiling < 1
    summary = sa.summary_table(pairs, crit, runs)
    md = sa.render(summary, crit, pairs, ["| x | | | | |"], notes, 2)
    assert "GO." in md and "95% upper bound" in md   # T0 has zero flips -> bound printed


def test_zero_flip_bound():
    assert abs(sa.zero_flip_bound(36) - 0.0799) < 0.001


def test_task_and_policy():
    assert sa.task_and_policy("a/b/scenario-01/kimi-k3/phase1-a1") == ("a/b/scenario-01", "kimi-k3")


def test_already_scored_refuses_temperature_collision(tmp_path):
    from lhr.judges.grade import already_scored, score_path
    rd = tmp_path / "run"
    p = score_path(rd, "deepseek-v4p1-flash", "rubric_criterion", 1)
    p.parent.mkdir(parents=True)
    p.write_text(json.dumps({"criteria_results": [{"id": "C1", "verdict": "pass"}], "meta": {"temperature": 0.0}}))
    crits = [{"id": "C1"}]
    assert already_scored(rd, "deepseek-v4p1-flash", "rubric_criterion", 1, crits, 0.0)
    with pytest.raises(SystemExit, match="temperature"):
        already_scored(rd, "deepseek-v4p1-flash", "rubric_criterion", 1, crits, 1.0)


def test_anthropic_batch_sends_temperature():
    from lhr.judges.client import _anthropic_request
    assert _anthropic_request("k", "claude-sonnet-4-6", "p", 100, 0.0)["params"]["temperature"] == 0.0
    assert "temperature" not in _anthropic_request("k", "claude-sonnet-4-6", "p", 100)["params"]


def test_validation_and_plot(tree, tmp_path):
    df, notes, pairs, crit = _all(tree)
    lines = sa.validation(pairs, df)
    assert lines and lines[0].startswith("| Phase 1 panel split")
    assert any("skipped" in l or "risk pattern" in l for l in lines)
    summary = sa.summary_table(pairs, crit, sa.run_table(df, pairs))
    sa.plot(summary, tmp_path / "f.png")
    assert (tmp_path / "f.png").stat().st_size > 1000
