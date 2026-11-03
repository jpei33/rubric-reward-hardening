"""Per-step training metrics: reward stats, zero-variance fraction, KL, logprob mismatch, length, finish mix.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def log_step(step: int, batch: dict) -> None:
    raise NotImplementedError
