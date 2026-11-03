"""Per-call API cost ledger (JSONL) priced from configs/costs.yaml.

--summary prints spend by phase and model.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def log_call(phase: str, model: str, input_tokens: int, cached_tokens: int, output_tokens: int) -> float:
    raise NotImplementedError

def summary(path: str = 'results/cost_ledger.jsonl') -> 'pd.DataFrame':
    raise NotImplementedError
