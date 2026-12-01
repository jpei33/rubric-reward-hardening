# Direction 1: X thread (13 posts)

Attach the figure named after a post (`results/figures/post/`). Previews: `results/figures/post/thread/`.
Sources: Vals HLAB leaderboard (vals.ai/benchmarks/hlab, v1.1, 120 held-out tasks, 2026-11-19); LAB size from Mercor's Harvey LAB page (1,749 tasks). Tables: results/tables/d1_{noise_budget,nearmiss,oos,t0,rank,short}.md.

**1/13** [fig10_vals_leaderboard.png]

Harvey's LAB is now on public leaderboards as frontier models ship. Grading is all-or-nothing: a task counts only if every rubric criterion passes (~60/task).

On @ValsAI's leaderboard, the top model (Gemini 4 Argon) has a 96.3% criteria pass rate but just a 27.1% task score on a 120-task held-out set.

How much of this gap is from models missing a few criteria, and how much is noise?

**2/13**

So I audited LAB myself: 20 tasks, 783 criteria, answers from 2 models, 3 LLM judges (DeepSeek V4.1 Flash, GLM 5.3 Flash, Claude Sonnet 4.6), each criterion re-graded 4x at T=0, 5x at T=1.

Do judges agree with each other? With themselves? Is the noise even or clustered?

**3/13** [fig2_noise_budget.png]

Even at T=0, a DeepSeek re-grade changes at least one of an answer's ~39 verdicts 37% of the time.

But it's clustered. On the 35 criteria (4.5%) where the 3 judges split, a judge contradicts its own previous grade 13% of the time. On the other 748: 1%.

**4/13**

Why there? Judges agree on the deliverable but read the criterion differently:

• It names a $2.4M note. Is the amount required or an example?
• It asks for "severity ratings". Does calling an issue "strongest ground" count?
• It says "likely triggered". Does "may trigger" pass?

**5/13** [fig9_same_answers_by_judge.png]

Does it move task scores? I ran 10 models on 14 of the tasks. On the 70 answers passing ≥90% of criteria, the task score is 14% (DeepSeek), 24% (Sonnet), 31% (GLM). Same answers.

19 of them miss by one criterion, 14 by two. Same-judge re-grades at T=0 flip 0 of 140 tasks.

**6/13**

So the noise that decides tasks isn't sampling. It's under-specified criteria, which each judge resolves differently.

Can rewriting just those criteria make grading close to deterministic, without changing what LAB measures? I built a loop that hill-climbs judge disagreement.

**7/13** [fig3_loop.png]

GPT-6 Astra sees the criterion and the judges' reasons and settles ONE disputed point. A checker rejects anything broader.

Kept only if splits and self-flips fall, unanimous verdicts and planted-error checks hold, and it passes fresh re-grades. 4 rounds: 60% → 18% in-sample.

**8/13** [fig4_out_of_sample.png]

In-sample is inflated by selection, so I froze all 24 rewrites and graded new answers (3 models, one new to the loop):

• judges disagree 16.9% → 3.9% (−13.0 pts, 95% CI [−20.8, −5.2])
• held-out GPT-5.5, one of Vals' two judges, agrees with the panel 87% → 99% (CI [+3.9, +19.5])

**9/13** [fig7_t0_by_model.png]

Self-disagreement at T=0, 10 models, 501 units: 7.4% → 3.0% (CI [−7.0, −1.8]; 34 fixed vs 12 new, sign test p = 0.002).

Better for 9 of 10 models; the 7 models new to the loop alone give p = 0.007. MiniMax M3 goes the other way (2.1% → 8.3%).

**10/13** [fig5_ranking.png]

Not just easier criteria: GPT-5.5's pass rate is flat (61% → 60%).

Leaderboard preserved: 2 of 45 model pairs swap (τ = 0.91), the same as a re-grade with one judge (2/45).

Task verdicts that depend on the judge: 13 → 8 of 140 (p = 0.06, not yet significant).

**11/13** [fig6_short_vs_full.png]

What the rewrites change: listing the near-misses that fail (0% → 54% of criteria), saying which details are optional (0% → 75%), accepting equivalent wording (8% → 88%).

Ablation: 1-2 sentences settling only the disputed point get ~60% of the gain, at 40% of the length.

**12/13**

Consistency is not accuracy. Each rewrite picks a reading, 6 against the judges' majority. Pick wrong and judges agree on a wrong verdict.

Some wording may be deliberate ("likely" vs "may" has legal weight). The loop finds which criteria need a ruling; lawyers should make it.

**13/13**

Limits: 20 tasks from a small-task pool, not LAB's 1,700+; "out of sample" means new answers on the same tasks; the diffuse 1% noise is untouched.

Next: lawyers in the loop, scored vs expert labels; screen every task; hold out whole tasks.

github.com/jpei33/rubric-reward-hardening
