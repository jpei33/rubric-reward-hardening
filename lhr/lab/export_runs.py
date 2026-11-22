"""Copy the useful part of LAB run dirs into the repo, so any machine (and git) has them.

    python -m lhr.lab.export_runs --runs results/runs_phase1_kimi-k3.txt
    python -m lhr.lab.export_runs --all                     # every completed run under <LAB_ROOT>/results
    python -m lhr.lab.export_runs --runs ... --no-transcripts

LAB writes runs to <LAB_ROOT>/results/<run_id>/ (gitignored, one machine only). This copies, per run:

    config.json, metrics.json            run settings + tokens/turns/finish reason
    lhr_env.json                         env-variant settings + every nudge (if the run used lhr_launcher)
    lhr_messages.jsonl.gz                full conversation incl. reasoning (runs with --save-messages; D2 SFT source)
    output/**                            the deliverables (docx/xlsx/md...) -- what judges grade
    scores_*.json, lhr_scores/*.json     every judge's verdicts (LAB's and ours)
    transcript.jsonl -> transcript.jsonl.gz   (gzip; for the failure taxonomy; skip with --no-transcripts)

into  <repo>/results/runs/<run_id>/  (committed). It skips LAB's scratch workspace/, report.html and any file
over --max-mb. Re-running is safe: only new or changed files are copied.

After export, lhr.lab.paths.run_dir() prefers the exported copy, so grading/analysis on any machine reads and
writes results/runs/<run_id>/ -- commit it again after grading.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import shutil
from pathlib import Path

from lhr.env import load_env
from lhr.lab.paths import EXPORT_ROOT, lab_root

KEEP_FILES = ("config.json", "metrics.json", "lhr_env.json", "lhr_messages.jsonl.gz")  # last: --save-messages (D2)
SKIP_DIRS = {"workspace"}


def _digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _copy_if_changed(src: Path, dst: Path) -> bool:
    if dst.exists() and dst.stat().st_size == src.stat().st_size and _digest(dst) == _digest(src):
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return True


def _gzip_if_changed(src: Path, dst: Path) -> bool:
    data = src.read_bytes()
    if dst.exists():
        with gzip.open(dst, "rb") as f:
            if f.read() == data:
                return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    with gzip.GzipFile(dst, "wb", mtime=0) as f:  # mtime=0: identical input -> identical bytes (clean git diffs)
        f.write(data)
    return True


def export_run(src: Path, dst: Path, transcripts: bool = True, max_mb: float = 20.0) -> dict:
    if not (src / "metrics.json").exists():
        return {"run": str(src), "status": "skipped (no metrics.json)"}
    changed, skipped = 0, []
    files = [src / f for f in KEEP_FILES if (src / f).exists()]
    files += sorted(src.glob("scores_*.json"))
    files += sorted(p for p in (src / "lhr_scores").rglob("*") if p.is_file()) if (src / "lhr_scores").exists() else []
    files += sorted(p for p in (src / "output").rglob("*") if p.is_file()) if (src / "output").exists() else []
    for p in files:
        rel = p.relative_to(src)
        if rel.parts[0] in SKIP_DIRS:
            continue
        if p.stat().st_size > max_mb * 1e6:
            skipped.append(str(rel))
            continue
        changed += _copy_if_changed(p, dst / rel)
    t = src / "transcript.jsonl"
    if transcripts and t.exists():
        changed += _gzip_if_changed(t, dst / "transcript.jsonl.gz")
    return {"run": str(src), "status": "ok", "changed": changed, "skipped_large": skipped}


def completed_runs(results_root: Path) -> list[str]:
    return sorted(str(p.parent.relative_to(results_root)) for p in results_root.rglob("metrics.json")
                  if "workspace" not in p.parts)


def main(argv=None) -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--runs", help="file of LAB run ids (one per line), or one run id")
    g.add_argument("--all", action="store_true", help="every run under <LAB_ROOT>/results with metrics.json")
    ap.add_argument("--no-transcripts", action="store_true")
    ap.add_argument("--max-mb", type=float, default=20.0, help="skip any single file larger than this")
    a = ap.parse_args(argv)

    results_root = lab_root() / "results"
    if a.all:
        ids = completed_runs(results_root)
    else:
        p = Path(a.runs)
        ids = [x for x in (p.read_text().split() if p.is_file() else [a.runs]) if x]
    n_ok = n_changed = 0
    for rid in ids:
        src = results_root / rid
        if not src.exists():
            print(f"missing on this machine: {rid}")
            continue
        r = export_run(src, EXPORT_ROOT / rid, transcripts=not a.no_transcripts, max_mb=a.max_mb)
        if r["status"] == "ok":
            n_ok += 1
            n_changed += r["changed"]
            if r["skipped_large"]:
                print(f"{rid}: skipped large files {r['skipped_large']}")
        else:
            print(f"{rid}: {r['status']}")
    size = sum(f.stat().st_size for f in EXPORT_ROOT.rglob("*") if f.is_file()) / 1e6 if EXPORT_ROOT.exists() else 0
    print(f"exported {n_ok} runs ({n_changed} files new/changed) -> {EXPORT_ROOT}  [{size:.1f} MB total]\n"
          f"next: git add results/runs && git commit -m 'export runs' && git push")


if __name__ == "__main__":
    main()
