"""Statistics used for every headline number.

* cluster_bootstrap_ci: resample tasks (clusters), then criteria within the resampled tasks.
  Use for criteria pass rate (criteria are correlated within a task).
* bootstrap_ci: plain bootstrap over tasks, for all-pass rate.
* paired_bootstrap_diff: difference between two systems evaluated on the same tasks.
* cohen_kappa, specific_agreement: judge agreement (report kappa, not raw agreement).
* n_for_two_proportions / power_two_proportions: sample size for detecting e.g. a 2-pt all-pass change.
"""

from __future__ import annotations

from math import sqrt

import numpy as np
from scipy.stats import norm


def bootstrap_ci(values, n_boot: int = 10_000, alpha: float = 0.05, seed: int = 0):
    v = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(v), size=(n_boot, len(v)))
    means = v[idx].mean(axis=1)
    return float(v.mean()), float(np.quantile(means, alpha / 2)), float(np.quantile(means, 1 - alpha / 2))


def cluster_bootstrap_ci(clusters, values, n_boot: int = 5_000, alpha: float = 0.05, seed: int = 0,
                         two_stage: bool = True):
    """clusters: task id per row; values: 0/1 per criterion row. Returns (mean, lo, hi) of pooled rate."""
    clusters = np.asarray(clusters)
    values = np.asarray(values, dtype=float)
    uniq, inv = np.unique(clusters, return_inverse=True)
    groups = [values[inv == k] for k in range(len(uniq))]
    rng = np.random.default_rng(seed)
    stats = np.empty(n_boot)
    for b in range(n_boot):
        pick = rng.integers(0, len(groups), size=len(groups))
        tot = cnt = 0.0
        for k in pick:
            g = groups[k]
            if two_stage:
                g = g[rng.integers(0, len(g), size=len(g))]
            tot += g.sum()
            cnt += len(g)
        stats[b] = tot / cnt
    return float(values.mean()), float(np.quantile(stats, alpha / 2)), float(np.quantile(stats, 1 - alpha / 2))


def paired_bootstrap_diff(a, b, n_boot: int = 10_000, alpha: float = 0.05, seed: int = 0):
    """a, b: per-task scores for two systems on the same tasks. Returns (mean diff b-a, lo, hi)."""
    d = np.asarray(b, dtype=float) - np.asarray(a, dtype=float)
    return bootstrap_ci(d, n_boot, alpha, seed)


def cohen_kappa(y1, y2) -> float:
    y1, y2 = np.asarray(y1), np.asarray(y2)
    labels = np.union1d(y1, y2)
    po = float(np.mean(y1 == y2))
    pe = float(sum(np.mean(y1 == l) * np.mean(y2 == l) for l in labels))
    return 1.0 if pe == 1.0 else (po - pe) / (1 - pe)


def specific_agreement(y1, y2, positive=1) -> dict:
    """Positive agreement (on pass) and negative agreement (on fail), reported separately."""
    y1, y2 = np.asarray(y1) == positive, np.asarray(y2) == positive
    a = np.sum(y1 & y2); d = np.sum(~y1 & ~y2); bc = np.sum(y1 ^ y2)
    return {
        "pos_agreement": float(2 * a / (2 * a + bc)) if (2 * a + bc) else float("nan"),
        "neg_agreement": float(2 * d / (2 * d + bc)) if (2 * d + bc) else float("nan"),
        "raw_agreement": float((a + d) / len(y1)),
    }


def power_two_proportions(p1: float, p2: float, n: int, alpha: float = 0.05, paired_rho: float = 0.0) -> float:
    """Power of a two-sided z-test for p1 vs p2 with n tasks per arm.
    paired_rho > 0 approximates the variance reduction from evaluating both arms on the same tasks."""
    var = (p1 * (1 - p1) + p2 * (1 - p2) - 2 * paired_rho * sqrt(p1 * (1 - p1) * p2 * (1 - p2))) / n
    z = abs(p2 - p1) / sqrt(var)
    za = norm.ppf(1 - alpha / 2)
    return float(norm.cdf(z - za) + norm.cdf(-z - za))


def n_for_two_proportions(p1: float, p2: float, power: float = 0.8, alpha: float = 0.05,
                          paired_rho: float = 0.0) -> int:
    za, zb = norm.ppf(1 - alpha / 2), norm.ppf(power)
    var1 = p1 * (1 - p1) + p2 * (1 - p2) - 2 * paired_rho * sqrt(p1 * (1 - p1) * p2 * (1 - p2))
    return int(np.ceil((za + zb) ** 2 * var1 / (p2 - p1) ** 2))
