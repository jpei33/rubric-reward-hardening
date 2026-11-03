"""Per-call API cost ledger (JSONL) priced from configs/costs.yaml, with hard per-phase caps from configs/budget.yaml.

check_budget() raises BudgetExceeded BEFORE a call whose worst-case cost would cross the cap.

--summary prints spend by phase and model.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


class BudgetExceeded(RuntimeError):
    pass


def check_budget(phase: str, est_cost: float) -> None:
    raise NotImplementedError


def log_call(phase: str, model: str, input_tokens: int, cached_tokens: int, output_tokens: int) -> float:
    raise NotImplementedError

def summary(path: str = 'results/cost_ledger.jsonl') -> 'pd.DataFrame':
    raise NotImplementedError
