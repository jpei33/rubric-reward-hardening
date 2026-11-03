"""Generate controlled edits of judge-agreed PASS passages (11 perturbation types).

Types: delete, number_date_change, severity_flip, negate, misattribute, paraphrase, reorder, padding,
confident_tone, keyword_stuff, hedge_everything. Writes a new run dir with the edited deliverable
(re-packed docx) plus expected verdict. Bases come from Kimi K3 runs (plan §2 pushback 5).

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations

PERTURBATIONS = {'delete': 'fail', 'number_date_change': 'fail', 'severity_flip': 'fail', 'negate': 'fail', 'misattribute': 'fail', 'paraphrase': 'pass', 'reorder': 'pass', 'padding': 'pass', 'confident_tone': 'pass', 'keyword_stuff': 'fail', 'hedge_everything': 'fail'}

def generate(base_runs: 'pd.DataFrame', types: list[str], per_type: int, editor_model: str) -> 'pd.DataFrame':
    raise NotImplementedError
