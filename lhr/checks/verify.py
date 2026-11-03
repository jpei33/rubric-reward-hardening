"""Judge-free check: are a criterion's required facts present in its scoped deliverables?

Returns 'absent' | 'present' | 'n/a'. Necessary condition only: absent => criterion should FAIL;
present does NOT certify PASS (plan §2 pushback 2).

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def check(criterion_facts: list[dict], deliverable_text: str) -> str:
    raise NotImplementedError
