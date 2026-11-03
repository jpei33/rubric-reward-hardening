"""Wrap lab_core.harness.agent_loop.run_agent as an RL episode with the same tools/prompt/skills/sandbox.

Adds turn cap + old-tool-output truncation (logged in config). Returns trajectory + run dir.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def rollout(task_id: str, policy, max_turns: int, max_context_tokens: int) -> dict:
    raise NotImplementedError
