"""Run N tasks x model through the LAB harness, then grade with a chosen judge set.

Parallel + resumable (skips run dirs that already have scores). Tags each run with phase/split.
Refuses any task in the test split unless --final; appends every --final call to results/test_access.log.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def run_batch(task_ids: list[str], model: str, judges: list[str], phase: str, parallel: int = 4, final: bool = False) -> list[str]:
    raise NotImplementedError
