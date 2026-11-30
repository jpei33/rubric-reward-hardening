"""D2 Step 7: evaluate the students on real LAB (40 small_pool_dev tasks) and report, paired by task.

    python -m lhr.analysis.d2_report d1-criteria   # D1's adopted rewrites (minus reverted) -> data/d2/eval/criteria_d1.jsonl
    python -m lhr.analysis.d2_report report        # -> results/tables/d2_eval.md + results/d2/eval_runs.csv
    python -m lhr.analysis.d2_report affected      # runs needing LAB's LLM file match -> data/d2/eval/rematch_runs.txt
Runs/grading: scripts/d2_eval.sh. Plan: docs/d2_plan.html Step 7.

Models (v1; each in the mode it was trained in; same env: prompt addendum + nudge 2, T=1.0, 1 rollout per task):
  base_on  vllm/tinker-nemotron256-think        base_off  vllm/tinker-nemotron256-nothink
  A        ...-think--d2A-lr025 (K3 + CoT)      C         ...-nothink--d2C-lr025 (Astra, no CoT)
Judges: DeepSeek V4.1 Flash + GLM 5.3 Flash (eval judges; disjoint from the Sonnet filter). Criterion verdicts are
averaged over the two judges (1, 0.5, 0); per-judge numbers are reported too. On the 14 D1 tasks the 23 adopted D1
rewrites are also graded (score tag d1) and reported next to the original criteria.

Metrics (per model, task-level bootstrap CIs; criteria pass uses lhr.analysis.stats.cluster_bootstrap_ci):
  harness   finish rate (finish_tool), valid deliverable (expected file present and readable), tool-call error rate
            ((unparsed + malformed) / model calls, from the Tinker adapter), nudges, turns, share of documents read,
            output tokens
  content   criteria pass (all runs; and among runs that finished), all-pass rate,
            grounding: deliverable figures not found in the matter documents (record-only check, as in D2 Step 4)
  paired    per-task differences with paired bootstrap CIs: A - base_on, C - base_off (Q1), A - C (Q1b)
"""

from __future__ import annotations

import argparse
import csv
import json
import os
from collections import defaultdict
from pathlib import Path

import numpy as np

from lhr.analysis.stats import bootstrap_ci, cluster_bootstrap_ci, paired_bootstrap_diff
from lhr.lab.paths import REPO_ROOT, lab_root, load_task, read_split, run_dir

PHASE = "d2_eval"
VARIANT = os.environ.get("D2_EVAL_VARIANT", "both")   # both = 16K tokens/turn; both48k = 48K (scripts/d2_eval.sh MAXTOK)
MODELS = {   # key -> (model id as run_batch names it, label)
    "base_on": ("tinker-nemotron256-think", "Base (reasoning on)"),
    "base_off": ("tinker-nemotron256-nothink", "Base (reasoning off)"),
    "A": ("tinker-nemotron256-think--d2A-lr025", "A: K3 + CoT (SFT)"),
    "C": ("tinker-nemotron256-nothink--d2C-lr025", "C: Astra, no CoT (SFT)"),
}
PAIRS = [("A", "base_on", "Q1  A vs Base (on)"), ("C", "base_off", "Q1  C vs Base (off)"), ("A", "C", "Q1b A vs C")]
JUDGES = ["deepseek-v4p1-flash", "glm-5p3-flash"]
D1_SRC, D1_REJ = REPO_ROOT / "data/d1/oos/criteria_rw.jsonl", REPO_ROOT / "data/d1/oos/rejected.jsonl"
D1_FILE = REPO_ROOT / "data/d2/eval/criteria_d1.jsonl"
_SUF = "" if VARIANT == "both" else f"_{VARIANT}"
OUT_MD, OUT_CSV = REPO_ROOT / f"results/tables/d2_eval{_SUF}.md", REPO_ROOT / f"results/d2/eval_runs{_SUF}.csv"


def runs_list(key: str) -> Path:
    return REPO_ROOT / "results" / f"runs_{PHASE}-{VARIANT}_{MODELS[key][0]}.txt"


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []


def cmd_d1_criteria(a) -> None:
    rej = {(r["task"], r["id"]) for r in read_jsonl(D1_REJ)}
    rows = [r for r in read_jsonl(D1_SRC) if (r["task"], r["id"]) not in rej]
    D1_FILE.parent.mkdir(parents=True, exist_ok=True)
    D1_FILE.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    dev = set(read_split("small_pool_dev"))
    print(f"{len(rows)} adopted D1 rewrites ({len(rej)} reverted excluded) on {len({r['task'] for r in rows})} tasks, "
          f"all in small_pool_dev: {all(r['task'] in dev for r in rows)} -> {D1_FILE.relative_to(REPO_ROOT)}")


# ---------------------------------------------------------------------------------------------------------------
def verdicts(rd: Path, judge: str, tag: str | None = None) -> dict[str, str] | None:
    from lhr.judges.grade import score_path
    p = score_path(rd, judge, tag=tag)
    if not p.exists():
        return None
    # An unreadable deliverable (corrupt .docx -> "deliverable read error") is the agent's failure, not a judge error:
    # count it as fail (2026-11-29: once grade.py found deliverables saved one folder down, 6 such runs came back as
    # all-"error" and dropped out of the means, inflating A and C).
    return {c["id"]: ("fail" if c["verdict"] == "error" and "deliverable read error" in (c.get("reasoning") or "")
                      else c["verdict"])
            for c in json.loads(p.read_text(encoding="utf-8"))["criteria_results"]}


def expected_files(task: dict) -> list[str]:
    """Deliverable filenames exactly as LAB's score_rubric builds its map (criterion-level deliverables lists)."""
    return sorted({d for c in task["criteria"] for d in c.get("deliverables") or []})


def resolve(rd: Path, task: dict) -> dict[str, str]:
    """expected filename -> file LAB's grader used. The map grade.py recorded (lhr_deliverable_match.json, written
    when LAB's matching ran, incl. its LLM step), else LAB's own deterministic steps (exact, only same-extension
    file, keyword overlap) without the LLM step."""
    rec = rd / "lhr_deliverable_match.json"
    if rec.exists():
        return json.loads(rec.read_text(encoding="utf-8"))["expected_to_file"]
    exp = expected_files(task)
    out = rd / "output"
    if not exp or not out.exists():
        return {e: e for e in exp}
    from lab_core.evaluation.scoring import _match_deliverables
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):     # LAB prints each match
        return _match_deliverables({e: e for e in exp}, [f.name for f in out.rglob("*") if f.is_file()], output_dir=None)


def _readable(p: Path) -> bool:
    from lhr.synth.verify import text_of
    try:
        return p.exists() and len(text_of(p).strip()) >= 200
    except Exception:  # noqa: BLE001 -- unreadable = not valid
        return False


def deliverable_ok(rd: Path, task: dict) -> bool:
    """Every expected deliverable resolves (as LAB's grader resolves it) to a readable file with real content."""
    res = resolve(rd, task)
    return bool(res) and all(_readable(_locate(rd, f)) for f in res.values())


def _locate(rd: Path, name: str) -> Path:
    """The file LAB reads for a resolved name: output/<name> (LAB joins output_dir / filename); only if that does not
    exist, the first same-named file in a subfolder (agents sometimes save twice, e.g. output/output/<name>)."""
    top = rd / "output" / name
    if top.exists() or not (rd / "output").exists():
        return top
    return next((q for q in sorted((rd / "output").rglob(Path(name).name)) if q.is_file()), top)


def deliverable_exact(rd: Path, task: dict) -> bool:
    """Stricter: every expected deliverable saved under exactly the expected filename."""
    exp = expected_files(task)
    return bool(exp) and all(_readable(rd / "output" / Path(e).name) for e in exp)


def needs_llm_match(rd: Path, task: dict) -> bool:
    """A deliverable LAB's deterministic steps cannot resolve while other output files exist: LAB's LLM matching
    step runs (and failed before grade.py's 2026-11-27 patch)."""
    exp = expected_files(task)
    out = rd / "output"
    if not exp or not out.exists():
        return False
    from lab_core.evaluation.scoring import _is_thread_export, _match_deliverables
    import contextlib
    import io
    actual = [f.name for f in out.rglob("*") if f.is_file()]
    with contextlib.redirect_stdout(io.StringIO()):
        res = _match_deliverables({e: e for e in exp}, actual, output_dir=None)
    unresolved = [e for e, f in res.items() if f not in actual]
    remaining = [f for f in actual if f not in res.values() and not _is_thread_export(f)]
    return bool(unresolved and remaining)


def deliverable_text(rd: Path, task: dict) -> str:
    from lhr.synth.verify import text_of
    out, txt = rd / "output", []
    for f in sorted(set(resolve(rd, task).values())):
        p = _locate(rd, f)
        if p.exists():
            try:
                txt.append(text_of(p))
            except Exception:  # noqa: BLE001
                pass
    return "\n".join(txt)


_DOC_FIGS: dict[str, tuple] = {}


def doc_figures(task_id: str, task: dict):
    from lhr.sft.select import figures
    from lhr.synth.verify import text_of
    if task_id not in _DOC_FIGS:
        ddir = (lab_root() / "tasks" / task_id / (task.get("docs_dir") or "documents")).resolve()
        text = []
        for p in sorted(ddir.rglob("*")) if ddir.exists() else []:
            if p.is_file():
                try:
                    text.append(text_of(p))
                except Exception:  # noqa: BLE001
                    pass
        f = figures("\n".join(text))
        _DOC_FIGS[task_id] = (sorted({v for v, _, _, _ in f if v}), sorted({v for v, _, p, _ in f if v and not p}))
    return _DOC_FIGS[task_id]


def unsupported_figures(rd: Path, task_id: str, task: dict) -> int | None:
    from lhr.sft.select import figure_support, figures
    text = deliverable_text(rd, task)
    if not text:
        return None
    vals, money = doc_figures(task_id, task)
    return sum(figure_support(v, h, p, vals, money) is None for v, h, p, _ in figures(text))


def collect() -> list[dict]:
    d1 = defaultdict(set)
    for r in read_jsonl(D1_FILE):
        d1[r["task"]].add(r["id"])
    rows = []
    for key in MODELS:
        lst = runs_list(key)
        if not lst.exists():
            print(f"missing {lst.relative_to(REPO_ROOT)}: {key} not run yet")
            continue
        for rid in lst.read_text().split():
            rd = run_dir(rid)
            task_id = rid.split(f"/{MODELS[key][0]}/")[0]
            task = load_task(task_id)
            m = json.loads((rd / "metrics.json").read_text()) if (rd / "metrics.json").exists() else {}
            e = json.loads((rd / "lhr_env.json").read_text()) if (rd / "lhr_env.json").exists() else {}
            t = e.get("tinker") or {}
            v = {j: verdicts(rd, j) for j in JUDGES}
            vd1 = {j: verdicts(rd, j, "d1") for j in JUDGES} if task_id in d1 else {}
            rows.append({"model": key, "task": task_id, "run_id": rid, "finish": m.get("finish_reason") == "finish_tool",
                         "finish_reason": m.get("finish_reason"), "turns": m.get("turn_count"),
                         "docs_read": (m.get("documents_read") or 0) / max(1, m.get("total_documents") or 1),
                         "out_tokens": m.get("output_tokens"), "nudges": e.get("nudges_used", 0),
                         "calls": t.get("calls", 0), "tool_errors": (t.get("unparsed_tool_calls", 0) or 0) + (t.get("malformed", 0) or 0),
                         "truncated": t.get("truncated", 0), "deliverable_ok": deliverable_ok(rd, task),
                         "deliverable_exact": deliverable_exact(rd, task),
                         "llm_matched": (rd / "lhr_deliverable_match.json").exists() and needs_llm_match(rd, task),
                         "unsupported_figures": unsupported_figures(rd, task_id, task),
                         "criteria": [c["id"] for c in task["criteria"]], "v": v, "v_d1": vd1, "d1_ids": sorted(d1.get(task_id, []))})
    return rows


def crit_scores(r: dict, use_d1: bool = False, judge: str | None = None) -> list[float] | None:
    """Per-criterion score: judge verdict (1/0), or the mean over both judges. use_d1: D1 rewrites replace originals."""
    js = [judge] if judge else JUDGES
    if any(r["v"].get(j) is None for j in js):
        return None
    out = []
    for cid in r["criteria"]:
        vals = []
        for j in js:
            src = r["v_d1"].get(j) if (use_d1 and cid in r["d1_ids"] and r["v_d1"].get(j)) else r["v"][j]
            x = src.get(cid)
            if x in ("pass", "fail"):
                vals.append(1.0 if x == "pass" else 0.0)
        if vals:
            out.append(sum(vals) / len(vals))
    return out


def fmt(t) -> str:
    m, lo, hi = t
    return f"{100 * m:.1f} [{100 * lo:.1f}, {100 * hi:.1f}]"


def fmt_d(t) -> str:
    m, lo, hi = t
    star = " *" if lo > 0 or hi < 0 else ""
    return f"{100 * m:+.1f} [{100 * lo:+.1f}, {100 * hi:+.1f}]{star}"


def cmd_affected(a) -> None:
    """Runs whose grading needs LAB's LLM deliverable match -> data/d2/eval/rematch_runs.txt (regrade with --force)."""
    out = REPO_ROOT / f"data/d2/eval/rematch_runs{_SUF}.txt"
    hits = []
    for key in MODELS:
        lst = runs_list(key)
        for rid in (lst.read_text().split() if lst.exists() else []):
            task_id = rid.split(f"/{MODELS[key][0]}/")[0]
            if needs_llm_match(run_dir(rid), load_task(task_id)):
                hits.append(rid)
    out.write_text("".join(f"{r}\n" for r in hits), encoding="utf-8")
    from collections import Counter
    print(f"{len(hits)} runs need LAB's LLM deliverable match: "
          f"{dict(Counter(next(k for k in MODELS if f'/{MODELS[k][0]}/' in r) for r in hits))} -> "
          f"{out.relative_to(REPO_ROOT)}")


def cmd_report(a) -> None:
    rows = collect()
    if not rows:
        raise SystemExit("no runs")
    by = defaultdict(dict)
    for r in rows:
        by[r["model"]][r["task"]] = r
    keys = [k for k in MODELS if k in by]
    L = [f"# D2 Step 7: students on real LAB (small_pool_dev) -- variant {VARIANT}", "",
         f"1 rollout per task per model; env: prompt addendum + nudge 2, T=1.0, per-turn generation cap "
         f"{'16,384' if VARIANT == 'both' else VARIANT.removeprefix('both')} tokens. Criteria pass = mean of DeepSeek V4.1 Flash "
         "and GLM 5.3 Flash verdicts (per criterion), LAB's original criteria. 95% CIs: task-clustered bootstrap; "
         "* = paired CI excludes 0.", ""]
    # ---- per-model table
    L += ["## Per model", "", "| | " + " | ".join(MODELS[k][1] for k in keys) + " |", "|---" * (len(keys) + 1) + "|"]

    def row(name, fn):
        L.append(f"| {name} | " + " | ".join(fn(k) for k in keys) + " |")

    def rate(k, f):
        v = [1.0 if f(r) else 0.0 for r in by[k].values()]
        return fmt(bootstrap_ci(v)) if v else "-"

    def mean(k, f, d=1):
        v = [f(r) for r in by[k].values() if f(r) is not None]
        return f"{np.mean(v):.{d}f}" if v else "-"

    def crit(k, finished_only=False, judge=None, use_d1=False):
        cl, val = [], []
        for r in by[k].values():
            if finished_only and not r["finish"]:
                continue
            s = crit_scores(r, use_d1, judge)
            if s:
                cl += [r["task"]] * len(s)
                val += s
        return fmt(cluster_bootstrap_ci(cl, val)) if val else "-"

    def allpass(k):
        v = [1.0 if s and min(s) == 1.0 else 0.0 for r in by[k].values() if (s := crit_scores(r)) is not None]
        return fmt(bootstrap_ci(v)) if v else "-"

    row("runs", lambda k: str(len(by[k])))
    row("finish rate (%)", lambda k: rate(k, lambda r: r["finish"]))
    row("valid deliverable, as LAB's grader matches it (%)", lambda k: rate(k, lambda r: r["deliverable_ok"]))
    row("deliverable under the exact expected name (%)", lambda k: rate(k, lambda r: r["deliverable_exact"]))
    row("runs needing LAB's LLM file match", lambda k: str(sum(r["llm_matched"] for r in by[k].values())))
    row("tool-call errors / call (%)", lambda k: f"{100 * sum(r['tool_errors'] for r in by[k].values()) / max(1, sum(r['calls'] for r in by[k].values())):.1f}")
    row("truncated turns / run", lambda k: mean(k, lambda r: r["truncated"], 2))
    row("nudges / run", lambda k: mean(k, lambda r: r["nudges"], 2))
    row("turns / run", lambda k: mean(k, lambda r: r["turns"]))
    row("documents read (share)", lambda k: mean(k, lambda r: r["docs_read"], 2))
    row("output tokens / run", lambda k: mean(k, lambda r: r["out_tokens"], 0))
    row("**criteria pass (%)**", lambda k: crit(k))
    row("criteria pass, finished runs (%)", lambda k: crit(k, finished_only=True))
    for j in JUDGES:
        row(f"criteria pass, {j} only (%)", lambda k, j=j: crit(k, judge=j))
    row("all-pass rate (%)", allpass)
    row("unsupported figures / deliverable", lambda k: mean(k, lambda r: r["unsupported_figures"], 1))
    L.append("")
    # ---- paired differences
    L += ["## Paired differences (same tasks)", "", "| comparison | tasks | finish rate | valid deliverable | criteria pass "
          "| criteria pass (both finished) |", "|---|---|---|---|---|---|"]
    for x, y, name in PAIRS:
        if x not in by or y not in by:
            continue
        ts = sorted(set(by[x]) & set(by[y]))

        def task_score(r):
            s = crit_scores(r)
            return float(np.mean(s)) if s else None
        fin = paired_bootstrap_diff([by[y][t]["finish"] for t in ts], [by[x][t]["finish"] for t in ts])
        dok = paired_bootstrap_diff([by[y][t]["deliverable_ok"] for t in ts], [by[x][t]["deliverable_ok"] for t in ts])
        tc = [t for t in ts if task_score(by[x][t]) is not None and task_score(by[y][t]) is not None]
        cp = paired_bootstrap_diff([task_score(by[y][t]) for t in tc], [task_score(by[x][t]) for t in tc]) if tc else None
        tf = [t for t in tc if by[x][t]["finish"] and by[y][t]["finish"]]
        cpf = paired_bootstrap_diff([task_score(by[y][t]) for t in tf], [task_score(by[x][t]) for t in tf]) if len(tf) > 2 else None
        L.append(f"| {name} | {len(ts)} | {fmt_d(fin)} | {fmt_d(dok)} | {fmt_d(cp) if cp else '-'} | "
                 f"{(fmt_d(cpf) + f' (n={len(tf)})') if cpf else '-'} |")
    L.append("")
    # ---- D1 criteria
    d1rows = [r for r in rows if r["d1_ids"]]
    if d1rows:
        L += ["## D1 rewritten criteria (14 tasks with adopted D1 rewrites)", "",
              "Criteria pass on those tasks with LAB's original criteria vs with the 23 D1 rewrites swapped in; and "
              "DeepSeek-vs-GLM split rate on the rewritten criteria only (cleaner criteria -> less eval noise).", "",
              "| model | pass, original | pass, D1 rewrites | judge split on the 23, original | judge split, D1 |", "|---|---|---|---|---|"]
        for k in keys:
            rs = [r for r in d1rows if r["model"] == k]
            o = [x for r in rs if (s := crit_scores(r)) for x in s]
            w = [x for r in rs if (s := crit_scores(r, use_d1=True)) for x in s]

            def split(use_d1):
                n = d = 0
                for r in rs:
                    src = r["v_d1"] if use_d1 else r["v"]
                    if any(src.get(j) is None for j in JUDGES):
                        continue
                    for cid in r["d1_ids"]:
                        a_, b_ = (src[j].get(cid) for j in JUDGES)
                        if a_ in ("pass", "fail") and b_ in ("pass", "fail"):
                            n += 1
                            d += a_ != b_
                return f"{100 * d / n:.1f}% (n={n})" if n else "-"
            L.append(f"| {MODELS[k][1]} | {100 * np.mean(o):.1f} | {100 * np.mean(w) if w else float('nan'):.1f} | "
                     f"{split(False)} | {split(True)} |")
        L.append("")
    missing = sum(1 for r in rows if any(r["v"].get(j) is None for j in JUDGES))
    L.append(f"Runs without both judges' scores: {missing}. Runs table: {OUT_CSV.relative_to(REPO_ROOT)}.")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    cols = ["model", "task", "run_id", "finish", "finish_reason", "turns", "docs_read", "out_tokens", "nudges", "calls",
            "tool_errors", "truncated", "deliverable_ok", "deliverable_exact", "llm_matched", "unsupported_figures"]
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols + ["criteria_pass_mean_judges", "criteria_pass_deepseek", "criteria_pass_glm"])
        for r in rows:
            s, s1, s2 = crit_scores(r), crit_scores(r, judge=JUDGES[0]), crit_scores(r, judge=JUDGES[1])
            w.writerow([r[c] for c in cols] + [round(float(np.mean(x)), 4) if x else "" for x in (s, s1, s2)])
    print("\n".join(L))
    print(f"\n-> {OUT_MD.relative_to(REPO_ROOT)}, {OUT_CSV.relative_to(REPO_ROOT)}")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("d1-criteria")
    sub.add_parser("report")
    sub.add_parser("affected")
    a = ap.parse_args(argv)
    {"d1-criteria": cmd_d1_criteria, "report": cmd_report, "affected": cmd_affected}[a.cmd](a)


if __name__ == "__main__":
    main()
