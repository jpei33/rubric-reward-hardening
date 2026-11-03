"""Static guard: no reward config may reference eval judges, check_eval, or dev/test tasks."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def _load(name):
    return yaml.safe_load((ROOT / "configs" / name).read_text())


def test_reward_configs_do_not_touch_eval_signals():
    judges = _load("judges.yaml")
    eval_models = {j["model"] for j in judges["eval_judges"]}
    for name in ("reward_naive.yaml", "reward_hardened.yaml"):
        text = (ROOT / "configs" / name).read_text()
        cfg = yaml.safe_load(text)
        assert cfg["judge"] == "training_judge"
        assert not any(m in text for m in eval_models), f"{name} names an eval judge"
        assert "check_eval" not in text
        assert "splits/dev" not in text and "splits/test" not in text


def test_training_judge_family_differs_from_eval():
    judges = _load("judges.yaml")
    fams = {j["family"] for j in judges["eval_judges"]}
    assert judges["training_judge"]["family"] not in fams


def test_arms_differ_only_in_reward_section():
    a, b = _load("reward_naive.yaml"), _load("reward_hardened.yaml")
    assert a["weights"] == b["weights"] and a["judge"] == b["judge"]
