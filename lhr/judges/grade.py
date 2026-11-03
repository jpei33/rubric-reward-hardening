"""Grade (run dir, criteria subset, judge, prompt variant, n samples) -> verdict rows.

Reuses LAB's deliverable scoping + docx->text so the judge sees exactly what the official grader sees.
Prompt variants live in lhr/judges/prompts/: lab_default (copy of LAB rubric_criterion.txt), reworded, hardened_quote.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def grade(run_dir: str, criteria: list[dict], judge: str, prompt_variant: str = 'lab_default', n_samples: int = 1, temperature: float = 0.0) -> list[dict]:
    raise NotImplementedError
