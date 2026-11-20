#!/usr/bin/env bash
# Direction 1, step D1.2: grade one round of rewritten criteria exactly the way the originals were graded.
#
#   bash scripts/d1_rewrite_round.sh --round 1                 # DeepSeek + GLM realtime; Sonnet batch SUBMIT
#   python -m lhr.judges.grade collect                         # until the Sonnet batches are collected
#   bash scripts/d1_rewrite_round.sh --round 1 --write         # write Sonnet's verdicts
#   bash scripts/d1_rewrite_round.sh --round 1 --gpt55         # optional, report-only: GPT-5.5 batch submit (~$2)
#   bash scripts/d1_rewrite_round.sh --round 1 --gpt55 --write # ... and write it after `collect`
#   bash scripts/d1_rewrite_round.sh --round 1 --dry-run       # print commands only
#   bash scripts/d1_rewrite_round.sh --round 1 --arm astra     # another rewriter arm: rewrites_astra.jsonl, tag r1astra
#   bash scripts/d1_rewrite_round.sh --round 4 --arm astra --variants 3   # best-of-3: tags r4astra_v1..v3
#   bash scripts/d1_rewrite_round.sh --round 4 --arm astra --confirm      # fresh repeats of the round's winners
#
# Inputs : data/d1/round<N>/runs[_arm].txt and rewrites[_arm].jsonl (from lhr.criteria.rewrite)
#          --confirm: confirm[_arm].jsonl (winners, written by lhr.analysis.rewrite_eval)
# Outputs: <run>/lhr_scores/<judge>__<tag>[__s<k>].json, same sampling as the "before" grades:
#   DeepSeek, GLM : s0-s3 at T=0 + s11-s15 at T=1        (confirm: s4-s7 at T=0 + s16-s20 at T=1, fresh)
#   Sonnet        : s0 at its default sampling (T=1)     (confirm: s1)
#   GPT-5.5       : s0 (report-only held-out judge)
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PY:-python}"
[[ -x .venv/bin/python && "$PY" == python ]] && PY=.venv/bin/python
PHASE=d1
OPEN_JUDGES=(deepseek-v4p1-flash glm-5p3-flash)

ROUND=""; WRITE=0; DRY=0; GPT55=0; ARM=""; VARIANTS=0; CONFIRM=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --round) ROUND="$2"; shift 2 ;;
    --arm) ARM="$2"; shift 2 ;;
    --variants) VARIANTS="$2"; shift 2 ;;
    --confirm) CONFIRM=1; shift ;;
    --write) WRITE=1; shift ;;
    --gpt55) GPT55=1; shift ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) sed -n '2,21p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
[[ -n "$ROUND" ]] || { echo "--round N is required" >&2; exit 2; }
DIR="data/d1/round$ROUND"
RUNS="$DIR/runs${ARM:+_$ARM}.txt"; [[ -f "$RUNS" ]] || RUNS="$DIR/runs.txt"   # per-arm from round 2
BASE_TAG="r$ROUND$ARM"

if [[ $CONFIRM == 1 ]]; then
  CF="$DIR/confirm${ARM:+_$ARM}.jsonl"; T0_IDX=(4 5 6 7); T1_IDX=(16 17 18 19 20); SONNET_IDX=1
  JOBS=("conf::${BASE_TAG}_conf")                    # one job: winners file, fresh sample indices
else
  CF="$DIR/rewrites${ARM:+_$ARM}.jsonl"; T0_IDX=(0 1 2 3); T1_IDX=(11 12 13 14 15); SONNET_IDX=0
  JOBS=()
  if [[ "$VARIANTS" -gt 0 ]]; then
    for (( v=1; v<=VARIANTS; v++ )); do JOBS+=("$v::${BASE_TAG}_v$v"); done
  else
    JOBS=("::$BASE_TAG")
  fi
fi
for f in "$RUNS" "$CF"; do [[ -f "$f" ]] || { echo "missing $f" >&2; exit 1; }; done

run() { echo "+ $*"; [[ $DRY == 1 ]] || "$@"; }
grade() {  # grade <variant-or-empty> <tag> <args...>
  local v="$1" tag="$2"; shift 2
  local vflag=(); [[ -n "$v" && "$v" != conf ]] && vflag=(--criteria-variant "$v")
  run "$PY" -m lhr.judges.grade "$@" --runs "$RUNS" --criteria-file "$CF" "${vflag[@]}" --tag "$tag" --phase "$PHASE"
}

if [[ $GPT55 == 1 ]]; then
  for job in "${JOBS[@]}"; do v="${job%%::*}"; tag="${job##*::}"
    if [[ $WRITE == 1 ]]; then grade "$v" "$tag" write --judge gpt-5.5 --sample-idx 0 --temperature 1
    else grade "$v" "$tag" submit --judge gpt-5.5 --sample-idx 0 --temperature 1; fi
  done
  exit 0
fi

if [[ $WRITE == 1 ]]; then
  for job in "${JOBS[@]}"; do v="${job%%::*}"; tag="${job##*::}"
    grade "$v" "$tag" write --judge claude-sonnet-4-6 --sample-idx "$SONNET_IDX" --temperature 1
  done
  run "$PY" -m lhr.lab.cost_ledger
  exit 0
fi

for job in "${JOBS[@]}"; do v="${job%%::*}"; tag="${job##*::}"
  grade "$v" "$tag" submit --judge claude-sonnet-4-6 --sample-idx "$SONNET_IDX" --temperature 1
done

mkdir -p results/d1
# Every repeat (and every variant) writes its own score files, so they all run as parallel processes
# (one request at a time per run was the bottleneck: most runs have only 1-2 rewritten criteria).
# PARALLEL_REPEATS=0 runs them one after another.
pids=()
for job in "${JOBS[@]}"; do v="${job%%::*}"; tag="${job##*::}"
  for j in "${OPEN_JUDGES[@]}"; do
    for k in "${T0_IDX[@]}" "${T1_IDX[@]}"; do
      temp=0; [[ $k -ge 11 ]] && temp=1
      log="results/d1/round${ROUND}_${tag}_${j}_s${k}.log"
      if [[ $DRY == 1 ]]; then
        grade "$v" "$tag" realtime --judge "$j" --sample-idx "$k" --temperature "$temp"
      elif [[ "${PARALLEL_REPEATS:-1}" == 0 ]]; then
        grade "$v" "$tag" realtime --judge "$j" --sample-idx "$k" --temperature "$temp" >> "$log" 2>&1
      else
        grade "$v" "$tag" realtime --judge "$j" --sample-idx "$k" --temperature "$temp" > "$log" 2>&1 &
        pids+=($!)
      fi
    done
  done
  [[ $DRY == 1 ]] || echo "started $tag: ${#OPEN_JUDGES[@]} judges x $(( ${#T0_IDX[@]} + ${#T1_IDX[@]} )) repeats in parallel (logs: results/d1/round${ROUND}_${tag}_*.log)"
done
rc=0
for p in "${pids[@]}"; do wait "$p" || rc=1; done
[[ $rc == 0 ]] || { echo "an open-judge job failed: see results/d1/round${ROUND}_*_s*.log" >&2; exit 1; }
run "$PY" -m lhr.lab.cost_ledger
echo "open judges done. Sonnet: python -m lhr.judges.grade collect (until collected), then:"
echo "  bash scripts/d1_rewrite_round.sh --round $ROUND${ARM:+ --arm $ARM}$( [[ $VARIANTS -gt 0 ]] && echo " --variants $VARIANTS")$( [[ $CONFIRM == 1 ]] && echo " --confirm") --write"
