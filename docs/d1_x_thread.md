# Direction 1: X thread (12 posts)

Attach the figure named after a post (`results/figures/post/`). Previews: `results/figures/post/thread/`.
Sources: Vals HLAB leaderboard (vals.ai/benchmarks/hlab, v1.1, 120 held-out tasks, 2026-11-19); LAB size from Mercor's Harvey LAB page (1,749 tasks). Tables: results/tables/d1_{noise_budget,oos,t0,rank,short}.md.

**1/12** [fig10_vals_leaderboard.png]

Harvey's LAB is now on public leaderboards as frontier models ship. Grading is all-or-nothing: a task counts only if every rubric criterion passes (~60/task).

On @ValsAI's leaderboard, the top model (Gemini 4 Argon) has a 96.3% criteria pass rate but just a 27.1% task score on a 120-task held-out set.

How much of this gap is from models missing a few criteria, and how much is noise?

**2/12** [fig2_noise_budget.png]

So I audited LAB myself: 20 tasks, 783 criteria, answering from 2 models (Kimi K3, gpt-oss-120B), 3 LLM judges (DeepSeek V4.1 Flash, GLM 5.3 Flash, Claude Sonnet 4.6), each criterion re-graded 4x at T=0, 5x at T=1.

At T=0, a DeepSeek re-grade changes at least one of an answer's 39 verdicts 37% of the time. These regrading flips are clustered. On the 35 criteria (4.5% of total) where the 3 judges split decisions, judges self-disagree 13% of the time. On the others, just around 1%.

**3/12**

From the judge's reasoning traces, judges almost always agree on what the deliverable means. The disagreement comes from how to read certain criteria:
- Criteria names a $2.4M note. Is the amount required or an example?
- Criterion asks for "severity ratings". Does calling an issue "strongest ground" count?
- Criterion says "likely triggered". Does "may trigger" pass?

**4/12**

So the noise that decides tasks isn't sampling. It's under-specified criteria, which each judge resolves differently.

Can rewriting just those criteria make grading closer to deterministic, without changing what LAB measures? I built a loop that hill-climbs judge's self-disagreement rate to test this.

**5/12** [fig3_loop.png]

The loop: GPT-6 Astra sees a disputed criterion plus every judge's verdict and reasoning, and rewrites it to settle that ONE point. A checker rejects broader changes.

A rewrite is kept only if judge splits and self-flips both fall and it passes again on fresh re-grades.

**6/12** [fig4_out_of_sample.png]

In-sample, splits on the 34 targeted criteria fell 60% → 18% over 4 rounds, but those criteria were picked for splitting.

So I froze all 24 rewrites and graded new answers (3 models, one new to the loop). Judges disagree: 16.9% → 3.9% (−13.0 pts, 95% CI [−20.8, −5.2]).

**7/12**

Did the rewrites just fit my 3 judges? GPT-5.5 never touched the loop, and it's one of Vals' two LAB judges. Its agreement with the panel: 87% → 99% (+11.7 pts, CI [+3.9, +19.5]).

Its pass rate stays flat (61% → 60%), so the criteria didn't just get easier.

**8/12** [fig7_t0_by_model.png]

Self-disagreement at T=0 across 10 models (501 judge × answer × criterion units): 7.4% → 3.0% (CI [−7.0, −1.8]; 34 fixed vs 12 new, sign test p = 0.002).

Better for 9 of 10 models; the 7 models new to the loop alone give p = 0.007. MiniMax M3 goes the other way (2.1% → 8.3%).

**9/12** [fig5_ranking.png]

Does it change what LAB measures? The model ranking barely moves: 2 of 45 pairs swap (τ = 0.91), the same as re-grading with one judge (2/45).

Task verdicts that depend on which judge grades: 13 → 8 of 140 (5 fixed, 0 new; p = 0.06, not yet significant).

**10/12** [fig6_short_vs_full.png]

What the rewrites change: listing the near-misses that fail (0% → 54% of criteria), saying which details are optional (0% → 75%), accepting equivalent wording (8% → 88%).

Ablation: 1-2 sentences settling only the disputed point get ~60% of the gain at 40% of the length.

**11/12**

Consistency is not accuracy. Each rewrite picks a reading, 6 against the judges' majority. Pick wrong and judges agree on a wrong verdict.

Some wording may be deliberate ("likely" vs "may" has legal weight). The loop finds which criteria need a ruling; lawyers should make it.

**12/12**

Limits: 20 tasks from a small-task pool, not LAB's 1,700+; "out of sample" means new answers on the same tasks; the diffuse 1% noise is untouched.

Next: lawyers in the loop, scored vs expert labels; screen every task; hold out whole tasks.

github.com/jpei33/rubric-reward-hardening
