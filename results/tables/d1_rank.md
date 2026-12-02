# D1 ranking check: model order under original vs rewritten criteria, and under grading noise

10 models, 14 tasks every model completed (24 rewritten criteria live on them, all pre-registered rewrites incl. the one reverted after the oos test).

## Does rewriting reorder the models?

| score | Kendall tau (original vs rewritten) | pairs that swap | 95% CI of swap share |
|---|---|---|---|
| pass rate on the rewritten criteria (panel) | 0.60 | 8/43 | [4%, 32%] |
| LAB-style criteria pass rate (panel) | 0.91 | 2/45 | [0%, 9%] |
| LAB-style all-pass (panel) | 0.80 | 0/36 | [0%, 10%] |
| LAB-style criteria pass rate (DeepSeek only) | 0.96 | 1/45 | [0%, 7%] |

## How much does grading noise alone reorder them? (original wording, criteria pass rate)

| comparison | Kendall tau | pairs that swap | 95% CI of swap share |
|---|---|---|---|
| DeepSeek vs a DeepSeek regrade (T=0) | 0.91 | 2/45 | [0%, 9%] |
| DeepSeek vs GLM | 0.96 | 1/45 | [0%, 11%] |
| DeepSeek vs Sonnet | 0.91 | 2/45 | [0%, 11%] |
| GLM vs Sonnet | 0.96 | 1/45 | [0%, 13%] |

## Task-level all-pass: how often does the verdict on a whole task depend on the judge?

| judges | original | rewritten |
|---|---|---|
| DeepSeek vs GLM | 8.6% | 5.7% |
| DeepSeek vs Sonnet | 5.0% | 2.1% |
| GLM vs Sonnet | 5.0% | 3.6% |
| all three judges unanimous? (not unanimous) | 9.3% (13/140) | 5.7% (8/140) |

Model x task pairs whose task verdict stopped depending on the judge: 5; started depending on it: 0 (two-sided sign test p = 0.062). Only the rewritten criteria differ between the columns.

## Per model

| model | rewritten criteria, orig → rw | LAB-style criteria pass (panel), orig → rw | all-pass (panel), orig → rw |
|---|---|---|---|
| muse-spark-open (d1rank) | 77% → 75% | 95.0% → 94.8% | 29% → 29% |
| qwen3p8-max (d1rank-both) | 79% → 73% | 94.4% → 93.9% | 21% → 14% |
| kimi-k3 (d1oos) | 82% → 76% | 94.1% → 93.5% | 29% → 21% |
| deepseek-v4p1-flash (d1rank-both) | 79% → 71% | 92.4% → 92.2% | 7% → 7% |
| claude-haiku-5-5 (d1rank) | 77% → 65% | 92.2% → 91.7% | 7% → 7% |
| glm-5p3-flash (d1rank) | 74% → 84% | 92.1% → 92.4% | 21% → 14% |
| minimax-m3 (d1oos-both) | 91% → 86% | 89.7% → 89.5% | 0% → 0% |
| gpt-6-luna (d1rank) | 74% → 59% | 84.0% → 83.3% | 0% → 0% |
| gpt-5.4-mini (d1rank) | 61% → 54% | 56.2% → 55.6% | 0% → 0% |
| gpt-oss-120b (d1oos-both) | 35% → 35% | 42.7% → 42.6% | 0% → 0% |
