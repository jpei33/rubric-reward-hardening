"""Where LAB lives and how task ids / run ids map to files. LAB_ROOT comes from .env (see lhr.env)."""

from __future__ import annotations

import json
import os
from pathlib import Path

from lhr.env import REPO_ROOT, load_env


def lab_root() -> Path:
    load_env()
    root = Path(os.environ.get("LAB_ROOT", "external/harvey-labs"))
    return root if root.is_absolute() else (REPO_ROOT / root).resolve()


def load_task(task_id: str) -> dict:
    p = lab_root() / "tasks" / task_id / "task.json"
    if not p.exists():
        raise FileNotFoundError(p)
    return json.loads(p.read_text(encoding="utf-8"))


def run_dir(run: str | Path) -> Path:
    """Accept an absolute run dir or a LAB run id (path under <LAB_ROOT>/results)."""
    p = Path(run)
    return p if p.is_absolute() else lab_root() / "results" / p


def task_of_run(rd: Path) -> str:
    """Read the task id from the run's config.json (written by lab_core.harness.run)."""
    cfg = json.loads((rd / "config.json").read_text(encoding="utf-8"))
    for k in ("task", "task_name", "task_id"):
        if cfg.get(k):
            return cfg[k]
    # fallback: run id layout is <task...>/<model-config>/<timestamp>
    rel = rd.relative_to(lab_root() / "results")
    return "/".join(rel.parts[:-2])


def read_split(name: str) -> list[str]:
    p = REPO_ROOT / "data" / "splits" / f"{name}.txt"
    return [x for x in p.read_text(encoding="utf-8").split() if x]
