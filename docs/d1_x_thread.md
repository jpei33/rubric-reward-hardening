# Direction 1: X thread (13 posts)

Rendered cards: one PNG per post (`post_01.png` ... `post_13.png`). Figures from `results/figures/post/`.

**1/13** [fig2_noise_budget.png]

Harvey's LAB benchmark gives a task credit only if every rubric criterion passes, so judge noise compounds.

I re-graded the same answers 4x with the same judge at T=0 (LAB's setting). With DeepSeek V4.1 Flash, 37% of re-grades changed at least one verdict. 🧵

**2/13**

The noise is concentrated. 35 of 783 criteria (4.5%) are ones a 3-judge panel splits on. There, a DeepSeek re-grade disagrees with itself 13% of the time; elsewhere, 1%.

A task with 3 of them: a perfect answer's verdict flips on re-grade 1 − 0.87³ ≈ 35% of the time.

**3/13**

I read the judges' reasons. They agree on what the answer says. They disagree on what the criterion means:

• is the $2.4M figure required, or an example?
• does "may trigger" satisfy "likely triggered"?
• does a fix without flagging it count?
• which entries does "each" cover?

**4/13**

So I rewrote only the disputed criteria. GPT-6 Astra sees the votes and reasons and must settle the ONE disputed point.

A rewrite is kept only if disagreement falls, stable verdicts and planted-error checks hold, and it passes again on fresh re-grades.

**5/13**

In-sample gains are inflated by selection (60% → 18%), so I froze all 24 rewrites first, including one that later failed, then tested on:

• new answers from models the loop never saw
• a held-out judge (GPT-5.5) never used to pick a rewrite
• repeated grades, CIs, sign tests

**6/13** [fig4_out_of_sample.png]

On new answers:

• judges disagree 16.9% → 3.9% (−13.0 pts, 95% CI [−20.8, −5.2])
• held-out GPT-5.5 agrees with the panel 87% → 99%
• GPT-5.5's pass rate barely moves (61% → 60%), so the rewrites didn't just make criteria easier

**7/13** [fig7_t0_by_model.png]

Does it hold up across repeats? At T=0 over 10 models: self-disagreement 7.4% → 3.0% (CI [−7.0, −1.8], 34 fixed vs 12 new, p = 0.002).

Better for 9 of 10 models; 13 criteria improve, 3 get worse. MiniMax M3 goes the other way (2.1% → 8.3%) on ~48 units.

**8/13** [fig5_ranking.png]

Is the change bigger than noise? Rewriting swaps 2 of 45 model pairs (τ = 0.91). Re-grading the same answers with the same judge also swaps 2/45: the ranking moves no more than grading noise.

Judge-dependent task verdicts: 13 → 8 of 140 (p = 0.06, not yet significant).

**9/13** [fig6_short_vs_full.png]

Why it works: rewrites write down the reading judges were guessing at. 0% → 54% list the near-misses that fail; 0% → 75% say which details are optional.

Ablation: 1-2 sentences settling only the disputed point get ~60% of the gain. The settled point does the work, not length.

**10/13**

Falls short (1): agreement ≠ accuracy. Each rewrite picks a reading, 6 against the judges' majority. Pick wrong and judges agree on a wrong answer.

Some wording may be deliberate: "likely" vs "may" can carry legal weight; vagueness can let several valid approaches pass.

**11/13**

Falls short (2):

• 20 of LAB's 1,251 tasks, from a small-task pool (≤50 criteria, 39 per task vs LAB's 59)
• "out of sample" = new answers on the same tasks, not new tasks
• the diffuse 1% noise on the other 748 criteria is untouched: half of DeepSeek's re-grade changes

**12/13**

What I'd test next:

1. a lawyer picks the reading in the loop; score accuracy vs expert labels, not agreement
2. the cheap panel-split screen on all 1,251 tasks, incl. long ones
3. hold out whole tasks
4. majority-of-k grading for the diffuse noise
5. effect as an RL reward

**13/13**

Code, every verdict, tables and figures (all re-compute without API calls): github.com/jpei33/rubric-reward-hardening

~$350 of API calls, built on Harvey's public LAB.

If you write legal rubrics: I'd most like to know which of these readings you'd pick.
