"""Unified, cached judge client over Anthropic / OpenAI / Google / OpenAI-compatible endpoints.

Needed because lab_core.evaluation.judge only routes claude/gemini/gpt/mistral (verified).
Cache key = sha256(model, prompt, temperature, sample_idx). Cacheable prefix (task + output) first so
provider prompt caching applies across criteria of one run. Every call goes to the cost ledger.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations

class JudgeClient:
    def __init__(self, model: str, endpoint: str | None = None, cache_dir: str = 'results/judge_cache'): ...
    def judge(self, prompt: str, temperature: float = 0.0, sample_idx: int = 0) -> dict:
        raise NotImplementedError
