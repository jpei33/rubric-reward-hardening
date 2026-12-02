#!/usr/bin/env bash
# D2 Step 6: LoRA SFT on Tinker (plan docs/d2_plan.html Step 6; code lhr/sft/train.py; same settings for every arm).
#   bash scripts/d2_train.sh dry A|C [--lr-mult x] [--tag t]    # local: steps / tokens / lr / est. cost   ($0)
#   bash scripts/d2_train.sh train A|C [--lr-mult x] [--tag t]  # Tinker LoRA SFT -> results/d2/train/<arm>[-<tag>]/
#   bash scripts/d2_train.sh sanity A|C [tag]   # that model on the 4 held-out synthetic tasks, eval env  (~$1-3/arm)
#   (2026-11-26: v1 models = --lr-mult 0.25 --tag lr025; the first lr 6.9e-4 run degenerated on arm C)
#   bash scripts/d2_train.sh sanity-base    # untrained base (think + nothink) on the same 4 tasks: the control (~$2-4)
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
    shift 2; lab "$CMD" "$ARM" "$@" ;;
  sanity)
    [[ "$ARM" =~ ^(A|C)$ ]] || { echo "arm must be A or C"; exit 1; }
    CARD="results/d2/train/$ARM${3:+-$3}/model.json"
    [ -f "$CARD" ] || { echo "no $CARD: train arm $ARM first"; exit 1; }
    read -r MODEL SAMPLER < <(python3 -c "import json;c=json.load(open('$CARD'));print(c['eval_model'],c['sampler_path'])")
    echo "sanity: $MODEL  <- $SAMPLER"
    LHR_TINKER_MODEL_PATH="$SAMPLER" uv run python -m lhr.lab.run_batch --model "$MODEL" --tasks data/d2/holdout.txt \
      --phase d2_smoke --variant both --prompt-addendum --nudge 2 --temperature 1.0 --parallel 4 --save-messages
    uv run python scripts/d2_gate0_report.py d2_smoke-both | grep -E -- "--d2|^$|runs=" ;;
  sanity-base)
    for p in tinker-nemotron256-think tinker-nemotron256-nothink; do
      uv run python -m lhr.lab.run_batch --model "vllm/$p" --tasks data/d2/holdout.txt --phase d2_smoke --variant both \
        --prompt-addendum --nudge 2 --temperature 1.0 --parallel 4 --save-messages
    done
    uv run python scripts/d2_gate0_report.py d2_smoke-both | grep -E "d2-synth|s0|s1|^$|runs=" ;;
  report)
    uv run python scripts/d2_gate0_report.py d2_smoke-both | grep -E -- "--d2|^$|runs=" ;;
  *) sed -n '2,11p' "$0"; exit 1 ;;
esac
