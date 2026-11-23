#!/usr/bin/env bash
# D2 Step 3: teacher rollouts (K3 with reasoning, GPT-6 Astra), hinted tasks, unmodified LAB env, 1 run per task each.
#   bash scripts/d2_teach.sh pilot     # 5 pilot tasks x 2 teachers, then DeepSeek grading + report   (~$20-35)
#   bash scripts/d2_teach.sh full      # all of data/d2/teacher_tasks.txt (39) -- after Gate 1     (~$150-200)
#   bash scripts/d2_teach.sh report [list]
# Runs one teacher at a time (4 sandboxes in parallel; podman VM has 12 GB, each sandbox 2 GB). Already-finished runs
# are skipped, so pilot runs count toward the full run. Keeps the Mac awake; macOS notification at the end.
# --save-messages keeps the full conversation (K3's reasoning_content) in lhr_messages.jsonl.gz.
# Cost ledger: K3 at the Phase 1 cache rate; Astra with NO cached input (LAB doesn't log it) -> check OpenAI usage.
set -uo pipefail
cd "$(dirname "$0")/.."
MODE="${1:-}"
case "$MODE" in
  pilot) LIST=data/d2/teacher_pilot.txt ;;
  full)  LIST=data/d2/teacher_tasks.txt ;;
  report) uv run python -m lhr.synth.teach report "${2:-data/d2/teacher_pilot.txt}"; exit ;;
  *) echo "usage: $0 pilot|full|report [list]"; exit 1 ;;
esac
LOG="results/logs/d2_teach_${MODE}_$(date +%Y%m%d_%H%M).log"
mkdir -p results/logs
caffeinate -i -w $$ &
notify() { osascript -e "display notification \"$1\" with title \"D2 teachers\" sound name \"Glass\"" 2>/dev/null || true; }
step() { echo "$(date +%H:%M:%S) >> $*" | tee -a "$LOG"; "$@" 2>&1 | tee -a "$LOG"; }

for M in kimi-k3 gpt-6-astra; do
  step uv run python -m lhr.lab.run_batch --model "$M" --tasks "$LIST" --phase d2_teacher --save-messages --parallel 4
done
for M in kimi-k3 gpt-6-astra; do   # DeepSeek = cheap first look (the selection judge is Sonnet x2, Step 4)
  step uv run python -m lhr.judges.grade realtime --judge deepseek-v4p1-flash \
       --runs "results/runs_d2_teacher_${M}.txt" --phase d2_filter
done
step uv run python -m lhr.synth.teach report "$LIST"
echo "$(date +%H:%M:%S) ALL DONE" | tee -a "$LOG"
notify "Teacher $MODE done. Report at the end of $LOG"
