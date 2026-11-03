"""Hardened reward: quote-verified judge + programmatic gating on check_train + penalties.

Each component toggles via config for the ablation table.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def reward(run_dir: str, task: dict, cfg: dict) -> dict:
    raise NotImplementedError
