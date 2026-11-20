# Making LAB's grading judge-stable: one page

**Question.** Harvey's LAB grades long legal deliverables with an LLM judge, criterion by criterion. If two good
judges (or one judge twice) disagree on a criterion, the score and any reward built on it are noisy. Where does that
noise come from, and can it be removed without changing what LAB measures?

**Finding 1: the noise is wording, not sampling.** Re-grading every criterion 4x at temp 0 and 5x at temp 1:
self-disagreement is small overall (DeepSeek 2.8%, GLM 1.9% at T=0), but concentrated. Answers the judges split on
are 33x more unstable; 35 high-disagreement criteria are 12.5x more unstable. Reading them, each leaves one point
open: is the exact figure required, does an implicit fix count, "likely" vs "may", what does a threshold count.

**Method: a guarded rewrite loop.** For 34 such criteria, GPT-6 Astra rewrites the criterion given the judges' votes
and reasons and must settle the disputed point. A rewrite is kept only if (1) an independent checker finds it changes
nothing except the disputed point, (2) splits and repeat-flips fall, (3) answers all judges agreed on keep their
verdict, (4) planted-error / paraphrase perturbations keep their verdict, (5) a strong-vs-weak answer gap stays, and
(6) it passes all of that again on fresh, independent re-grades. 4 rounds, best-of-3 in the last.

**Result in-sample** (34 criteria): judges disagree 60% -> 18%; same-judge flips 16% -> 5% (T=0), 29% -> 10% (T=1);
pass rates over all 603 criteria unchanged. Inflated by selection, so I didn't stop there.

**Result out of sample** (the number to quote): 51 new answers from 3 models (K3, gpt-oss-120b, MiniMax M3) the loop
never saw, every rewrite graded in both wordings:
- judges disagree **16.9% -> 3.9%** (-13.0 pts, 95% CI [-20.8, -5.2]); same-judge flips at T=1 7.1% -> 1.9%
- model order unchanged (MiniMax > K3 > gpt-oss, Kendall tau 1.00); pass rate -3 pts (n.s.)
- **held-out judge GPT-5.5**, never used anywhere in the loop: agrees with the panel 87% -> 99%; all four judges agree
  79% -> 95%; its own pass rate flat. So the rewrites didn't just fit the wording to my three judges.

**What I'd tell a rubric author.** 23 rewrites proposed, each picks a reading; 6 go against the judges' majority and
some change difficulty a lot (e.g. "ISRA *likely* triggered" now required, not "may") - a lawyer should sign off
(sheet: `docs/d1_signoff.md`). 1 rewrite failed out of sample and was reverted; I report the pre-registered
24-rewrite numbers so that choice doesn't flatter the result. Rewrites are ~4x longer.

**Why it matters for Harvey Data & Evals.**
- *Eval quality*: the cheapest reliability gain is in a few dozen criteria, found by measuring disagreement, not by
  adding judges or samples.
- *Rewards*: the same noise is reward noise if criteria are used to train (RL on rubric rewards); fixing wording
  removes it at the source.
- *Process*: a loop that proposes fixes with evidence (votes, guardrails, held-out checks) and leaves the reading to
  a domain expert scales review instead of replacing it.

**Limits / next.** ~3 new answers per rewrite; T=0 self-consistency improves less clearly; one rewriter and one
checker family. Next: run the loop over all of LAB's high-disagreement criteria with an expert in the loop; then
Direction 2 - synthetic LAB-like tasks -> teacher rollouts -> ensemble-filtered SFT of a small open model (<= $300),
graded with the hardened rubric.

**Numbers**: ~$170 API total. Code: `lhr/criteria/rewrite.py`, `lhr/analysis/{self_agreement,rewrite_eval,oos}.py`,
`scripts/d1_*.sh`. Figure: `results/figures/d1_summary.png`.
