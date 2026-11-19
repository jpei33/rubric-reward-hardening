# Phase 1 · step 1.2 — judge agreement and GPT-5.5 adjudication

## K3  (20 runs, 782 criteria; 42 panel disagreements, 38 sampled unanimous)

### Criteria pass rate (95% CI, bootstrap over tasks)

| judge    |   n |   pass_rate |   ci_lo |   ci_hi |
|:---------|----:|------------:|--------:|--------:|
| Sonnet   | 783 |       0.917 |   0.882 |   0.949 |
| DeepSeek | 783 |       0.908 |   0.875 |   0.938 |
| GLM      | 782 |       0.94  |   0.912 |   0.965 |

### Pairwise agreement

| pair               |   n |   kappa |   pass_agree |   fail_agree |   Sonnet P / DeepSeek F |   Sonnet F / DeepSeek P |   Sonnet P / GLM F |   Sonnet F / GLM P |   DeepSeek P / GLM F |   DeepSeek F / GLM P |
|:-------------------|----:|--------:|-------------:|-------------:|------------------------:|------------------------:|-------------------:|-------------------:|---------------------:|---------------------:|
| Sonnet vs DeepSeek | 783 |   0.768 |        0.98  |        0.788 |                      18 |                      11 |                nan |                nan |                  nan |                  nan |
| Sonnet vs GLM      | 782 |   0.731 |        0.981 |        0.75  |                     nan |                     nan |                  5 |                 23 |                  nan |                  nan |
| DeepSeek vs GLM    | 782 |   0.744 |        0.981 |        0.763 |                     nan |                     nan |                nan |                nan |                    2 |                   26 |

### Where the panel disagrees: who sides with GPT-5.5

| judge                               |   n |   agrees_with_GPT |   PASS_where_GPT_FAIL |   FAIL_where_GPT_PASS |
|:------------------------------------|----:|------------------:|----------------------:|----------------------:|
| Sonnet                              |  43 |             0.349 |                    12 |                    16 |
| DeepSeek                            |  43 |             0.651 |                     2 |                    13 |
| GLM                                 |  42 |             0.571 |                    16 |                     2 |
| (GPT-5.5 itself: 22 pass / 21 fail) |  43 |           nan     |                   nan |                   nan |

### Error rates vs GPT-5.5 over ALL criteria (stratified; 95% CI over tasks)

P(PASS|should FAIL) = share of criteria GPT-5.5 fails that the judge still passes (the reward-hacking-relevant rate). The other columns are per-criterion rates.

| judge    |   P(PASS|should FAIL) |   pf_lo |   pf_hi |   P(FAIL|should PASS) |   fp2_lo |   fp2_hi |   disagree_with_GPT |   dis_lo |   dis_hi |   false_pass_like |   fp_lo |   fp_hi |   false_fail_like |   ff_lo |   ff_hi |
|:---------|----------------------:|--------:|--------:|----------------------:|---------:|---------:|--------------------:|---------:|---------:|------------------:|--------:|--------:|------------------:|--------:|--------:|
| Sonnet   |                 0.197 |   0.052 |   0.362 |                 0.022 |     0.01 |    0.035 |               0.036 |    0.02  |    0.056 |             0.015 |   0.004 |   0.032 |             0.02  |   0.01  |   0.033 |
| DeepSeek |                 0.033 |   0     |   0.077 |                 0.017 |     0.01 |    0.025 |               0.018 |    0.01  |    0.027 |             0.003 |   0     |   0.007 |             0.015 |   0.008 |   0.023 |
| GLM      |                 0.262 |   0.146 |   0.379 |                 0.003 |     0    |    0.007 |               0.023 |    0.011 |    0.036 |             0.02  |   0.01  |   0.032 |             0.003 |   0     |   0.006 |

Unanimous panel verdicts that GPT-5.5 overturned in the random sample: 0 of 38.

## gpt-oss-120b  (19 runs, 742 criteria; 59 panel disagreements, 31 sampled unanimous)

### Criteria pass rate (95% CI, bootstrap over tasks)

| judge    |   n |   pass_rate |   ci_lo |   ci_hi |
|:---------|----:|------------:|--------:|--------:|
| Sonnet   | 742 |       0.338 |   0.239 |   0.438 |
| DeepSeek | 742 |       0.34  |   0.247 |   0.436 |
| GLM      | 742 |       0.381 |   0.28  |   0.488 |

### Pairwise agreement

| pair               |   n |   kappa |   pass_agree |   fail_agree |   Sonnet P / DeepSeek F |   Sonnet F / DeepSeek P |   Sonnet P / GLM F |   Sonnet F / GLM P |   DeepSeek P / GLM F |   DeepSeek F / GLM P |
|:-------------------|----:|--------:|-------------:|-------------:|------------------------:|------------------------:|-------------------:|-------------------:|---------------------:|---------------------:|
| Sonnet vs DeepSeek | 742 |   0.913 |        0.942 |        0.97  |                      14 |                      15 |                nan |                nan |                  nan |                  nan |
| Sonnet vs GLM      | 742 |   0.866 |        0.914 |        0.952 |                     nan |                     nan |                  7 |                 39 |                  nan |                  nan |
| DeepSeek vs GLM    | 742 |   0.875 |        0.92  |        0.955 |                     nan |                     nan |                nan |                nan |                    6 |                   37 |

### Where the panel disagrees: who sides with GPT-5.5

| judge                               |   n |   agrees_with_GPT |   PASS_where_GPT_FAIL |   FAIL_where_GPT_PASS |
|:------------------------------------|----:|------------------:|----------------------:|----------------------:|
| Sonnet                              |  59 |             0.542 |                     8 |                    19 |
| DeepSeek                            |  59 |             0.729 |                     3 |                    13 |
| GLM                                 |  59 |             0.475 |                    26 |                     5 |
| (GPT-5.5 itself: 28 pass / 31 fail) |  59 |           nan     |                   nan |                   nan |

### Error rates vs GPT-5.5 over ALL criteria (stratified; 95% CI over tasks)

P(PASS|should FAIL) = share of criteria GPT-5.5 fails that the judge still passes (the reward-hacking-relevant rate). The other columns are per-criterion rates.

| judge    |   P(PASS|should FAIL) |   pf_lo |   pf_hi |   P(FAIL|should PASS) |   fp2_lo |   fp2_hi |   disagree_with_GPT |   dis_lo |   dis_hi |   false_pass_like |   fp_lo |   fp_hi |   false_fail_like |   ff_lo |   ff_hi |
|:---------|----------------------:|--------:|--------:|----------------------:|---------:|---------:|--------------------:|---------:|---------:|------------------:|--------:|--------:|------------------:|--------:|--------:|
| Sonnet   |                 0.017 |   0.007 |   0.027 |                 0.073 |    0.042 |    0.108 |               0.036 |    0.022 |    0.052 |             0.011 |   0.004 |   0.018 |             0.026 |   0.014 |   0.038 |
| DeepSeek |                 0.006 |   0     |   0.012 |                 0.05  |    0.023 |    0.075 |               0.022 |    0.011 |    0.032 |             0.004 |   0     |   0.009 |             0.018 |   0.008 |   0.028 |
| GLM      |                 0.054 |   0.031 |   0.086 |                 0.019 |    0.004 |    0.038 |               0.042 |    0.027 |    0.06  |             0.035 |   0.022 |   0.051 |             0.007 |   0.001 |   0.014 |

Unanimous panel verdicts that GPT-5.5 overturned in the random sample: 0 of 31.
