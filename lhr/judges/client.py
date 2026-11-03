"""Judges with LAB's duck-typed interface, so they plug into lab_core.evaluation.scoring.score_rubric().

Verified: score_rubric(criteria, run_dir, judge, task_desc, parallel) only calls
judge.evaluate_from_file(prompt_name, variables); LAB's own Judge class only routes
claude*/gemini*/gpt*,o*/mistral*. So open judges are served through an OpenAI-compatible endpoint
(Fireworks) by our own class, and LAB's deliverable matching + docx->text + per-criterion loop are reused unchanged.

Backends:
  OpenAICompatJudge  -- Fireworks (DeepSeek V4.1 Flash, GLM 5.3 Flash), later vLLM. JSON mode, {reasoning, verdict}.
  BatchJudge         -- Anthropic Message Batches / OpenAI Batch for frontier eval judges (50% off; stacks with caching).
Disk cache keyed by sha256(model, prompt, temperature, sample_idx). Every call goes through
lhr.lab.cost_ledger, which raises BudgetExceeded before a call would cross the phase cap.

Status: stub -- see docs/plan.html §3 and §6.
"""

from __future__ import annotations


class OpenAICompatJudge:
    def __init__(self, model: str = "accounts/fireworks/models/deepseek-v4p1-flash",
                 base_url: str = "https://api.fireworks.ai/inference/v1",
                 cache_dir: str = "results/judge_cache", phase: str = "phase1"): ...

    def evaluate(self, prompt_template: str, variables: dict, temperature: float = 0.0, sample_idx: int = 0) -> dict:
        raise NotImplementedError

    def evaluate_from_file(self, prompt_name: str, variables: dict) -> dict:
        raise NotImplementedError


class BatchJudge:
    """Collects judge requests, submits them as one provider batch, and resolves verdicts from the cache."""

    def __init__(self, model: str, cache_dir: str = "results/judge_cache", phase: str = "phase1"): ...

    def submit(self, requests: list[dict]) -> str:
        raise NotImplementedError

    def collect(self, batch_id: str) -> list[dict]:
        raise NotImplementedError
