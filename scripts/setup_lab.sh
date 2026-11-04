#!/usr/bin/env bash
# Phase 0 step 1: clone + pin harvey-labs, install, check prerequisites.
set -euo pipefail
LAB_TAG="${LAB_TAG:-v1.3.0}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

# load repo-root .env (keys + LAB_ROOT) into this shell
if [ -f "$ROOT/.env" ]; then set -a; . "$ROOT/.env"; set +a; else echo "no .env -- copy .env.example to .env"; fi

# Where LAB lives. On WSL, prefer the Linux filesystem (e.g. LAB_ROOT=$HOME/harvey-labs in .env):
# ~63k files clone and run far faster there than on /mnt/c.
LAB_ROOT="${LAB_ROOT:-external/harvey-labs}"
LAB_ROOT="${LAB_ROOT/#\~/$HOME}"
case "$LAB_ROOT" in /*) DEST="$LAB_ROOT" ;; *) DEST="$ROOT/$LAB_ROOT" ;; esac
case "$DEST" in /mnt/[a-z]/*) echo "note: LAB_ROOT is on the Windows drive ($DEST); expect a slow clone. Consider LAB_ROOT=\$HOME/harvey-labs";; esac
echo "LAB_ROOT -> $DEST"

if [ ! -d "$DEST/.git" ]; then
  git clone --depth 1 --branch "$LAB_TAG" https://github.com/harveyai/harvey-labs.git "$DEST"
fi
# LAB loads <LAB_ROOT>/.env itself. Give it a copy of ours with LAB_ROOT made ABSOLUTE: LAB resolves a
# relative LAB_ROOT against its own cwd, which doubles the path. Re-run this script after changing keys.
rm -f "$DEST/.env"
grep -v '^LAB_ROOT=' "$ROOT/.env" > "$DEST/.env"
echo "LAB_ROOT=$DEST" >> "$DEST/.env"
chmod 600 "$DEST/.env"
git -C "$DEST" rev-parse HEAD > "$ROOT/data/LAB_COMMIT"
# LAB's own installer: uv, `uv sync` (all extras), pandoc, podman (apt only), sandbox image from ghcr.io.
# On dnf distros (AlmaLinux/RHEL/Fedora) install podman first: sudo dnf install -y podman
( cd "$DEST" && ./scripts/setup.sh )
# Make lab_core importable from OUR venv (our judges call lab_core.evaluation.scoring.score_rubric).
if [ -d "$ROOT/.venv" ]; then
  uv pip install -q -p "$ROOT/.venv" -e "$DEST" && echo "lab_core installed into $ROOT/.venv"
else
  echo "note: create our venv first (uv venv && uv pip install -e '.[dev]'), then re-run to install lab_core into it"
fi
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
  # LAB_ROOT comes from .env ($DEST)
  python -m lhr.lab.build_task_index && python -m lhr.lab.make_splits
  # tutorial task (see $DEST/docs/tutorial.md):
  cd $DEST && uv run python -m lab_core.harness.run --model kimi-k3 \\
     --task corporate-ma/analyze-change-of-control-provisions-across-targets-material-contracts
MSG
