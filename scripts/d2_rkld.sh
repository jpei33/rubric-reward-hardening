#!/usr/bin/env bash
# D2 on-policy distillation (RKLD) from Nemotron 3 Ultra into the Nemotron 3.5 Lightning student (2026-11-28).
# Feasibility first (is Ultra a usable teacher?), then a 1-step smoke test, then training:
#   bash scripts/d2_rkld.sh tokenizer        # same tokenizer + chat template as the student? (must be "usable True")  $0
#   bash scripts/d2_rkld.sh signal [n]       # Ultra's per-token reverse KL on base's good runs vs A/C collapsed turns  ~$4
#   bash scripts/d2_rkld.sh ultra-run [N]    # Ultra as a LAB agent on the first N (10) eval tasks, 48K cap          ~$25
#   bash scripts/d2_rkld.sh ultra-grade      # export + DeepSeek/GLM grading of those runs                           ~$3
#   bash scripts/d2_rkld.sh compare          # Ultra vs base_on on the same tasks
#   bash scripts/d2_rkld.sh smoke            # RKLD, 1 step x 2 tasks x 1 rollout: checks traces, chains, update      ~$3
#   bash scripts/d2_rkld.sh train [args]     # RKLD (default 20 steps x 4 tasks x 2 rollouts, tag v1; see --help)  ~$5-8/step
#   bash scripts/d2_rkld.sh sanity <tag> [step|final]   # that checkpoint on the 4 held-out tasks (16K cap)           ~$1-3
#   bash scripts/d2_rkld.sh status <tag>     # per-step metrics
# Ledger phases d2_ultra / d2_rkld (rollout sampling); Ultra scoring + training are Tinker-only (logged per step).
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
CMD="${1:-}"
labpy() { (set -a; [ -f "$REPO/.env" ] && . "$REPO/.env"; set +a
           cd external/harvey-labs && uv run --no-sync python "$@" --repo "$REPO"); }
UL_TASKS=data/d2/rkld_ultra_tasks.txt
case "$CMD" in
  tokenizer) labpy "$REPO/lhr/distill/ultra_check.py" tokenizer ;;
  signal)    labpy "$REPO/lhr/distill/ultra_check.py" signal --n "${2:-3}" ;;
  ultra-run)
    head -n "${2:-10}" data/splits/small_pool_dev.txt > "$UL_TASKS"
    LHR_TINKER_MAX_TOKENS=49152 uv run python -m lhr.lab.run_batch --model vllm/tinker-ultra256-think --tasks "$UL_TASKS" \
      --phase d2_ultra --variant both48k --prompt-addendum --nudge 2 --temperature 1.0 --parallel "${PARALLEL:-4}" --save-messages ;;
  ultra-grade)
    L=results/runs_d2_ultra-both48k_tinker-ultra256-think.txt
    uv run python -m lhr.lab.export_runs --runs "$L"
    for j in deepseek-v4p1-flash glm-5p3-flash; do uv run python -m lhr.judges.grade realtime --judge $j --runs "$L" --phase d2_ultra; done ;;
  compare) uv run python lhr/distill/ultra_check.py compare --repo "$REPO" ;;
  smoke)   labpy "$REPO/lhr/distill/rkld.py" --tag smoke --steps 1 --tasks-per-step 2 --group 1 --budget-usd 10 "${@:2}" ;;
  train)   labpy "$REPO/lhr/distill/rkld.py" "${@:2}" ;;
  sanity)
    TAG="${2:?tag}"; S="${3:-final}"
    P=$(python3 -c "
import json,sys
for l in open('results/d2/rkld/$TAG/checkpoints.jsonl'):
    r=json.loads(l)
    if str(r['step'])=='$S' or (str(r['step']).isdigit() and '$S'.isdigit() and int(r['step'])==int('$S')): p=r['sampler_path']
print(p)")
    MODE=$(python3 -c "import json;print(json.load(open('results/d2/rkld/$TAG/config.json'))['mode'])")
    PROF=$([ "$MODE" = think ] && echo tinker-nemotron256-think || echo tinker-nemotron256-nothink)
    echo "sanity: $TAG step $S <- $P"
    LHR_TINKER_MODEL_PATH="$P" uv run python -m lhr.lab.run_batch --model "vllm/$PROF--rkld-$TAG-$S" \
      --tasks data/d2/holdout.txt --phase d2_rkld --variant sanity --prompt-addendum --nudge 2 --temperature 1.0 \
      --parallel 4 --save-messages
    uv run python scripts/d2_gate0_report.py d2_rkld-sanity | grep -E -- "--rkld|^$|runs=" || true ;;
  status)
    python3 - "${2:?tag}" <<'PY'
import json, sys
for l in open(f"results/d2/rkld/{sys.argv[1]}/metrics.jsonl"):
    m = json.loads(l)
    print(f"step {m['step']:3d}  runs {m['runs']:2d}  finished {m['finished']:2d}  chains/run {m['chains_per_run']:4.1f}  "
          f"sampled tok {m['sampled_tokens']:8,d}  reverse KL/token {m['reverse_kl_per_token']:.4f}  "
          f"{'' if m.get('reward_mean') is None else 'reward %.3f  ' % m['reward_mean']}"
          f"Tinker ${m['tinker_usd']:.2f} (total ${m['tinker_usd_total']:.2f})  {m['minutes']} min")
PY
    ;;
  *) sed -n '2,14p' "$0"; exit 1 ;;
esac
