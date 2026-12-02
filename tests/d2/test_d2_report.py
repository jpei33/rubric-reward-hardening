"""lhr.analysis.d2_report: per-criterion scoring, D1 swap, direction of paired differences (no LAB, no API)."""
import pytest

from lhr.analysis import d2_report as R
from lhr.analysis.stats import paired_bootstrap_diff

J1, J2 = R.JUDGES


def _row(v1, v2, d1=None, d1_ids=()):
    return {"criteria": ["C-1", "C-2", "C-3"], "v": {J1: v1, J2: v2}, "v_d1": d1 or {}, "d1_ids": list(d1_ids)}


def test_crit_scores_average_and_d1_swap():
    r = _row({"C-1": "pass", "C-2": "fail", "C-3": "pass"}, {"C-1": "pass", "C-2": "pass", "C-3": "error"},
             d1={J1: {"C-2": "pass"}, J2: {"C-2": "pass"}}, d1_ids=["C-2"])
    assert R.crit_scores(r) == [1.0, 0.5, 1.0]                 # judge error on C-3 -> the other judge alone
    assert R.crit_scores(r, use_d1=True) == [1.0, 1.0, 1.0]    # rewritten C-2 replaces the original verdicts
    assert R.crit_scores(r, judge=J1) == [1.0, 0.0, 1.0]
    assert R.crit_scores(_row(None, {"C-1": "pass"})) is None  # a judge missing -> not scored


def test_paired_diff_direction():
    # report calls paired_bootstrap_diff(y, x) to get x - y (e.g. A - base_on)
    m, lo, hi = paired_bootstrap_diff([0.2, 0.3, 0.4], [0.5, 0.6, 0.7])
    assert m == pytest.approx(0.3) and lo > 0
