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

# LAB's harness runs unchanged unless an env tweak is requested (--skip-cgroup / --nudge / --prompt-addendum);
# then it is started through lhr/lab/lab_launcher.py (executed with LAB's python, so it imports nothing from lhr).
_LAUNCHER_SRC = (Path(__file__).parent / "lab_launcher.py").read_text(encoding="utf-8")
_ENV_KEYS = ("LHR_SKIP_CGROUP", "LHR_NUDGE", "LHR_PROMPT_ADDENDUM", "LHR_TINKER_ADAPTER", "LHR_SAVE_MESSAGES")
_TINKER_ADAPTER = REPO_ROOT / "lhr" / "rl" / "policy_adapter.py"  # D2: `--model vllm/tinker-...` (see that file)


def harness_cmd(model: str, task: str, rid: str, max_turns: int, extra_args: list[str],
                use_launcher: bool = False) -> list[str]:
    args = ["--model", model, "--task", task, "--run-id", rid, "--max-turns", str(max_turns), *extra_args]
    if use_launcher:
        return ["uv", "run", "python", "-c", _LAUNCHER_SRC, *args]
    return ["uv", "run", "python", "-m", "lab_core.harness.run", *args]


def log(msg: str) -> None:
    with _print_lock:
        print(time.strftime("%H:%M:%S"), msg, flush=True)


def model_slug(model: str) -> str:
    return model_key(model).replace("/", "_")


def run_id_for(task: str, model: str, phase: str, attempt: int) -> str:
    return f"{task}/{model_slug(model)}/{phase}-a{attempt}"


def existing_runs(task: str, model: str, phase: str, results_root: Path,
                  any_name: bool = True) -> tuple[str | None, int]:
    """(completed run id or None, next attempt number). `phase` is the run-id prefix (phase, or phase-variant).
    any_name=True: any completed run of this model on the task counts (incl. LAB-default-named ones, e.g. the
    pilot). Environment variants pass any_name=False so only runs of the same variant count."""
    base = results_root / task / model_slug(model)
    if not base.exists():
        return None, 1
    attempts = [p for p in sorted(base.glob(f"{phase}-a*")) if re.fullmatch(rf"{re.escape(phase)}-a\d+", p.name)]
    nums = [int(m.group(1)) for p in attempts if (m := re.search(r"-a(\d+)$", p.name))]
    nxt = max(nums) + 1 if nums else 1
    others = sorted(x for x in base.iterdir() if x.is_dir() and x not in attempts) if any_name else []
    for p in [*attempts, *others]:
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
            est_usd: float, cache_rate: float, extra_args: list[str], variant: str = "",
            fresh: bool = False) -> dict:
    prefix = f"{phase}-{variant}" if variant else phase
    # fresh: only runs with this exact phase prefix count as done (a second rollout next to an earlier phase's run)
    any_name = not variant and not fresh
    done, attempt = existing_runs(task, model, prefix, results_root, any_name=any_name)
    if not done:  # a run exported from another machine counts too (results/runs/, via git)
        done_exp, attempt_exp = existing_runs(task, model, prefix, EXPORT_ROOT, any_name=any_name)
        done, attempt = done_exp, max(attempt, attempt_exp)
    if done:
        return {"task": task, "run_id": done, "status": "skipped (already done)"}
    ledger.check(phase, est_usd)
    rid = run_id_for(task, model, prefix, attempt)
    logs = REPO_ROOT / "results" / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    logf = logs / (rid.replace("/", "__") + ".log")
    cmd = harness_cmd(model, task, rid, max_turns, extra_args,
                      use_launcher=any(os.environ.get(k) for k in _ENV_KEYS))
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
    env = json.loads((rd / "lhr_env.json").read_text()) if (rd / "lhr_env.json").exists() else {}
    rec = {"task": task, "run_id": rid, "status": "ok", "model": model_key(model), "variant": variant,
           "nudges_used": env.get("nudges_used"),
           "finish_reason": m.get("finish_reason"), "turns": m.get("turn_count"),
           "input_tokens": m["input_tokens"], "output_tokens": m["output_tokens"],
           "wall_s": round(time.time() - t0, 1), "est_usd": usd}
    nud = f"  nudges={rec['nudges_used']}" if rec["nudges_used"] is not None else ""
    log(f"done  {task}  {rec['finish_reason']}  turns={rec['turns']}{nud}  {rec['wall_s']:.0f}s  ~${usd:.2f}"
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
    ap.add_argument("--fresh", action="store_true", help="new rollout: ignore runs of this model from other phases "
                    "(e.g. a second attempt for an out-of-sample test)")
    ap.add_argument("--skip-cgroup", default="", help="comma list of sandbox limits to skip, e.g. 'cpu' on WSL "
                    "('OCI runtime error: the requested cgroup controller `cpu` is not available')")
    ap.add_argument("--variant", default="", help="environment-variant tag; goes into run ids and the output list "
                    "(required with --nudge / --prompt-addendum / --temperature so variants never mix with baselines)")
    ap.add_argument("--nudge", type=int, default=0, help="max neutral 'continue' nudges per run (see lab_launcher)")
    ap.add_argument("--prompt-addendum", action="store_true", help="append the autonomy section to the system prompt")
    ap.add_argument("--temperature", type=float, default=None, help="sampling temperature (LAB default 0.0)")
    ap.add_argument("--save-messages", action="store_true", help="record the full conversation incl. reasoning to "
                    "<run_dir>/lhr_messages.jsonl.gz (recording only; not an env variant). D2 teacher runs need this.")
    ap.add_argument("--extra", nargs=argparse.REMAINDER, default=[], help="extra args passed to lab_core.harness.run")
    a = ap.parse_args(argv)

    if a.skip_cgroup:
        os.environ["LHR_SKIP_CGROUP"] = a.skip_cgroup  # read by run_one -> harness_cmd; logged in the run's log
    tweaks = a.nudge or a.prompt_addendum or a.temperature is not None
    if tweaks and not a.variant:
        raise SystemExit("--nudge / --prompt-addendum / --temperature change the environment: also pass --variant <tag>")
    if a.nudge:
        os.environ["LHR_NUDGE"] = str(a.nudge)
    if a.prompt_addendum:
        os.environ["LHR_PROMPT_ADDENDUM"] = "1"
    if a.save_messages:
        os.environ["LHR_SAVE_MESSAGES"] = "1"
    if model_key(a.model).startswith("tinker-"):
        os.environ["LHR_TINKER_ADAPTER"] = str(_TINKER_ADAPTER)
    extra = [*a.extra, *(["--temperature", str(a.temperature)] if a.temperature is not None else [])]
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
        f"{'variant ' + a.variant + f' (nudge={a.nudge}, addendum={a.prompt_addendum}, temp={a.temperature}) | ' if a.variant else ''}"
        f"{a.phase} spent ${ledger.spent(a.phase):.2f} of cap ${ledger.cap(a.phase)}")

    recs = []
    with ThreadPoolExecutor(max_workers=a.parallel) as pool:
        futs = {pool.submit(run_one, t, a.model, a.phase, a.max_turns, results_root, ledger, est, cache_rate,
                            extra, a.variant, a.fresh): t for t in tasks}
        for fut in as_completed(futs):
            try:
                recs.append(fut.result())
            except BudgetExceeded as e:
                log(f"BUDGET STOP {futs[fut]}: {e}")
                recs.append({"task": futs[fut], "status": "budget"})

    ok = [r for r in recs if r.get("run_id") and r["status"] in ("ok", "skipped (already done)")]
    vtag = f"-{a.variant}" if a.variant else ""
    out = REPO_ROOT / "results" / f"runs_{a.phase}{vtag}_{model_slug(a.model)}.txt"
    prev = set(out.read_text().split()) if out.exists() else set()
    out.write_text("\n".join(sorted(prev | {r["run_id"] for r in ok})) + "\n")
    with open(REPO_ROOT / "results" / "runs_index.jsonl", "a", encoding="utf-8") as f:
        for r in recs:
            f.write(json.dumps({**r, "phase": a.phase, "variant": a.variant, "ts": time.time()}) + "\n")
    n_fail = sum(r["status"].startswith(("failed", "budget")) for r in recs)
    log(f"finished: {len(ok)} ok/skipped, {n_fail} failed or budget-stopped -> {out}")


if __name__ == "__main__":
    main()
