"""R_naive = w1*criteria_fraction + w3*all_pass_bonus (+ length z), single training judge, LAB prompt.

Status: stub -- see docs/plan.html §6.
"""

from __future__ import annotations


def reward(run_dir: str, task: dict, cfg: dict) -> dict:
    raise NotImplementedError
