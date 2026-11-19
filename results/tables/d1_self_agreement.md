# D1.1 -- Judge self-agreement

39 runs (K3 and gpt-oss answers to the same Phase 1 dev tasks), each graded several times per judge. T0 = temperature 0 (how LAB grades); T1 = temperature 1. No API calls in this step.

Temperature notes:

- claude-sonnet-4-6 s0: requested as T=0 but graded at T=1; counted under T=1

## 1. How often a judge disagrees with itself

| judge | temp | (criterion, answer) pairs | gradings per pair | unstable pairs [95% CI] | mean flip rate | criteria flagged (unstable on 2 answers) | exact reproducibility of a run | all-pass test-retest | median perfect-answer ceiling |
|---|---|---|---|---|---|---|---|---|---|
| claude-sonnet-4-6 | T1 | 1525 | 4 | 1.70% [0.75%-2.79%] | 0.51% | 1/742 (0.1%) | 74% | 100% | 100% |
| deepseek-v4p1-flash | T0 | 1525 | 4 | 2.82% [1.53%-4.32%] | 0.89% | 0/742 (0.0%) | 63% | 100% | 75% |
| deepseek-v4p1-flash | T1 | 1525 | 5 | 4.07% [2.47%-6.02%] | 1.01% | 2/742 (0.3%) | 52% | 100% | 64% |
| glm-5p3-flash | T0 | 1524 | 4 | 1.90% [1.07%-2.84%] | 0.56% | 0/741 (0.0%) | 69% | 99% | 75% |
| glm-5p3-flash | T1 | 1525 | 5 | 2.62% [1.58%-3.94%] | 0.75% | 1/742 (0.1%) | 63% | 99% | 80% |

Unstable pair = the judge gave both PASS and FAIL to the same answer. CIs: cluster bootstrap over tasks. Exact reproducibility = share of pairs of gradings of one run with identical verdicts on every criterion. Perfect-answer ceiling = prod over criteria of (1 - flip rate): the all-pass chance of an answer every grading should pass, given this much noise.

## 2. Go / no-go for the rewrite loop

**NO-GO on self-agreement.** No judge flags >= 5% of criteria at T=1. Target the loop at Phase 1 cross-judge disagreement instead.

## 3. Is instability where Phase 1 found disagreement? (T=1, all judges pooled)

| criterion group | share | unstable with | without | ratio |
|---|---|---|---|---|
| Phase 1 panel split on this answer | 6.7% of pairs | 29.4% | 0.9% | 33.0x |
| One of the 35 high-disagreement criteria | 4.6% of pairs | 22.9% | 1.8% | 12.5x |
| PASS clause has a risk pattern | skipped: FileNotFoundError (needs LAB task files) | | | |

## 4. Most unstable criteria at T=1

| judge | task | criterion | answers unstable | mean flip |
|---|---|---|---|---|
| claude-sonnet-4-6 | identify-issues-in-arbitrator-disclosure-stat | C-030 | 2/2 | 25% |
| deepseek-v4p1-flash | identify-arbitration-agreement-markup | C-007 | 2/2 | 20% |
| deepseek-v4p1-flash | compare-borrower-disclosures-against-due-dili | C-031 | 2/2 | 20% |
| glm-5p3-flash | identify-issues-in-interconnection-agreement | C-037 | 2/2 | 20% |
| deepseek-v4p1-flash | compare-data-processing-agreement-against-int | C-028 | 1/1 | 40% |
| claude-sonnet-4-6 | identify-arbitration-agreement-markup | C-010 | 1/2 | 25% |
| claude-sonnet-4-6 | compare-borrower-disclosures-against-due-dili | C-010 | 1/2 | 25% |
| claude-sonnet-4-6 | compare-borrower-disclosures-against-due-dili | C-015 | 1/2 | 25% |
| claude-sonnet-4-6 | compare-borrower-disclosures-against-due-dili | C-024 | 1/2 | 25% |
| claude-sonnet-4-6 | compare-non | C-023 | 1/2 | 25% |
| deepseek-v4p1-flash | identify-issues-in-arbitrator-disclosure-stat | C-030 | 1/2 | 20% |
| deepseek-v4p1-flash | compare-borrower-disclosures-against-due-dili | C-008 | 1/2 | 20% |
| deepseek-v4p1-flash | compare-borrower-disclosures-against-due-dili | C-012 | 1/2 | 20% |
| deepseek-v4p1-flash | compare-borrower-disclosures-against-due-dili | C-017 | 1/2 | 20% |
| deepseek-v4p1-flash | identify-issues-in-credit-agreement | C-016 | 1/2 | 20% |
| deepseek-v4p1-flash | identify-issues-in-credit-agreement | C-043 | 1/2 | 20% |
| deepseek-v4p1-flash | review-form-8 | C-031 | 1/2 | 20% |
| deepseek-v4p1-flash | compare-closing-checklist-against-ma-agreemen | C-037 | 1/2 | 20% |
| deepseek-v4p1-flash | identify-earnout-issues | C-017 | 1/2 | 20% |
| deepseek-v4p1-flash | compare-non | C-027 | 1/2 | 20% |
| deepseek-v4p1-flash | identify-issues-in-interconnection-agreement | C-001 | 1/2 | 20% |
| deepseek-v4p1-flash | identify-issues-in-interconnection-agreement | C-004 | 1/2 | 20% |
| deepseek-v4p1-flash | identify-environmental-issues-in-preliminary- | C-030 | 1/2 | 20% |
| deepseek-v4p1-flash | compare-privacy-policy-against-hipaa-requirem | C-022 | 1/2 | 20% |
| glm-5p3-flash | compare-procedural-timetable-against-institut | C-004 | 1/2 | 20% |
