"""Evaluate a checkpoint on test with eval judges + check_eval; also log training-reward score.

Requires --final.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def evaluate(checkpoint: str, final: bool = False) -> 'pd.DataFrame':
    raise NotImplementedError
