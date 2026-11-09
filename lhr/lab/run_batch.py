"""Run many LAB tasks for one model through LAB's own harness, in parallel, resumably, under a budget cap.

    python -m lhr.lab.run_batch --model kimi-k3 --tasks data/splits/small_pool_dev.txt --n 40 --parallel 6
    python -m lhr.lab.run_batch --model kimi-k3 --tasks <one/task/id> --n 1

* Each task runs `uv run python -m lab_core.harness.run --model M --task T --run-id <T>/<model>/<phase>-a<k>`
  inside LAB_ROOT, unchanged. Grading is NOT done here (use lhr.judges.grade).
* Resumable: a task is skipped if any run of this model on it already has metrics.json (incl. the pilot).
  A crashed attempt is left on disk and the next attempt gets a new suffix.
* Budget: before launching each run, checks est_usd against the phase cap (configs/budget.yaml).
  After each run, logs its cost to the ledger. LAB does not record cached input tokens, so cost is an
  ESTIMATE using `assumed_cache_rate` for the model in configs/costs.yaml (flagged estimated=true).
* Test split is locked: tasks in data/splits/test.txt are refused unless --final (access is logged).
* Writes results/runs_<phase>.txt (run ids, for grading) and appends results/runs_index.jsonl.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yaml

from lhr.env import load_env
from lhr.lab.cost_ledger import BudgetExceeded, Ledger, model_key
from lhr.lab.paths import EXPORT_ROOT, REPO_ROOT, lab_root, read_split

_print_lock = threading.Lock()

# Runs LAB's harness unchanged, except that the named cgroup controllers are reported unavailable to LAB's
# sandbox, so it skips those resource limits (e.g. --cpus). Needed on WSL, where rootless podman cannot use
# the cpu controller and LAB's own detection wrongly reports it available. Executed with LAB's python
# (`uv run` inside LAB_ROOT), so it must not import anything from this repo.
_LAB_LAUNCHER = """
import os, runpy, sys
import lab_core.sandbox.sandbox as _sb
_skip = {c for c in os.environ.get("LHR_SKIP_CGROUP", "").split(",") if c}
_orig = _sb._cgroup_controller_available
_sb._cgroup_controller_available = lambda c: c not in _skip and _orig(c)
sys.argv = ["lab_core.harness.run", *sys.argv[1:]]
runpy.run_module("lab_core.harness.run", run_name="__main__", alter_sys=True)
"""


def harness_cmd(model: str, task: str, rid: str, max_turns: int, extra_args: list[str],
                skip_cgroup: str = "") -> list[str]:
    args = ["--model", model, "--task", task, "--run-id", rid, "--max-turns", str(max_turns), *extra_args]
    if skip_cgroup:
        return ["uv", "run", "python", "-c", _LAB_LAUNCHER, *args]
    return ["uv", "run", "python", "-m", "lab_core.harness.run", *args]


def log(msg: str) -> None:
    with _print_lock:
        print(time.strftime("%H:%M:%S"), msg, flush=True)


def model_slug(model: str) -> str:
    return model_key(model).replace("/", "_")


def run_id_for(task: str, model: str, phase: str, attempt: int) -> str:
    return f"{task}/{model_slug(model)}/{phase}-a{attempt}"


def existing_runs(task: str, model: str, phase: str, results_root: Path) -> tuple[str | None, int]:
    """(completed run id or None, next attempt number)."""
    base = results_root / task / model_slug(model)
    if not base.exists():
        return None, 1
    attempts = sorted(base.glob(f"{phase}-a*"))
    nums = [int(m.group(1)) for p in attempts if (m := re.search(r"-a(\d+)$", p.name))]
    nxt = max(nums) + 1 if nums else 1
    # any completed run of this model on this task counts, incl. LAB-default-named ones (e.g. the pilot)
    for p in [*attempts, *sorted(x for x in base.iterdir() if x.is_dir() and x not in attempts)]:
        if (p / "metrics.json").exists():
            return str(p.relative_to(results_root)), nxt
    return None, nxt


def guard_test_split(tasks: list[str], final: bool) -> None:
    try:
        test = set(read_split("test"))
    except FileNotFoundError:
        return
    hit = [t for t in tasks if t in test]
    if hit and not final:
        raise SystemExit(f"refusing to run {len(hit)} TEST-split task(s) without --final (e.g. {hit[0]})")
    if hit:
        with open(REPO_ROOT / "results" / "test_access.log", "a", encoding="utf-8") as f:
            f.write(json.dumps({"ts": time.time(), "n": len(hit), "tasks": hit}) + "\n")


def run_one(task: str, model: str, phase: str, max_turns: int, results_root: Path, ledger: Ledger,
            est_usd: float, cache_rate: float, extra_args: list[str]) -> dict:
    done, attempt = existing_runs(task, model, phase, results_root)
    if not done:  # a run exported from another machine counts too (results/runs/, via git)
        done_exp, attempt_exp = existing_runs(task, model, phase, EXPORT_ROOT)
        done, attempt = done_exp, max(attempt, attempt_exp)
    if done:
        return {"task": task, "run_id": done, "status": "skipped (already done)"}
    ledger.check(phase, est_usd)
    rid = run_id_for(task, model, phase, attempt)
    logs = REPO_ROOT / "results" / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    logf = logs / (rid.replace("/", "__") + ".log")
    cmd = harness_cmd(model, task, rid, max_turns, extra_args, os.environ.get("LHR_SKIP_CGROUP", ""))
    log(f"start {task}  ({rid})")
    t0 = time.time()
    with open(logf, "w", encoding="utf-8") as f:
        proc = subprocess.run(cmd, cwd=lab_root(), stdout=f, stderr=subprocess.STDOUT, env=os.environ.copy())
    rd = results_root / rid
    mpath = rd / "metrics.json"
    if proc.returncode != 0 or not mpath.exists():
        log(f"FAIL  {task}  exit={proc.returncode}  log={logf}")
        return {"task": task, "run_id": rid, "status": f"failed (exit {proc.returncode})", "log": str(logf)}
    m = json.loads(mpath.read_text(encoding="utf-8"))
    cached = int(m["input_tokens"] * cache_rate)
    usd = ledger.log(phase, model, m["input_tokens"], cached, m["output_tokens"], kind="agent", estimated=True,
                     meta={"run_id": rid, "cache_rate_assumed": cache_rate})
    rec = {"task": task, "run_id": rid, "status": "ok", "model": model_key(model),
           "finish_reason": m.get("finish_reason"), "turns": m.get("turn_count"),
           "input_tokens": m["input_tokens"], "output_tokens": m["output_tokens"],
           "wall_s": round(time.time() - t0, 1), "est_usd": usd}
    log(f"done  {task}  {rec['finish_reason']}  turns={rec['turns']}  {rec['wall_s']:.0f}s  ~${usd:.2f}"
        f"  | {phase} spent ${ledger.spent(phase):.2f}")
    return rec


def main(argv=None) -> None:
    load_env()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--tasks", required=True, help="file of task ids, or a single task id")
    ap.add_argument("--n", type=int, default=None, help="first N tasks from the list")
    ap.add_argument("--phase", default="phase1")
    ap.add_argument("--parallel", type=int, default=4)
    ap.add_argument("--max-turns", type=int, default=200, help="LAB default 200 (keep for K3 parity)")
    ap.add_argument("--est-usd", type=float, default=None, help="pre-run cost estimate for the budget check")
    ap.add_argument("--final", action="store_true", help="allow test-split tasks (logged)")
    ap.add_argument("--skip-cgroup", default="", help="comma list of sandbox limits to skip, e.g. 'cpu' on WSL "
                    "('OCI runtime error: the requested cgroup controller `cpu` is not available')")
    ap.add_argument("--extra", nargs=argparse.REMAINDER, default=[], help="extra args passed to lab_core.harness.run")
    a = ap.parse_args(argv)

    if a.skip_cgroup:
        os.environ["LHR_SKIP_CGROUP"] = a.skip_cgroup  # read by run_one -> harness_cmd; logged in the run's log
    p = Path(a.tasks)
    tasks = [t for t in (p.read_text().split() if p.is_file() else [a.tasks]) if t]
    tasks = tasks[: a.n] if a.n else tasks
    guard_test_split(tasks, a.final)

    prices = yaml.safe_load((REPO_ROOT / "configs" / "costs.yaml").read_text())
    pr = prices.get(model_key(a.model), {})
    cache_rate = pr.get("assumed_cache_rate", 0.0)
    est = a.est_usd if a.est_usd is not None else pr.get("est_run_usd", 2.0)
    ledger, results_root = Ledger(), lab_root() / "results"
    log(f"{len(tasks)} tasks x {a.model} | parallel {a.parallel} | est ${est:.2f}/run | "
        f"{'skip sandbox limits: ' + a.skip_cgroup + ' | ' if a.skip_cgroup else ''}"
        f"{a.phase} spent ${ledger.spent(a.phase):.2f} of cap ${ledger.cap(a.phase)}")

    recs = []
    with ThreadPoolExecutor(max_workers=a.parallel) as pool:
        futs = {pool.submit(run_one, t, a.model, a.phase, a.max_turns, results_root, ledger, est, cache_rate,
                            a.extra): t for t in tasks}
        for fut in as_completed(futs):
            try:
                recs.append(fut.result())
            except BudgetExceeded as e:
                log(f"BUDGET STOP {futs[fut]}: {e}")
                recs.append({"task": futs[fut], "status": "budget"})

    ok = [r for r in recs if r.get("run_id") and r["status"] in ("ok", "skipped (already done)")]
    out = REPO_ROOT / "results" / f"runs_{a.phase}_{model_slug(a.model)}.txt"
    prev = set(out.read_text().split()) if out.exists() else set()
    out.write_text("\n".join(sorted(prev | {r["run_id"] for r in ok})) + "\n")
    with open(REPO_ROOT / "results" / "runs_index.jsonl", "a", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps({**r, "phase": a.phase, "ts": time.time()}) + "\n")
    n_fail = sum(r["status"].startswith(("failed", "budget")) for r in recs)
    log(f"finished: {len(ok)} ok/skipped, {n_fail} failed or budget-stopped -> {out}")


if __name__ == "__main__":
    main()
