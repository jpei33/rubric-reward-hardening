"""Judge-free check: are a criterion's required facts present in its scoped deliverables?

Returns 'absent' | 'present' | 'n/a'. Necessary condition only: absent => criterion should FAIL;
present does NOT certify PASS (plan §2 item 2).

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def check(criterion_facts: list[dict], deliverable_text: str) -> str:
    raise NotImplementedError
