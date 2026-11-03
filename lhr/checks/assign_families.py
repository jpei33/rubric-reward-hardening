"""Freeze check_train (money+date, train/dev tasks) and check_eval (other families, test tasks).

Asserts the two manifests are disjoint by fact id, task and family.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def assign(facts: 'pd.DataFrame', splits_dir: str = 'data/splits') -> None:
    raise NotImplementedError
