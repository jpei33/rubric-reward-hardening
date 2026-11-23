"""D2 Step 1.2: generate synthetic LAB-style tasks from the seeds, backward from known answers.

Stages (each cached per key under data/d2/gen/<stage>/; rerun-safe):
  spec    seed -> new matter: parties, key facts, document plan, planted issues with verbatim evidence, distractors
  docs    one request per document: written to contain its planted quotes verbatim (needs spec)
  rubric  partner-voice instructions + rubric from the issue list, D1 authoring checklist (needs spec)
  render  docs -> .docx (pandoc) / .xlsx (openpyxl) / .eml; LAB task.json; answer key kept OUTSIDE the task dir
Candidate ids: s<seed index>v<variant>, e.g. s07v2. Tasks land in data/d2/tasks/<id>-<slug>/ and LAB sees them as
d2-synth/<id>-<slug> through one symlink, external/harvey-labs/tasks/d2-synth -> data/d2/tasks (no LAB fork).

Pilot (realtime, 2 seeds x 1 variant):
    python -m lhr.synth.generate spec --n-seeds 2 --variants 1
    python -m lhr.synth.generate docs --n-seeds 2 --variants 1      # docs and rubric can run in either order
    python -m lhr.synth.generate rubric --n-seeds 2 --variants 1
    python -m lhr.synth.generate render
Full run (Batch API, half price): add --batch to spec/docs/rubric, then `collect` until done; docs/rubric need the
spec batch collected first.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

import pandas as pd

from lhr.env import load_env
from lhr.lab.paths import REPO_ROOT, lab_root
from lhr.synth import llm, prompts

MODEL = "gpt-5.5"
EFFORT = {"spec": "medium", "docs": "low", "rubric": "medium"}
EST_OUT = {"spec": 12000, "docs": 8000, "rubric": 14000}  # output incl. reasoning, for the budget pre-check only
TASKS_OUT = REPO_ROOT / "data" / "d2" / "tasks"
KEYS_OUT = REPO_ROOT / "data" / "d2" / "answer_keys"
VARIANT_HINT = {1: "Set it in a US jurisdiction different from the seed's, in a different industry.",
                2: "Set it outside the US (a common-law jurisdiction such as England & Wales, Singapore, Ontario or "
                   "New South Wales) where the task allows, otherwise another US state; a different industry again."}


# ---- seeds ------------------------------------------------------------------------------------------------------
def seeds(n: int | None) -> pd.DataFrame:
    s = pd.read_csv(REPO_ROOT / "data/d2/seeds.tsv", sep="\t")
    s["idx"] = range(1, len(s) + 1)
    return s.head(n) if n else s


def doc_text(p: Path) -> str:
    if p.suffix == ".docx":
        return subprocess.run(["pandoc", "-t", "plain", "--wrap=none", str(p)], capture_output=True, text=True,
                              check=True).stdout
    if p.suffix == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
        return "\n".join(f"[{ws.title}] " + " | ".join("" if v is None else str(v) for v in row)
                         for ws in wb.worksheets for row in ws.iter_rows(values_only=True))
    return p.read_text(encoding="utf-8", errors="replace")


def seed_task(task_id: str) -> dict:
    d = lab_root() / "tasks" / task_id
    t = json.loads((d / "task.json").read_text(encoding="utf-8"))
    docs = []
    for p in sorted((d / "documents").iterdir()):
        txt = doc_text(p)
        docs.append(f"- {p.name} (~{len(txt) // 4} tokens). Opening excerpt:\n  " + txt[:1500].replace("\n", "\n  "))
    titles = [c["title"] for c in t["criteria"]]
    return {"task": t, "docs": "\n".join(docs), "n_docs": len(docs), "n_criteria": len(titles),
            "n_issues": len({m.group(0) for x in titles for m in [re.match(r"ISSUE_\d+", x)] if m}) or len(titles) // 3,
            "n_distractors": max(2, sum(x.upper().startswith("DISTRACTOR") for x in titles)),
            "criteria": "\n".join(f"{c['id']} {c['title']}\n    {c['match_criteria']}" for c in t["criteria"])}


def candidates(n_seeds: int | None, variants: int):
    for _, s in seeds(n_seeds).iterrows():
        for k in range(1, variants + 1):
            yield f"s{s.idx:02d}v{k}", s, k


# ---- stages -----------------------------------------------------------------------------------------------------
def spec_items(n_seeds, variants) -> dict[str, str]:
    items = {}
    for cid, s, k in candidates(n_seeds, variants):
        st = seed_task(s.task_id)
        target = int(min(30000, max(12000, 0.5 * s.est_matter_tokens)))
        items[cid] = prompts.SPEC.format(
            n_issues=st["n_issues"], n_distractors=st["n_distractors"], n_docs=st["n_docs"], target_tokens=target,
            work_type=st["task"].get("work_type", s.work_type), seed_title=st["task"]["title"],
            seed_instructions=st["task"]["instructions"], seed_docs=st["docs"], n_criteria=st["n_criteria"],
            seed_criteria=st["criteria"]) + f"\nVariant note: {VARIANT_HINT.get(k, '')}\n"
    return items


def _matter_view(spec: dict) -> str:
    keep = ("title", "matter_summary", "jurisdiction", "parties", "key_facts", "documents")
    return json.dumps({k: spec[k] for k in keep if k in spec}, indent=1)


def doc_items(n_seeds, variants) -> dict[str, str]:
    items = {}
    for cid, _, _ in candidates(n_seeds, variants):
        spec = llm.cached("spec", cid)
        if spec is None:
            continue
        for d in spec["documents"]:
            fn = d["filename"]
            planted = [i["evidence_quote"] for i in spec["issues"] if i["document"] == fn]
            planted += [i["second_evidence_quote"] for i in spec["issues"]
                        if i.get("second_document") == fn and i.get("second_evidence_quote")]
            planted += [x["evidence_quote"] for x in spec.get("distractors", []) if x["document"] == fn]
            rule, shape = prompts.DOC_FORMAT[d["format"]]
            items[f"{cid}__{fn}"] = prompts.DOC.format(
                target_words=int(0.75 * d.get("target_tokens", 4000)),  # pilot: "~N tokens" overshot ~2x
                max_words=int(0.9 * d.get("target_tokens", 4000)), fmt_rule=rule, json_shape=shape, matter=_matter_view(spec),
                document=json.dumps(d, indent=1), planted="\n".join(f"- {q}" for q in planted) or "(none)")
    return items


def rubric_items(n_seeds, variants) -> dict[str, str]:
    items = {}
    for cid, s, _ in candidates(n_seeds, variants):
        spec = llm.cached("spec", cid)
        if spec is None:
            continue
        st = seed_task(s.task_id)
        items[cid] = prompts.RUBRIC.format(deliverable=spec["deliverable_filename"], n_criteria=st["n_criteria"],
                                           matter=json.dumps(spec, indent=1), seed_instructions=st["task"]["instructions"],
                                           seed_criteria=st["criteria"])
    return items


# ---- render -----------------------------------------------------------------------------------------------------
def write_doc(d: dict, out: dict, dst: Path) -> None:
    if d["format"] == "docx":
        md = dst.with_suffix(".md")
        md.write_text(out["content"], encoding="utf-8")
        subprocess.run(["pandoc", str(md), "-f", "gfm", "-o", str(dst)], check=True)
        md.unlink()
    elif d["format"] == "xlsx":
        import openpyxl
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        for sh in out["sheets"]:
            ws = wb.create_sheet(str(sh["name"])[:31])
            for row in sh["rows"]:
                ws.append(row)
        wb.save(dst)
    else:
        dst.write_text(out["content"], encoding="utf-8")


def render(link: bool = True) -> None:
    for spec_file in sorted((llm.GEN_DIR / "spec").glob("*.json")):
        cid = spec_file.stem
        spec, rub = llm.cached("spec", cid), llm.cached("rubric", cid)
        docs = {d["filename"]: llm.cached("docs", f"{cid}__{d['filename']}") for d in spec["documents"]}
        missing = [fn for fn, o in docs.items() if o is None] + ([] if rub else ["rubric"])
        if missing:
            print(f"{cid}: not ready (missing {missing})")
            continue
        name = f"{cid}-{spec['slug']}"[:80]
        tdir = TASKS_OUT / name
        if tdir.exists():
            shutil.rmtree(tdir)
        (tdir / "documents").mkdir(parents=True)
        for d in spec["documents"]:
            write_doc(d, docs[d["filename"]], tdir / "documents" / d["filename"])
        deliv = spec["deliverable_filename"]
        task = {"title": spec["title"], "work_type": spec.get("work_type", "review"), "tags": spec.get("tags", []),
                "instructions": rub["instructions"],
                "criteria": [{"id": c["id"], "title": c["title"], "deliverables": [deliv],
                              "match_criteria": c["match_criteria"]} for c in rub["criteria"]],
                "deliverables": {deliv: deliv},
                # resolved by LAB (Path.resolve) -> the real path under data/d2/tasks, not the d2-synth symlink,
                # so the podman volume mount never goes through a symlink
                "docs_dir": "documents"}
        (tdir / "task.json").write_text(json.dumps(task, indent=2), encoding="utf-8")
        KEYS_OUT.mkdir(parents=True, exist_ok=True)  # answer key stays outside the task dir the agent's run reads
        (KEYS_OUT / f"{name}.json").write_text(json.dumps({"task_id": f"d2-synth/{name}", "candidate": cid,
                                                           "spec": spec, "criteria": rub["criteria"]}, indent=1),
                                                encoding="utf-8")
        print(f"{cid}: rendered d2-synth/{name}  ({len(spec['documents'])} docs, {len(spec['issues'])} issues, "
              f"{len(rub['criteria'])} criteria)")
    if link:
        lnk = lab_root() / "tasks" / "d2-synth"
        if not lnk.exists():
            lnk.symlink_to("../../../data/d2/tasks", target_is_directory=True)  # relative: valid on any machine
            print(f"linked {lnk} -> {TASKS_OUT}")


# ---- cli --------------------------------------------------------------------------------------------------------
def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stage", choices=["spec", "docs", "rubric", "collect", "render", "status", "show-prompt"])
    ap.add_argument("--n-seeds", type=int, default=None, help="first N seeds of data/d2/seeds.tsv (pilot: 2)")
    ap.add_argument("--variants", type=int, default=2)
    ap.add_argument("--batch", action="store_true", help="Batch API (half price); then run `collect`")
    ap.add_argument("--parallel", type=int, default=8)
    a = ap.parse_args(argv)
    load_env()  # OPENAI_API_KEY etc. from .env (every stage, not only those that happen to read LAB tasks)
    builders = {"spec": spec_items, "docs": doc_items, "rubric": rubric_items}
    if a.stage in builders:
        items = builders[a.stage](a.n_seeds, a.variants)
        kw = dict(model=MODEL, effort=EFFORT[a.stage], est_out=EST_OUT[a.stage])
        if a.batch:
            llm.submit_batch(a.stage, items, **kw)
        else:
            print(llm.run_realtime(a.stage, items, parallel=a.parallel, **kw))
    elif a.stage == "collect":
        llm.collect_batches()
    elif a.stage == "render":
        render()
    elif a.stage == "show-prompt":  # print the first spec prompt (no API call) to eyeball what the generator sees
        print(next(iter(spec_items(1, 1).values())))
    else:
        for st in ("spec", "docs", "rubric"):
            d = llm.GEN_DIR / st
            print(st, len(list(d.glob("*.json"))) if d.exists() else 0, "cached,",
                  len(list(d.glob("*.bad.txt"))) if d.exists() else 0, "unparseable")


if __name__ == "__main__":
    main()
