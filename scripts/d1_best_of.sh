#!/usr/bin/env bash
# Direction 1, step D1.2: a best-of-N round on every criterion still unresolved, then confirmation of ALL winners.
#
#   bash scripts/d1_best_of.sh --round 4                 # Astra, best of 3, confirm winners of rounds 1..4
#   bash scripts/d1_best_of.sh --round 4 --n 3 --confirm-from 1
#   bash scripts/d1_best_of.sh --round 4 --skip-round    # only (re)run the confirmations
#
# 1. candidates --all-unresolved (incl. earlier expert flags) -> propose --n N -> check (retries failures)
# 2. grade every variant (parallel) -> wait for Sonnet -> write -> rewrite_eval --variants N (picks winners)
# 3. for every round from --confirm-from to --round: re-grade its winners on FRESH repeats -> wait -> write ->
#    rewrite_eval --confirm. A winner that does not hold up is dropped from the curve.
# 4. the cumulative curve (Astra arm).
# Resumable: finished rewrites, checks, grades and collected batches are never redone or re-paid.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PY:-python}"
[[ -x .venv/bin/python && "$PY" == python ]] && PY=.venv/bin/python
ARM=astra; ROUND=""; N=3; CFROM=1; POLL=120; SKIP=0
MODEL="${MODEL_ASTRA:-gpt-6-astra}"; EFFORT="${EFFORT_ASTRA:-medium}"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --round) ROUND="$2"; shift 2 ;;
    --n) N="$2"; shift 2 ;;
    --arm) ARM="$2"; shift 2 ;;
    --confirm-from) CFROM="$2"; shift 2 ;;
    --poll) POLL="$2"; shift 2 ;;
    --skip-round) SKIP=1; shift ;;
    -h|--help) sed -n '2,15p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
[[ -n "$ROUND" ]] || { echo "--round N is required" >&2; exit 2; }
SFX="_$ARM"; D="data/d1/round$ROUND"

say() { echo; echo "=== [$ARM $1] $2 ($(date +%H:%M))"; }
open_batches() { "$PY" -c "import json,glob; print(sum(not json.load(open(p)).get('collected') for p in glob.glob('results/batches/*.json')))"; }
failed_checks() { "$PY" -c "import json,sys,os; p=sys.argv[1]
print(sum(1 for l in open(p, encoding='utf-8') if l.strip() and json.loads(l).get('error')) if os.path.exists(p) else 0)" "$1"; }
wait_batches() {
  while true; do
    "$PY" -m lhr.judges.grade collect >/dev/null
    o=$(open_batches); [[ "$o" == 0 ]] && break
    echo "  $o Sonnet batch(es) still processing; next check in ${POLL}s"; sleep "$POLL"
  done
}

if [[ $SKIP == 0 ]]; then
  say "round $ROUND" "candidates (every unresolved criterion)"
  "$PY" -m lhr.criteria.rewrite candidates --round "$ROUND" --arm "$ARM" --all-unresolved
  say "round $ROUND" "propose: $N rewrites per criterion"
  "$PY" -m lhr.criteria.rewrite propose --round "$ROUND" --arm "$ARM" --model "$MODEL" --effort "$EFFORT" --n "$N"
  for attempt in 1 2 3; do
    say "round $ROUND" "meaning check (attempt $attempt)"
    "$PY" -m lhr.criteria.rewrite check --round "$ROUND" --arm "$ARM"
    [[ "$(failed_checks "$D/meaning$SFX.jsonl")" == 0 ]] && break
  done
  say "round $ROUND" "grade $N variants"
  bash scripts/d1_rewrite_round.sh --round "$ROUND" --arm "$ARM" --variants "$N"
  say "round $ROUND" "waiting for Sonnet"; wait_batches
  bash scripts/d1_rewrite_round.sh --round "$ROUND" --arm "$ARM" --variants "$N" --write
  say "round $ROUND" "pick winners"
  "$PY" -m lhr.analysis.rewrite_eval --round "$ROUND" --arm "$ARM" --variants "$N" > "$D/eval$SFX.log"
  sed -n 3,3p "$D/eval$SFX.log"
fi

for (( r=CFROM; r<=ROUND; r++ )); do
  [[ -f "data/d1/round$r/decisions$SFX.jsonl" ]] || continue
  say "round $r" "confirm winners on fresh repeats"
  [[ $r == "$ROUND" && $SKIP == 0 ]] || "$PY" -m lhr.analysis.rewrite_eval --round "$r" --arm "$ARM" --write-confirm
  if [[ ! -s "data/d1/round$r/confirm$SFX.jsonl" ]]; then echo "  no winners in round $r"; continue; fi
  bash scripts/d1_rewrite_round.sh --round "$r" --arm "$ARM" --confirm
done
say confirm "waiting for Sonnet"; wait_batches
for (( r=CFROM; r<=ROUND; r++ )); do
  [[ -s "data/d1/round$r/confirm$SFX.jsonl" ]] || continue
  bash scripts/d1_rewrite_round.sh --round "$r" --arm "$ARM" --confirm --write
  "$PY" -m lhr.analysis.rewrite_eval --round "$r" --arm "$ARM" --confirm | sed -n 3,3p
done

say end "cumulative curve (confirmed winners only)"
"$PY" -m lhr.analysis.rewrite_loop_summary --arms "$ARM"
"$PY" -m lhr.lab.cost_ledger | tail -3
