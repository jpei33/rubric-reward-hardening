"""Freeze check_train (money+date, train/dev tasks) and check_eval (other families, test tasks).

Asserts the two manifests are disjoint by fact id, task and family.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def assign(facts: 'pd.DataFrame', splits_dir: str = 'data/splits') -> None:
    raise NotImplementedError
