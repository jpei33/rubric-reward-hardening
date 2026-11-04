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
