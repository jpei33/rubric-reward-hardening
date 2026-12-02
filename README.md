# rubric-reward-hardening

**How noisy is LLM-judge grading on Harvey's LAB, and can better-written criteria fix it?** LAB credits a task only
if every rubric criterion passes, so small grading noise decides scores: on the Vals leaderboard the top model passes
96.3% of criteria but 27.1% of tasks. Auditing 20 LAB tasks with 3 judges, I found the judge disagreement is
concentrated in a few criteria (4.5%) that judges *read* differently. Rewriting just those criteria cut judge
disagreement on new answers from 16.9% to 3.9% (95% CI for the drop: 5 to 21 points), raised a held-out judge's
agreement from 87% to 99%, and left the model ranking intact. Every verdict is committed, so all numbers below
re-compute without API calls.

![Out of sample](results/figures/post/fig4_out_of_sample.png)

Contents: [Direction 1 result](#direction-1-result-labs-grading-noise-lives-in-a-few-ambiguous-criteria-and-rewriting-them-removes-most-of-it)
(complete) · [Roadmap](#roadmap) (original RL plan; Direction 2, in progress) · [Quickstart](#quickstart-phase-0) ·
[Status](#status). Running log: [`NOTES.md`](NOTES.md).

## Direction 1 result: LAB's grading noise lives in a few ambiguous criteria, and rewriting them removes most of it

**Why it matters.** LAB gives a task credit only if *every* criterion passes, so per-criterion judge noise
compounds. Re-grading the same answers 4x with the same judge at T=0 (LAB's setting), on 20 tasks / 783 criteria:
a DeepSeek V4.1 Flash re-grade changes at least one of an answer's ~39 verdicts 37% of the time (GLM 5.3 Flash 31%).

**Finding 1: the noise is concentrated, but not all of it.** On the 35 criteria a 3-judge panel splits on (4.5% of
criteria), a DeepSeek re-grade disagrees with the previous grade 13.3% of the time vs 0.96% on the other 748 (14x;
GLM 3.7% vs 0.85%). They account for about half of DeepSeek's re-grade changes and a fifth of GLM's; the
rest is diffuse ~1% noise spread over every criterion ([`results/tables/d1_noise_budget.md`](results/tables/d1_noise_budget.md);
same result when the grading used to pick the 35 is excluded). Reading the judges' reasons, the disputed cases are
about *what the criterion means* (is the $2.4M figure required or illustrative? does "may trigger" satisfy
"likely triggered"?), not about what the answer says.

![Noise budget](results/figures/post/fig2_noise_budget.png)

**What decides task scores is the judge's reading, not sampling.** Across 10 models x 14 tasks, the same judge
re-grading at T=0 changed 0 of 140 task verdicts (most failed answers miss several criteria, median 4). But which
judge grades matters: on the 70 answers passing >= 90% of criteria, the task score is 14% with DeepSeek, 24% with
Sonnet and 31% with GLM ([`results/tables/d1_nearmiss.md`](results/tables/d1_nearmiss.md)); 19 of them miss by one
criterion, 14 by two. Part of that spread is overall strictness, part is reading disputed criteria differently.

![Same answers, different judge](results/figures/post/fig9_same_answers_by_judge.png)


**Finding 2: five kinds of ambiguity** ([`docs/d1_case_analysis.md`](docs/d1_case_analysis.md)):
specificity (is this exact detail required?), near-miss (does a related point count?), scope (what is being
counted?), strength ("likely" vs "may"), and pass-by-omission. Near-miss is the most common and the best fixed.
None of the 24 original criteria lists a failing near-miss; 54% of the rewrites do. 75% of rewrites say which
details are optional (0% of originals), 88% accept equivalent wording (8%).

**Method.**
1. *Measure* (D1.1): re-grade every criterion of 20 LAB tasks (783 criteria) 4x at T=0 and 5x at T=1 with a panel
   of DeepSeek V4.1 Flash, GLM 5.3 Flash (both T=0) and Claude Sonnet 4.6. Target the 34 criteria the panel
   splits on (2 verified rubric errors excluded; 1 left for a lawyer).
2. *Guarded rewrite loop* (4 rounds; rewriter GPT-6 Astra): the rewriter sees the criterion, the votes and the
   judges' reasons, and must settle the single disputed point. A DeepSeek meaning-checker rejects rewrites that
   change more than that point. A rewrite is kept only if splits and self-flips fall, stable unanimous verdicts
   keep their verdict, planted-error / paraphrase perturbations keep their expected verdict, and a strong-vs-weak
   answer gap stays clear; winners are re-graded on fresh repeats and must pass again.
3. *Test out of sample*: new answers from models and runs the loop never saw, graded in both wordings with the
   same sampling, plus a held-out judge (GPT-5.5) never used to select or accept a rewrite.

**In-sample** (inflated by selection; shown for completeness):

![Rewrite loop, in-sample](results/figures/post/fig3_loop.png)

**Out of sample** (all 24 rewrites as fixed before the test; 1 later reverted, still counted):

![Out of sample](results/figures/post/fig4_out_of_sample.png)

| | original | rewritten | difference [95% CI] |
|---|---|---|---|
| the 3 panel judges disagree (77 answer x criterion pairs, 3 models) | 16.9% | 3.9% | -13.0 pts [-20.8, -5.2] |
| same judge flips on re-grade, T=1 (77 pairs) | 7.1% | 1.9% | -5.2 pts [-9.7, -0.6] |
| same judge flips on re-grade, T=0 (501 judge x answer x criterion units, 10 models) | 7.4% | 3.0% | -4.4 pts [-7.0, -1.8]; 34 fixed / 12 new, sign test p = 0.002 |
| task pass/fail depends on which judge (140 model x task) | 13/140 | 8/140 | 5 fixed, 0 new (p = 0.062) |
| held-out GPT-5.5 agrees with the panel majority | 87.0% | 98.7% | +11.7 pts [+3.9, +19.5] |
| all four judges agree | 79.2% | 94.8% | +15.6 pts [+6.5, +24.7] |
| GPT-5.5 pass rate | 61% | 60% | -1.3 pts [-9.1, +6.5] (n.s.) |

The T=0 result holds without the loop's own models (the 7 new models alone: 7.8% -> 3.0%, p = 0.007) and per judge
for GLM (p = 0.007); DeepSeek's CI excludes zero (p = 0.11). One exception: MiniMax M3 rises 2.1% -> 8.3%.
If the rewrites had only fitted the wording to the panel, GPT-5.5 would not agree with them more.

**The leaderboard survives.** 10 models x 14 tasks, mean criterion pass rate, panel majority: rewriting swaps 2 of
45 model pairs (Kendall tau 0.91), both between near-ties. The same judge re-grading the same answers also swaps
2/45, and swapping one panel judge swaps 1-2/45, so the rewrite moves the ranking no more than grading noise does.
On the rewritten criteria alone, 8/43 pairs swap (tau 0.60): these criteria were the noisy ones. GLM 5.3 Flash
rises on them; this is not self-preference (3 loosened criteria flipped unanimously, all judges).

![Ranking](results/figures/post/fig5_ranking.png)

![T=0 by model](results/figures/post/fig7_t0_by_model.png)

**Does it need the length?** Rewrites are 3.9x longer (290 -> 1,136 characters; ~3% more judge tokens per call).
A short version (one or two sentences settling the disputed point, 467 characters) gets ~60% of the gain:
disagreement 16.9% -> 9.1% vs 3.9% for the full rewrite, with the same pass rate (59.8% vs 60.1%). The gap
concentrates in two scope/near-miss criteria that need the explicit FAIL cases.

![Short vs full](results/figures/post/fig6_short_vs_full.png)

**Limitations.**
- *Agreement is not accuracy.* Each rewrite picks a reading (6 of 24 against the judges' majority, some change
  difficulty). If the reading is wrong, judges now agree on a wrong verdict. Some original wording may also be
  deliberate (e.g. "likely" vs "may" carries legal weight; vagueness can let several valid approaches pass). The
  reading should be chosen by a lawyer or the rubric author inside the loop: [`docs/d1_signoff.md`](docs/d1_signoff.md).
- *Not representative of LAB yet.* 20 of LAB's 1,251 tasks, drawn from a small-task pool (<= 50 criteria, one
  deliverable; 39 criteria per task vs LAB's 59). Out of sample means new answers on the same 14 tasks, not new tasks.
- *Only the concentrated half of the noise.* The diffuse ~1% per-criterion noise (half of DeepSeek's re-grade
  changes) is untouched; it needs repeated / majority grading, not rubric edits.
- Small n: ~3 new answers per rewrite; per-model T=0 numbers rest on ~48 units each. MiniMax M3 gets worse (2.1% ->
  8.3%), 3 criteria get worse at T=0, and 1 of 24 rewrites was reverted (still counted in the headline).
- Rewrites are 3.9x longer; the short version keeps ~60% of the gain.

**Next.** (1) Lawyer-in-the-loop reading choice, scored for accuracy against expert labels rather than agreement;
(2) run the cheap panel-split screen over all 1,251 tasks, including long ones, to size the problem; (3) hold out
whole tasks; (4) cost/benefit of majority-of-k grading for the diffuse noise; (5) effect on a rubric RL reward.

**Cost.** ~$350 in API calls: measurement + loop $110, out-of-sample rollouts + grading $51, 10-model ranking
rollouts $90 and grading (incl. T=0 repeats) $100.

**Reproduce** (WSL/Linux, after the Phase 1 setup below):
```bash
python -m lhr.analysis.self_agreement --runs results/runs_phase1_kimi-k3.txt results/runs_phase1-both_gpt-oss-120b.txt
python -m lhr.analysis.d1_noise_budget                     # -> results/tables/d1_noise_budget.md
bash scripts/d1_best_of.sh --round 4                      # rounds 1-3: scripts/d1_loop.sh --arm astra
bash scripts/d1_oos.sh rollout k3 && bash scripts/d1_oos.sh rollout gptoss
bash scripts/d1_oos.sh grade <runs-file> [--gpt55]; python -m lhr.judges.grade collect; bash scripts/d1_oos.sh write <runs-file> [--gpt55]
bash scripts/d1_oos.sh report                             # -> results/tables/d1_oos.md
bash scripts/d1_rank.sh rollout && bash scripts/d1_rank.sh grade && bash scripts/d1_rank.sh write && bash scripts/d1_rank.sh report
bash scripts/d1_rank.sh t0                                # T=0 repeats -> results/tables/d1_t0.md
python -m lhr.analysis.d1_cases && python -m lhr.analysis.d1_short && python -m lhr.analysis.d1_post_figs
```
All verdicts are committed under `results/runs/*/lhr_scores/`, so every table and figure re-computes without API
calls. Tables: `results/tables/d1_{oos,rank,t0,short,perturb}.md`. Interview summary: [`docs/d1_onepager.md`](docs/d1_onepager.md).
Thread version: [`docs/d1_x_thread.md`](docs/d1_x_thread.md).

## Roadmap

**Original plan (not started): hardened rubric rewards for RL.** Rubric rewards graded by an LLM judge (as used to train Harvey Tenet) can be exploited in specific,
measurable ways. A hardened reward (LLM judge + programmatic checks + penalties) closes most of those exploits
while keeping enough learning signal to train on.
Planned experiment: train the same small model twice on Harvey LAB, once with a naive judge reward and once with the
hardened reward, then evaluate both on signals neither reward saw (cross-family eval judges + held-out
programmatic check families, on a locked test split).

Full plan, scripts, checkpoint tests and eval points: [`docs/plan.html`](docs/plan.html). Running log: [`NOTES.md`](NOTES.md).

**Direction 2 (in progress): synthetic LAB-style tasks for training.** Generate synthetic legal tasks with answer
keys, fine-tune a small student on them, and test on real LAB. So far, supervised fine-tuning on the synthetic data
made the students worse on real LAB (criteria pass 56% for the base model vs 28% and 3% for the two fine-tuned
students, [`results/tables/d2_eval.md`](results/tables/d2_eval.md)); diagnostics and an on-policy distillation run
with a rubric reward are logged in [`NOTES.md`](NOTES.md). Plan: [`docs/d2_plan.html`](docs/d2_plan.html).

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

| Direction | State |
|---|---|
| D1: judge noise audit + rubric rewrite loop | **done**: in-sample, confirmation, out of sample, held-out judge, T=0 across 10 models, ranking, short-version ablation |
| D2: synthetic tasks -> student training | in progress: SFT evaluated (hurt the students); on-policy distillation with a rubric reward being tested |
| Original plan: hardened reward + RL | not started; Phase 0 setup and Phase 1 judge tooling built and reused by D1 |
