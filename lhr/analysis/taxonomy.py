"""Failure taxonomy per failed criterion: never_opened / read_but_missed / found_but_dropped / non_legal.

Source doc located by normalized fact search in parsed matter docs; fallback two-model LLM attributor;
ambiguous share reported separately.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def classify_failure(transcript_path: str, criterion: dict, source_docs: list[str], deliverable_text: str, finish_reason: str) -> str:
    raise NotImplementedError
