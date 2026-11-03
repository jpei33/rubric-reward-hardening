#!/usr/bin/env bash
# Phase 0 step 1: clone + pin harvey-labs, install, check prerequisites.
set -euo pipefail
LAB_TAG="${LAB_TAG:-v1.3.0}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$ROOT/external/harvey-labs"

# load repo-root .env (keys + LAB_ROOT) into this shell
if [ -f "$ROOT/.env" ]; then set -a; . "$ROOT/.env"; set +a; else echo "no .env -- copy .env.example to .env"; fi

if [ ! -d "$DEST/.git" ]; then
  git clone --depth 1 --branch "$LAB_TAG" https://github.com/harveyai/harvey-labs.git "$DEST"
fi
# LAB loads <LAB_ROOT>/.env itself; point it at ours so manual `uv run python -m lab_core...` calls see the keys
ln -sf "$ROOT/.env" "$DEST/.env" 2>/dev/null || cp "$ROOT/.env" "$DEST/.env"
( cd "$DEST" && git rev-parse HEAD > "$ROOT/data/LAB_COMMIT" && uv sync )
echo "harvey-labs @ $(cat "$ROOT/data/LAB_COMMIT")"

ok=1
command -v podman >/dev/null || { echo "MISSING: podman (sandbox)"; ok=0; }
if command -v pandoc >/dev/null; then
  pandoc --version | head -1
else
  echo "MISSING: pandoc >= 3.5 (needed to grade .docx). Installer: $DEST/lab_core/sandbox/install_pandoc.sh"; ok=0
fi
for k in FIREWORKS_API_KEY ANTHROPIC_API_KEY OPENAI_API_KEY; do
  [ -n "${!k:-}" ] || echo "unset: $k"
done
[ "$ok" = 1 ] && echo "prereqs OK"
cat <<MSG

Next:
  export LAB_ROOT=$DEST
  python -m lhr.lab.build_task_index && python -m lhr.lab.make_splits
  # tutorial task (see $DEST/docs/tutorial.md):
  cd $DEST && uv run python -m lab_core.harness.run --model kimi-k3 \\
     --task corporate-ma/analyze-change-of-control-provisions-across-targets-material-contracts
MSG
