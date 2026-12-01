# Direction 1: X thread (13 posts)

Attach the figure named after a post (`results/figures/post/`). Previews: `results/figures/post/thread/`.
Sources: Vals HLAB leaderboard (vals.ai/benchmarks/hlab, 2026-11-19); LAB size from Mercor's Harvey LAB page (1,749 public tasks, 100k+ criteria). Post 2-3 numbers: results/tables/d1_nearmiss.md.

**1/13** [fig8_criteria_vs_tasks.png]

Harvey's LAB ranks frontier models on public leaderboards. It grades strictly: a task counts only if all of its ~57 criteria pass.

On @ValsAI's board, Gemini 4 Argon passes 96.3% of criteria but 27.1% of tasks.

How much of that gap is the model, and how much is the judge? 🧵

**2/13** [fig9_same_answers_by_judge.png]

I ran 10 models on 14 LAB tasks and graded every answer with 3 judges.

On the 70 answers passing ≥90% of criteria (mean 95.7%, close to Argon), the task score is 14% with DeepSeek V4.1 Flash, 24% with Claude Sonnet 4.6, 31% with GLM 5.3 Flash.

Same answers.

**3/13**

Most of the gap is real: a failed answer misses a median of 4 criteria.

But the margin is thin. Of those 70 strong answers, 16 pass, 19 miss by exactly one criterion and 14 by two. 8 fail only on criteria the judges split on: which judge you ask decides the task.

**4/13** [fig2_noise_budget.png]

Is it random noise? Mostly not: DeepSeek re-grading at T=0 (LAB's setting) changed 0 of 140 task verdicts.

It's judges disagreeing with each other, concentrated in 35 of 783 criteria (4.5%). There, a judge also contradicts itself 13% of the time vs 1% elsewhere.

**5/13**

I read the judges' reasons. They agree on what the answer says. They disagree on what the criterion means:

• is the $2.4M figure required, or an example?
• does "may trigger" satisfy "likely triggered"?
• does a fix without flagging it count?
• which entries does "each" cover?

**6/13**

The fix: rewrite only the disputed criteria. GPT-6 Astra sees the judges' reasons and settles ONE point; a checker rejects broader changes; a rewrite is kept only if it holds on fresh re-grades.

Then I froze all 24 rewrites and tested on new models' answers and a held-out judge.

**7/13** [fig4_out_of_sample.png]

On answers the loop never saw:

• judges disagree 16.9% → 3.9% (−13.0 pts, 95% CI [−20.8, −5.2])
• held-out GPT-5.5, never used to pick a rewrite, agrees with the panel 87% → 99%
• its pass rate barely moves (61% → 60%): the rewrites didn't just make criteria easier

**8/13** [fig7_t0_by_model.png]

Does it hold up across repeats? At T=0 over 10 models, a judge contradicting itself on a rewritten criterion: 7.4% → 3.0% (CI [−7.0, −1.8], 34 fixed vs 12 new, p = 0.002).

Better for 9 of 10 models. MiniMax M3 goes the other way (2.1% → 8.3%) on ~48 units.

**9/13** [fig5_ranking.png]

Back to task scores. Task verdicts that depend on the judge: 13 → 8 of 140. The judge spread in task passes narrows from 10-22 to 10-18.

And the leaderboard survives: 2 of 45 model pairs swap (τ = 0.91), the same as re-grading with one judge (2/45).

**10/13** [fig6_short_vs_full.png]

Why it works: rewrites write down the reading judges were guessing at. 0% → 54% list the near-misses that fail; 0% → 75% say which details are optional.

Ablation: 1-2 sentences settling only the disputed point get ~60% of the gain. The settled point does the work, not length.

**11/13**

Where it falls short:

• agreement ≠ accuracy. Each rewrite picks a reading (6 against the judges' majority). Pick wrong and judges agree on a wrong verdict
• some wording may be deliberate: "likely" vs "may" carries legal weight. A lawyer should pick the reading

**12/13**

Also:

• 20 tasks from a small-task pool (≤50 criteria), not LAB's full 1,700+
• "out of sample" = new answers on the same tasks
• only 24 criteria rewritten, so most of the judge spread remains: DeepSeek is still stricter overall
• rewrites are 3.9x longer

**13/13**

Next: a lawyer picks the reading inside the loop, scored vs expert labels; screen every LAB task for judge splits; hold out whole tasks; separate judge strictness from interpretation.

Code + every verdict (re-computes without API calls): github.com/jpei33/rubric-reward-hardening
