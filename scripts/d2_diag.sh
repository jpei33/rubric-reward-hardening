#!/usr/bin/env bash
# D2 diagnostics (2026-11-28): why did both SFT students score below the base model? Three tests:
#   bash scripts/d2_diag.sh probe            # 1. forgetting: NLL of base's own successful 48K runs under base vs A/C
#                                            #    epoch 1 / 2 / final  -> results/d2/diag/forgetting.json  (~$2 Tinker)
#   bash scripts/d2_diag.sh epoch A|C 1|2    # 2. that arm's epoch-1/2 checkpoint on the 4 held-out tasks   (~$1-3)
#   bash scripts/d2_diag.sh temp A|C|on|off [T]   # 3. trained arm (or base on/off) at temperature T (default 0.6)
#   bash scripts/d2_diag.sh all              # everything above, in order (~$15-20)
#   bash scripts/d2_diag.sh report           # sanity tables: epochs vs final (T=1.0), and T=0.6 vs T=1.0
# Same env as the Step 6 sanity runs (16K cap, addendum, nudge 2), so results compare with `d2_train.sh report`.
# Checkpoints are kept 7 days by Tinker: the epoch-1/2 weights (saved 2026-11-26) expire about 2026-12-03.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
CMD="${1:-}"
card_path() {   # arm, checkpoint name -> sampler path
  python3 -c "import json,sys;print({json.loads(l)['name']:json.loads(l)['sampler_path'] for l in open('results/d2/train/$1-lr025/checkpoints.jsonl') if l.strip()}['$2'])"; }
sanity() {   # model, sampler path ('' for base), variant, temperature
  echo "== $1  T=$4  ${2:-(base weights)}"
  LHR_TINKER_MODEL_PATH="$2" uv run python -m lhr.lab.run_batch --model "$1" --tasks data/d2/holdout.txt \
    --phase d2_diag --variant "$3" --prompt-addendum --nudge 2 --temperature "$4" --parallel 4 --save-messages; }
profile() { [ "$1" = A ] || [ "$1" = on ] && echo tinker-nemotron256-think || echo tinker-nemotron256-nothink; }
case "$CMD" in
  probe)
    (set -a; [ -f "$REPO/.env" ] && . "$REPO/.env"; set +a
     cd external/harvey-labs && uv run --no-sync python "$REPO/lhr/sft/probe.py" --repo "$REPO" "${@:2}") ;;
  epoch)
    ARM="${2:-}"; E="${3:-}"
    [[ "$ARM" =~ ^(A|C)$ && "$E" =~ ^(1|2)$ ]] || { echo "usage: epoch A|C 1|2"; exit 1; }
    CK=$([ "$E" = 1 ] && echo 000004 || echo 000008)
    sanity "vllm/$(profile $ARM)--d2$ARM-lr025-e$E" "$(card_path $ARM $CK)" both 1.0 ;;
  temp)
    W="${2:-}"; T="${3:-0.6}"
    [[ "$W" =~ ^(A|C|on|off)$ ]] || { echo "usage: temp A|C|on|off [T]"; exit 1; }
    V="bothT${T/./}"
    if [[ "$W" =~ ^(A|C)$ ]]; then sanity "vllm/$(profile $W)--d2$W-lr025" "$(card_path $W final)" "$V" "$T"
    else sanity "vllm/$(profile $W)" "" "$V" "$T"; fi ;;
  all)
    bash "$0" probe
    for a in A C; do for e in 1 2; do bash "$0" epoch $a $e; done; done
    for w in A C on off; do bash "$0" temp $w 0.6; done
    bash "$0" report ;;
  report)
    echo "### epochs (T=1.0; final + base rows are the Step 6 sanity runs)"
    { uv run python scripts/d2_gate0_report.py d2_diag-both; uv run python scripts/d2_gate0_report.py d2_smoke-both; } \
      | grep -E -- "lr025|^$|runs=" || true
    echo; echo "### temperature 0.6 (compare T=1.0 rows above / d2_train.sh report)"
    uv run python scripts/d2_gate0_report.py d2_diag-bothT06 | grep -E -- "nemotron|^$|runs=" || true
    [ -f results/d2/diag/forgetting.json ] && python3 - <<'PY' || true
import json
r = json.load(open("results/d2/diag/forgetting.json"))
print("\n### forgetting probe: NLL of base's own successful runs (token-weighted; change vs base)")
for m, d in r["modes"].items():
    print(f"reasoning {m} ({d['arm']}, {len(d['runs'])} runs, {sum(d['assistant_tokens']):,} tokens)")
    for x in d["rows"]:
        print(f"  {x['model']:8s} {x['nll']:.4f}  {x['delta_vs_base']:+.4f}  median/traj {x['median_traj_delta']:+.4f}")
PY
    ;;
  *) sed -n '2,10p' "$0"; exit 1 ;;
esac
