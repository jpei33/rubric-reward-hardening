# rubric-reward-hardening

**Claim.** Rubric rewards graded by an LLM judge (as used to train Harvey Tenet) can be exploited in specific,
measurable ways. A hardened reward (LLM judge + programmatic checks + penalties) closes most of those exploits
while keeping enough learning signal to train on.

**Experiment.** Train the same small model twice on Harvey LAB, once with a naive judge reward and once with the
hardened reward, then evaluate both on signals neither reward saw (cross-family eval judges + held-out
programmatic check families, on a locked test split).

Full plan, scripts, checkpoint tests and eval points: [`docs/plan.html`](docs/plan.html). Running log: [`NOTES.md`](NOTES.md).

## Direction 1 result: rewriting ambiguous LAB criteria makes the judges agree, on new answers too

**Claim.** Most of the grading noise in Harvey's LAB comes from a small set of criteria whose wording leaves a
point open (is the exact figure required? does an implicit fix count? "likely" vs "may"). Rewriting just those
criteria, with guardrails that keep the benchmark's meaning and ranking, cuts judge disagreement on answers the
rewrite loop never saw, and a held-out judge from another model family agrees with the rewrites too.

![Direction 1 summary](results/figures/d1_summary.png)

**Setup.** Public LAB at commit `81d6a31` (lab-core v1.3.0), 15 tasks, 603 criteria. Panel judges: DeepSeek V4.1
Flash and GLM 5.3 Flash (temp 0, LAB's setting; repeats at temp 0 and 1) and Claude Sonnet 4.6 (default sampling).
GPT-5.5 is held out: never used to select, accept or confirm a rewrite.

**Method.**
1. *Measure* (D1.1): re-grade every criterion 4x at T=0 and 5x at T=1. Self-disagreement is low overall
   (DeepSeek 2.8%, GLM 1.9% at T=0) but concentrated: answers the judges split on are 33x more unstable, and the 35
   high-disagreement criteria 12.5x. So the target is *cross-judge* disagreement on those 34 criteria (2 excluded as
   verified rubric errors; 1 left for a lawyer), not sampling noise.
2. *Rewrite loop* (4 rounds; rewriter GPT-6 Astra, best-of-3 in round 4): the rewriter gets the criterion, the
   judges' votes and reasons, and must settle the disputed point. A DeepSeek checker classifies each rewrite as
   same meaning / changes only the disputed point / changes more (rejected). Re-graded with the same sampling, a
   rewrite is kept only if: splits and T=0/T=1 flips don't rise and their sum falls; stable unanimous verdicts keep
   their verdict; planted-error and paraphrase perturbations keep their expected verdict; a clear gap between a
   strong and a weak answer stays clear. Winners are then **re-graded on fresh repeats** and must pass again.
3. *Out of sample*: second rollouts of Kimi K3 and gpt-oss-120b plus a new family (MiniMax M3) on the 14 tasks,
   and unseen pilot runs; every rewrite graded in both wordings with the same sampling, plus GPT-5.5.

**Results.**

*In-sample (the loop's own answers, 34 targeted criteria; 23 rewrites in use):*

| | before | after |
|---|---|---|
| judges disagree | 59.7% | 17.9% |
| same judge flips, T=0 | 16.3% | 5.2% |
| same judge flips, T=1 | 28.7% | 10.3% |
| judges disagree, all 603 criteria of these tasks | 6.6% | 4.3% |
| pass rate, all 603 criteria (gpt-oss / K3) | 38% / 94% | 38% / 94% |

These numbers are inflated by selection: the criteria were picked because judges split on these answers (the
original text re-graded fresh still splits 24/45 times). The out-of-sample test is the real result.

*Out of sample (51 new answers, 3 models, 77 answer x criterion pairs; all 24 rewrites as fixed before the test):*

| | original | rewritten | difference [95% CI] |
|---|---|---|---|
| judges disagree | 16.9% | 3.9% | -13.0 pts [-20.8, -5.2] |
| same judge flips, T=1 | 7.1% | 1.9% | -5.2 pts [-9.7, -0.6] |
| same judge flips, T=0 | 6.5% | 3.2% | -3.2 pts [-8.4, +1.3] (n.s.) |
| pass rate | 63.4% | 60.1% | -3.3 pts [-9.5, +2.2] (n.s.) |

| model | pass rate, original -> rewritten | judges disagree |
|---|---|---|
| MiniMax M3 | 93% -> 90% | 18% -> 5% |
| Kimi K3 | 88% -> 81% | 14% -> 5% |
| gpt-oss-120b | 34% -> 30% | 18% -> 5% |

Model order unchanged (Kendall tau 1.00).

*Held-out judge GPT-5.5 (same 77 pairs):*

| | original | rewritten | difference [95% CI] |
|---|---|---|---|
| GPT-5.5 agrees with the panel majority | 87.0% | 98.7% | +11.7 pts [+3.9, +19.5] |
| all four judges agree | 79.2% | 94.8% | +15.6 pts [+6.5, +24.7] |
| GPT-5.5 pass rate | 61% | 60% | -1.3 pts [-9.1, +6.5] |

If the rewrites had only fitted the wording to the three panel judges, GPT-5.5 would not agree with them more.

**Limitations.**
- Small n out of sample: ~3 answers per rewrite (5-8 for the arbitration tasks); 2 round-4 rewrites untested.
- 1 of 24 rewrites (non-compete C-024) got worse out of sample and was reverted; the 23-rewrite numbers in
  `results/tables/d1_oos.md` are therefore optimistic, and the 24-rewrite numbers above are the headline.
- Same-judge consistency at T=0 improves less clearly than cross-judge agreement.
- None of the rewrites is a pure clarification: each picks a reading. 6 go against the judges' majority and
  several change difficulty a lot, so they need a rubric author's sign-off: [`docs/d1_signoff.md`](docs/d1_signoff.md).
- Rewrites are ~3.9x longer (290 -> 1,136 characters on average): more judge tokens, more to maintain.

**Cost.** About $170 in API calls: measurement + loop $110, out-of-sample rollouts $38, out-of-sample grading incl. GPT-5.5 ~$20.

**Reproduce** (WSL/Linux, after the Phase 1 setup below):
```bash
python -m lhr.analysis.self_agreement --runs results/runs_phase1_kimi-k3.txt results/runs_phase1-both_gpt-oss-120b.txt
bash scripts/d1_best_of.sh --round 4                      # rounds 1-3: scripts/d1_loop.sh --arm astra
python -m lhr.analysis.rewrite_loop_summary --arms astra  # -> results/tables/d1_rewrite_curve.md
bash scripts/d1_oos.sh rollout k3 && bash scripts/d1_oos.sh rollout gptoss
bash scripts/d1_oos.sh grade <runs-file> [--gpt55]; python -m lhr.judges.grade collect; bash scripts/d1_oos.sh write <runs-file> [--gpt55]
bash scripts/d1_oos.sh report                             # -> results/tables/d1_oos.md
python -m lhr.analysis.d1_figure && python -m lhr.analysis.d1_signoff
```
All verdicts are committed under `results/runs/*/lhr_scores/`, so every table re-computes without API calls.
Interview summary: [`docs/d1_onepager.md`](docs/d1_onepager.md).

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
| D1 Rubric rewrite loop | in-sample, confirmation, out of sample, held-out judge | done (see Direction 1 result above) |
| D2 Synthetic tasks -> SFT | - | planned |
