#!/usr/bin/env bash
# Direction 1, step D1.2: run the rewrite loop for one rewriter arm, several rounds, unattended.
#
#   bash scripts/d1_loop.sh --arm astra --rounds 3          # rounds 1..3 (resumes: finished steps are skipped)
#   bash scripts/d1_loop.sh --arm k3 --rounds 3             # the Kimi K3 arm
#   bash scripts/d1_loop.sh --arm astra --rounds 3 --from 2 # start at round 2 (round 1 already evaluated)
#
# Each round: candidates -> propose -> check -> grade (open judges + Sonnet batch) -> poll `collect` until the
# Sonnet batches are in -> write -> rewrite_eval. Stops early when a round has no candidates left or accepts
# nothing new. Ends with the cumulative curve (lhr.analysis.rewrite_loop_summary, both arms).
# Every API call is budget-checked against configs/budget.yaml `d1`; a BudgetExceeded error stops the loop.
set -euo pipefail
cd "$(dirname "$0")/.."

PY="${PY:-python}"
[[ -x .venv/bin/python && "$PY" == python ]] && PY=.venv/bin/python
ARM=k3; ROUNDS=3; FROM=""; POLL=120
MODEL_ASTRA="${MODEL_ASTRA:-gpt-6-astra}"; EFFORT_ASTRA="${EFFORT_ASTRA:-medium}"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --arm) ARM="$2"; shift 2 ;;
    --rounds) ROUNDS="$2"; shift 2 ;;
    --from) FROM="$2"; shift 2 ;;
    --poll) POLL="$2"; shift 2 ;;
    -h|--help) sed -n '2,13p' "$0"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

if [[ "$ARM" == k3 ]]; then AFLAG=(); SFX=""; MFLAG=()
else AFLAG=(--arm "$ARM"); SFX="_$ARM"; MFLAG=(); [[ "$ARM" == astra ]] && MFLAG=(--model "$MODEL_ASTRA" --effort "$EFFORT_ASTRA"); fi

say() { echo; echo "=== [$ARM round $1] $2 ($(date +%H:%M))"; }
jcount() { "$PY" -c "import json,sys; p=sys.argv[1]; import os
rows=[json.loads(l) for l in open(p, encoding='utf-8') if l.strip()] if os.path.exists(p) else []
print(sum(1 for r in rows if eval(sys.argv[2])))" "$1" "$2"; }
open_batches() { "$PY" -c "import json,glob; print(sum(not json.load(open(p)).get('collected') for p in glob.glob('results/batches/*.json')))"; }

if [[ -z "$FROM" ]]; then  # next round without a decisions file
  FROM=1; while [[ -f "data/d1/round$FROM/decisions$SFX.jsonl" ]]; do FROM=$((FROM + 1)); done
fi

for (( r=FROM; r<=ROUNDS; r++ )); do
  D="data/d1/round$r"
  if [[ $r == 1 ]]; then
    [[ -f "$D/candidates.jsonl" ]] || { say $r candidates; "$PY" -m lhr.criteria.rewrite candidates --round 1; }
    CAND="$D/candidates.jsonl"
  else
    say $r candidates; "$PY" -m lhr.criteria.rewrite candidates --round "$r" "${AFLAG[@]}"
    CAND="$D/candidates$SFX.jsonl"; [[ -f "$CAND" ]] || CAND="$D/candidates.jsonl"
  fi
  n=$(jcount "$CAND" "not r.get('skip')")
  if [[ "$n" == 0 ]]; then echo "no criteria left to rewrite: stopping"; break; fi
  say $r "propose ($n criteria)"; "$PY" -m lhr.criteria.rewrite propose --round "$r" "${AFLAG[@]}" "${MFLAG[@]}"
  say $r check;   "$PY" -m lhr.criteria.rewrite check --round "$r" "${AFLAG[@]}"
  if [[ "$(jcount "$D/rewrites$SFX.jsonl" "not r.get('skip')")" == 0 ]]; then
    echo "every rewrite is an expert decision: nothing to grade, stopping"; break
  fi
  say $r grade;   bash scripts/d1_rewrite_round.sh --round "$r" "${AFLAG[@]}"
  say $r "waiting for Sonnet batches"
  while true; do
    "$PY" -m lhr.judges.grade collect >/dev/null
    o=$(open_batches); [[ "$o" == 0 ]] && break
    echo "  $o batch(es) still processing; next check in ${POLL}s"; sleep "$POLL"
  done
  say $r write;   bash scripts/d1_rewrite_round.sh --round "$r" "${AFLAG[@]}" --write
  say $r evaluate; "$PY" -m lhr.analysis.rewrite_eval --round "$r" "${AFLAG[@]}" > "$D/eval$SFX.log"; sed -n 3,4p "$D/eval$SFX.log"
  acc=$(jcount "$D/decisions$SFX.jsonl" "r.get('accepted')")
  res=$(jcount "$D/decisions$SFX.jsonl" "r.get('resolved')")
  rej=$(jcount "$D/decisions$SFX.jsonl" "r.get('status') == 'rejected'")
  echo "round $r: $acc accepted, $res resolved (need sign-off), $rej rejected"
  if [[ "$acc" == 0 && "$res" == 0 ]]; then echo "no gain this round: stopping"; break; fi
done

say end "cumulative curve"
"$PY" -m lhr.analysis.rewrite_loop_summary
"$PY" -m lhr.lab.cost_ledger | tail -4
