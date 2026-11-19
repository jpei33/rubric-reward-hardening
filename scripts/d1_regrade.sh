#!/usr/bin/env bash
# Direction 1, step D1.1: re-grade the Phase 1 K3 + gpt-oss answers several times per judge.
#
#   bash scripts/d1_regrade.sh --smoke             # 1 run, DeepSeek, s1 at T=0; prints d1 spend (~$0.15)
#   bash scripts/d1_regrade.sh --only t0           # DeepSeek + GLM realtime, s1-s3 at T=0
#   bash scripts/d1_regrade.sh --only t1           # DeepSeek + GLM realtime, s11-s15 at T=1
#   bash scripts/d1_regrade.sh --only sonnet       # Sonnet batch SUBMIT, s11-s13 at its default sampling (T=1)
#   python -m lhr.judges.grade collect             # poll Sonnet batches (minutes-hours); repeat until all collected
#   bash scripts/d1_regrade.sh --only sonnet --write   # write Sonnet's collected verdicts into score files
#   bash scripts/d1_regrade.sh --dry-run ...       # print the commands without running them
#
# Sample-index convention (score files: <run>/lhr_scores/<judge>__s<k>.json):
#   s0 = Phase 1 (T=0 for DeepSeek/GLM; T=1 for Sonnet, whose batch requests never sent a temperature)
#   s1-s3 = T=0 repeats, s11-s15 = T=1 repeats. grade.py refuses to mix temperatures in one file.
#   Sonnet 4.6 rejects a temperature parameter, so it has no T=0: its repeats are s11-s13 at the API default.
# Every call is budget-checked against configs/budget.yaml `d1` (hard cap) and logged in results/cost_ledger.jsonl.
# Re-running is safe: complete score files are skipped and every verdict is cached in results/judge_cache/.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PY:-python}"
[[ -x .venv/bin/python && "$PY" == python ]] && PY=.venv/bin/python
PHASE=d1
RUNS=(results/runs_phase1_kimi-k3.txt results/runs_phase1-both_gpt-oss-120b.txt)
T0_IDX=(1 2 3)
T1_IDX=(11 12 13 14 15)
SONNET_IDX=(11 12 13)
OPEN_JUDGES=(deepseek-v4p1-flash glm-5p3-flash)
BATCH_JUDGE=claude-sonnet-4-6

ONLY=all; WRITE=0; SMOKE=0; DRY=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --only) ONLY="$2"; shift 2 ;;
    --write) WRITE=1; shift ;;
    --smoke) SMOKE=1; shift ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) sed -n '2,19p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
[[ "$ONLY" =~ ^(all|t0|t1|sonnet)$ ]] || { echo "--only must be t0, t1, sonnet or all" >&2; exit 2; }

run() { echo "+ $*"; [[ $DRY == 1 ]] || "$@"; }
grade() { run "$PY" -m lhr.judges.grade "$@" --phase "$PHASE"; }

for f in "${RUNS[@]}"; do [[ -f "$f" ]] || { echo "missing run list $f" >&2; exit 1; }; done

if [[ $SMOKE == 1 ]]; then
  first=$(head -n 1 "${RUNS[0]}" | tr -d '\r')
  grade realtime --judge deepseek-v4p1-flash --runs "$first" --sample-idx 1 --temperature 0
  run "$PY" -m lhr.lab.cost_ledger
  echo "smoke OK: check lhr_scores/deepseek-v4p1-flash__s1.json under results/runs/$first and the d1 spend above"
  exit 0
fi

# Open judges run concurrently (one background loop per judge); each loop is sequential over runs/indices.
open_judges() {  # $1 = temperature, rest = sample indices
  local temp="$1"; shift
  local pids=()
  for j in "${OPEN_JUDGES[@]}"; do
    (
      for k in "$@"; do
        for f in "${RUNS[@]}"; do
          grade realtime --judge "$j" --runs "$f" --sample-idx "$k" --temperature "$temp"
        done
      done
    ) > "results/d1_${j}_T${temp}.log" 2>&1 &
    pids+=($!)
    echo "started $j at T=$temp (log: results/d1_${j}_T${temp}.log)"
  done
  local rc=0
  for p in "${pids[@]}"; do wait "$p" || rc=1; done
  [[ $rc == 0 ]] || { echo "an open-judge loop failed: see results/d1_*_T${temp}.log" >&2; exit 1; }
}

if [[ "$ONLY" == t0 || "$ONLY" == all ]] && [[ $WRITE == 0 ]]; then
  if [[ $DRY == 1 ]]; then
    for j in "${OPEN_JUDGES[@]}"; do for k in "${T0_IDX[@]}"; do for f in "${RUNS[@]}"; do
      grade realtime --judge "$j" --runs "$f" --sample-idx "$k" --temperature 0
    done; done; done
  else
    open_judges 0 "${T0_IDX[@]}"
  fi
fi

# Sonnet: batch only, default sampling (the API rejects a temperature), recorded as T=1.
if [[ "$ONLY" == sonnet || "$ONLY" == all ]]; then
  for k in "${SONNET_IDX[@]}"; do for f in "${RUNS[@]}"; do
    if [[ $WRITE == 1 ]]; then
      grade write --judge "$BATCH_JUDGE" --runs "$f" --sample-idx "$k" --temperature 1
    else
      grade submit --judge "$BATCH_JUDGE" --runs "$f" --sample-idx "$k" --temperature 1
    fi
  done; done
  [[ $WRITE == 1 ]] || echo "Sonnet submitted. Run 'python -m lhr.judges.grade collect' until all are collected, then: bash scripts/d1_regrade.sh --only sonnet --write"
fi

if [[ "$ONLY" == t1 || "$ONLY" == all ]] && [[ $WRITE == 0 ]]; then
  if [[ $DRY == 1 ]]; then
    for j in "${OPEN_JUDGES[@]}"; do for k in "${T1_IDX[@]}"; do for f in "${RUNS[@]}"; do
      grade realtime --judge "$j" --runs "$f" --sample-idx "$k" --temperature 1
    done; done; done
  else
    open_judges 1 "${T1_IDX[@]}"
  fi
fi

run "$PY" -m lhr.lab.cost_ledger
