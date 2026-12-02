#!/usr/bin/env bash
# D2 RKLD: a trained checkpoint on the 40 LAB eval tasks, same env as base_on's 48K eval (2026-11-29).
# (separate file so d2_rkld.sh is never edited while a training run is executing it)
#   bash scripts/d2_rkld_eval.sh eval <tag> [step|final]        # 40 runs, 48K per-turn cap          ~$12
#   bash scripts/d2_rkld_eval.sh eval-grade <tag> [step|final]  # export + DeepSeek/GLM + compare with base_on  ~$8
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
CMD="${1:-}"
case "$CMD" in
  eval|eval-grade)
    TAG="${2:?tag}"; S="${3:-final}"
    P=$(python3 -c "
import json
for l in open('results/d2/rkld/$TAG/checkpoints.jsonl'):
    r=json.loads(l)
    if str(r['step'])=='$S' or (str(r['step']).isdigit() and '$S'.isdigit() and int(r['step'])==int('$S')): p=r['sampler_path']
print(p)")
    MODE=$(python3 -c "import json;print(json.load(open('results/d2/rkld/$TAG/config.json'))['mode'])")
    PROF=$([ "$MODE" = think ] && echo tinker-nemotron256-think || echo tinker-nemotron256-nothink)
    M="$PROF--rkld-$TAG-$S"; L="results/runs_d2_rkld-both48k_$M.txt"
    if [ "$CMD" = eval ]; then
      echo "eval: $TAG step $S <- $P"
      LHR_TINKER_MAX_TOKENS=49152 LHR_TINKER_MODEL_PATH="$P" uv run python -m lhr.lab.run_batch --model "vllm/$M" \
        --tasks data/splits/small_pool_dev.txt --phase d2_rkld --variant both48k --prompt-addendum --nudge 2 \
        --temperature 1.0 --parallel "${PARALLEL:-4}" --save-messages
    else
      uv run python -m lhr.lab.export_runs --runs "$L"
      for j in deepseek-v4p1-flash glm-5p3-flash; do uv run python -m lhr.judges.grade realtime --judge $j --runs "$L" --phase d2_rkld; done
      uv run python lhr/distill/ultra_check.py compare --repo "$REPO" --runs "$L" --label "RKLD-$S"
    fi ;;
  *) sed -n '2,5p' "$0"; exit 1 ;;
esac
