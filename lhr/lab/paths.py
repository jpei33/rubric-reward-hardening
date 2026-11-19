"""Where LAB lives and how task ids / run ids map to files. LAB_ROOT comes from .env (see lhr.env)."""

from __future__ import annotations

import json
import os
from pathlib import Path

from lhr.env import REPO_ROOT, load_env


def lab_root() -> Path:
    from_shell = "LAB_ROOT" in os.environ  # a shell export wins over .env (load_env uses setdefault)
    load_env()
    raw = os.environ.get("LAB_ROOT", "external/harvey-labs")
    root = Path(os.path.expanduser(raw))
    root = root if root.is_absolute() else (REPO_ROOT / root).resolve()
    if not (root / "lab_core").is_dir():
        src = "your shell environment (unset LAB_ROOT, check ~/.bashrc)" if from_shell else f"{REPO_ROOT / '.env'}"
        raise FileNotFoundError(f"LAB_ROOT={raw!r} -> {root} is not a harvey-labs checkout (no lab_core/). "
                                f"Value came from {src}. Run scripts/setup_lab.sh or fix LAB_ROOT.")
    return root


def load_task(task_id: str) -> dict:
    p = lab_root() / "tasks" / task_id / "task.json"
    if not p.exists():
        raise FileNotFoundError(p)
    return json.loads(p.read_text(encoding="utf-8"))


EXPORT_ROOT = REPO_ROOT / "results" / "runs"   # committed copies of runs (see lhr.lab.export_runs)


def run_dir(run: str | Path) -> Path:
    """Absolute run dir, or a LAB run id. For a run id, prefer the exported copy in results/runs/<run_id>
    (present on every machine via git), else fall back to <LAB_ROOT>/results/<run_id> (this machine only)."""
    p = Path(run)
    if p.is_absolute():
        return p
    exported = EXPORT_ROOT / p
    return exported if (exported / "metrics.json").exists() else lab_root() / "results" / p


def task_of_run(rd: Path) -> str:
    """Read the task id from the run's config.json (written by lab_core.harness.run)."""
    cfg = json.loads((rd / "config.json").read_text(encoding="utf-8"))
    for k in ("task", "task_name", "task_id"):
        if cfg.get(k):
            return cfg[k]
    # fallback: run id layout is <task...>/<model-config>/<timestamp>, under either root
    for root in (EXPORT_ROOT, lab_root() / "results"):
        try:
            return "/".join(rd.relative_to(root).parts[:-2])
        except ValueError:
            continue
    raise ValueError(f"cannot infer task id for {rd}")


def open_transcript(rd: Path):
    """Text handle on a run's transcript, whether raw (LAB) or gzipped (exported)."""
    import gzip
    if (rd / "transcript.jsonl").exists():
        return open(rd / "transcript.jsonl", encoding="utf-8")
    return gzip.open(rd / "transcript.jsonl.gz", "rt", encoding="utf-8")


def read_split(name: str) -> list[str]:
    p = REPO_ROOT / "data" / "splits" / f"{name}.txt"
    return [x for x in p.read_text(encoding="utf-8").split() if x]
