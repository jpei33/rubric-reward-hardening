#!/usr/bin/env bash
# D2: wait for the generation batches, then run render + all Step 2 checks, unattended.
#   bash scripts/d2_wait_and_check.sh
# Leave the terminal open. Keeps the Mac awake while running (caffeinate). Checks the OpenAI batches every 5 min;
# when all are collected, resubmits any failed requests (at most 2 extra rounds), then runs render -> verify ->
# leakage -> llm_check -> fidelity. A macOS notification says when it is done or if a step failed.
# Full log: results/logs/d2_wait_<timestamp>.log
set -uo pipefail
cd "$(dirname "$0")/.."
LOG="results/logs/d2_wait_$(date +%Y%m%d_%H%M).log"
mkdir -p results/logs
caffeinate -i -w $$ &   # no sleep while this script runs
notify() { osascript -e "display notification \"$1\" with title \"D2 pipeline\" sound name \"Glass\"" 2>/dev/null || true; }
say() { echo "$(date +%H:%M:%S) $*" | tee -a "$LOG"; }
run() {
  say ">> $*"
  if ! uv run python -m "$@" 2>&1 | tee -a "$LOG"; then
    say "FAILED: $*"; notify "Failed at: $* (see $LOG)"; exit 1
  fi
}
pending() {  # number of submitted batches not yet collected
  uv run python - <<'PY'
import json, pathlib
print(sum(not json.loads(p.read_text())["collected"] for p in pathlib.Path("data/d2/gen/batches").glob("*.json")))
PY
}

say "waiting for batches (log: $LOG)"
retries=0
while true; do
  uv run python -m lhr.synth.generate collect 2>&1 | tee -a "$LOG"
  n=$(pending)
  if [ "$n" -gt 0 ]; then say "$n batch(es) still running; next check in 5 min"; sleep 300; continue; fi
  # everything collected: resubmit anything missing (failed or unparseable); stops when nothing is left to submit
  [ "$retries" -ge 2 ] && break
  before=$(ls data/d2/gen/batches/*.json | wc -l)
  for st in spec docs rubric; do uv run python -m lhr.synth.generate "$st" --batch 2>&1 | tee -a "$LOG"; done
  after=$(ls data/d2/gen/batches/*.json | wc -l)
  [ "$after" -eq "$before" ] && break
  retries=$((retries + 1)); say "resubmitted missing requests (round $retries)"; sleep 300
done
uv run python -m lhr.synth.generate status 2>&1 | tee -a "$LOG"
notify "Batches collected; running checks"

run lhr.synth.generate render
run lhr.synth.verify
run lhr.synth.leakage
run lhr.synth.llm_check run
run lhr.synth.llm_check report
run lhr.synth.fidelity discriminate
run lhr.synth.fidelity report
say "ALL DONE"
notify "Done: tasks generated and checked. Log: $LOG"
