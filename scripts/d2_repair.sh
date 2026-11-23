#!/usr/bin/env bash
# D2 Step 2.3, unattended: plan -> GPT-5.5 repair -> apply -> DeepSeek/GLM re-check of repaired tasks -> finalize.
#   bash scripts/d2_repair.sh
# Keeps the Mac awake; macOS notification when done or if a step fails. Log: results/logs/d2_repair_<timestamp>.log
# Output: data/d2/tasks_final.txt (the tasks teachers will run), data/d2/verify/dropped.json (and why).
set -uo pipefail
cd "$(dirname "$0")/.."
LOG="results/logs/d2_repair_$(date +%Y%m%d_%H%M).log"
mkdir -p results/logs
caffeinate -i -w $$ &
notify() { osascript -e "display notification \"$1\" with title \"D2 repair\" sound name \"Glass\"" 2>/dev/null || true; }
run() {
  echo "$(date +%H:%M:%S) >> $*" | tee -a "$LOG"
  if ! uv run python -m "$@" 2>&1 | tee -a "$LOG"; then notify "Failed at: $*"; exit 1; fi
}
run lhr.synth.repair plan
run lhr.synth.repair run
run lhr.synth.repair run          # second pass retries any request that failed (cached ones are skipped)
run lhr.synth.repair apply
run lhr.synth.llm_check run --round 1
run lhr.synth.llm_check run --round 1   # retry failed votes
run lhr.synth.llm_check report --round 1
run lhr.synth.repair finalize
echo "$(date +%H:%M:%S) ALL DONE" | tee -a "$LOG"
notify "Done: final task list in data/d2/tasks_final.txt"
