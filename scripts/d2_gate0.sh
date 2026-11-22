#!/usr/bin/env bash
# D2 Gate 0 (docs/d2_plan.html Step 0.2): base Nemotron 3.5 Lightning via Tinker on 5 small_pool_dev tasks,
# reasoning on and off, small-policy env (prompt addendum + nudge 2, temperature 1.0) = gpt-oss-120b's "both" variant.
# Pass: tool calls parse cleanly (no reasoning text in arguments) and >= 3/5 runs write a valid deliverable in one mode.
# Cost ~ $1-3 total (Tinker sampling, ledgered under d2_smoke). Run from the repo root on the Mac.
#
#   bash scripts/d2_gate0.sh check     # offline render/parse check (no spend)
#   bash scripts/d2_gate0.sh run       # 10 runs (5 tasks x think/nothink), 256K profiles by default;
#                                      # PROFILES="tinker-nemotron-think ..." to pick others
#   bash scripts/d2_gate0.sh report    # tool-call / finish summary from lhr_env.json + metrics.json
#   bash scripts/d2_gate0.sh grade     # DeepSeek-grade the 256K runs, then compare with gpt-oss-120b / K3
set -euo pipefail
cd "$(dirname "$0")/.."
TASKS=data/d2/gate0_tasks.txt
mkdir -p data/d2
[ -f "$TASKS" ] || head -5 data/splits/small_pool_dev.txt > "$TASKS"

case "${1:-}" in
  check)
    (cd external/harvey-labs && uv run --no-sync python ../../scripts/d2_check_adapter.py) ;;
  run)
    for p in ${PROFILES:-tinker-nemotron256-think tinker-nemotron256-nothink}; do
      uv run python -m lhr.lab.run_batch --model "vllm/$p" --tasks "$TASKS" --phase d2_smoke --variant both \
        --prompt-addendum --nudge 2 --temperature 1.0 --parallel 5
    done ;;
  report)
    uv run python scripts/d2_gate0_report.py ;;
  grade)   # DeepSeek on the 256K runs (~$0.2/run, ledgered under d2_smoke), then compare with gpt-oss / K3
    for p in tinker-nemotron256-think tinker-nemotron256-nothink; do
      uv run python -m lhr.judges.grade realtime --judge deepseek-v4p1-flash \
        --runs "results/runs_d2_smoke-both_${p}.txt" --phase d2_smoke
    done
    uv run python scripts/d2_gate0_compare.py ;;
  compare)
    uv run python scripts/d2_gate0_compare.py ;;
  *) echo "usage: $0 check|run|report|grade|compare"; exit 1 ;;
esac
