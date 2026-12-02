"""D2 v2 SFT (2026-11-30): self-distillation + shape-matched K3 traces + replay. Settings: configs/d2v2.yaml.

Repo venv (no Tinker calls); driven by scripts/d2v2.sh:
    python -m lhr.sft.v2 tasks              # task lists -> data/d2v2/{tasks,pilot}[_shaped].txt
    python -m lhr.sft.v2 shape              # teacher-only copies with the WORKING METHOD note -> data/d2/tasks_shaped/
    python -m lhr.sft.v2 checks [--pilot]   # free checks on every candidate run -> data/d2v2/checks.jsonl + grade list
    python -m lhr.sft.v2 select [--pilot]   # Sonnet score (r1 criteria excluded) + top-K per task -> selection.jsonl
    python -m lhr.sft.v2 build [--pilot]    # SFT jsonl per dataset (S, K, KR; pilot: pilot_S, pilot_K, pilot_K3orig)
    python -m lhr.sft.v2 shape-report [--pilot]   # turn-size / shape stats: self vs shaped K3 vs original K3
    python -m lhr.sft.v2 gate NAME          # held-out sanity + forgetting probe per checkpoint vs base -> pass/fail
    python -m lhr.sft.v2 eval-report NAME   # 40-task LAB eval of NAME vs base_on (48K), paired, cluster bootstrap

Sources (candidate runs come from the run lists run_batch writes):
    self    base student (vllm/tinker-nemotron256-think) on d2-synth/<task>, eval env (addendum, nudge 2, T=1.0,
            48K/turn), one --variant per sample (s1..sN) -> results/runs_d2v2_self-s<k>_tinker-nemotron256-think.txt
    shaped  K3 on d2-synth-shaped/<task> (plain instructions + a teacher-only WORKING METHOD note before "Output:"),
            unmodified env like the v1 teachers -> results/runs_d2v2_shaped_kimi-k3.txt
Every example is rebuilt exactly like v1 (lhr.sft.build_dataset): plain task as the only user message, LAB system
prompt + AUTONOMY_ADDENDUM, reasoning kept, trailing turns dropped, generator words patched; renderer nemotron3_ultra.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

import yaml

from lhr.lab.lab_launcher import AUTONOMY_ADDENDUM
from lhr.lab.paths import REPO_ROOT, lab_root, run_dir
from lhr.lab.run_batch import model_slug
from lhr.sft.build_dataset import patch_obj, to_lab_dicts
from lhr.sft.select import (DISPUTED, SEL, TASKS, check_run, plain_task, read_jsonl, task_name, verdicts,
                            write_jsonl)
from lhr.sft.trajectory import load_messages, steps

V2 = REPO_ROOT / "data" / "d2v2"
OUT = REPO_ROOT / "results" / "d2v2"
SHAPED = REPO_ROOT / "data" / "d2" / "tasks_shaped"
D2 = REPO_ROOT / "data" / "d2"
METHOD_MARK = "WORKING METHOD"
METHOD_RE = re.compile(r"(?i)working[- ]method|method note|(?:the|this) (?:working|process|workflow|method) "
                       r"(?:note|rules|instructions)|as (?:the )?(?:note|instructions?) (?:says?|asks?|requires?)")

SHAPE_NOTE = f"""{METHOD_MARK} (applies to how you work, not to the work product; never mention or quote this note).
Work in small, steady steps -- the way a careful junior associate works, not in one long burst:
1. List the documents first. Then read them ONE document per turn. After each read, append 3-8 short lines of the
   key facts (parties, dates, amounts, section numbers, anything that looks inconsistent) to the scratch file
   /workspace/scratch/notes.md (create it on the first read; it is for you only, never put it in the output folder).
2. Keep your thinking for any single turn short: a few paragraphs at most. Never do the whole analysis in one turn.
3. When every document is read, re-open your notes and work through the issues one topic per turn, checking any
   figure with a small bash/python calculation.
4. Draft the deliverable section by section in /workspace/scratch/draft.md: create it with the first section, then add
   each further section with a separate edit or append. Then build the final file in the output folder (e.g. with
   the docx skill scripts), check it opens, and call finish."""


# ---------------------------------------------------------------------------------------------------------------
def cfg() -> dict:
    return yaml.safe_load((REPO_ROOT / "configs" / "d2v2.yaml").read_text(encoding="utf-8"))


def names(listfile: Path) -> list[str]:
    return [l.split("/", 1)[1] for l in listfile.read_text().split() if l.strip()]


def dropped_tasks() -> set[str]:
    return {r["task"] for r in read_jsonl(DISPUTED) if r.get("drop_task")} if DISPUTED.exists() else set()


def r1_ids() -> dict[str, set[str]]:
    """{task: {criterion ids v1 dropped or rewrote}} -- excluded from the v2 selection score."""
    p = SEL / "criteria_r1.jsonl"
    out: dict[str, set[str]] = defaultdict(set)
    for r in read_jsonl(p) if p.exists() else []:
        out[r["task"].split("/")[-1]].add(r["id"])
    return out


def run_lists(source: str) -> list[Path]:
    c = cfg()
    if source == "self":
        return sorted(REPO_ROOT.glob(f"results/runs_d2v2_self-s*_{model_slug(c['student'])}.txt"))
    return sorted(REPO_ROOT.glob(f"results/runs_d2v2_shaped_{model_slug(c['teacher'])}.txt"))


def candidate_runs(pilot: bool) -> list[tuple[str, str]]:
    keep = set(names(V2 / ("pilot.txt" if pilot else "tasks.txt")))
    out = []
    for src in ("self", "shaped"):
        for lst in run_lists(src):
            out += [(src, r) for r in lst.read_text().split() if r.strip() and task_name(r) in keep]
    return sorted(set(out))


# ---------------------------------------------------------------------------------------------------------------
def cmd_tasks(a) -> None:
    """39 teacher tasks (v1 list incl. the 7 v2 siblings not run in v1) minus tasks v1 dropped for disputed criteria;
    holdout (4) stays out. Pilot = v1's 5 pilot tasks (one per work type; they have original K3 runs to compare)."""
    V2.mkdir(parents=True, exist_ok=True)
    hold = set(names(D2 / "holdout.txt"))
    drop = dropped_tasks()
    ts = [t for t in names(D2 / "teacher_tasks_all39.txt") if t not in hold and t not in drop]
    pilot = [t for t in names(D2 / "teacher_pilot.txt") if t in ts]
    for fn, lst in (("tasks", ts), ("pilot", pilot)):
        (V2 / f"{fn}.txt").write_text("".join(f"d2-synth/{t}\n" for t in lst))
        (V2 / f"{fn}_shaped.txt").write_text("".join(f"d2-synth-shaped/{t}\n" for t in lst))
    print(f"{len(ts)} tasks (dropped as disputed in v1: {sorted(drop) or 'none'}), pilot {len(pilot)}: {pilot}\n"
          f"-> {V2.relative_to(REPO_ROOT)}/{{tasks,pilot}}[_shaped].txt")


def cmd_shape(a) -> None:
    ts = names(V2 / "tasks.txt")
    for t in ts:
        task = json.loads((TASKS / t / "task.json").read_text(encoding="utf-8"))
        instr = task["instructions"]
        head, sep, tail = instr.rpartition("Output:")
        task["instructions"] = (head.rstrip() + "\n\n" + SHAPE_NOTE + "\n\n" + sep + tail) if sep \
            else instr + "\n\n" + SHAPE_NOTE
        task["docs_dir"] = f"../../tasks/{t}/documents"      # resolved by LAB from data/d2/tasks_shaped/<t>
        task.pop("_original", None)
        d = SHAPED / t
        d.mkdir(parents=True, exist_ok=True)
        (d / "task.json").write_text(json.dumps(task, indent=2), encoding="utf-8")
    ok = all((SHAPED / t / f"../../tasks/{t}/documents").resolve().is_dir() for t in ts)
    msg = f"shaped {len(ts)} tasks -> {SHAPED.relative_to(REPO_ROOT)} (docs resolve: {ok})"
    try:
        lnk = lab_root() / "tasks" / "d2-synth-shaped"
        if not lnk.exists() and not lnk.is_symlink():
            hinted = lab_root() / "tasks" / "d2-synth-hinted"
            target = (Path(str(hinted.readlink()).replace("tasks_hinted", "tasks_shaped")) if hinted.is_symlink()
                      else SHAPED)
            lnk.symlink_to(target, target_is_directory=True)
        msg += f"; LAB: tasks/d2-synth-shaped -> {lnk.resolve()} ({'ok' if (lnk / ts[0] / 'task.json').exists() else 'BROKEN'})"
    except OSError as e:
        msg += f"; could not link LAB tasks/d2-synth-shaped ({e}): run this command where LAB_ROOT exists"
    print(msg)


# ---------------------------------------------------------------------------------------------------------------
def lab_msgs(run_id: str) -> list[dict]:
    return to_lab_dicts(load_messages(run_dir(run_id)))


def shape_stats(msgs: list[dict]) -> dict:
    """Turn-size profile of one conversation (LAB dicts): what the student would be trained to emit per turn."""
    asst = [m for m in msgs if m["role"] == "assistant"]
    rc = [len(m.get("reasoning_content") or "") for m in asst]
    out_chars = [len(m.get("reasoning_content") or "") + len(m.get("content") or "")
                 + sum(len(tc["function"]["arguments"]) for tc in m.get("tool_calls") or []) for m in asst]
    args = [len(tc["function"]["arguments"]) for m in asst for tc in m.get("tool_calls") or []]
    reads = [sum(tc["function"]["name"] == "read" for tc in m.get("tool_calls") or []) for m in asst]
    q = sorted(out_chars) or [0]
    return {"turns": len(asst), "reasoning_chars": sum(rc), "max_turn_reasoning": max(rc or [0]),
            "max_turn_output": max(out_chars or [0]), "p90_turn_output": q[int(0.9 * (len(q) - 1))],
            "median_turn_output": statistics.median(q), "max_call_arg": max(args or [0]),
            "max_reads_per_turn": max(reads or [0]), "turns_over_16k": sum(x > 16000 for x in out_chars),
            "output_chars": sum(out_chars)}


def env_of(run_id: str) -> dict:
    p = run_dir(run_id) / "lhr_env.json"
    return json.loads(p.read_text()) if p.exists() else {}


def cmd_checks(a) -> None:
    c = cfg()
    ck = dict(c["checks"])
    rows = []
    for src, rid in candidate_runs(a.pilot):
        rd = run_dir(rid)
        if not (rd / "metrics.json").exists() or not (rd / "lhr_messages.jsonl.gz").exists():
            rows.append({"source": src, "run_id": rid, "task": task_name(rid), "checks_ok": False,
                         "check_fails": ["missing_files"]})
            continue
        r = check_run(src, rid, ck)
        msgs = lab_msgs(rid)
        e = env_of(rid)
        t = e.get("tinker") or {}
        r["source"] = src
        r["nudges"] = e.get("nudges_used", 0)
        r["user_msgs"] = sum(m["role"] == "user" for m in msgs)
        r["format_errors"] = (t.get("unparsed_tool_calls", 0) or 0) + (t.get("malformed", 0) or 0)
        r["truncated"] = t.get("truncated", 0) or 0
        r["shape"] = shape_stats(msgs)
        reasoning = "\n".join(m.get("reasoning_content") or "" for m in msgs if m["role"] == "assistant")
        r["method_leak"] = [x.group(0) for x in METHOD_RE.finditer(reasoning)][:5]
        fails = r["check_fails"]
        if ck.get("require_no_nudge") and (r["nudges"] or r["user_msgs"] != 1):
            fails.append("nudged")
        if r["format_errors"] or r["truncated"]:
            fails.append("format_or_truncated")
        if src == "shaped" and ck.get("method_leak_drop") and r["method_leak"]:
            fails.append("method_leak")
        if ck.get("max_turn_reasoning_chars") and r["shape"]["max_turn_reasoning"] > ck["max_turn_reasoning_chars"]:
            fails.append("turn_too_long")
        r["checks_ok"] = not fails
        rows.append(r)
    V2.mkdir(parents=True, exist_ok=True)
    tag = "_pilot" if a.pilot else ""
    write_jsonl(V2 / f"checks{tag}.jsonl", rows)
    ok = [r["run_id"] for r in rows if r["checks_ok"]]
    (V2 / f"grade_runs{tag}.txt").write_text("".join(x + "\n" for x in ok))
    for src in ("self", "shaped"):
        rs = [r for r in rows if r["source"] == src]
        if rs:
            fc = Counter(f for r in rs for f in r["check_fails"])
            print(f"{src:7s} {len(rs):4d} runs, pass {sum(r['checks_ok'] for r in rs):4d} | fails: {dict(fc.most_common())}")
    print(f"-> {V2.relative_to(REPO_ROOT)}/checks{tag}.jsonl ; grade list grade_runs{tag}.txt ({len(ok)} runs)")


# ---------------------------------------------------------------------------------------------------------------
def score(run_id: str, c: dict, excl: dict[str, set[str]]) -> float | None:
    rates = []
    drop = excl.get(task_name(run_id), set()) if c["select"]["exclude_r1_criteria"] else set()
    for s in c["select"]["samples"]:
        v = verdicts(run_id, c["select"]["judge"], s)
        if v is None:
            return None
        g = [x for k, x in v.items() if k not in drop and x in ("pass", "fail")]
        rates.append(sum(x == "pass" for x in g) / len(g) if g else 0.0)
    return round(statistics.mean(rates), 4)


def cmd_select(a) -> None:
    c = cfg()
    tag = "_pilot" if a.pilot else ""
    checks = read_jsonl(V2 / f"checks{tag}.jsonl")
    excl = r1_ids()
    thr = a.threshold if a.threshold is not None else c["select"]["threshold"]
    rows = []
    for r in checks:
        s = score(r["run_id"], c, excl) if r["checks_ok"] else None
        rows.append({"source": r["source"], "run_id": r["run_id"], "task": r["task"], "score": s,
                     "checks_ok": r["checks_ok"], "check_fails": r["check_fails"], "shape": r.get("shape"),
                     "keep": False})
    by = defaultdict(list)
    for r in rows:
        if r["score"] is not None and r["score"] >= thr:
            by[(r["source"], r["task"])].append(r)
    for (src, _), rs in by.items():
        for r in sorted(rs, key=lambda x: (-x["score"], x["run_id"]))[: c["select"]["keep_per_task"][src]]:
            r["keep"] = True
    write_jsonl(V2 / f"selection{tag}.jsonl", rows)
    ungraded = sum(r["checks_ok"] and r["score"] is None for r in rows)
    print(f"threshold {thr} | ungraded check-passing runs: {ungraded}")
    for src in ("self", "shaped"):
        rs = [r for r in rows if r["source"] == src]
        if not rs:
            continue
        sc = sorted(r["score"] for r in rs if r["score"] is not None)
        kept = [r for r in rs if r["keep"]]
        q = (lambda p: sc[int(p * (len(sc) - 1))]) if sc else (lambda p: float("nan"))
        print(f"{src:7s} runs {len(rs):4d} | graded {len(sc):4d} | score p25/p50/p75 {q(.25):.2f}/{q(.5):.2f}/{q(.75):.2f}"
              f" | kept {len(kept)} on {len({r['task'] for r in kept})} tasks")
    print(f"-> {V2.relative_to(REPO_ROOT)}/selection{tag}.jsonl")


# ---------------------------------------------------------------------------------------------------------------
def build_example(name: str, run_id: str, renderer: str) -> dict:
    """Same rules as v1 build_dataset.build_example; the user message is swapped back to the plain task for shaped
    runs (teacher-only note), and the autonomy addendum is not added twice (student runs already ran with it)."""
    task = task_name(run_id)
    msgs = lab_msgs(run_id)
    if [m["role"] for m in msgs[:2]] != ["system", "user"]:
        raise ValueError(f"{run_id}: expected system + user first")
    if sum(m["role"] == "user" for m in msgs) != 1:
        raise ValueError(f"{run_id}: more than one user message (nudge)")
    plain = plain_task(task)["instructions"]
    first = msgs[1]["content"].strip()
    if first != plain.strip() and METHOD_MARK not in first:
        raise ValueError(f"{run_id}: first user message is neither the plain task nor the shaped copy")
    sysmsg = msgs[0]["content"]
    if AUTONOMY_ADDENDUM.strip() not in sysmsg:
        sysmsg = sysmsg.rstrip("\n") + AUTONOMY_ADDENDUM
    msgs[0] = {"role": "system", "content": sysmsg}
    msgs[1] = {"role": "user", "content": plain}
    last = max(i for i, m in enumerate(msgs) if m["role"] == "assistant")
    msgs = patch_obj(msgs[:last + 1])
    ids = {tc["id"] for m in msgs if m["role"] == "assistant" for tc in m.get("tool_calls") or []}
    orphan = [m["tool_call_id"] for m in msgs if m["role"] == "tool" and m["tool_call_id"] not in ids]
    if orphan:
        raise ValueError(f"{run_id}: tool results without a matching call: {orphan[:3]}")
    if METHOD_MARK in json.dumps(msgs, ensure_ascii=False):
        raise ValueError(f"{run_id}: the WORKING METHOD note is still in the conversation")
    return {"arm": name, "run_id": run_id, "task": task, "renderer": renderer, "enable_finish": True,
            "messages": msgs, "stats": shape_stats(msgs)}


def k3_orig_rows(tasks: set[str]) -> list[dict]:
    """v1 arm A examples (original K3 plain runs) for the given tasks -- the comparison for the pilot."""
    p = D2 / "sft" / "A.jsonl"
    rows = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l] if p.exists() else []
    out = []
    for r in rows:
        if r["task"] in tasks:
            r = dict(r, arm="pilot_K3orig", stats=shape_stats(r["messages"]))
            out.append(r)
    return out


def cmd_build(a) -> None:
    c = cfg()
    tag = "_pilot" if a.pilot else ""
    sel = [r for r in read_jsonl(V2 / f"selection{tag}.jsonl") if r["keep"]]
    by_src = defaultdict(list)
    for r in sel:
        by_src[r["source"]].append(r)
    (V2 / "sft").mkdir(parents=True, exist_ok=True)
    rng = random.Random(c["train"]["seed"])
    built = {}
    for name, d in c["datasets"].items():
        main_rows = [r for s in d["sources"] for r in by_src[s]]
        rep = []
        if d.get("replay") and main_rows:
            pool = sorted(by_src[d["replay"]["source"]], key=lambda r: r["run_id"])
            f = d["replay"]["frac"]
            n = min(len(pool), round(f / (1 - f) * len(main_rows)))
            rep = rng.sample(pool, n)
        exs = [build_example(("pilot_" if a.pilot else "") + name, r["run_id"], c["renderer"]) for r in main_rows + rep]
        out_name = ("pilot_" if a.pilot else "") + name
        if exs:
            write_jsonl(V2 / "sft" / f"{out_name}.jsonl", exs)
        built[out_name] = (exs, len(rep))
    if a.pilot:
        orig = k3_orig_rows(set(names(V2 / "pilot.txt")))
        if orig:
            write_jsonl(V2 / "sft" / "pilot_K3orig.jsonl", orig)
        built["pilot_K3orig"] = (orig, 0)
    for n, (exs, nrep) in built.items():
        if not exs:
            print(f"{n:14s} (no examples yet)")
            continue
        st = [e["stats"] for e in exs]
        print(f"{n:14s} {len(exs):4d} examples on {len({e['task'] for e in exs}):3d} tasks (replay {nrep}) | turns/ex "
              f"{statistics.mean(s['turns'] for s in st):5.1f} | max turn out {max(s['max_turn_output'] for s in st):>7,} "
              f"chars | turns >16K chars {sum(s['turns_over_16k'] for s in st)} -> data/d2v2/sft/{n}.jsonl")


# ---------------------------------------------------------------------------------------------------------------
def cmd_shape_report(a) -> None:
    """Per source: how big are the turns the student would learn to emit? Base's own runs are the target shape."""
    tag = "_pilot" if a.pilot else ""
    rows = read_jsonl(V2 / f"checks{tag}.jsonl")
    groups = defaultdict(list)
    for r in rows:
        if r.get("shape"):
            groups[r["source"] + (" (kept)" if r["checks_ok"] else " (all)")].append(r["shape"])
            if r["checks_ok"]:
                groups[r["source"] + " (all)"].append(r["shape"])
    orig = k3_orig_rows(set(names(V2 / ("pilot.txt" if a.pilot else "tasks.txt"))))
    groups["K3 original (v1 A)"] = [r["stats"] for r in orig]
    sel = {r["run_id"]: r["score"] for r in read_jsonl(V2 / f"selection{tag}.jsonl")} \
        if (V2 / f"selection{tag}.jsonl").exists() else {}
    keys = ["turns", "max_turn_reasoning", "reasoning_chars", "median_turn_output", "p90_turn_output", "max_turn_output", "turns_over_16k", "max_call_arg",
            "max_reads_per_turn", "output_chars"]
    print(f"{'source':22s} {'n':>3s} " + " ".join(f"{k[:14]:>14s}" for k in keys) + "   (medians over runs; chars)")
    for g, ss in groups.items():
        if g.endswith("(kept)"):
            continue
        print(f"{g:22s} {len(ss):3d} " + " ".join(f"{statistics.median(s[k] for s in ss):>14,.0f}" for k in keys))
    if sel:
        for src in ("self", "shaped"):
            v = [s for r in rows if r["source"] == src and (s := sel.get(r["run_id"])) is not None]
            if v:
                print(f"Sonnet score {src}: median {statistics.median(v):.3f}, n {len(v)}")
    print("Target: shaped K3 should look like `self` (many small turns), not like `K3 original` (a few giant turns).")


# ---------------------------------------------------------------------------------------------------------------
GATE_LIST = "results/runs_d2v2_gate-g48k_{slug}.txt"      # run_batch: runs_<phase>-<variant>_<model slug>.txt


def gate_runs(label: str | None) -> list[str]:
    """label None = base student; else '<NAME>-<checkpoint>' (model vllm/tinker-nemotron256-think--d2v2<label>)."""
    slug = model_slug(cfg()["student"]) + (f"--d2v2{label}" if label else "")
    p = REPO_ROOT / GATE_LIST.format(slug=slug)
    return p.read_text().split() if p.exists() else []


def sanity_stats(run_ids: list[str]) -> dict:
    fin = fmt = out = exec_err = 0
    for rid in run_ids:
        rd = run_dir(rid)
        m = json.loads((rd / "metrics.json").read_text()) if (rd / "metrics.json").exists() else {}
        t = env_of(rid).get("tinker") or {}
        task = task_name(rid)
        from lhr.sft.select import deliverable_check, is_tool_error
        d = deliverable_check(rd, task, 1500)
        fin += m.get("finish_reason") == "finish_tool" and d["ok"]
        fmt += (t.get("unparsed_tool_calls", 0) or 0) + (t.get("malformed", 0) or 0) + (t.get("truncated", 0) or 0)
        out += m.get("output_tokens") or 0
        if (rd / "lhr_messages.jsonl.gz").exists():
            exec_err += sum(is_tool_error(s) for s in steps(load_messages(rd)))
    return {"runs": len(run_ids), "finished": fin, "format_errors": fmt, "exec_errors": exec_err, "out_tokens": out}


def cmd_gate(a) -> None:
    c = cfg()
    g = c["gate"]
    base = sanity_stats(gate_runs(None))
    if not base["runs"]:
        raise SystemExit("no base gate runs: bash scripts/d2v2.sh gate-base")
    probe = OUT / "train" / a.name / "forgetting.json"
    nll = {r["checkpoint"]: r for r in json.loads(probe.read_text())["rows"]} if probe.exists() else {}
    print(f"base: {base}")
    print(f"{'checkpoint':12s} {'dNLL':>7s} {'fin':>4s} {'fmt':>4s} {'exec':>5s} {'out/base':>8s}  gate")
    pre = f"--d2v2{a.name}-"
    cks = sorted({*nll} | {p.stem.split(pre)[-1] for p in REPO_ROOT.glob(f"results/runs_d2v2_gate-g48k_*{pre}*.txt")})
    for ck in cks:
        s = sanity_stats(gate_runs(f"{a.name}-{ck}"))
        d = nll.get(ck, {}).get("delta_vs_base")
        checks = []
        if d is not None:
            checks.append(d <= g["max_nll_increase"])
        if s["runs"]:
            checks += [s["finished"] == s["runs"] if g["finish_all"] else True,
                       s["format_errors"] + s["exec_errors"] <= base["format_errors"] + base["exec_errors"]
                       + g["max_extra_tool_errors"],
                       s["out_tokens"] <= g["max_output_ratio"] * base["out_tokens"] * s["runs"] / max(1, base["runs"])]
        verdict = "PASS" if checks and all(checks) and s["runs"] and d is not None else ("fail" if checks and not all(checks) else "incomplete")
        print(f"{ck:12s} {'' if d is None else f'{d:+.4f}':>7s} {s['finished']}/{s['runs']:<2d} {s['format_errors']:>4d} "
              f"{s['exec_errors']:>5d} {s['out_tokens'] / max(1, base['out_tokens'] * s['runs'] / max(1, base['runs'])):>8.2f}  {verdict}")
    print(f"gate: dNLL <= {g['max_nll_increase']}, finish 4/4, errors <= base + {g['max_extra_tool_errors']}, "
          f"output <= {g['max_output_ratio']}x base. Probe every checkpoint first; run sanity only on candidates.")


# ---------------------------------------------------------------------------------------------------------------
def cmd_eval_report(a) -> None:
    """New model vs base_on on the 40 small_pool_dev tasks, both at 48K/turn; criteria pass = mean of DeepSeek + GLM
    (LAB's original criteria), paired by task, 2000-sample bootstrap over tasks."""
    from lhr.lab.paths import task_of_run
    judges = ("deepseek-v4p1-flash", "glm-5p3-flash")

    def pass_rate(rid: str) -> float | None:
        vs = []
        for j in judges:
            v = verdicts(rid, j, 0)
            if v is None:
                return None
            g = [x for x in v.values() if x in ("pass", "fail")]
            vs.append(sum(x == "pass" for x in g) / len(g) if g else 0.0)
        return statistics.mean(vs)

    def by_task(lst: Path) -> dict[str, tuple[float | None, bool]]:
        out = {}
        for rid in lst.read_text().split():
            m = json.loads((run_dir(rid) / "metrics.json").read_text()) if (run_dir(rid) / "metrics.json").exists() else {}
            out[task_of_run(rid)] = (pass_rate(rid), m.get("finish_reason") == "finish_tool")
        return out

    base = by_task(REPO_ROOT / "results/runs_d2_eval-both48k_tinker-nemotron256-think.txt")
    new_l = REPO_ROOT / f"results/runs_d2v2_eval-both48k_{model_slug(cfg()['student'])}--d2v2{a.name}.txt"
    if not new_l.exists():
        raise SystemExit(f"no {new_l.relative_to(REPO_ROOT)}: run `bash scripts/d2v2.sh eval <NAME> <ckpt>` first "
                         "(the label is <NAME>-<ckpt>, e.g. S-000012)")
    new = by_task(new_l)
    pairs = [(new[t][0], base[t][0]) for t in new if t in base and new[t][0] is not None and base[t][0] is not None]
    if not pairs:
        raise SystemExit("no graded pairs yet")
    diffs = [x - y for x, y in pairs]
    rng = random.Random(0)
    boots = sorted(statistics.mean(rng.choices(diffs, k=len(diffs))) for _ in range(2000))
    print(f"{a.name}: n={len(pairs)} paired tasks | pass {100 * statistics.mean(x for x, _ in pairs):.1f} vs base_on "
          f"{100 * statistics.mean(y for _, y in pairs):.1f} | diff {100 * statistics.mean(diffs):+.1f} "
          f"[{100 * boots[50]:+.1f}, {100 * boots[1949]:+.1f}] | finish {sum(v[1] for v in new.values())}/{len(new)} "
          f"(base {sum(v[1] for v in base.values())}/{len(base)})")
    print("v1 for reference (48K): A 27.6 vs base_on 53.8, diff -23.7 [-33.9,-13.2]. Base round-to-round noise ~ +-3-5.")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("tasks", "shape"):
        sub.add_parser(n)
    for n in ("checks", "select", "build", "shape-report"):
        s = sub.add_parser(n)
        s.add_argument("--pilot", action="store_true")
        if n == "select":
            s.add_argument("--threshold", type=float, default=None)
    sub.add_parser("gate").add_argument("name", help="dataset/run name, e.g. S")
    sub.add_parser("eval-report").add_argument("name", help="<NAME>-<checkpoint>, e.g. S-000012")
    a = ap.parse_args(argv)
    {"tasks": cmd_tasks, "shape": cmd_shape, "checks": cmd_checks, "select": cmd_select, "build": cmd_build,
     "shape-report": cmd_shape_report, "gate": cmd_gate, "eval-report": cmd_eval_report}[a.cmd](a)


if __name__ == "__main__":
    main()
