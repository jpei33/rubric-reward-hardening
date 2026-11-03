"""Extract checkable facts from match_criteria (money, date, pct, duration, section, party).

Keep only facts that also occur in the matter documents (grounding).

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def extract_facts(criterion: dict, matter_text: str) -> list[dict]:
    raise NotImplementedError
