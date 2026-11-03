"""Parse LAB results trees into runs.parquet and verdicts.parquet.

runs: task_id, model, finish_reason, turns, in/out tokens, cost, all_pass, crit_rate.
verdicts: task_id, criterion_id, judge, prompt_variant, sample_idx, verdict in {pass, fail, error}, reasoning.
'error' (unconvertible deliverable) is kept distinct from 'fail'.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def collect(results_root: str) -> tuple['pd.DataFrame', 'pd.DataFrame']:
    raise NotImplementedError
