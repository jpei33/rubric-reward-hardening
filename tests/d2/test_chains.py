import gzip, json
from lhr.distill.chains import build_chains, rkld_advantages, chains_for_run


def test_chain_extends_and_resets():
    recs = [{"full": [1, 2, 3], "sample": [4, 5], "logprobs": [-0.1, -0.2], "call": 0},
            {"delta": [6], "sample": [7], "logprobs": [-0.3], "call": 1},
            {"full": [1, 2, 9], "sample": [8], "logprobs": [-0.4], "call": 2}]
    c = build_chains(recs)
    assert len(c) == 2
    assert c[0].tokens == [1, 2, 3, 4, 5, 6, 7] and c[0].sampled == [0, 0, 0, 1, 1, 0, 1]
    assert c[0].logprobs == [0, 0, 0, -0.1, -0.2, 0, -0.3] and c[0].calls == [0, 1]
    a = c[0].training_arrays()
    assert a["targets"] == [2, 3, 4, 5, 6, 7] and a["mask"] == [0, 0, 1, 1, 0, 1]
    assert a["old_logprobs"] == [0, 0, -0.1, -0.2, 0, -0.3]
    assert c[1].tokens == [1, 2, 9, 8] and c[1].n_sampled == 1


def test_missing_logprobs_flagged():
    c = build_chains([{"full": [1], "sample": [2, 3], "logprobs": None}])
    assert c[0].missing_logprobs and c[0].logprobs == [0, 0, 0]


def test_advantages_and_kl():
    adv, kl, n = rkld_advantages([-1.0, -0.5, -2.0], [-0.5, -0.5, -0.1], [1, 0, 1])
    assert adv == [-0.5, 0.0, -1.9] and n == 2 and abs(kl - 2.4) < 1e-9
    adv, _, _ = rkld_advantages([-1.0, -0.5, -2.0], [-0.5, -0.5, -0.1], [1, 0, 1], discount=0.5)
    assert abs(adv[2] + 1.9) < 1e-9 and abs(adv[0] - (-0.5 + 0.25 * -1.9)) < 1e-9 and adv[1] == 0.0


def test_chains_for_run(tmp_path):
    with gzip.open(tmp_path / "abc.jsonl.gz", "wt") as f:
        f.write(json.dumps({"full": [1], "sample": [2], "logprobs": [-1.0], "call": 0}) + "\n")
    msgs = [{"role": "system", "content": ""}, {"role": "assistant", "_lhr": {"trace": "abc", "call": 0}}]
    chains, ids = chains_for_run(msgs, tmp_path)
    assert ids == ["abc"] and chains[0].tokens == [1, 2]


def test_rubric_reward_and_group_advantages():
    from lhr.distill.chains import rubric_reward, group_advantages
    s = {"criteria_results": [{"verdict": "pass"}, {"verdict": "fail"}, {"verdict": "error"}, {"verdict": "pass"}]}
    assert abs(rubric_reward(s) - 2 / 3) < 1e-9 and rubric_reward({"criteria_results": [{"verdict": "error"}]}) is None
    assert rubric_reward({"criteria_results": [{"verdict": "error", "reasoning": "deliverable read error: x"}]}) == 0.0
    task = lambda r: r.split("|")[0]
    adv = group_advantages({"t1|a": 0.8, "t1|b": 0.4, "t2|a": 0.5, "t3|a": None, "t3|b": 0.9}, task)
    assert abs(adv["t1|a"] - 0.2) < 1e-9 and abs(adv["t1|b"] + 0.2) < 1e-9
    assert adv["t2|a"] == 0.0 and adv["t3|a"] == 0.0 and adv["t3|b"] == 0.0
