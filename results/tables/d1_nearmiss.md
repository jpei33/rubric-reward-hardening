# D1: criteria pass rate vs task score -- real misses or the judge?

140 answers (10 models x 14 LAB tasks), original criteria, panel majority unless stated.

- Tasks passed (panel): 16/140. Failed answers miss a median of 4 criteria; 19 miss exactly 1, 14 exactly 2.
- Failed answers whose every failing criterion is split between judges: 8.
- Strong answers (>= 90% of criteria, n = 70, mean 95.7%): 16 pass, 19 miss by 1, 14 by 2.

| grader | task score, all answers | task score, strong answers |
|---|---|---|
| DeepSeek | 10/140 (7.1%) | 10/70 (14.3%) |
| GLM | 22/140 (15.7%) | 22/70 (31.4%) |
| Sonnet | 17/140 (12.1%) | 17/70 (24.3%) |
| DeepSeek regrade | 10/140 (7.1%) | 10/70 (14.3%) |

Same-judge re-grade (DeepSeek, T=0) flips 0/140 task verdicts; judge choice changes 13/140.
