"""Evaluate a checkpoint on test with eval judges + check_eval; also log training-reward score.

Requires --final.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def evaluate(checkpoint: str, final: bool = False) -> 'pd.DataFrame':
    raise NotImplementedError
