#!/usr/bin/env bash
# D2 Step 6: LoRA SFT on Tinker (plan docs/d2_plan.html Step 6; code lhr/sft/train.py; same settings for every arm).
#   bash scripts/d2_train.sh dry A|C       # local: build datums, print steps / tokens / est. cost   ($0)
#   bash scripts/d2_train.sh train A|C     # Tinker LoRA SFT -> results/d2/train/<arm>/model.json  (~$5-7/arm)
#   bash scripts/d2_train.sh sanity A|C    # trained model on the 4 held-out synthetic tasks, eval env  (~$1-3/arm)
#   bash scripts/d2_train.sh report        # sanity summary: finish / tool calls / parse errors / docx per run
# Needs TINKER_API_KEY in .env and tinker + tinker-cookbook in LAB's venv (scripts/d2_setup_lab_venv.sh).
# Tinker spend is not in the cost ledger: note it in NOTES (the cookbook logs per-step cost in metrics.jsonl).
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
CMD="${1:-}"; ARM="${2:-}"
lab() { (set -a; [ -f "$REPO/.env" ] && . "$REPO/.env"; set +a
         cd external/harvey-labs && uv run --no-sync python "$REPO/lhr/sft/train.py" "$@" --repo "$REPO"); }
case "$CMD" in
  dry|train)
    [[ "$ARM" =~ ^(A|C)$ ]] || { echo "arm must be A or C"; exit 1; }
    lab "$CMD" "$ARM" ;;
  sanity)
    [[ "$ARM" =~ ^(A|C)$ ]] || { echo "arm must be A or C"; exit 1; }
    CARD="results/d2/train/$ARM/model.json"
    [ -f "$CARD" ] || { echo "no $CARD: train arm $ARM first"; exit 1; }
    read -r MODEL SAMPLER < <(python3 -c "import json;c=json.load(open('$CARD'));print(c['eval_model'],c['sampler_path'])")
    echo "sanity: $MODEL  <- $SAMPLER"
    LHR_TINKER_MODEL_PATH="$SAMPLER" uv run python -m lhr.lab.run_batch --model "$MODEL" --tasks data/d2/holdout.txt \
      --phase d2_smoke --variant both --prompt-addendum --nudge 2 --temperature 1.0 --parallel 4
    uv run python scripts/d2_gate0_report.py d2_smoke-both | grep -E -- "--d2|^$|runs=" ;;
  report)
    uv run python scripts/d2_gate0_report.py d2_smoke-both | grep -E -- "--d2|^$|runs=" ;;
  *) sed -n '2,9p' "$0"; exit 1 ;;
esac
