#!/usr/bin/env bash
# D2 Step 4: filter + select teacher runs (plan docs/d2_plan.html Step 4; settings configs/d2.yaml `select`).
# Run the stages in order; each is resumable and skips work already done.
#   bash scripts/d2_select.sh scrub-sample  # scrub the note out of 2 K3 runs' reasoning; read data/d2/select/scrub_*.md
#   bash scripts/d2_select.sh scrub         # ... all 32 K3 runs (K3 rewriter, ledger phase d2_scrub, ~$5-8)
#   bash scripts/d2_select.sh checks        # 4.1/4.2 free checks                         ($0)
#   bash scripts/d2_select.sh grade         # Sonnet x2 batch submit (+ DeepSeek x1 fill-in) (~$20-25, batch)
#   bash scripts/d2_select.sh collect       # poll batches; write Sonnet score files (re-run until all written)
#   bash scripts/d2_select.sh disputes      # disputed criteria + Sonnet/DeepSeek kappa     ($0)
#   bash scripts/d2_select.sh fix           # GPT-5.5 rewrite/drop + DeepSeek guardrails    (~$2-4)
#   bash scripts/d2_select.sh regrade       # Sonnet x2 (batch) + DeepSeek on rewritten criteria only
#   bash scripts/d2_select.sh recollect     # poll batches; write r1 score files
#   bash scripts/d2_select.sh select [thr]  # threshold + keep/drop -> data/d2/selection.jsonl   ($0)
#   bash scripts/d2_select.sh report        # print the tables again
set -euo pipefail
cd "$(dirname "$0")/.."
STAGE="${1:-}"
RUNS=data/d2/select/runs.txt
FIX=data/d2/select/criteria_r1.jsonl
SONNET=claude-sonnet-4-6
DS=deepseek-v4p1-flash
PH=d2_filter
G="uv run python -m lhr.judges.grade"
S="uv run python -m lhr.sft.select"

case "$STAGE" in
  scrub-sample)
    for t in s01v1 s23v2; do uv run python -m lhr.sft.scrub run --task $t; uv run python -m lhr.sft.scrub show $t; done ;;
  scrub)    uv run python -m lhr.sft.scrub run; uv run python -m lhr.sft.scrub status ;;
  checks)   $S runs; $S checks ;;
  grade)
    $S runs
    # --est-cache-share: budget estimate only (past Sonnet batches cached 84% of input; real cost ~$13/sample)
    for k in 11 12; do $G submit --judge $SONNET --runs $RUNS --phase $PH --sample-idx $k --temperature 1 --est-cache-share 0.8; done
    $G realtime --judge $DS --runs $RUNS --phase $PH          # already done by d2_teach.sh: skips complete files
    echo "next: bash scripts/d2_select.sh collect   (Anthropic batches: minutes to a few hours)" ;;
  collect)
    $G collect
    for k in 11 12; do $G write --judge $SONNET --runs $RUNS --phase $PH --sample-idx $k --temperature 1; done ;;
  disputes) $S disputes ;;
  fix)
    uv run python -m lhr.synth.fix_criteria propose
    uv run python -m lhr.synth.fix_criteria check ;;
  regrade)
    [ -s "$FIX" ] || { echo "no $FIX (nothing disputed, or run fix first)"; exit 0; }
    for k in 11 12; do
      $G submit --judge $SONNET --runs $RUNS --phase $PH --sample-idx $k --temperature 1 --est-cache-share 0.8 \
         --criteria-file $FIX --tag r1
    done
    $G realtime --judge $DS --runs $RUNS --phase $PH --criteria-file $FIX --tag r1
    echo "next: bash scripts/d2_select.sh recollect" ;;
  recollect)
    $G collect
    for k in 11 12; do
      $G write --judge $SONNET --runs $RUNS --phase $PH --sample-idx $k --temperature 1 --criteria-file $FIX --tag r1
    done ;;
  select)   if [ -n "${2:-}" ]; then $S select --threshold "$2"; else $S select; fi ;;
  report)   $S report ;;
  *) sed -n '2,15p' "$0"; exit 1 ;;
esac
