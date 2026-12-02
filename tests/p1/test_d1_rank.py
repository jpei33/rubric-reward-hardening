import pandas as pd

from lhr.analysis import d1_rank


def test_swaps_counts_only_strict_pairs():
    a = pd.Series({"m1": 0.9, "m2": 0.5, "m3": 0.1})
    assert d1_rank.swaps(a, a)[1:] == (0, 3)
    b = pd.Series({"m1": 0.5, "m2": 0.9, "m3": 0.1})        # m1/m2 swap
    tau, sw, n = d1_rank.swaps(a, b)
    assert (sw, n) == (1, 3) and abs(tau - 1 / 3) < 1e-9
    c = pd.Series({"m1": 0.5, "m2": 0.5, "m3": 0.1})        # a tie is not a swap
    assert d1_rank.swaps(a, c)[1:] == (0, 2)


def test_slug():
    assert d1_rank.slug("accounts/fireworks/models/qwen3p8-max") == "qwen3p8-max"
