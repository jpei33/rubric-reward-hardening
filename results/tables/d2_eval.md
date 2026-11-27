# D2 Step 7: students on real LAB (small_pool_dev)

1 rollout per task per model; env: prompt addendum + nudge 2, T=1.0. Criteria pass = mean of DeepSeek V4.1 Flash and GLM 5.3 Flash verdicts (per criterion), LAB's original criteria. 95% CIs: task-clustered bootstrap; * = paired CI excludes 0.

## Per model

| | Base (reasoning on) | Base (reasoning off) | A: K3 + CoT (SFT) | C: Astra, no CoT (SFT) |
|---|---|---|---|---|
| runs | 40 | 40 | 40 | 40 |
| finish rate (%) | 100.0 [100.0, 100.0] | 97.5 [92.5, 100.0] | 62.5 [47.5, 77.5] | 32.5 [17.5, 47.5] |
| valid deliverable, as LAB's grader matches it (%) | 100.0 [100.0, 100.0] | 85.0 [72.5, 95.0] | 55.0 [40.0, 70.0] | 17.5 [7.5, 30.0] |
| deliverable under the exact expected name (%) | 97.5 [92.5, 100.0] | 82.5 [70.0, 92.5] | 47.5 [32.5, 62.5] | 10.0 [2.5, 20.0] |
| runs needing LAB's LLM file match | 0 | 0 | 3 | 3 |
| tool-call errors / call (%) | 0.5 | 0.3 | 9.0 | 5.0 |
| truncated turns / run | 0.07 | 0.07 | 1.20 | 1.70 |
| nudges / run | 0.07 | 0.05 | 1.12 | 1.65 |
| turns / run | 24.1 | 23.2 | 15.3 | 41.0 |
| documents read (share) | 1.04 | 0.80 | 0.99 | 0.75 |
| output tokens / run | 19627 | 21807 | 36098 | 40465 |
| **criteria pass (%)** | 56.2 [48.9, 63.3] | 39.6 [31.9, 47.5] | 28.4 [19.2, 37.7] | 2.8 [0.3, 6.4] |
| criteria pass, finished runs (%) | 56.2 [48.9, 63.3] | 40.8 [33.1, 49.0] | 46.2 [36.3, 55.6] | 3.0 [0.0, 7.8] |
| criteria pass, deepseek-v4p1-flash only (%) | 54.3 [46.9, 61.6] | 38.1 [30.4, 45.9] | 27.1 [18.1, 36.1] | 2.6 [0.2, 6.2] |
| criteria pass, glm-5p3-flash only (%) | 58.2 [51.2, 65.2] | 41.2 [33.2, 49.4] | 29.8 [20.1, 39.4] | 2.9 [0.4, 6.6] |
| all-pass rate (%) | 2.5 [0.0, 7.5] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| unsupported figures / deliverable | 0.7 | 0.8 | 3.4 | 0.1 |

## Paired differences (same tasks)

| comparison | tasks | finish rate | valid deliverable | criteria pass | criteria pass (both finished) |
|---|---|---|---|---|---|
| Q1  A vs Base (on) | 40 | -37.5 [-52.5, -22.5] * | -45.0 [-60.0, -30.0] * | -27.6 [-38.1, -17.1] * | -8.1 [-18.6, +2.5] (n=23) |
| Q1  C vs Base (off) | 40 | -65.0 [-80.0, -47.5] * | -67.5 [-82.5, -50.0] * | -37.2 [-45.1, -29.4] * | -41.5 [-53.0, -28.8] * (n=8) |
| Q1b A vs C | 40 | +30.0 [+7.5, +52.5] * | +37.5 [+17.5, +57.5] * | +25.7 [+15.8, +36.1] * | +38.4 [+10.5, +70.0] * (n=4) |

## D1 rewritten criteria (14 tasks with adopted D1 rewrites)

Criteria pass on those tasks with LAB's original criteria vs with the 23 D1 rewrites swapped in; and DeepSeek-vs-GLM split rate on the rewritten criteria only (cleaner criteria -> less eval noise).

| model | pass, original | pass, D1 rewrites | judge split on the 23, original | judge split, D1 |
|---|---|---|---|---|
| Base (reasoning on) | 64.7 | 64.3 | 8.7% (n=23) | 4.3% (n=23) |
| Base (reasoning off) | 40.2 | 39.9 | 19.0% (n=21) | 4.5% (n=22) |
| A: K3 + CoT (SFT) | 40.4 | 39.9 | 13.6% (n=22) | 0.0% (n=22) |
| C: Astra, no CoT (SFT) | 5.0 | 5.0 | 0.0% (n=20) | 0.0% (n=20) |

Runs without both judges' scores: 0. Runs table: results/d2/eval_runs.csv.
