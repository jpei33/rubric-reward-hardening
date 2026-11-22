"""Build a one-row-per-task index of Harvey LAB.

Usage:
    python -m lhr.lab.build_task_index [--lab-root external/harvey-labs] [--out data/index/task_index.parquet]
                                        [--include-extensions]

Verified against harvey-labs HEAD (lab-core v1.3.0):
  * tasks live at tasks/<area>/<workflow>[/<scenario>]/task.json with a sibling documents/ dir
  * task.json keys: title, work_type, tags, instructions, deliverables, criteria
  * criterion keys: id, title, deliverables, match_criteria  (no issue grouping)
  * contracts / firm-knowledge / diligence are LAB extensions and are excluded by default
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

import pandas as pd

EXTENSION_AREAS = {"contracts", "firm-knowledge", "diligence", "d2-synth"}  # d2-synth: D2 synthetic tasks
CHARS_PER_TOKEN = 4.0  # rough; exact counts need parsing docx -> text (done later on demand)


def _sha1(path: Path) -> str:
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_task_files(tasks_dir: Path, include_extensions: bool = False) -> list[Path]:
    out = []
    for p in sorted(tasks_dir.rglob("task.json")):
        area = p.relative_to(tasks_dir).parts[0]
        if not include_extensions and area in EXTENSION_AREAS:
            continue
        out.append(p)
    return out


def index_task(task_json: Path, tasks_dir: Path) -> dict:
    rel = task_json.parent.relative_to(tasks_dir)
    parts = rel.parts
    task_id = "/".join(parts)
    area = parts[0]
    workflow = "/".join(parts[:2]) if len(parts) >= 2 else task_id
    scenario = "/".join(parts[2:]) if len(parts) > 2 else ""

    d = json.loads(task_json.read_text(encoding="utf-8"))
    criteria = d.get("criteria", []) or []
    deliverables = d.get("deliverables", {}) or {}
    deliv_names = set(deliverables.keys()) | set(deliverables.values()) if isinstance(deliverables, dict) else set(deliverables)

    docs_dir = task_json.parent / "documents"
    doc_files = sorted(p for p in docs_dir.rglob("*") if p.is_file()) if docs_dir.exists() else []
    doc_bytes = sum(p.stat().st_size for p in doc_files)
    doc_hashes = sorted({_sha1(p) for p in doc_files})

    crit_no_deliv = sum(1 for c in criteria if not c.get("deliverables"))
    crit_bad_deliv = sum(
        1 for c in criteria for dv in (c.get("deliverables") or []) if dv not in deliv_names
    )

    return {
        "task_id": task_id,
        "area": area,
        "workflow": workflow,
        "scenario": scenario,
        "title": d.get("title", ""),
        "work_type": d.get("work_type", ""),
        "n_docs": len(doc_files),
        "doc_bytes": doc_bytes,
        # docx/xlsx are zipped XML, so bytes overstate text; treat as an upper-bound proxy.
        "est_matter_tokens": int(doc_bytes / CHARS_PER_TOKEN),
        "n_criteria": len(criteria),
        "n_deliverables": len(deliverables),
        "deliverable_exts": ",".join(sorted({Path(x).suffix.lower() for x in deliverables})),
        "n_crit_no_deliverables": crit_no_deliv,
        "n_crit_unknown_deliverable": crit_bad_deliv,
        "instructions_words": len((d.get("instructions") or "").split()),
        "doc_hashes": doc_hashes,
    }


def build_index(lab_root: Path, include_extensions: bool = False) -> pd.DataFrame:
    tasks_dir = lab_root / "tasks"
    if not tasks_dir.exists():
        raise FileNotFoundError(f"{tasks_dir} not found. Run scripts/setup_lab.sh or set LAB_ROOT.")
    rows = [index_task(p, tasks_dir) for p in find_task_files(tasks_dir, include_extensions)]
    df = pd.DataFrame(rows)
    if df["task_id"].duplicated().any():
        raise ValueError("duplicate task ids")
    return df


def main(argv: list[str] | None = None) -> None:
    from lhr.env import load_env
    load_env()  # picks up LAB_ROOT from .env
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lab-root", default=os.environ.get("LAB_ROOT", "external/harvey-labs"))
    ap.add_argument("--out", default="data/index/task_index.parquet")
    ap.add_argument("--include-extensions", action="store_true")
    a = ap.parse_args(argv)
    df = build_index(Path(a.lab_root), a.include_extensions)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(a.out, index=False)
    print(f"indexed {len(df)} tasks across {df['area'].nunique()} areas -> {a.out}")
    print(df.groupby("area").size().sort_values(ascending=False).to_string())
    print(df[["n_docs", "est_matter_tokens", "n_criteria", "n_deliverables"]].describe().round(1).to_string())


if __name__ == "__main__":
    main()
