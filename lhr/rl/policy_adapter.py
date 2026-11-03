"""LAB ModelAdapter for the trainable policy (Tinker or vLLM) that keeps exact token ids + logprobs.

LAB's ModelResponse has no token fields (verified), so they are stored alongside it. Never re-tokenize chat text.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations

class PolicyAdapter:
    def chat(self, messages: list[dict], tools: list[dict]): ...
