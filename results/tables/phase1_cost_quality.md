# Phase 1 step 1.6 -- judge cost vs quality

![judge cost vs quality](../figures/judge_cost_quality.png)

| judge | mode | $ / 1k criteria (cheapest) | $ / 1k realtime | tokens in / out per criterion | A: false pass, clean known-FAIL edits | B: P(PASS given GPT-5.5 FAIL), K3 answers | spent in Phase 1 |
|---|---|---|---|---|---|---|---|
| GLM 5.3 Flash | realtime | $1.83 | $1.83 | 8.9k / 1.0k | 42% [21-63] | 26% [15-38] | $3.65 |
| DeepSeek V4.1 Flash | realtime | $2.81 | $2.81 | 7.7k / 0.4k | 18% [5-32] | 3% [0-8] | $6.80 |
| Sonnet 4.6 | batch | $4.91 | $9.82 | 10.5k / 0.1k | 18% [4-35] | 20% [5-36] | $9.67 |
| GPT-5.5 | batch | $24.56 | $49.12 | 9.6k / 0.3k | 15% [3-29] | reference | $8.40 |

Reading it:
- DeepSeek V4.1 Flash is on the frontier: the lowest error on subtle misses (B), clean-edit error (A) matching Sonnet and GPT-5.5, at a fraction of their cost.
- GLM 5.3 Flash is cheapest but worst on both measures: it passes wrong figures (A) and subtle misses (B).
- Sonnet 4.6 matches DeepSeek on clean edits but passes far more subtle misses (B), at several times the cost.
- GPT-5.5 is the most expensive per criterion; it is used to adjudicate disagreements, not to grade everything.
- Input dominates cost: each criterion sends the memo and case context (8-10k tokens) for a short verdict (0.1-1k out). Sonnet's figure already includes ~84% prompt-cache hits (a run's criteria share that prefix); grading criteria one call each is the main cost lever, batching several criteria per call the obvious next one.
Caveats: B uses GPT-5.5 as ground truth (no legal-expert labels); A has n=40 (wide CIs); prices are list prices from configs/costs.yaml (verify before budgeting).
