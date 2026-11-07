# rubric-reward-hardening

**Claim.** Rubric rewards graded by an LLM judge (as used to train Harvey Tenet) can be exploited in specific,
measurable ways. A hardened reward (LLM judge + programmatic checks + penalties) closes most of those exploits
while keeping enough learning signal to train on.

**Experiment.** Train the same small model twice on Harvey LAB, once with a naive judge reward and once with the
hardened reward, then evaluate both on signals neither reward saw (cross-family eval judges + held-out
programmatic check families, on a locked test split).

Full plan, scripts, checkpoint tests and eval points: [`docs/plan.html`](docs/plan.html). Running log: [`NOTES.md`](NOTES.md).

## Quickstart (Phase 0)

```bash
uv venv && uv pip install -e ".[dev]"
bash scripts/setup_lab.sh                 # clones harvey-labs, runs its setup.sh (uv, pandoc, podman, sandbox image)
export LAB_ROOT=external/harvey-labs
python -m lhr.lab.build_task_index        # -> data/index/task_index.parquet
python -m lhr.lab.make_splits             # -> data/splits/{train,dev,test,small_pool_*}.txt
pytest                                    # unit tests (no API)
pytest -m live tests/p0                   # checkpoint gate tests (spend money / need podman)
```

## Phase 1 workflow (lite)

```bash
# 1. agent runs (LAB harness unchanged; parallel, resumable, budget-checked)
python -m lhr.lab.run_batch --model kimi-k3 --tasks data/splits/small_pool_dev.txt --n 20 --parallel 4
R=results/runs_phase1_kimi-k3.txt

# 2. open judges, realtime (Fireworks)
python -m lhr.judges.grade realtime --judge deepseek-v4p1-flash --runs $R
python -m lhr.judges.grade realtime --judge glm-5p3-flash       --runs $R

# 3. Sonnet on everything, batch (50% off): submit -> collect (minutes-hours) -> write
python -m lhr.judges.grade submit --judge claude-sonnet-4-6 --runs $R
python -m lhr.judges.grade collect
python -m lhr.judges.grade write  --judge claude-sonnet-4-6 --runs $R

# 4. GPT-5.5 only where Sonnet and the training judge disagree, plus a 5% sample
python -m lhr.judges.grade submit --judge gpt-5.5 --runs $R --disagree claude-sonnet-4-6,deepseek-v4p1-flash --sample 0.05

python -m lhr.lab.cost_ledger             # spend by phase/model vs caps

# 5. make runs available on every machine: copy deliverables + metrics + scores (+ gz transcript) into git
python -m lhr.lab.export_runs --runs $R && git add results/runs && git commit -m "export runs" && git push
```
After export, `run_dir()` prefers `results/runs/<run_id>`, so grading/analysis works on any machine with only
uv + pandoc (no Podman). Re-export and commit after grading on the machine that ran the agents.

## Status

| Phase | Checkpoint | State |
|---|---|---|
| 0 Setup & pilot | CP0 | done: harness + sandbox + keys + index/splits; K3 pilot graded (see NOTES) |
| 1 Judge threat model | CP1a, CP1b | tooling built (run_batch, grade, cost_ledger); runs next |
| 2 Hardened reward | CP2 | not started |
| 3 RL | CP3a, CP3b | not started |
