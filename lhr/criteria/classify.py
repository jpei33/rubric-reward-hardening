"""Label criterion type (fact/number/date/citation/severity/recommendation/format) with two cross-family LLMs.

Keep agreed labels, report kappa, mark the rest 'ambiguous'.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def classify_criteria(index_path: str, models: tuple[str, str]) -> 'pd.DataFrame':
    raise NotImplementedError
