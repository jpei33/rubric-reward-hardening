#!/usr/bin/env bash
# D2 Step 5: build the SFT datasets (plan docs/d2_plan.html Step 5).
#   bash scripts/d2_sft.sh patch-docs   # strip leaked generator words from 5 synthetic workbooks (done 2026-11-25)
#   bash scripts/d2_sft.sh build        # selection.jsonl -> data/d2/sft/{A,C}.jsonl            (repo venv, $0)
#   bash scripts/d2_sft.sh smoke        # render + check 2 examples per arm                    (LAB venv, $0)
#   bash scripts/d2_sft.sh render       # render + check all -> data/d2/sft/render_stats.jsonl  (LAB venv, $0)
# render needs tinker-cookbook in LAB's venv: bash scripts/d2_setup_lab_venv.sh (once). No Tinker API calls.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
lab() { (cd external/harvey-labs && uv run --no-sync python "$REPO/lhr/sft/render.py" --repo "$REPO" "$@"); }
case "${1:-}" in
  patch-docs) uv run python -m lhr.sft.build_dataset patch-docs ;;
  build)      uv run python -m lhr.sft.build_dataset build ;;
  smoke)      lab --limit 2 ;;
  render)     lab ;;
  *) sed -n '2,8p' "$0"; exit 1 ;;
esac
