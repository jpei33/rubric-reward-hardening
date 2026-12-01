#!/usr/bin/env bash
# Direction 1 out-of-sample test: grade the loop's winning rewrites, in original and rewritten form, on answers the
# loop never saw. Safe to run next to round 4 (own budget phases, own score tags, own run ids).
#
#   bash scripts/d1_oos.sh tier0                    # free answers: build criteria files + unseen pilot runs, grade them
#   bash scripts/d1_oos.sh rollout k3               # 2nd K3 rollout on the 14 tasks          (~$29, 1-2 h)
#   bash scripts/d1_oos.sh rollout gptoss           # 2nd gpt-oss-120b rollout, env "both"     (~$0.40)
#   bash scripts/d1_oos.sh rollout new --pilot      # new family (default qwen3p7-plus), 1 task first
#   bash scripts/d1_oos.sh rollout new [--model accounts/fireworks/models/minimax-m3] [--env both]
#   bash scripts/d1_oos.sh grade <runs-file>        # DeepSeek+GLM realtime (both forms) + Sonnet batch submit
#   python -m lhr.judges.grade collect              # until collected
#   bash scripts/d1_oos.sh write <runs-file>        # write Sonnet's verdicts
#   bash scripts/d1_oos.sh report                   # -> results/tables/d1_oos.md
#   bash scripts/d1_oos.sh grade <runs-file> --gpt55  # held-out GPT-5.5 (OpenAI batch submit), both forms
#   bash scripts/d1_oos.sh write <runs-file> --gpt55  # ... write it after `collect`
#   FORMS="short" bash scripts/d1_oos.sh grade <runs-file>   # another criteria form: criteria_short.jsonl, tag oos_short
#   bash scripts/d1_oos.sh grade <runs-file> --t0-only        # only DeepSeek + GLM s0-s3 at T=0 (self-disagreement test)
#   add --dry-run to print commands only
#
# Sampling = the loop's: DeepSeek, GLM s0-s3 at T=0 + s11-s15 at T=1; Sonnet s0 (default sampling).
# Tags: oos_orig (original text), oos_rw (rewrite). Budget phases: d1oos (rollouts, $40), d1oos_grade ($15).
set -euo pipefail
cd "$(dirname "$0")/.."
PY="${PY:-python}"
[[ -x .venv/bin/python && "$PY" == python ]] && PY=.venv/bin/python
OPEN_JUDGES=(deepseek-v4p1-flash glm-5p3-flash)
T0_IDX=(0 1 2 3); T1_IDX=(11 12 13 14 15)
OOS=data/d1/oos
SKIP_CGROUP="${SKIP_CGROUP-cpu}"          # WSL: rootless podman lacks the cpu cgroup (NOTES 2026-11-09); SKIP_CGROUP= to disable
PAR="${PAR:-4}"                           # LAB runs in parallel per rollout
GPAR="${GPAR:-4}"
ROLL_PHASE="${ROLL_PHASE:-d1oos}"         # budget phase for rollouts (d1_rank.sh sets d1rank)
GRADE_PHASE="${GRADE_PHASE:-d1oos_grade}"                         # requests in flight per grading process (round 4 shares the Fireworks quota)

CMD="${1:-}"; shift || true
DRY=0; POS=(); WHO=""; MODEL=""; PILOT=0; ENV=""; GPT55=0; QUICK=0; T0ONLY=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY=1; shift ;;
    --model) MODEL="$2"; shift 2 ;;
    --pilot) PILOT=1; shift ;;
    --env) ENV="$2"; shift 2 ;;
    --gpt55) GPT55=1; shift ;;
    --quick) QUICK=1; shift ;;   # grade: J3 at s0 only (no T=0/T=1 repeats)
    --t0-only) T0ONLY=1; shift ;;   # grade: DeepSeek + GLM s0-s3 at T=0 only (no Sonnet, no T=1)
    -h|--help) sed -n '2,21p' "$0"; exit 0 ;;
    *) POS+=("$1"); shift ;;
  esac
done
run() { echo "+ $*"; [[ $DRY == 1 ]] || "$@"; }
skip=(); [[ -n "$SKIP_CGROUP" ]] && skip=(--skip-cgroup "$SKIP_CGROUP")

grade_form() {  # grade_form <runs> <orig|rw> <subcmd> <judge> <idx> <temp>
  run "$PY" -m lhr.judges.grade "$3" --judge "$4" --sample-idx "$5" --temperature "$6" --runs "$1" \
      --criteria-file "$OOS/criteria_$2.jsonl" --tag "oos_$2" --phase "$GRADE_PHASE" --parallel "$GPAR"
}

case "$CMD" in
  tier0)
    run "$PY" -m lhr.analysis.oos build
    run "$PY" -m lhr.analysis.oos tier0
    exec bash "$0" grade "$OOS/runs_tier0.txt" $([[ $DRY == 1 ]] && echo --dry-run)
    ;;
  rollout)
    WHO="${POS[0]:-}"
    [[ -f "$OOS/tasks.txt" ]] || run "$PY" -m lhr.analysis.oos build
    n=(); [[ $PILOT == 1 ]] && n=(--n 1)
    case "$WHO" in
      k3)     args=(--model kimi-k3 --phase "$ROLL_PHASE" --fresh); out="results/runs_${ROLL_PHASE}_kimi-k3.txt" ;;
      gptoss) args=(--model accounts/fireworks/models/gpt-oss-120b --phase "$ROLL_PHASE" --variant both --prompt-addendum
                    --nudge 2 --temperature 1.0); out="results/runs_${ROLL_PHASE}-both_gpt-oss-120b.txt" ;;
      new)    M="${MODEL:-accounts/fireworks/models/qwen3p7-plus}"; slug="${M##*/}"
              if [[ "$ENV" == both ]]; then
                args=(--model "$M" --phase "$ROLL_PHASE" --variant both --prompt-addendum --nudge 2 --temperature 1.0)
                out="results/runs_${ROLL_PHASE}-both_${slug}.txt"
              else
                args=(--model "$M" --phase "$ROLL_PHASE" --fresh); out="results/runs_${ROLL_PHASE}_${slug}.txt"
              fi ;;
      *) echo "rollout k3 | gptoss | new" >&2; exit 2 ;;
    esac
    run "$PY" -m lhr.lab.run_batch "${args[@]}" --tasks "$OOS/tasks.txt" "${n[@]}" --parallel "$PAR" "${skip[@]}"
    run "$PY" -m lhr.lab.export_runs --runs "$out"
    echo "next: bash scripts/d1_oos.sh grade $out"
    ;;
  grade)
    R="${POS[0]:?grade <runs-file>}"
    [[ -f "$OOS/criteria_orig.jsonl" ]] || run "$PY" -m lhr.analysis.oos build
    if [[ $GPT55 == 1 ]]; then   # report-only held-out judge, same settings as the loop's GPT-5.5 grades
      for f in ${FORMS:-orig rw}; do grade_form "$R" "$f" submit gpt-5.5 0 1; done
      echo "GPT-5.5: python -m lhr.judges.grade collect (until collected), then: bash scripts/d1_oos.sh write $R --gpt55"
      exit 0
    fi
    [[ $T0ONLY == 1 ]] || for f in ${FORMS:-orig rw}; do grade_form "$R" "$f" submit claude-sonnet-4-6 0 1; done
    mkdir -p results/d1
    [[ $QUICK == 1 ]] && { T0_IDX=(0); T1_IDX=(); }
    [[ $T0ONLY == 1 ]] && { T0_IDX=(0 1 2 3); T1_IDX=(); }
    for f in ${FORMS:-orig rw}; do      # one form at a time: 2 judges x 9 repeats in parallel
      pids=()
      for j in "${OPEN_JUDGES[@]}"; do
        for k in "${T0_IDX[@]}" "${T1_IDX[@]}"; do
          temp=0; [[ $k -ge 11 ]] && temp=1
          log="results/d1/oos_$(basename "$R" .txt)_${f}_${j}_s${k}.log"
          if [[ $DRY == 1 ]]; then grade_form "$R" "$f" realtime "$j" "$k" "$temp"
          else grade_form "$R" "$f" realtime "$j" "$k" "$temp" > "$log" 2>&1 & pids+=($!); fi
        done
      done
      rc=0; for p in "${pids[@]}"; do wait "$p" || rc=1; done
      [[ $rc == 0 ]] || { echo "a grading job failed: see results/d1/oos_*_${f}_*.log" >&2; exit 1; }
      echo "open judges done for oos_$f"
    done
    run "$PY" -m lhr.lab.cost_ledger
    echo "Sonnet: python -m lhr.judges.grade collect (until collected), then: bash scripts/d1_oos.sh write $R"
    ;;
  write)
    R="${POS[0]:?write <runs-file>}"
    J=claude-sonnet-4-6; [[ $GPT55 == 1 ]] && J=gpt-5.5
    for f in ${FORMS:-orig rw}; do grade_form "$R" "$f" write "$J" 0 1; done
    ;;
  report)
    files=("$OOS/runs_tier0.txt")
    for f in results/runs_d1oos*.txt; do [[ -f "$f" ]] && files+=("$f"); done
    run "$PY" -m lhr.analysis.oos report --runs "${files[@]}"
    ;;
  *) sed -n '2,19p' "$0"; exit 2 ;;
esac
