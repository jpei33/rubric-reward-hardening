# Making LAB's grading judge-stable: one page

**Question.** Harvey's LAB grades long legal deliverables with an LLM judge, criterion by criterion, and credits a
task only if every criterion passes (on the Vals leaderboard the top model passes 96.3% of criteria but 27.1% of
tasks). If judges disagree on a criterion, the task score is noisy. Where does that noise come from, and can it be
removed without changing what LAB measures?

**Audit.** 20 LAB tasks (783 criteria), answers from Kimi K3 and gpt-oss-120b, 3 judges (DeepSeek V4.1 Flash,
GLM 5.3 Flash, Claude Sonnet 4.6), every criterion re-graded 4x at T=0 and 5x at T=1.
- Even at T=0, a DeepSeek re-grade changes at least one of an answer's ~39 verdicts 37% of the time.
- The noise is clustered: on the 35 criteria (4.5%) the panel splits on, a DeepSeek re-grade disagrees with itself
  13.3% of the time vs 0.96% elsewhere (GLM 3.7% vs 0.85%). These criteria hold about half of DeepSeek's re-grade
  changes; the other half is diffuse ~1% noise on every criterion.
- Reading the judges' reasons, they agree on what the deliverable says and disagree on what the criterion means:
  is a cited figure required or an example, does a related point count, what does "each" cover, does "may trigger"
  satisfy "likely triggered", can an answer pass by never raising the issue.
- What moves task scores is the reading, not sampling: the same judge re-grading at T=0 flipped 0 of 140 task
  verdicts (10 models x 14 tasks), but on the 70 answers passing >= 90% of criteria the task score is 14%, 24% or 31%
  depending on the judge.

**Method: a guarded rewrite loop.** For 34 disputed criteria, GPT-6 Astra rewrites the criterion given the judges'
votes and reasons and must settle the one disputed point. A rewrite is kept only if (1) a checker finds it changes
nothing else, (2) judge splits and self-flips fall, (3) unanimous verdicts keep their verdict, (4) planted-error and
paraphrase perturbations keep their verdict, (5) a strong-vs-weak answer gap stays, and (6) it passes all of that
again on fresh re-grades. 4 rounds; in-sample, judge splits fell 60% -> 18% (inflated by selection).

**Results on answers the loop never saw** (all 24 rewrites frozen first, including one later reverted):
- judges disagree **16.9% -> 3.9%** (-13.0 pts, 95% CI [-20.8, -5.2]); 77 answer x criterion pairs, 3 models
  (Kimi K3 and gpt-oss-120b new rollouts, MiniMax M3 new to the loop)
- **held-out GPT-5.5** (never used in the loop; one of Vals' two LAB judges): agreement with the panel 87% -> 99%
  (+11.7 pts, CI [+3.9, +19.5]); its pass rate flat (61% -> 60%), so the rewrites didn't just loosen criteria
- **T=0 self-disagreement, 10 models, 501 units: 7.4% -> 3.0%** (CI [-7.0, -1.8]; 34 fixed vs 12 new, p = 0.002);
  better for 9 of 10 models, the 7 models new to the loop alone p = 0.007; MiniMax M3 got worse (2.1% -> 8.3%)
- ranking preserved: 2 of 45 model pairs swap (tau 0.91), the same as one judge re-grading (2/45); task verdicts
  that depend on the judge 13 -> 8 of 140 (p = 0.06, not yet significant)
- what the rewrites add: what does NOT count (0% -> 54% of criteria), which details are optional (0% -> 75%),
  equivalent wording counts (8% -> 88%). A 1-2 sentence version gets ~60% of the gain at 40% of the length.

**Consistency is not accuracy.** Each rewrite picks a reading, 6 against the judges' majority; a wrong reading makes
judges agree on a wrong verdict, and some original wording may be deliberate ("likely" vs "may" has legal weight).
The loop finds which criteria need a ruling and proposes one with evidence; a lawyer or rubric author should make
it (sheet: `docs/d1_signoff.md`).

**Why it matters for Harvey Data & Evals.**
- *Eval quality*: much of the reliability gain is in a few dozen criteria, found by measuring disagreement, not by
  adding judges or samples.
- *Rewards*: the same noise is reward noise if criteria are used to train; fixing wording removes it at the source.
- *Process*: a loop that proposes fixes with evidence and leaves the reading to a domain expert scales review
  instead of replacing it.

**Limits / next.** 20 tasks from a small-task pool (<= 50 criteria), not LAB's 1,700+; "out of sample" is new
answers on the same tasks; ~3 new answers per rewrite; the diffuse 1% noise is untouched; one rewriter and one
checker family. Next: lawyer-in-the-loop readings scored against expert labels; screen every LAB task for judge
splits; hold out whole tasks; separate judge strictness from interpretation.

**Numbers**: ~$350 API total. Code: `lhr/criteria/rewrite.py`, `lhr/analysis/{self_agreement,d1_noise_budget,
d1_nearmiss,oos,d1_rank,d1_t0,d1_short}.py`, `scripts/d1_*.sh`. Figures: `results/figures/post/`.
