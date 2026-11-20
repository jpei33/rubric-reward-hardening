import json

from lhr.analysis import oos
from lhr.lab import run_batch


def test_kendall_tau():
    assert oos.kendall_tau([3, 2, 1], [30, 20, 10]) == 1.0
    assert oos.kendall_tau([3, 2, 1], [10, 20, 30]) == -1.0


def test_policy_and_task_of():
    r = "a-b/task-x/kimi-k3/d1oos-a1"
    assert oos.task_of(r) == "a-b/task-x"
    assert oos.policy_of(r) == "kimi-k3 (d1oos)"
    assert oos.policy_of("a/t/gpt-oss-120b/d1oos-both-a2") == "gpt-oss-120b (d1oos-both)"


def test_winners_latest_and_failed_confirmation(tmp_path, monkeypatch):
    monkeypatch.setattr(oos, "REPO_ROOT", tmp_path)
    def w(r, rows):
        d = tmp_path / "data" / "d1" / f"round{r}"
        d.mkdir(parents=True, exist_ok=True)
        (d / "decisions_astra.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    base = {"task": "t/a", "original_match_criteria": "ORIG"}
    w(1, [{**base, "id": "C-1", "status": "rejected", "match_criteria": "x"},
          {**base, "id": "C-2", "status": "resolved", "match_criteria": "R2", "confirmed": False},
          {**base, "id": "C-3", "status": "accepted", "match_criteria": "R3"}])
    w(2, [{**base, "id": "C-1", "status": "resolved", "match_criteria": "R1"}])
    got = {x["id"]: x for x in oos.winners("astra")}
    assert set(got) == {"C-1", "C-3"}
    assert got["C-1"]["rewrite"] == "R1" and got["C-1"]["original"] == "ORIG" and got["C-1"]["round"] == 2


def test_fresh_rollout_ignores_other_phases(tmp_path):
    base = tmp_path / "task" / "kimi-k3"
    (base / "phase1-a1").mkdir(parents=True)
    (base / "phase1-a1" / "metrics.json").write_text("{}")
    assert run_batch.existing_runs("task", "kimi-k3", "d1oos", tmp_path, any_name=True)[0] is not None
    assert run_batch.existing_runs("task", "kimi-k3", "d1oos", tmp_path, any_name=False) == (None, 1)
