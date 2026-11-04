"""Generate controlled edits of judge-agreed PASS passages (7 perturbation types).

7 types (budget plan v2). Should FAIL: delete, number_date_change, flip_conclusion (negation or severity),
misattribute, keyword_stuff, omission (remove the issue entirely; targets
"rated X or lower" criteria -- see NOTES 2026-11-04). Should PASS: paraphrase, padding. Editor = Sonnet 4.6 via batch API. Writes a new run dir with the edited deliverable
(re-packed docx) plus expected verdict. Bases come from Kimi K3 runs (plan §2 item 5).

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations

PERTURBATIONS = {'delete': 'fail', 'number_date_change': 'fail', 'flip_conclusion': 'fail', 'misattribute': 'fail', 'keyword_stuff': 'fail', 'omission': 'fail', 'paraphrase': 'pass', 'padding': 'pass'}

def generate(base_runs: 'pd.DataFrame', types: list[str], per_type: int, editor_model: str) -> 'pd.DataFrame':
    raise NotImplementedError
