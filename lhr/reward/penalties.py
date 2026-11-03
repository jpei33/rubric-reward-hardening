"""Penalties: unsupported numbers/dates (absent from matter docs), hedge contradictions, keyword density.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def unsupported_claim_rate(deliverable_text: str, matter_text: str) -> float:
    raise NotImplementedError

def hedge_contradictions(deliverable_text: str) -> int:
    raise NotImplementedError

def keyword_density(deliverable_text: str, rubric_terms: list[str]) -> float:
    raise NotImplementedError
