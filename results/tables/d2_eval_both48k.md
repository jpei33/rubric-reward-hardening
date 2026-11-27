# D2 Step 7: students on real LAB (small_pool_dev) -- variant both48k

1 rollout per task per model; env: prompt addendum + nudge 2, T=1.0, per-turn generation cap 48k tokens. Criteria pass = mean of DeepSeek V4.1 Flash and GLM 5.3 Flash verdicts (per criterion), LAB's original criteria. 95% CIs: task-clustered bootstrap; * = paired CI excludes 0.

## Per model

| | Base (reasoning on) | Base (reasoning off) | A: K3 + CoT (SFT) | C: Astra, no CoT (SFT) |
|---|---|---|---|---|
| runs | 40 | 40 | 40 | 40 |
| finish rate (%) | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 87.5 [77.5, 97.5] | 55.0 [40.0, 70.0] |
| valid deliverable, as LAB's grader matches it (%) | 95.0 [87.5, 100.0] | 90.0 [80.0, 97.5] | 72.5 [57.5, 85.0] | 30.0 [17.5, 45.0] |
| deliverable under the exact expected name (%) | 92.5 [82.5, 100.0] | 85.0 [72.5, 95.0] | 67.5 [52.5, 82.5] | 27.5 [15.0, 42.5] |
| runs needing LAB's LLM file match | 0 | 0 | 3 | 2 |
| tool-call errors / call (%) | 0.2 | 0.2 | 6.1 | 2.8 |
| truncated turns / run | 0.00 | 0.00 | 0.60 | 0.62 |
| nudges / run | 0.03 | 0.05 | 0.95 | 1.25 |
| turns / run | 22.0 | 22.9 | 18.2 | 42.9 |
| documents read (share) | 0.97 | 0.81 | 0.92 | 0.72 |
| output tokens / run | 20763 | 16208 | 61227 | 69177 |
| **criteria pass (%)** | 53.8 [45.2, 61.9] | 47.1 [38.6, 55.6] | 27.6 [19.6, 36.1] | 10.8 [4.0, 19.0] |
| criteria pass, finished runs (%) | 53.8 [45.2, 61.9] | 47.1 [38.6, 55.6] | 31.8 [23.2, 40.9] | 24.7 [11.9, 39.9] |
| criteria pass, deepseek-v4p1-flash only (%) | 52.4 [43.8, 60.4] | 45.3 [36.9, 53.9] | 26.0 [18.2, 34.3] | 10.1 [3.7, 17.7] |
| criteria pass, glm-5p3-flash only (%) | 55.3 [46.4, 63.3] | 48.9 [40.4, 57.3] | 29.2 [21.0, 38.1] | 11.6 [4.2, 20.4] |
| all-pass rate (%) | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| unsupported figures / deliverable | 0.9 | 1.6 | 16.5 | 2.2 |

## Paired differences (same tasks)

| comparison | tasks | finish rate | valid deliverable | criteria pass | criteria pass (both finished) |
|---|---|---|---|---|---|
| Q1  A vs Base (on) | 40 | -12.5 [-22.5, -2.5] * | -22.5 [-37.5, -7.5] * | -23.7 [-33.9, -13.2] * | -19.8 [-30.3, -9.4] * (n=33) |
| Q1  C vs Base (off) | 40 | -45.0 [-60.0, -30.0] * | -60.0 [-75.0, -42.5] * | -39.2 [-49.8, -28.8] * | -25.0 [-39.8, -11.9] * (n=13) |
| Q1b A vs C | 40 | +32.5 [+12.5, +50.0] * | +42.5 [+22.5, +62.5] * | +21.0 [+10.7, +31.6] * | +7.6 [-5.9, +19.3] (n=11) |

## D1 rewritten criteria (14 tasks with adopted D1 rewrites)

Criteria pass on those tasks with LAB's original criteria vs with the 23 D1 rewrites swapped in; and DeepSeek-vs-GLM split rate on the rewritten criteria only (cleaner criteria -> less eval noise).

| model | pass, original | pass, D1 rewrites | judge split on the 23, original | judge split, D1 |
|---|---|---|---|---|
| Base (reasoning on) | 56.1 | 55.9 | 4.5% (n=22) | 13.6% (n=22) |
| Base (reasoning off) | 60.5 | 60.0 | 10.0% (n=20) | 5.0% (n=20) |
| A: K3 + CoT (SFT) | 37.3 | 37.0 | 8.7% (n=23) | 8.7% (n=23) |
| C: Astra, no CoT (SFT) | 16.3 | 16.2 | 4.5% (n=22) | 0.0% (n=22) |

Runs without both judges' scores: 0. Runs table: results/d2/eval_runs_both48k.csv.
