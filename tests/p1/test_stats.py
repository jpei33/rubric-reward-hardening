import numpy as np
import pytest

from lhr.analysis.stats import (bootstrap_ci, cluster_bootstrap_ci, cohen_kappa, n_for_two_proportions,
                                power_two_proportions, specific_agreement)


def test_kappa_matches_sklearn():
    sk = pytest.importorskip("sklearn.metrics")
    rng = np.random.default_rng(0)
    a = rng.integers(0, 2, 500); b = np.where(rng.random(500) < 0.8, a, 1 - a)
    assert cohen_kappa(a, b) == pytest.approx(sk.cohen_kappa_score(a, b))


def test_kappa_vs_raw_agreement_on_skewed_labels():
    # 95% pass, judges agree mostly by chance: raw agreement high, kappa ~0
    rng = np.random.default_rng(1)
    a = (rng.random(4000) < 0.95).astype(int); b = (rng.random(4000) < 0.95).astype(int)
    sa = specific_agreement(a, b)
    assert sa["raw_agreement"] > 0.88 and abs(cohen_kappa(a, b)) < 0.05 and sa["neg_agreement"] < 0.15


def test_bootstrap_coverage():
    rng = np.random.default_rng(2)
    hits = 0
    for i in range(200):
        x = rng.binomial(1, 0.3, 150)
        _, lo, hi = bootstrap_ci(x, n_boot=1000, seed=i)
        hits += lo <= 0.3 <= hi
    assert 0.90 <= hits / 200 <= 0.99


def test_cluster_ci_wider_than_naive_when_correlated():
    rng = np.random.default_rng(3)
    clusters, vals = [], []
    for t in range(60):
        p = rng.beta(2, 2)  # task-level difficulty -> within-task correlation
        n = 20
        clusters += [t] * n; vals += list(rng.binomial(1, p, n))
    _, lo_c, hi_c = cluster_bootstrap_ci(clusters, vals, n_boot=1000)
    _, lo_n, hi_n = bootstrap_ci(vals, n_boot=1000)
    assert (hi_c - lo_c) > 1.5 * (hi_n - lo_n)


def test_power_closed_form():
    n = n_for_two_proportions(0.10, 0.12, power=0.8)
    assert 3500 < n < 4200  # textbook: ~3,840 per arm for 10% vs 12%
    assert power_two_proportions(0.10, 0.12, n) == pytest.approx(0.8, abs=0.01)
    assert n_for_two_proportions(0.10, 0.12, paired_rho=0.6) < n
