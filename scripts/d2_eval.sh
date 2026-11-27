#!/usr/bin/env bash
# D2 Step 7: the 4 v1 models on real LAB (40 small_pool_dev tasks), graded by DeepSeek + GLM (plan Step 7).
#   bash scripts/d2_eval.sh run [base_on|base_off|A|C ...]   # LAB runs, eval env, 1 rollout/task (default: all 4)
#   bash scripts/d2_eval.sh export                           # copy runs into results/runs (before grading)
#   bash scripts/d2_eval.sh grade                            # DeepSeek + GLM on LAB's criteria (+ D1 rewrites, tag d1)
#   bash scripts/d2_eval.sh rematch                          # regrade runs that need LAB's LLM file match (2026-11-27)
#   bash scripts/d2_eval.sh report                           # -> results/tables/d2_eval.md
#   bash scripts/d2_eval.sh status                           # runs done per model
# Ledger phase d2_eval (cap $130): Tinker sampling (ledger estimate, no cache assumed) + judge calls.
# Same env for every model: prompt addendum + nudge 2, temperature 1.0 (as Gate 0 and the sanity runs).
# MAXTOK = per-turn generation cap (LHR_TINKER_MAX_TOKENS). Default 16384 -> variant "both" (first eval, 2026-11-26);
# MAXTOK=49152 -> variant "both48k" (2026-11-27: A's long memo turns were cut off at 16K). Every stage below follows it:
#   MAXTOK=49152 bash scripts/d2_eval.sh run | export | grade | rematch | report
set -euo pipefail
cd "$(dirname "$0")/.."
TASKS=data/splits/small_pool_dev.txt
PH=d2_eval
MAXTOK="${MAXTOK:-16384}"
VAR=$([ "$MAXTOK" = "16384" ] && echo both || echo "both$((MAXTOK / 1024))k")
export D2_EVAL_VARIANT="$VAR"
D1=data/d2/eval/criteria_d1.jsonl
declare -A MODEL=( [base_on]=tinker-nemotron256-think [base_off]=tinker-nemotron256-nothink
                   [A]=tinker-nemotron256-think--d2A-lr025 [C]=tinker-nemotron256-nothink--d2C-lr025 )
declare -A CARD=( [A]=results/d2/train/A-lr025/model.json [C]=results/d2/train/C-lr025/model.json )
ORDER=(base_off base_on C A)
list() { echo "results/runs_${PH}-${VAR}_${MODEL[$1]}.txt"; }

run_model() {
  local k="$1" path=""
  [ -n "${MODEL[$k]:-}" ] || { echo "unknown model $k (base_on base_off A C)"; exit 1; }
  if [ -n "${CARD[$k]:-}" ]; then
    path=$(python3 -c "import json;print(json.load(open('${CARD[$k]}'))['sampler_path'])")
  fi
  echo "== $k: vllm/${MODEL[$k]} ${path:+<- $path} | max_tokens/turn $MAXTOK (variant $VAR)"
  LHR_TINKER_MAX_TOKENS="$MAXTOK" LHR_TINKER_MODEL_PATH="$path" uv run python -m lhr.lab.run_batch \
    --model "vllm/${MODEL[$k]}" --tasks "$TASKS" --phase $PH --variant "$VAR" --prompt-addendum --nudge 2 \
    --temperature 1.0 --parallel "${PARALLEL:-4}" --save-messages
}

case "${1:-}" in
  run)
    shift; ks=("$@"); [ ${#ks[@]} -eq 0 ] && ks=("${ORDER[@]}")
    for k in "${ks[@]}"; do run_model "$k"; done ;;
  export)
    for k in "${ORDER[@]}"; do [ -f "$(list $k)" ] && uv run python -m lhr.lab.export_runs --runs "$(list $k)"; done ;;
  grade)
    [ -f "$D1" ] || uv run python -m lhr.analysis.d2_report d1-criteria
    for k in "${ORDER[@]}"; do
      L=$(list $k); [ -f "$L" ] || { echo "skip $k (not run)"; continue; }
      for j in deepseek-v4p1-flash glm-5p3-flash; do
        uv run python -m lhr.judges.grade realtime --judge $j --runs "$L" --phase $PH
        uv run python -m lhr.judges.grade realtime --judge $j --runs "$L" --phase $PH --criteria-file "$D1" --tag d1
      done
    done ;;
  rematch)   # LAB's LLM deliverable match used to fail (Sonnet 4.6 rejects temperature); grade.py now patches it
    uv run python -m lhr.analysis.d2_report affected
    R=data/d2/eval/rematch_runs$([ "$VAR" = both ] || echo "_$VAR").txt
    if [ -s "$R" ]; then
      for j in deepseek-v4p1-flash glm-5p3-flash; do
        uv run python -m lhr.judges.grade realtime --judge $j --runs "$R" --phase $PH --force
        uv run python -m lhr.judges.grade realtime --judge $j --runs "$R" --phase $PH --criteria-file "$D1" --tag d1 --force
      done
    fi
    uv run python -m lhr.analysis.d2_report report ;;
  report) uv run python -m lhr.analysis.d2_report report ;;
  status)
    for k in "${ORDER[@]}"; do L=$(list $k); printf "%-9s %s\n" "$k" "$([ -f "$L" ] && wc -l < "$L" || echo 0) / 40 runs"; done ;;
  *) sed -n '2,10p' "$0"; exit 1 ;;
esac
