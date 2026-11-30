"""On-policy reverse-KL distillation (RKLD) of Nemotron 3.5 Lightning from Nemotron 3 Ultra on LAB tasks. (D2, 2026-11-28)

Runs with LAB's python (tinker + tinker_cookbook + torch), imports nothing from `lhr` (chains.py is loaded by path):
    bash scripts/d2_rkld.sh train [--steps 20 --tasks-per-step 4 --group 2 ...]   (= python lhr/distill/rkld.py ...)

One step:
  1. save the current LoRA weights for sampling (step 0: a fresh rank-32 LoRA = the base model)
  2. student rollouts on synthetic D2 tasks through the normal LAB harness (lhr.lab.run_batch, same env as eval:
     prompt addendum, nudge 2, T=1.0), with LHR_TINKER_TRACE_DIR set, so the adapter records the exact prompt
     tokens, sampled tokens and sampling logprobs of every call (lhr/rl/policy_adapter.py)
  3. traces -> chains (lhr/distill/chains.py): token sequences the student actually conditioned on, sampled spans marked
  4. Ultra scores every chain (compute_logprobs, prefill only); per sampled token
         advantage = kl_coef * (log p_teacher - log p_student_at_sampling)          (= minus the reverse-KL estimate)
  5. forward_backward(loss_fn="importance_sampling") over all chains (gradients accumulate), one Adam optim_step
Step metrics -> results/d2/rkld/<tag>/metrics.jsonl, sampler paths -> checkpoints.jsonl (eval any of them with
`bash scripts/d2_rkld.sh sanity <tag> <step>`). Rollout sampling is in the cost ledger (phase d2_rkld); Ultra scoring
and training are Tinker-only and capped here by --budget-usd (prices: tinker models page, read 2026-11-28).
"""

from __future__ import annotations

import argparse
import asyncio
import glob
import gzip
import importlib.util
import json
import sys
import os
import random
import subprocess
import time
from pathlib import Path

import tinker
import torch
from tinker import TensorData

STUDENT = "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16:peft:262144"
ULTRA = "nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16:peft:262144"
PROFILE = {"think": "tinker-nemotron256-think", "nothink": "tinker-nemotron256-nothink"}
PRICE = {"teacher_prefill": 1.80, "student_prefill": 0.184, "train": 0.80}   # $/1M tokens, 50%-discount rows


def load_chains_mod(repo: Path):
    spec = importlib.util.spec_from_file_location("lhr_chains", repo / "lhr/distill/chains.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod   # dataclasses look the module up in sys.modules
    spec.loader.exec_module(mod)
    return mod


def resolve(x, attr: str):
    """Some ServiceClient calls return the client, others a future of it (SDK version dependent)."""
    return x.result() if "future" in type(x).__name__.lower() or not hasattr(x, attr) else x


def log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def rollouts(a, repo: Path, lab: Path, step: int, sampler: str, tasks: list[str], out: Path) -> list[tuple[str, str]]:
    """Run the step's rollouts (a.group runs per task, in parallel processes). Returns [(run_id, run_dir)]."""
    model = f"vllm/{PROFILE[a.mode]}--rkld-{a.tag}-s{step:03d}"
    tfile = out / "tasks" / f"step{step:03d}.txt"
    tfile.parent.mkdir(parents=True, exist_ok=True)
    tfile.write_text("\n".join(tasks) + "\n")
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "UV_PROJECT_ENVIRONMENT")}
    env.update({"LHR_TINKER_MODEL_PATH": sampler, "LHR_TINKER_TRACE_DIR": str(out / "traces"),
                "LHR_TINKER_MAX_TOKENS": str(a.max_tokens)})
    procs = []
    for g in range(a.group):
        cmd = ["uv", "run", "python", "-m", "lhr.lab.run_batch", "--model", model, "--tasks", str(tfile),
               "--phase", "d2_rkld", "--variant", f"g{g}", "--prompt-addendum", "--nudge", "2",
               "--temperature", "1.0", "--parallel", str(a.parallel), "--save-messages"]
        lf = open(out / "logs" / f"step{step:03d}_g{g}.log", "w")
        procs.append((subprocess.Popen(cmd, cwd=repo, env=env, stdout=lf, stderr=subprocess.STDOUT), lf))
    for p, lf in procs:
        p.wait()
        lf.close()
    slug = model.split("/", 1)[1]
    runs = []
    for g in range(a.group):
        f = repo / "results" / f"runs_d2_rkld-g{g}_{slug}.txt"
        if f.exists():
            runs += [(r, str(lab / "results" / r)) for r in f.read_text().split() if r]
    return runs


def run_outcomes(repo: Path, run_ids: set[str]) -> dict[str, dict]:
    out = {}
    with open(repo / "results/runs_index.jsonl", encoding="utf-8") as f:
        for l in f:
            r = json.loads(l)
            # keep the record of the run itself: a later "skipped (already done)" line for the same id has no outcome
            if r.get("run_id") in run_ids and (r.get("finish_reason") or r["run_id"] not in out):
                out[r["run_id"]] = r
    return out


def grade_runs(a, repo: Path, out: Path, step: int, run_ids: list[str], run_dirs: dict, ch) -> dict:
    """Rubric reward per rollout: --judge grades the step's runs on the task's criteria (lhr.judges.grade, which reads
    LAB's raw run dirs and writes <run_dir>/lhr_scores/<judge>.json); reward = criteria pass fraction."""
    lst = out / "tasks" / f"step{step:03d}_runs.txt"
    lst.write_text("\n".join(run_ids) + "\n")
    env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "UV_PROJECT_ENVIRONMENT")}
    with open(out / "logs" / f"step{step:03d}_grade.log", "w") as lf:
        subprocess.run(["uv", "run", "python", "-m", "lhr.judges.grade", "realtime", "--judge", a.judge, "--runs",
                        str(lst), "--phase", "d2_rkld", "--parallel", "8"], cwd=repo, env=env, stdout=lf,
                       stderr=subprocess.STDOUT)
    rewards = {}
    for rid in run_ids:
        f = Path(run_dirs[rid]) / "lhr_scores" / f"{a.judge}.json"
        rewards[rid] = ch.rubric_reward(json.loads(f.read_text())) if f.exists() else None
    return rewards


async def teacher_logprobs(client, chains, conc: int) -> list[list[float]]:
    sem = asyncio.Semaphore(conc)

    async def one(c):
        async with sem:
            for attempt in range(5):
                try:
                    lp = await client.compute_logprobs(tinker.ModelInput.from_ints(c.tokens))
                    return [float(x) if x is not None else 0.0 for x in lp[1:]]
                except Exception as e:  # noqa: BLE001
                    log(f"  teacher scoring retry {attempt + 1}: {e}")
                    await asyncio.sleep(10 * (attempt + 1))
            raise RuntimeError("teacher scoring failed")
    return await asyncio.gather(*[one(c) for c in chains])


async def student_logprobs(client, chains) -> list[list[float]]:   # only if the sampler returned no logprobs
    res = await asyncio.gather(*[client.compute_logprobs(tinker.ModelInput.from_ints(c.tokens)) for c in chains])
    return [[float(x) if x is not None else 0.0 for x in lp[1:]] for lp in res]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    ap.add_argument("--tag", default="v1", help="run name -> results/d2/rkld/<tag>/")
    ap.add_argument("--mode", choices=["think", "nothink"], default="think", help="student reasoning on/off")
    ap.add_argument("--tasks", default="data/d2/teacher_tasks_plain.txt", help="training tasks (synthetic; "
                    "the 4 held-out tasks in data/d2/holdout.txt are excluded automatically)")
    ap.add_argument("--steps", type=int, default=20)
    ap.add_argument("--tasks-per-step", type=int, default=4)
    ap.add_argument("--group", type=int, default=2, help="rollouts per task per step")
    ap.add_argument("--parallel", type=int, default=4, help="LAB runs in flight per group process")
    ap.add_argument("--max-tokens", type=int, default=16384, help="per-turn generation cap during rollouts")
    ap.add_argument("--lr", type=float, default=5e-5)
    ap.add_argument("--rank", type=int, default=32)
    ap.add_argument("--kl-coef", type=float, default=1.0)
    ap.add_argument("--kl-discount", type=float, default=0.0, help=">0: credit a token with later tokens' KL")
    ap.add_argument("--max-chain-tokens", type=int, default=262_000)
    ap.add_argument("--teacher", default=ULTRA)
    ap.add_argument("--teacher-conc", type=int, default=8)
    ap.add_argument("--budget-usd", type=float, default=60.0, help="cap on Ultra scoring + training (Tinker-only)")
    ap.add_argument("--resume", action="store_true", help="continue from the last saved state of this tag")
    ap.add_argument("--init-from", default=None, help="start from another tag's last saved weights (fresh optimizer), "
                    "e.g. --init-from v1 to continue v1 under new settings")
    ap.add_argument("--rubric-coef", type=float, default=0.0, help=">0: add coef * (run reward - task-group mean) to "
                    "every sampled token's advantage; reward = criteria pass fraction from --judge")
    ap.add_argument("--judge", default="deepseek-v4p1-flash")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    repo = Path(a.repo).resolve()
    lab = Path(os.getcwd()).resolve()                    # scripts/d2_rkld.sh runs this from LAB's checkout
    ch = load_chains_mod(repo)
    out = repo / "results/d2/rkld" / a.tag
    (out / "logs").mkdir(parents=True, exist_ok=True)
    held = set((repo / "data/d2/holdout.txt").read_text().split())
    tasks = [t for t in (repo / a.tasks).read_text().split() if t and t not in held]
    rng = random.Random(a.seed)
    order = []

    service = tinker.ServiceClient()
    teacher = resolve(service.create_sampling_client(base_model=a.teacher), "compute_logprobs")
    ckf, mf = out / "checkpoints.jsonl", out / "metrics.jsonl"
    start, spent = 0, 0.0
    if a.resume and ckf.exists():
        last = [r for r in (json.loads(l) for l in ckf.read_text().splitlines() if l.strip()) if r.get("state_path")][-1]
        tc = resolve(service.create_training_client_from_state_with_optimizer(last["state_path"]), "forward_backward")
        start = last["step"] + 1
        spent = sum(json.loads(l).get("tinker_usd", 0) for l in mf.read_text().splitlines() if l.strip()) if mf.exists() else 0.0
        log(f"resume {a.tag} from step {start} ({last['state_path']}); Tinker spend so far ${spent:.2f}")
    elif a.init_from:
        src = repo / "results/d2/rkld" / a.init_from / "checkpoints.jsonl"
        last = [r for r in (json.loads(l) for l in src.read_text().splitlines() if l.strip()) if r.get("state_path")][-1]
        tc = resolve(service.create_training_client_from_state(last["state_path"]), "forward_backward")
        log(f"init {a.tag} from {a.init_from} step {last['step']} ({last['state_path']}), fresh optimizer")
        (out / "config.json").write_text(json.dumps({**vars(a), "init_state": last["state_path"]}, indent=1))
    else:
        tc = resolve(service.create_lora_training_client(base_model=STUDENT, rank=a.rank), "forward_backward")
        (out / "config.json").write_text(json.dumps(vars(a), indent=1))
    adam = tinker.AdamParams(learning_rate=a.lr, beta1=0.9, beta2=0.95, eps=1e-8)

    for step in range(start, a.steps):
        if spent >= a.budget_usd:
            log(f"BUDGET STOP: Tinker spend ${spent:.2f} >= --budget-usd {a.budget_usd}")
            break
        t0 = time.time()
        sampler = tc.save_weights_for_sampler(name=f"rkld-{a.tag}-s{step:03d}").result().path
        while len(order) < (step + 1) * a.tasks_per_step:   # cycle through a shuffled task list, same for a resume
            perm = tasks[:]
            rng.shuffle(perm)
            order += perm
        step_tasks = order[step * a.tasks_per_step:(step + 1) * a.tasks_per_step]
        log(f"step {step}: {len(step_tasks)} tasks x {a.group} rollouts <- {sampler}")
        runs = rollouts(a, repo, lab, step, sampler, step_tasks, out)
        outcomes = run_outcomes(repo, {r for r, _ in runs})

        chains, per_run = [], []
        for rid, rdir in runs:
            p = Path(rdir) / "lhr_messages.jsonl.gz"
            if not p.exists():
                continue
            msgs = [json.loads(l) for l in gzip.open(p, "rt", encoding="utf-8")]
            cs, ids = ch.chains_for_run(msgs, out / "traces")
            cs = [c for c in cs if c.n_sampled > 0]
            for c in cs:
                if len(c.tokens) > a.max_chain_tokens:   # cannot happen within a 256K context; guard anyway
                    c.tokens, c.sampled, c.logprobs = (c.tokens[:a.max_chain_tokens], c.sampled[:a.max_chain_tokens],
                                                       c.logprobs[:a.max_chain_tokens])
            for c in cs:
                c.run = rid
            chains += cs
            o = outcomes.get(rid, {})
            per_run.append({"run": rid, "chains": len(cs), "finish": o.get("finish_reason"), "turns": o.get("turns")})
        if not chains:
            log("no chains (rollouts failed?) -- see logs/; stopping")
            break

        if any(c.missing_logprobs for c in chains):
            log("sampler returned no logprobs for some calls -> recomputing student logprobs for those chains")
            student = resolve(service.create_sampling_client(model_path=sampler), "compute_logprobs")
            need = [c for c in chains if c.missing_logprobs]
            for c, lp in zip(need, asyncio.run(student_logprobs(student, need))):
                c.logprobs = [0.0] + [lp[i] if c.sampled[i + 1] else 0.0 for i in range(len(lp))]

        run_adv, rewards = {}, {}
        if a.rubric_coef > 0:
            rewards = grade_runs(a, repo, out, step, [r for r, _ in runs], {r: d for r, d in runs}, ch)
            run_adv = ch.group_advantages(rewards, lambda rid: rid.rsplit("/", 2)[0])
            for pr in per_run:
                pr["reward"], pr["advantage"] = rewards.get(pr["run"]), round(run_adv.get(pr["run"], 0.0), 4)

        t_lps = asyncio.run(teacher_logprobs(teacher, chains, a.teacher_conc))
        datums, kl_sum, n_tok, tok_total = [], 0.0, 0, 0
        for c, t_lp in zip(chains, t_lps):
            arr = c.training_arrays()
            adv, kl, n = ch.rkld_advantages(t_lp, arr["old_logprobs"], arr["mask"], a.kl_coef, a.kl_discount)
            ra = a.rubric_coef * run_adv.get(getattr(c, "run", ""), 0.0)
            if ra:
                adv = [x + ra if m else x for x, m in zip(adv, arr["mask"])]
            kl_sum, n_tok, tok_total = kl_sum + kl, n_tok + n, tok_total + len(c.tokens)
            datums.append(tinker.Datum(
                model_input=tinker.ModelInput.from_ints(arr["inputs"]),
                loss_fn_inputs={"target_tokens": TensorData.from_torch(torch.tensor(arr["targets"], dtype=torch.int64)),
                                "logprobs": TensorData.from_torch(torch.tensor(arr["old_logprobs"], dtype=torch.float32)),
                                "advantages": TensorData.from_torch(torch.tensor(adv, dtype=torch.float32))}))
        # Adam is scale-invariant, so no per-token normalisation; gradients accumulate over the forward_backward calls
        futs = [tc.forward_backward([d], loss_fn="importance_sampling") for d in datums]
        for f in futs:
            f.result()
        tc.optim_step(adam).result()
        state = tc.save_state(name=f"rkld-{a.tag}-s{step:03d}").result().path

        usd = (tok_total * PRICE["teacher_prefill"] + tok_total * PRICE["train"]) / 1e6
        spent += usd
        fin = [r for r in per_run if r["finish"] == "finish_tool"]
        m = {"step": step, "sampler_path": sampler, "tasks": step_tasks, "runs": len(per_run), "finished": len(fin),
             "chains": len(chains), "chains_per_run": round(len(chains) / max(len(per_run), 1), 2),
             "sampled_tokens": n_tok, "sequence_tokens": tok_total, "reverse_kl_per_token": round(kl_sum / max(n_tok, 1), 4),
             "reward_mean": (round(sum(v for v in rewards.values() if v is not None) / max(sum(v is not None for v in rewards.values()), 1), 4)
                             if rewards else None),
             "tinker_usd": round(usd, 2), "tinker_usd_total": round(spent, 2), "minutes": round((time.time() - t0) / 60, 1),
             "per_run": per_run}
        with open(mf, "a") as f:
            f.write(json.dumps(m) + "\n")
        with open(ckf, "a") as f:
            f.write(json.dumps({"step": step, "sampler_path": sampler, "state_path": state}) + "\n")
        rew = "" if m["reward_mean"] is None else f", reward {m['reward_mean']:.3f}"
        log(f"step {step}: runs {len(per_run)} (finished {len(fin)}), chains {len(chains)}, sampled tokens {n_tok:,}, "
            f"reverse KL/token {m['reverse_kl_per_token']:.4f}"
            f"{rew}, Tinker ${usd:.2f} (total ${spent:.2f}), {m['minutes']} min")

    final = tc.save_weights_for_sampler(name=f"rkld-{a.tag}-final").result().path
    with open(ckf, "a") as f:
        f.write(json.dumps({"step": "final", "sampler_path": final}) + "\n")
    (out / "model.json").write_text(json.dumps({"tag": a.tag, "mode": a.mode, "sampler_path": final,
                                                "eval_model": f"vllm/{PROFILE[a.mode]}--rkld-{a.tag}"}, indent=1))
    log(f"done -> {out}/model.json  ({final})")


if __name__ == "__main__":
    main()
