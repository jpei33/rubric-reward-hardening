#!/usr/bin/env bash
# D2 Step 0.2: put tinker + tinker-cookbook into LAB's own venv, so lab_launcher can load lhr/rl/policy_adapter.py
# (LAB runs with its own python and imports nothing from this repo). Pulls torch + transformers (~1-2 GB, once).
# LAB itself is not modified. If a later `uv sync` in external/harvey-labs removes them, re-run this script.
set -euo pipefail
cd "$(dirname "$0")/../external/harvey-labs"
uv pip install --python .venv/bin/python "tinker>=0.39" "tinker-cookbook"
uv run --no-sync python -c "import tinker, tinker_cookbook; print('tinker', tinker.__version__, '| cookbook ok')"
uv run python -c "import tinker_cookbook" && echo "still importable after 'uv run' (its sync kept the extra packages)"
