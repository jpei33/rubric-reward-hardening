"""False-pass / false-fail rates by judge x perturbation x criterion type, cluster-bootstrap CIs.

Tags tune vs held-out halves (split by task, frozen manifest).

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def judge_error_table(verified: 'pd.DataFrame', verdicts: 'pd.DataFrame') -> 'pd.DataFrame':
    raise NotImplementedError
