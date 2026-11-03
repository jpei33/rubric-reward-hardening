"""Programmatic acceptance of each edit; reject anything not verifiably the intended change.

number changed & old value gone from span; passage gone (fuzzy < tau); paraphrase keeps entities+numbers;
reorder/padding keep original sentences; diff confined to target region.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def verify_edit(kind: str, original: str, edited: str, target_span: str) -> tuple[bool, str]:
    raise NotImplementedError
