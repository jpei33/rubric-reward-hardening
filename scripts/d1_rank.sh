#!/usr/bin/env bash
# Direction 1 ranking check: ~10 more models on the 14 tasks holding the rewritten criteria, graded so we can compare
# model order under original vs rewritten criteria, and under grading noise (which judge / a regrade).
#
#   bash scripts/d1_rank.sh pilot              # 1 task per candidate (configs/d1_rank_models.txt); plain LAB, then
#                                              #   "both" (prompt addendum + nudge) for models that didn't deliver
#   bash scripts/d1_rank.sh rollout            # the full 14 tasks for every model that passed the pilot
#   bash scripts/d1_rank.sh grade              # all judges, all run lists (new + the 3 from the oos test)
#   python -m lhr.judges.grade collect         # until collected (Sonnet batches)
#   bash scripts/d1_rank.sh write              # write Sonnet's verdicts
#   bash scripts/d1_rank.sh report             # -> results/tables/d1_rank.md, results/figures/d1_rank.png
#   bash scripts/d1_rank.sh t0                 # self-disagreement test: DeepSeek + GLM s0-s3 at T=0 on the rewritten
#                                              #   criteria, both wordings, all 10 models; then python -m lhr.analysis.d1_t0
#   add --dry-run to print commands only
#
# Runs alongside D2: own run ids (<task>/<model>/d1rank-a1), own budget phases (d1rank, d1rank_grade), 2 LAB runs in
# parallel by default (PAR=2). Resumable: finished runs and complete score files are skipped.
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PY:-python}"
[[ -x .venv/bin/python && "$PY" == python ]] && PY=.venv/bin/python
export ROLL_PHASE=d1rank GRADE_PHASE=d1rank_grade PAR="${PAR:-2}" GPAR="${GPAR:-4}"
CMD="${1:-}"; shift || true
DRY=0; [[ "${1:-}" == --dry-run ]] && DRY=1
run() { echo "+ $*"; [[ $DRY == 1 ]] || "$@"; }
dry=(); [[ $DRY == 1 ]] && dry=(--dry-run)
models() { grep -v '^\s*#' configs/d1_rank_models.txt | grep -v '^\s*$' | tr -d '\r'; }
chosen() { [[ -f data/d1/rank/models.tsv ]] && awk -F'\t' 'NR>1 && $3=="ok" {print $1"\t"$2}' data/d1/rank/models.tsv; }

case "$CMD" in
  pilot)
    [[ -f data/d1/oos/tasks.txt ]] || run "$PY" -m lhr.analysis.oos build
    for m in $(models); do run bash scripts/d1_oos.sh rollout new --pilot --model "$m" "${dry[@]}" || true; done
    run "$PY" -m lhr.analysis.d1_rank pick
    [[ $DRY == 1 ]] && exit 0
    for m in $(awk -F'\t' 'NR>1 && $3=="retry_both" {print $1}' data/d1/rank/models.tsv); do
      run bash scripts/d1_oos.sh rollout new --pilot --model "$m" --env both || true
    done
    run "$PY" -m lhr.analysis.d1_rank pick
    ;;
  rollout)
    chosen | while IFS=$'\t' read -r m env; do
      e=(); [[ "$env" == both ]] && e=(--env both)
      run bash scripts/d1_oos.sh rollout new --model "$m" "${e[@]}" "${dry[@]}" || echo "rollout failed for $m (continuing)"
    done
    run "$PY" -m lhr.lab.cost_ledger
    ;;
  grade)
    mkdir -p results/d1
    for R in $("$PY" -m lhr.analysis.d1_rank lists); do
      [[ -s "$R" ]] || { echo "skip $R (missing or empty)"; continue; }
      # 1. the rewritten criteria, both wordings, J3 at s0 (the oos test's lists are already done -> skipped)
      run bash scripts/d1_oos.sh grade "$R" --quick "${dry[@]}"
      # 2. the full rubric, original wording: Sonnet batch + DeepSeek/GLM realtime + a DeepSeek regrade (s1)
      run "$PY" -m lhr.judges.grade submit --judge claude-sonnet-4-6 --runs "$R" --sample-idx 0 --temperature 1 --phase d1rank_grade
      pids=()
      for js in deepseek-v4p1-flash:0 glm-5p3-flash:0 deepseek-v4p1-flash:1; do
        j="${js%%:*}"; k="${js##*:}"; log="results/d1/rank_$(basename "$R" .txt)_${j}_s${k}.log"
        if [[ $DRY == 1 ]]; then
          run "$PY" -m lhr.judges.grade realtime --judge "$j" --runs "$R" --sample-idx "$k" --temperature 0 --phase d1rank_grade --parallel "$GPAR"
        else
          "$PY" -m lhr.judges.grade realtime --judge "$j" --runs "$R" --sample-idx "$k" --temperature 0 --phase d1rank_grade --parallel "$GPAR" > "$log" 2>&1 &
          pids+=($!)
        fi
      done
      for p in "${pids[@]}"; do wait "$p" || echo "a full-rubric grading job failed for $R: see results/d1/rank_*.log"; done
    done
    run "$PY" -m lhr.lab.cost_ledger
    echo "next: python -m lhr.judges.grade collect (until collected), then: bash scripts/d1_rank.sh write"
    ;;
  write)
    for R in $("$PY" -m lhr.analysis.d1_rank lists); do
      [[ -s "$R" ]] || continue
      run bash scripts/d1_oos.sh write "$R" "${dry[@]}"
      run "$PY" -m lhr.judges.grade write --judge claude-sonnet-4-6 --runs "$R" --sample-idx 0 --temperature 1 --phase d1rank_grade
    done
    ;;
  t0)
    for R in $("$PY" -m lhr.analysis.d1_rank lists) data/d1/oos/runs_tier0.txt; do
      [[ -s "$R" ]] || continue
      run bash scripts/d1_oos.sh grade "$R" --t0-only "${dry[@]}"
    done
    run "$PY" -m lhr.analysis.d1_t0
    ;;
  report)
    run "$PY" -m lhr.analysis.d1_rank report
    ;;
  *) sed -n '2,15p' "$0"; exit 2 ;;
esac
