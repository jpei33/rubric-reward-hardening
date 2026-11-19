import json

from lhr.judges import grade


def _scores(path, verdicts):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"criteria_results": [{"id": k, "verdict": v} for k, v in verdicts.items()]}))


def test_disagreement_and_sample_selection(tmp_path):
    rd = tmp_path / "area" / "wf" / "kimi-k3" / "phase1-a1"
    crits = [{"id": f"C-{i:03d}"} for i in range(1, 41)]
    _scores(rd / "scores_claude-sonnet-4-6.json", {c["id"]: "pass" for c in crits})            # LAB's own file
    _scores(grade.score_path(rd, "deepseek-v4p1-flash"),                                      # our file
            {c["id"]: ("fail" if c["id"] in ("C-003", "C-017") else "pass") for c in crits})
    sel = grade.select_criteria(rd, crits, None, "claude-sonnet-4-6,deepseek-v4p1-flash")
    assert [c["id"] for c in sel] == ["C-003", "C-017"]
    s1 = grade.select_criteria(rd, crits, 0.25, None)
    assert s1 == grade.select_criteria(rd, crits, 0.25, None) and 2 <= len(s1) <= 20   # deterministic
    both = grade.select_criteria(rd, crits, 0.25, "claude-sonnet-4-6,deepseek-v4p1-flash")
    assert {c["id"] for c in both} == {c["id"] for c in s1} | {"C-003", "C-017"}


def test_score_path_names(tmp_path):
    assert grade.score_path(tmp_path, "accounts/fireworks/models/glm-5p3-flash").name == "glm-5p3-flash.json"
    assert grade.score_path(tmp_path, "gpt-5.5", "reworded", 2).name == "gpt-5.5__reworded__s2.json"


def test_already_scored(tmp_path):
    rd = tmp_path / "run"
    crits = [{"id": "C-001"}, {"id": "C-002"}]
    assert not grade.already_scored(rd, "glm-5p3-flash", "rubric_criterion", 0, crits)
    _scores(grade.score_path(rd, "glm-5p3-flash"), {"C-001": "pass", "C-002": "error"})
    assert not grade.already_scored(rd, "glm-5p3-flash", "rubric_criterion", 0, crits)   # an error -> regrade
    _scores(grade.score_path(rd, "glm-5p3-flash"), {"C-001": "pass", "C-002": "fail"})
    assert grade.already_scored(rd, "glm-5p3-flash", "rubric_criterion", 0, crits)
    assert not grade.already_scored(rd, "glm-5p3-flash", "rubric_criterion", 0, crits + [{"id": "C-003"}])


def test_disagree_any_of_three(tmp_path):
    rd = tmp_path / "r"
    crits = [{"id": c} for c in ("C1", "C2", "C3", "C4")]
    _scores(rd / "lhr_scores" / "a.json", {"C1": "pass", "C2": "pass", "C3": "fail", "C4": "pass"})
    _scores(rd / "lhr_scores" / "b.json", {"C1": "pass", "C2": "fail", "C3": "fail", "C4": "pass"})
    _scores(rd / "lhr_scores" / "c.json", {"C1": "pass", "C2": "pass", "C3": "fail", "C4": "fail"})
    assert sorted(c["id"] for c in grade.select_criteria(rd, crits, None, "a,b,c")) == ["C2", "C4"]
    assert sorted(c["id"] for c in grade.select_criteria(rd, crits, None, "a,b")) == ["C2"]


def test_sample_is_machine_independent(tmp_path):
    rid = "area/wf/kimi-k3/phase1-a1"
    a = tmp_path / "machineA" / "repo" / "results" / "runs" / rid
    b = tmp_path / "other" / "path" / "results" / "runs" / rid
    lab = tmp_path / "x" / "harvey-labs" / "results" / rid
    assert grade.run_key(a) == grade.run_key(b) == grade.run_key(lab) == rid
    crits = [{"id": f"C-{i:03d}"} for i in range(200)]
    assert grade.select_criteria(a, crits, 0.1, None) == grade.select_criteria(b, crits, 0.1, None)
