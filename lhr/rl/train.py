"""GRPO/GSPO LoRA training; identical across arms except the reward key.

Group-normalized advantages, sequence-level ratio, double-sided clip, staleness-bounded async rollouts.
The train loader refuses any dev/test task id.

Status: stub -- see docs/plan.html §5.
"""

from __future__ import annotations


def group_advantages(rewards: 'np.ndarray') -> 'np.ndarray':
    raise NotImplementedError

def train(config_path: str) -> None:
    raise NotImplementedError
