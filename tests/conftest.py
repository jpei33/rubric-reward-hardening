"""Synthetic LAB tree mirroring the verified layout: area/workflow[/scenario-NN]/{task.json,documents/}."""
import json
from pathlib import Path

import pytest


def _task(dirpath: Path, docs: dict[str, bytes], n_crit: int = 3, deliverable: str = "memo.docx"):
    (dirpath / "documents").mkdir(parents=True, exist_ok=True)
    for name, content in docs.items():
        (dirpath / "documents" / name).write_bytes(content)
    crit = [{"id": f"C-{i:03d}", "title": f"crit {i}", "deliverables": [deliverable],
             "match_criteria": f"PASS if ... $45{i}M ..."} for i in range(n_crit)]
    (dirpath / "task.json").write_text(json.dumps({
        "title": dirpath.name, "work_type": "analyze", "tags": [], "instructions": "Review and report.",
        "deliverables": {deliverable: deliverable}, "criteria": crit}))


@pytest.fixture
def lab_root(tmp_path: Path) -> Path:
    t = tmp_path / "tasks"
    areas = ["corporate-ma", "tax", "real-estate", "insurance", "immigration"]
    for a in areas:
        for w in range(8):
            wf = t / a / f"wf-{w}"
            if w % 3 == 0:  # scenario variants sharing a document set
                shared = {"shared.docx": f"{a}-{w}-shared".encode()}
                for s in range(3):
                    _task(wf / f"scenario-0{s+1}", {**shared, f"s{s}.docx": f"{a}{w}{s}".encode()})
            else:
                _task(wf, {"a.docx": f"{a}-{w}-a".encode(), "b.xlsx": f"{a}-{w}-b".encode()}, n_crit=5 + w)
    # cross-workflow document reuse (should be merged into one leak group)
    _task(t / "tax" / "wf-x1", {"dup.docx": b"IDENTICAL-DOC"})
    _task(t / "corporate-ma" / "wf-x2", {"dup.docx": b"IDENTICAL-DOC"})
    # extensions excluded by default
    _task(t / "contracts" / "c1", {"x.docx": b"c"})
    _task(t / "firm-knowledge" / "f1", {"x.docx": b"f"})
    return tmp_path
