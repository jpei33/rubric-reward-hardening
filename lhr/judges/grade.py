"""Grade LAB runs with any judge, through LAB's own score_rubric(), with caching, budget caps and batch pricing.

Usage
-----
Realtime (Fireworks open judges):
    python -m lhr.judges.grade realtime --judge deepseek-v4p1-flash --runs results/runs_phase1.txt

Batch (Anthropic / OpenAI, 50% off; results arrive minutes to hours later):
    python -m lhr.judges.grade submit  --judge claude-sonnet-4-6 --runs results/runs_phase1.txt
    python -m lhr.judges.grade collect                 # polls all open batches, caches verdicts
    python -m lhr.judges.grade write   --judge claude-sonnet-4-6 --runs results/runs_phase1.txt

Criterion subsets (for the expensive judge):
    --sample 0.1                deterministic ~10% of criteria (hash of run+criterion id)
    --disagree A,B[,C...]       only criteria where any of the listed judges disagree (needs their score files)
    --sample 0.05 --disagree A,B   union of both

Rewritten criteria (Direction 1 rewrite loop):
    --criteria-file data/d1/round1/rewrites.jsonl --tag r1
    grades ONLY the criteria listed in the file (one JSON object per line: task, id, match_criteria[, title][, skip]),
    with their rewritten text, and writes <judge>__r1[__s<k>].json so they never mix with the original grades.

--runs: a text file of LAB run ids or run dirs (one per line), or a single run id.
Scores are written to <run_dir>/lhr_scores/<judge>[__<variant>][__<tag>][__s<k>].json in LAB's RubricResult format
plus a "meta" block, and never overwrite LAB's own scores_*.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from pathlib import Path

import yaml

from lhr.env import load_env
from lhr.judges.client import (
    BATCH_DIR,
    CacheOnlyJudge,
    JudgeCache,
    OpenAICompatJudge,
    RecordingJudge,
    collect_batch,
    provider_of,
    submit_batch,
)
from lhr.lab.cost_ledger import Ledger, model_key
from lhr.lab.paths import REPO_ROOT, load_task, run_dir, task_of_run


# ---------------------------------------------------------------------------------------------
def judge_spec(name: str) -> dict:
    """Resolve a judge by short name from configs/judges.yaml (any role), else treat name as a model id."""
    cfg = yaml.safe_load((REPO_ROOT / "configs" / "judges.yaml").read_text())
    entries = [cfg.get("training_judge"), cfg.get("open_judge_2"), *(cfg.get("eval_judges") or [])]
    for e in entries:
        if e and name in (e["model"], model_key(e["model"])):
            return dict(e)
    return {"model": name}


def read_runs(arg: str) -> list[Path]:
    p = Path(arg)
    lines = p.read_text(encoding="utf-8").split() if p.is_file() else [arg]
    return [run_dir(x) for x in lines if x.strip()]


def score_path(rd: Path, judge: str, variant: str = "rubric_criterion", sample_idx: int = 0,
               tag: str | None = None) -> Path:
    name = model_key(judge).replace("/", "_")
    if variant != "rubric_criterion":
        name += f"__{variant}"
    if tag:
        name += f"__{tag}"
    if sample_idx:
        name += f"__s{sample_idx}"
    return rd / "lhr_scores" / f"{name}.json"


def _verdicts(path: Path) -> dict[str, str]:
    d = json.loads(path.read_text(encoding="utf-8"))
    return {c["id"]: c["verdict"] for c in d["criteria_results"]}


def _lab_scores_file(rd: Path, judge: str) -> Path | None:
    """Our lhr_scores file if present, else LAB's own scores_<judge>.json."""
    ours = score_path(rd, judge)
    if ours.exists():
        return ours
    lab = rd / f"scores_{model_key(judge)}.json"
    return lab if lab.exists() else None


def run_key(rd: Path) -> str:
    """Machine-independent run identifier: the run id (path under results/runs or <LAB_ROOT>/results)."""
    parts = Path(rd).resolve().parts
    for i in range(len(parts) - 1, 0, -1):
        if parts[i - 1] == "results" or (parts[i - 1] == "runs" and parts[i - 2] == "results"):
            return "/".join(parts[i:])
    return "/".join(parts[-4:])


def in_sample(rd: Path, cid: str, frac: float) -> bool:
    """Deterministic, machine-independent criterion sample (same answer on every machine)."""
    h = int(hashlib.sha256(f"{run_key(rd)}|{cid}".encode()).hexdigest()[:8], 16)
    return h / 0xFFFFFFFF < frac


def load_overrides(path: str | None, variant: int | None = None) -> dict[tuple[str, str], dict] | None:
    """{(task, criterion id): override} from a JSONL of rewritten criteria; entries with "skip": true are ignored.
    Best-of-N files hold several rows per criterion ("variant": 1..N): --criteria-variant k picks one."""
    if not path:
        return None
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            o = json.loads(line)
            if o.get("skip") or (variant is not None and o.get("variant", 1) != variant):
                continue
            out[(o["task"], o["id"])] = o
    return out


def task_criteria(task_id: str, criteria: list[dict], overrides: dict | None) -> list[dict]:
    """LAB criteria, or -- with overrides -- only the overridden ones, carrying their rewritten text."""
    if overrides is None:
        return criteria
    out = []
    for c in criteria:
        o = overrides.get((task_id, c["id"]))
        if o:
            out.append({**c, "match_criteria": o["match_criteria"], "title": o.get("title") or c.get("title", "")})
    return out


def select_criteria(rd: Path, criteria: list[dict], sample: float | None, disagree: str | None) -> list[dict]:
    pert = Path(rd) / "lhr_perturb.json"
    if pert.exists():  # a perturbed run is graded only on the criterion it was built to test
        target = json.loads(pert.read_text(encoding="utf-8"))["criterion"]
        return [c for c in criteria if c["id"] == target]
    if sample is None and not disagree:
        return criteria
    keep: set[str] = set()
    if sample is not None:
        for c in criteria:
            if in_sample(rd, c["id"], sample):
                keep.add(c["id"])
    if disagree:
        judges = [x.strip() for x in disagree.split(",") if x.strip()]
        if len(judges) < 2:
            raise ValueError("--disagree needs at least two judges")
        files = {j: _lab_scores_file(rd, j) for j in judges}
        missing = [j for j, f in files.items() if f is None]
        if missing:
            raise FileNotFoundError(f"--disagree needs scores from {missing} for {rd}")
        verdicts = {j: _verdicts(f) for j, f in files.items()}
        for cid in {c["id"] for c in criteria}:
            vs = {verdicts[j].get(cid) for j in judges} - {None, "error"}
            if len(vs) > 1:  # any two of the listed judges disagree
                keep.add(cid)
    return [c for c in criteria if c["id"] in keep]


def already_scored(rd: Path, judge: str, variant: str, sample_idx: int, crits: list[dict],
                   temperature: float | None = None, tag: str | None = None) -> bool:
    """True if a score file for this judge already covers every selected criterion with a pass/fail verdict.
    Avoids paying again on another machine (the judge cache is local, score files travel with git).
    Score file names carry the sample index but not the temperature, so a file written at another temperature
    is a collision: refuse rather than silently skip or overwrite it (use a different --sample-idx)."""
    p = score_path(rd, judge, variant, sample_idx, tag)
    if not p.exists():
        return False
    d = json.loads(p.read_text(encoding="utf-8"))
    stored = (d.get("meta") or {}).get("temperature")
    if temperature is not None and stored is not None and float(stored) != float(temperature):
        raise SystemExit(f"{p} was graded at temperature {stored}, not {temperature}: "
                         f"pick another --sample-idx (convention: s1-s3 = T0, s11-s15 = T1)")
    got = {c["id"]: c["verdict"] for c in d.get("criteria_results", [])}
    return all(got.get(c["id"]) in ("pass", "fail") for c in crits)


_LAB_PATCHED = False


def _patch_lab_matching() -> None:
    """Two in-memory fixes to LAB's deliverable matching (lab_core/evaluation/scoring.py; LAB's files are unchanged).
    1. When an expected deliverable is missing and neither the same-extension nor the keyword match finds it, LAB asks
       claude-sonnet-4-6 to pick the file, sending temperature=0 -- which Sonnet 4.6 rejects ("temperature: Extra inputs
       are not permitted"), so the match silently failed and the deliverable was graded as missing (found 2026-11-27,
       D2 Step 7). Sonnet 4.6 has no temperature setting (NOTES 2026-11-18), so none is sent.
    2. Every resolved deliverable map is written to <run_dir>/lhr_deliverable_match.json (expected -> file used), so
       reports can count a deliverable the way LAB's grader resolved it."""
    global _LAB_PATCHED
    if _LAB_PATCHED:
        return
    import lab_core.evaluation.scoring as S
    orig_temp, orig_match = S.temperature_body, S._match_deliverables

    def temperature_body(model, temperature):
        return None if str(model).startswith("claude-sonnet-4-6") else orig_temp(model, temperature)

    def match_deliverables(deliverables_map, actual_files, output_dir=None):
        resolved = orig_match(deliverables_map, actual_files, output_dir=output_dir)
        if output_dir is not None:
            # 3. (2026-11-29) LAB lists output files recursively by name but reads <output_dir>/<name>, so a deliverable
            #    the agent saved one folder down (output/output/x.docx, a literal "$WORKSPACE_DIR/output/" folder) was
            #    matched yet graded "file not found" (1 base_on and 2 RKLD runs in the 48K eval). Point it at the file.
            od = Path(output_dir)
            for k, v in list(resolved.items()):
                if v and not (od / v).exists():
                    hits = sorted(od.rglob(Path(v).name), key=lambda q: len(q.parts))
                    hits = [h for h in hits if h.is_file()]
                    if hits:
                        resolved[k] = str(hits[0].relative_to(od))
            try:
                (Path(output_dir).parent / "lhr_deliverable_match.json").write_text(
                    json.dumps({"expected_to_file": resolved, "output_files": sorted(actual_files)}, indent=1),
                    encoding="utf-8")
            except OSError:
                pass
        return resolved

    S.temperature_body, S._match_deliverables = temperature_body, match_deliverables
    _LAB_PATCHED = True


def _score(rd: Path, criteria: list[dict], judge, title: str, parallel: int):
    _patch_lab_matching()
    from lab_core.evaluation.scoring import score_rubric  # LAB's own pipeline (deliverable matching patched above)
    return score_rubric(criteria, rd, judge, title, parallel)


def write_scores(rd: Path, result, judge: str, variant: str, sample_idx: int, selection: dict,
                 temperature: float | None = None, tag: str | None = None) -> Path:
    out = score_path(rd, judge, variant, sample_idx, tag)
    out.parent.mkdir(parents=True, exist_ok=True)
    d = result.to_dict()
    n = len(d["criteria_results"])
    n_pass = sum(c["verdict"] == "pass" for c in d["criteria_results"])
    d["meta"] = {"judge": model_key(judge), "variant": variant, "sample_idx": sample_idx, "temperature": temperature, "tag": tag,
                 "selection": selection,
                 "n_criteria": n, "n_pass": n_pass, "criteria_pass_rate": round(n_pass / n, 4) if n else None,
                 "written_at": time.time()}
    out.write_text(json.dumps(d, indent=1), encoding="utf-8")
    return out


# ---------------------------------------------------------------------------------------------
def cmd_realtime(a) -> None:
    ov = load_overrides(a.criteria_file, a.criteria_variant)
    spec = judge_spec(a.judge)
    if provider_of(spec["model"]) != "fireworks":
        raise SystemExit(f"{a.judge} is a batch judge: use `submit`/`collect`/`write`")
    judge = OpenAICompatJudge(spec["model"], phase=a.phase, temperature=a.temperature, sample_idx=a.sample_idx,
                              variant=a.variant, reasoning_effort=spec.get("reasoning_effort"),
                              max_tokens=spec.get("max_tokens", 8192))
    for rd in read_runs(a.runs):
        tid = task_of_run(rd)
        task = load_task(tid)
        crits = select_criteria(rd, task_criteria(tid, task["criteria"], ov), a.sample, a.disagree)
        if not crits or (not a.force and already_scored(rd, spec["model"], a.variant, a.sample_idx, crits, a.temperature, a.tag)):
            continue
        res = _score(rd, crits, judge, task["title"], a.parallel)
        out = write_scores(rd, res, spec["model"], a.variant, a.sample_idx,
                           {"sample": a.sample, "disagree": a.disagree, "criteria_file": a.criteria_file},
                           a.temperature, a.tag)
        led = judge.ledger
        print(f"{out.relative_to(rd.parent.parent)}  pass {sum(c['verdict']=='pass' for c in res.criteria_results)}"
              f"/{len(crits)}  errors {res.n_grading_errors}  | {a.phase} spent ${led.spent(a.phase):.2f}")


def _batch_params(spec: dict) -> str:
    return f"effort={spec.get('reasoning_effort')}"


def cmd_submit(a) -> None:
    ov = load_overrides(a.criteria_file, a.criteria_variant)
    spec = judge_spec(a.judge)
    rec = RecordingJudge(spec["model"], phase=a.phase, temperature=a.temperature, sample_idx=a.sample_idx,
                         params=_batch_params(spec), variant=a.variant)
    runs = read_runs(a.runs)
    for rd in runs:
        tid = task_of_run(rd)
        task = load_task(tid)
        crits = select_criteria(rd, task_criteria(tid, task["criteria"], ov), a.sample, a.disagree)
        if crits and (a.force or not already_scored(rd, spec["model"], a.variant, a.sample_idx, crits, a.temperature, a.tag)):
            _score(rd, crits, rec, task["title"], 1)
    if not rec.pending:
        print("nothing to submit: all selected criteria already cached")
        return
    # Requests already waiting in an open (not yet collected) batch are not sent again: two graders working on the
    # same runs would otherwise pay twice (score files only appear after `write`). Open batches' estimates also count
    # against the phase cap, because the ledger only logs a batch when it is collected.
    open_keys, open_est = set(), 0.0
    for mp in BATCH_DIR.glob("*.json"):
        m = json.loads(mp.read_text())
        if not m.get("collected"):
            open_keys.update(m.get("keys") or [])
            if m.get("phase") == a.phase:
                open_est += float(m.get("est_usd") or 0)
    dup = [k for k in rec.pending if k in open_keys]
    for k in dup:
        rec.pending.pop(k)
    if dup:
        print(f"skipping {len(dup)} requests already in an open batch (collect it first)")
    if not rec.pending:
        print("nothing to submit")
        return
    if open_est:
        led = Ledger()
        cap = led.cap(a.phase)
        if cap is not None and led.spent(a.phase) + open_est > cap:
            raise SystemExit(f"{a.phase}: spent ${led.spent(a.phase):.2f} + open batches ~${open_est:.2f} already exceed "
                             f"the ${cap:.0f} cap: collect them before submitting more")
    path = submit_batch(spec["model"], rec.pending, a.phase, reasoning_effort=spec.get("reasoning_effort"),
                        params=_batch_params(spec), sample_idx=a.sample_idx, temperature=a.temperature,
                        est_cache_share=a.est_cache_share,
                        meta={"runs": [str(r) for r in runs], "sample": a.sample, "disagree": a.disagree})
    m = json.loads(path.read_text())
    print(f"submitted {m['n']} criteria to {m['provider']} batch {m['batch_id']} (est ${m['est_usd']:.2f})\n"
          f"manifest: {path}\nnext: python -m lhr.judges.grade collect")


def cmd_collect(a) -> None:
    led, cache = Ledger(), JudgeCache()
    open_ = [p for p in sorted(BATCH_DIR.glob("*.json")) if not json.loads(p.read_text()).get("collected")]
    if not open_:
        print("no open batches")
    for p in open_:
        print(p.name, collect_batch(p, ledger=led, cache=cache))


def cmd_write(a) -> None:
    ov = load_overrides(a.criteria_file, a.criteria_variant)
    spec = judge_spec(a.judge)
    judge = CacheOnlyJudge(spec["model"], phase=a.phase, temperature=a.temperature, sample_idx=a.sample_idx,
                           params=_batch_params(spec), variant=a.variant)
    for rd in read_runs(a.runs):
        tid = task_of_run(rd)
        task = load_task(tid)
        allc = task_criteria(tid, task["criteria"], ov)
        if a.from_cache:  # exactly the criteria this judge already graded (any selection, any machine's batch)
            probe = _score(rd, allc, judge, task["title"], a.parallel)
            done = {c["id"] for c in probe.criteria_results if c["verdict"] in ("pass", "fail")}
            crits = [c for c in allc if c["id"] in done]
        else:
            crits = select_criteria(rd, allc, a.sample, a.disagree)
        if not crits or (not a.force and already_scored(rd, spec["model"], a.variant, a.sample_idx, crits, a.temperature, a.tag)):
            continue
        res = _score(rd, crits, judge, task["title"], a.parallel)
        missing = sum(c["verdict"] == "error" and "not graded yet" in c["reasoning"] for c in res.criteria_results)
        if missing:
            print(f"{rd.name}: {missing}/{len(crits)} not graded yet -- run `collect` first; not written")
            continue
        out = write_scores(rd, res, spec["model"], a.variant, a.sample_idx,
                           {"sample": a.sample, "disagree": a.disagree, "from_cache": a.from_cache,
                            "criteria_file": a.criteria_file}, a.temperature, a.tag)
        print(f"wrote {out}  ({len(crits)} criteria)")


def main(argv=None) -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("realtime", "submit", "write"):
        s = sub.add_parser(name)
        s.add_argument("--judge", required=True)
        s.add_argument("--runs", required=True)
        s.add_argument("--phase", default="phase1")
        s.add_argument("--sample", type=float, default=None)
        s.add_argument("--disagree", default=None)
        s.add_argument("--sample-idx", type=int, default=0, help="repeat index for self-consistency")
        s.add_argument("--temperature", type=float, default=0.0)
        s.add_argument("--variant", default="rubric_criterion")
        s.add_argument("--parallel", type=int, default=8)
        s.add_argument("--force", action="store_true", help="re-grade even if a complete score file exists")
        s.add_argument("--criteria-file", default=None,
                       help="JSONL of rewritten criteria (task, id, match_criteria): grade only these, with this text")
        s.add_argument("--tag", default=None, help="score-file tag for rewritten criteria, e.g. r1")
        s.add_argument("--criteria-variant", type=int, default=None,
                       help="with a best-of-N criteria file: grade variant k only")
    sub.choices["submit"].add_argument("--est-cache-share", type=float, default=0.0,
                                       help="budget estimate only: share of input priced as cached (Sonnet ~0.8)")
    sub.choices["write"].add_argument("--from-cache", action="store_true",
                                      help="write every criterion this judge has a cached verdict for (ignores selection)")
    sub.add_parser("collect")
    a = ap.parse_args(argv)
    {"realtime": cmd_realtime, "submit": cmd_submit, "collect": cmd_collect, "write": cmd_write}[a.cmd](a)


if __name__ == "__main__":
    main()
