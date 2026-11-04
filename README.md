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

## Status

| Phase | Checkpoint | State |
|---|---|---|
| 0 Setup & parity | CP0 | index + splits + stats + normalizers built and tested; harness runs pending |
| 1 Judge threat model | CP1a, CP1b | not started |
| 2 Hardened reward | CP2 | not started |
| 3 RL | CP3a, CP3b | not started |
