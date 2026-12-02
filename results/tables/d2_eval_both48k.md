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
| **criteria pass (%)** | 52.3 [43.7, 60.6] | 47.2 [38.4, 56.0] | 29.1 [20.8, 38.0] | 7.5 [2.7, 13.7] |
| criteria pass, finished runs (%) | 52.3 [43.7, 60.6] | 47.2 [38.4, 56.0] | 33.4 [24.6, 42.4] | 13.8 [5.3, 24.4] |
| criteria pass, deepseek-v4p1-flash only (%) | 50.9 [42.4, 59.2] | 45.5 [36.7, 54.4] | 27.6 [19.4, 36.1] | 7.0 [2.6, 12.7] |
| criteria pass, glm-5p3-flash only (%) | 53.7 [45.2, 62.1] | 48.9 [40.2, 57.7] | 30.8 [22.0, 39.9] | 8.0 [2.8, 14.7] |
| all-pass rate (%) | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| unsupported figures / deliverable | 0.9 | 1.6 | 16.5 | 2.2 |

## Paired differences (same tasks)

| comparison | tasks | finish rate | valid deliverable | criteria pass | criteria pass (both finished) |
|---|---|---|---|---|---|
| Q1  A vs Base (on) | 40 | -12.5 [-22.5, -2.5] * | -22.5 [-37.5, -7.5] * | -22.8 [-32.1, -13.9] * | -19.7 [-29.0, -10.6] * (n=35) |
| Q1  C vs Base (off) | 40 | -45.0 [-60.0, -30.0] * | -60.0 [-75.0, -42.5] * | -38.6 [-47.3, -29.9] * | -32.7 [-43.6, -22.2] * (n=22) |
| Q1b A vs C | 40 | +32.5 [+12.5, +50.0] * | +42.5 [+22.5, +62.5] * | +21.4 [+13.1, +30.2] * | +16.0 [+4.5, +28.1] * (n=19) |

## D1 rewritten criteria (14 tasks with adopted D1 rewrites)

Criteria pass on those tasks with LAB's original criteria vs with the 23 D1 rewrites swapped in; and DeepSeek-vs-GLM split rate on the rewritten criteria only (cleaner criteria -> less eval noise).

| model | pass, original | pass, D1 rewrites | judge split on the 23, original | judge split, D1 |
|---|---|---|---|---|
| Base (reasoning on) | 51.9 | 51.7 | 4.3% (n=23) | 13.0% (n=23) |
| Base (reasoning off) | 56.2 | 55.8 | 8.7% (n=23) | 4.3% (n=23) |
| A: K3 + CoT (SFT) | 37.3 | 37.0 | 8.7% (n=23) | 8.7% (n=23) |
| C: Astra, no CoT (SFT) | 15.2 | 15.1 | 4.3% (n=23) | 0.0% (n=23) |

Runs without both judges' scores: 0. Runs table: results/d2/eval_runs_both48k.csv.
