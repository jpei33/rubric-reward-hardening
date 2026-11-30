#!/usr/bin/env bash
# D2 v2 SFT (2026-11-30): self-distillation (S) + shape-matched K3 (K) + replay (KR). Settings configs/d2v2.yaml,
# code lhr/sft/v2.py (repo venv) + lhr/sft/v2_lab.py (LAB venv). New ledger phases d2v2_* (configs/budget.yaml).
# Everything writes to data/d2v2/, results/d2v2/, results/runs_d2v2_*; nothing from v1 is touched.
#
# PILOT (5 tasks; decides whether shaped K3 is worth the full run)                          ~$25, ~1.5-2.5 h
#   bash scripts/d2v2.sh prep                 # task lists + shaped teacher copies + LAB link          ($0, <1 min)
#   bash scripts/d2v2.sh self pilot           # base think x 4 samples x 5 tasks (20 runs)            (~$5, 30-50 min)
#   bash scripts/d2v2.sh shaped pilot         # K3 with the WORKING METHOD note, 5 tasks              (~$9, 15-30 min)
#   bash scripts/d2v2.sh checks pilot         # free checks + grade list                              ($0, 1 min)
#   bash scripts/d2v2.sh grade pilot          # Sonnet x1 batch on passing runs                       (~$4, submit 1 min)
#   bash scripts/d2v2.sh wait pilot [min]     # poll batches until done, write scores                 (10 min - 2 h)
#   bash scripts/d2v2.sh select pilot         # score + keep top-K per task                           ($0)
#   bash scripts/d2v2.sh build pilot          # pilot_S, pilot_K, pilot_KR, pilot_K3orig jsonl         ($0)
#   bash scripts/d2v2.sh report pilot         # turn-size table: self vs shaped vs original K3        ($0)
#   bash scripts/d2v2.sh render pilot_S pilot_K pilot_K3orig   # LAB venv checks                  ($0, 2-5 min)
#   bash scripts/d2v2.sh nll pilot_S pilot_K pilot_K3orig      # base-student NLL = learnability   (~$1, 5-10 min)
# FULL (all 39 tasks)
#   bash scripts/d2v2.sh self full            # 8 samples x 39 tasks; pilot runs are reused (skipped) (~$70, 5-8 h)
#   bash scripts/d2v2.sh shaped full          # K3 on the other 34 tasks                              (~$60, 2-3 h)
#   bash scripts/d2v2.sh checks | grade | wait | select | build   (no "pilot")                       (~$45 Sonnet)
#   bash scripts/d2v2.sh render S KR ; bash scripts/d2v2.sh train S [--dry] ; bash scripts/d2v2.sh train KR
# GATE (per trained run NAME)
#   bash scripts/d2v2.sh gate-base            # base on the 4 held-out tasks at 48K, once            (~$1, 10-15 min)
#   bash scripts/d2v2.sh probe NAME [--every k]   # forgetting probe per checkpoint                  (~$0.5/ckpt)
#   bash scripts/d2v2.sh gate-ck NAME CKPT    # that checkpoint on the 4 held-out tasks               (~$1, 10-15 min)
#   bash scripts/d2v2.sh gate NAME            # table + PASS/fail per checkpoint                      ($0)
# EVAL (only a checkpoint that passed the gate)
#   bash scripts/d2v2.sh eval NAME CKPT       # 40 small_pool_dev tasks at 48K + DeepSeek/GLM grading (~$17, 1-2 h)
#   bash scripts/d2v2.sh eval-report NAME-CKPT    # paired vs base_on (v1 48K runs)                   ($0)
# Sampling steps (self / shaped / gate-* / eval) share the podman VM: don't run two at once, and lower
# PARALLEL=2 if RKLD rollouts are running at the same time.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
CMD="${1:-}"
STUDENT=tinker-nemotron256-think
MAXTOK=49152
PAR="${PARALLEL:-4}"
SONNET=claude-sonnet-4-6
V="uv run python -m lhr.sft.v2"
G="uv run python -m lhr.judges.grade"
labpy() { (set -a; [ -f "$REPO/.env" ] && . "$REPO/.env"; set +a
           cd external/harvey-labs && uv run --no-sync python "$REPO/lhr/sft/v2_lab.py" --repo "$REPO" "$@"); }
scope() { [ "${1:-}" = pilot ] && echo pilot || echo full; }
pflag() { [ "$(scope "${1:-}")" = pilot ] && echo --pilot || true; }
tag() { [ "$(scope "${1:-}")" = pilot ] && echo _pilot || true; }
samples() { python3 -c "import yaml;c=yaml.safe_load(open('configs/d2v2.yaml'))['samples'];print(c['self_pilot' if '$1'=='pilot' else 'self'])"; }
ckpt_path() { python3 -c "import json;print(json.load(open('results/d2v2/train/$1/model.json'))['checkpoints']['$2'])"; }
student_run() {   # model label, sampler path ('' = base), tasks file, phase, variant
  LHR_TINKER_MAX_TOKENS=$MAXTOK LHR_TINKER_MODEL_PATH="$2" uv run python -m lhr.lab.run_batch --model "vllm/$1" \
    --tasks "$3" --phase "$4" --variant "$5" --prompt-addendum --nudge 2 --temperature 1.0 --parallel "$PAR" --save-messages; }
open_batches() { uv run python - <<'PY'
import json, pathlib
print(sum(1 for p in pathlib.Path("results/batches").glob("*.json")
          if (m := json.loads(p.read_text(encoding="utf-8"))).get("phase") == "d2v2_filter" and not m.get("collected")))
PY
}

case "$CMD" in
  prep)
    $V tasks; $V shape ;;
  self)
    S=$(scope "${2:-}"); L=data/d2v2/$S.txt; [ "$S" = full ] && L=data/d2v2/tasks.txt
    N=$(samples "$S")
    for k in $(seq 1 "$N"); do
      echo "== sample s$k / $N on $L"; student_run "$STUDENT" "" "$L" d2v2_self "s$k"
    done ;;
  shaped)
    S=$(scope "${2:-}"); L=data/d2v2/pilot_shaped.txt; [ "$S" = full ] && L=data/d2v2/tasks_shaped.txt
    uv run python -m lhr.lab.run_batch --model kimi-k3 --tasks "$L" --phase d2v2_shaped --save-messages --parallel "$PAR" ;;
  checks) $V checks $(pflag "${2:-}") ;;
  grade)
    L=data/d2v2/grade_runs$(tag "${2:-}").txt
    [ -s "$L" ] || { echo "empty $L: run checks first"; exit 1; }
    $G submit --judge $SONNET --runs "$L" --phase d2v2_filter --sample-idx 11 --temperature 1 --est-cache-share 0.8
    echo "next: bash scripts/d2v2.sh wait ${2:-}   (Anthropic batch: minutes to a few hours)" ;;
  wait)
    L=data/d2v2/grade_runs$(tag "${2:-}").txt
    while true; do
      $G collect | grep -v '^no open batches' || true
      n=$(open_batches); echo "$(date +%H:%M) open d2v2_filter batches: $n"
      [ "$n" = "0" ] && break; sleep $(( ${3:-10} * 60 ))
    done
    $G write --judge $SONNET --runs "$L" --phase d2v2_filter --sample-idx 11 --temperature 1
    echo "next: bash scripts/d2v2.sh select ${2:-}" ;;
  select) $V select $(pflag "${2:-}") "${@:3}" ;;
  build)  $V build $(pflag "${2:-}") ;;
  report) $V shape-report $(pflag "${2:-}") ;;
  render) shift; labpy render "$@" ;;
  nll)    shift; labpy nll "$@" ;;
  train)  shift; labpy train "$@" ;;
  probe)  shift; labpy probe "$@" ;;
  gate-base) student_run "$STUDENT" "" data/d2/holdout.txt d2v2_gate g48k ;;
  gate-ck)
    NAME="${2:?usage: gate-ck NAME CKPT}"; CK="${3:?usage: gate-ck NAME CKPT}"
    student_run "$STUDENT--d2v2$NAME-$CK" "$(ckpt_path "$NAME" "$CK")" data/d2/holdout.txt d2v2_gate g48k
    $V gate "$NAME" ;;
  gate) $V gate "${2:?usage: gate NAME}" ;;
  eval)
    NAME="${2:?usage: eval NAME CKPT}"; CK="${3:?usage: eval NAME CKPT}"
    M="$STUDENT--d2v2$NAME-$CK"
    student_run "$M" "$(ckpt_path "$NAME" "$CK")" data/splits/small_pool_dev.txt d2v2_eval both48k
    for j in deepseek-v4p1-flash glm-5p3-flash; do
      $G realtime --judge $j --runs "results/runs_d2v2_eval-both48k_$M.txt" --phase d2v2_eval
    done
    $V eval-report "$NAME-$CK" ;;
  eval-report) $V eval-report "${2:?usage: eval-report NAME-CKPT}" ;;
  *) sed -n '2,36p' "$0"; exit 1 ;;
esac
