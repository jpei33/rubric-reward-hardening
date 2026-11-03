"""Load the repo-root .env into os.environ (existing variables win, same rule as LAB's own loader).

Call load_env() at the top of every entry point that hits an API or LAB. Subprocesses that run
lab_core (harness/run_eval) inherit these variables, so LAB sees the same keys without its own .env.
"""

from __future__ import annotations

import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "phase0": ["FIREWORKS_API_KEY", "ANTHROPIC_API_KEY", "OPENAI_API_KEY"],
    "phase1": ["FIREWORKS_API_KEY", "ANTHROPIC_API_KEY", "OPENAI_API_KEY"],
}


def load_env(path: Path | None = None) -> dict[str, str]:
    path = path or REPO_ROOT / ".env"
    loaded = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key, value = key.strip(), value.strip().strip('"').strip("'")
            if value:
                os.environ.setdefault(key, value)
                loaded[key] = value
    if "LAB_ROOT" in os.environ and not Path(os.environ["LAB_ROOT"]).is_absolute():
        os.environ["LAB_ROOT"] = str((REPO_ROOT / os.environ["LAB_ROOT"]).resolve())
    return loaded


def missing_keys(phase: str = "phase1") -> list[str]:
    return [k for k in REQUIRED.get(phase, []) if not os.environ.get(k)]


if __name__ == "__main__":
    load_env()
    miss = missing_keys("phase1")
    print("all keys set" if not miss else f"missing: {', '.join(miss)}")
