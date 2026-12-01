# Direction 1: X thread

Figures are in `results/figures/post/`. Each post is kept under 280 characters (checked by the snippet at the end).

---

**1/** [fig1_hook.png]
Say an LLM judge wrongly fails a correct answer on just 2% of rubric criteria.

On a 50-criterion task, a perfect answer then passes only 36% of the time (0.98^50). It fails 64%.

That's how Harvey's LAB benchmark scores: a task counts only if every criterion passes 🧵

**2/**
LAB tasks average 59 criteria, so small per-criterion noise compounds.

I measured it. With DeepSeek V4.1 Flash at T=0 (LAB's setting), the median task's perfect-answer ceiling is 75%, and re-grading the same answer gives the same task result only 63% of the time.

**3/** [fig2_concentration.png]
So I audited where the noise comes from: 15 tasks, 603 criteria, a 3-judge panel (DeepSeek, GLM, Claude Sonnet), each criterion re-graded 4x at T=0 and 5x at T=1.

The noise is not spread evenly. It lives where judges disagree with each other.

**4/**
On the 6.7% of (criterion, answer) pairs where the panel splits, a judge's own re-grade is unstable 29% of the time, vs 0.9% everywhere else: 33x.

Those few pairs hold ~70% of all self-flips. Fix the disagreements and you fix most of the noise.

**5/**
Then I read the judges' reasons on the split pairs.

They rarely disagree about what the answer says. They disagree about what the criterion means.

Same memo, same facts, two readings of one sentence of rubric.

**6/**
Five kinds of ambiguity:
• specificity: is the $2.4M figure required, or an example?
• near-miss: does fixing a clause without flagging it count?
• scope: which entries does "each" cover?
• strength: does "may trigger" satisfy "likely triggered"?
• omission: can silence pass?

**7/**
The near-miss type is the most common.

None of the original criteria say which near-misses fail. A judge has to guess whether "related but not quite" counts, and different judges (and the same judge on different samples) guess differently.

**8/**
The fix: rewrite only the disputed criteria, with guardrails.

GPT-6 Astra sees the criterion, the votes and each judge's reasoning, and must settle the ONE disputed point. A separate checker rejects any rewrite that changes more than that point.

**9/**
A rewrite is kept only if:
• judge splits and self-flips both fall
• stable unanimous verdicts keep their verdict
• planted-error and paraphrase checks keep their expected verdict
• a strong vs weak answer stays clearly separated
• it passes again on fresh re-grades

**10/** [fig3_loop.png]
In-sample, over 4 rounds, panel disagreement on the 34 targeted criteria fell 60% → 18%.

But these criteria were picked because judges split on these exact answers, so this number is inflated by selection. The real test is on answers the loop never saw.

**11/** [fig4_out_of_sample.png]
Out of sample, all 24 rewrites frozen before the test (including one I later reverted):

judges disagree: 16.9% → 3.9% (−13.0 pts, 95% CI [−20.8, −5.2])
same judge flips at T=1: 7.1% → 1.9%
task pass/fail depends on which judge: 13/140 → 8/140

**12/**
Did the rewrites just overfit to my 3 judges?

GPT-5.5 was held out: never used to pick, accept or confirm a rewrite. Its agreement with the panel went 87.0% → 98.7% (+11.7 pts, CI [+3.9, +19.5]), and its pass rate didn't move (61% → 60%).

**13/**
Self-disagreement at T=0 is what LAB actually runs, so I tested it at scale: 10 models, 501 judge x answer x criterion units.

7.4% → 3.0% (−4.4 pts, CI [−7.0, −1.8]); 34 cases fixed vs 12 new, sign test p = 0.002.
The 7 models the loop never saw alone: p = 0.007.

**14/**
One exception I won't hide: on MiniMax M3's answers, T=0 self-flips went up, 2.1% → 8.3%.

And one of the 24 rewrites (a non-compete criterion) got worse out of sample, so I reverted it. The headline numbers still count it.

**15/** [fig5_ranking.png]
Does this scramble the leaderboard?

10 models x 14 tasks: rewriting swaps 2 of 45 model pairs (Kendall τ = 0.91), both near-ties.

For scale: the same judge re-grading the same answers also swaps 2/45. The rewrite moves the ranking no more than grading noise does.

**16/**
What changed in the wording:
• originals that list failing near-misses: 0% → 54%
• say which details are optional: 0% → 75%
• accept equivalent wording: 8% → 88%
• rule on hedging ("may" vs "likely"): 4% → 42%

The rewrites write down the reading judges were guessing at.

**17/** [fig6_short_vs_full.png]
Cost: rewrites are 3.9x longer (290 → 1,136 chars, ~3% more judge tokens).

Is the length needed? A short version, 1-2 sentences settling the disputed point (467 chars), gets ~60% of the gain: disagreement 16.9% → 9.1%, vs 3.9% for the full rewrite, same pass rate.

**18/**
Limits:
• every rewrite picks a reading (6 against the judges' majority): a lawyer or the rubric author should sign off
• small n: ~3 new answers per rewrite, 14 of LAB's 1,251 tasks
• planted-error checks only covered 2 rewritten criteria

**19/**
Takeaways for anyone building rubric rewards or all-pass benchmarks:
1. measure per-criterion noise; all-pass scoring compounds it
2. it concentrates where judges disagree, so audit those first
3. the fix is usually in the rubric, not the judge
4. validate on a held-out judge

**20/**
Code, every verdict, tables and figures (everything re-computes without API calls): github.com/jpei33/rubric-reward-hardening

Total API cost ~$350. Built on Harvey's public LAB benchmark. Feedback welcome, especially from people who write legal rubrics.

---

Check lengths:
```bash
python3 - <<'PY'
import re; s=open('docs/d1_x_thread.md').read().split('---')[1]
for m in re.finditer(r'\*\*(\d+)/\*\*(.*?)(?=\n\*\*\d+/\*\*|\Z)', s, re.S):
    t=re.sub(r'\[fig\S+\]','',m.group(1)+'/'+m.group(2)).strip(); print(m.group(1), len(t))
PY
```
