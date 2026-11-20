# D1 out-of-sample test: original vs rewritten criteria on answers the loop never saw

Reverted after this test (excluded below, original text kept): compare-non C-024 (failed out of sample (3 policies, 3 answers): cross-judge splits 1->2, T=1 unstable 1->2, pass 51%->82%)

**Pre-registered set (all 24 rewrites, before reverting)**: cross-judge split rate 16.9% -> 3.9% (-0.130 [-0.208, -0.052]), T=1 unstable 11/154 -> 3/154, pass 63.4% -> 60.1%. This is the unbiased headline: the tables below drop the reverted rewrite(s), chosen AFTER seeing these answers, so they are optimistic.

74 (answer, criterion) pairs: 48 new answers from 10 policies, 21 of 23 kept rewrites.

| metric | original | rewritten | diff [95% CI] |
|---|---|---|---|
| cross-judge split rate | 16.2% | 1.4% | -0.149 [-0.230, -0.068] |
| T=0 unstable (answer, judge) pairs | 9/148 (6.1%) | 5/148 (3.4%) | -0.027 [-0.074, +0.020] |
| T=1 unstable (answer, judge) pairs | 10/148 (6.8%) | 1/148 (0.7%) | -0.061 [-0.101, -0.027] |
| pass rate (all grades) | 63.9% | 59.3% | -0.047 [-0.108, +0.006] |

J3-majority verdict changed on 8 pairs (8 on resolved criteria, where a reading was chosen on purpose).

**In-sample, for comparison** (loop answers, same criteria): split rate 63.0% -> 2.2%; original text re-graded fresh 24/45 splits (regression-to-the-mean control). Out of sample there is no selection on these answers, so 'original' above is already an unselected baseline.

## Held-out judge: GPT-5.5

GPT-5.5 saw neither the rewrite loop, its guardrails, nor the three judges' grades. If the rewrites only fitted the wording to DeepSeek/GLM/Sonnet, GPT-5.5 would not agree with them more on the rewritten text.

| metric | original | rewritten | diff [95% CI] |
|---|---|---|---|
| GPT-5.5 agrees with the J3 majority | 89.2% (66/74) | 98.6% (73/74) | +0.095 [+0.027, +0.176] |
| all four judges agree | 81.1% | 97.3% | +0.162 [+0.081, +0.257] |
| GPT-5.5 pass rate | 59.5% | 58.1% | -0.014 [-0.095, +0.081] |

Policy order by GPT-5.5 pass rate: CHANGED (kimi-k3 (d1oos) 90% -> 81%, minimax-m3 (d1oos-both) 81% -> 86%, gpt-oss-120b (d1oos-both) 33% -> 29%).

## By policy (ranking check)

| policy | answers | pairs | split orig -> rw | pass orig -> rw |
|---|---|---|---|---|
| minimax-m3 (d1oos-both) | 13 | 21 | 14% -> 0% | 95% -> 90% |
| kimi-k3 (d1oos) | 13 | 21 | 14% -> 5% | 88% -> 81% |
| gpt-oss-120b (d1oos-both) | 13 | 21 | 19% -> 0% | 36% -> 29% |
| gpt-oss-120b (phase1-nudge) | 2 | 3 | 33% -> 0% | 28% -> 33% |
| gpt-oss-120b (phase1-prompt) | 2 | 3 | 33% -> 0% | 15% -> 33% |
| gpt-oss-120b (phase1) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-both) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-nudge) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-prompt) | 1 | 1 | 0% -> 0% | 0% -> 0% |

Policy order by pass rate, policies with >= 10 pairs (3): unchanged (minimax-m3 (d1oos-both) > kimi-k3 (d1oos) > gpt-oss-120b (d1oos-both); Kendall tau 1.00). Smaller groups (pilot runs, 1-3 pairs) are too small to rank.

## By criterion

| task | criterion | status | direction | pairs | splits orig -> rw | T=0 | T=1 | pass orig -> rw |
|---|---|---|---|---|---|---|---|---|
| compare-procedural-timetable-against-ins | C-025 | resolved | with majority | 8 | 2 -> 0 | 1 -> 1 | 1 -> 0 | 16% -> 12% |
| identify-arbitration-agreement-markup | C-004 | resolved | with majority | 5 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 60% -> 60% |
| identify-issues-in-arbitrator-disclosure | C-029 | resolved | with majority | 5 | 3 -> 0 | 2 -> 0 | 2 -> 0 | 83% -> 100% |
| identify-issues-in-arbitrator-disclosure | C-030 | resolved | with majority | 5 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 60% -> 60% |
| compare-borrower-disclosures-against-due | C-017 | resolved | against majority | 3 | 1 -> 0 | 1 -> 0 | 0 -> 0 | 69% -> 67% |
| compare-borrower-disclosures-against-due | C-025 | resolved | against majority | 3 | 1 -> 0 | 1 -> 1 | 1 -> 0 | 95% -> 67% |
| compare-borrower-disclosures-against-due | C-030 | resolved | against majority | 3 | 2 -> 0 | 0 -> 0 | 2 -> 0 | 28% -> 0% |
| review-form-8 | C-002 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100% -> 100% |
| draft-action-by-incorporator | C-010 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 67% -> 67% |
| compare-closing-checklist-against-ma-agr | C-037 | resolved | with majority | 3 | 1 -> 0 | 2 -> 0 | 1 -> 0 | 82% -> 100% |
| identify-earnout-issues | C-040 | resolved | with majority | 3 | 1 -> 1 | 1 -> 1 | 1 -> 0 | 59% -> 64% |
| compare-breach-notification-report-again | C-002 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 67% -> 67% |
| identify-issues-in-interconnection-agree | C-028 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100% -> 100% |
| identify-issues-in-interconnection-agree | C-037 | resolved | mixed | 3 | 0 -> 0 | 0 -> 1 | 0 -> 0 | 67% -> 67% |
| identify-issues-in-interconnection-agree | C-038 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 1 -> 0 | 69% -> 67% |
| identify-environmental-issues-in-prelimi | C-020 | resolved | mixed | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100% -> 33% |
| identify-environmental-issues-in-prelimi | C-029 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 67% -> 67% |
| identify-environmental-issues-in-prelimi | C-030 | resolved | with majority | 3 | 1 -> 0 | 1 -> 1 | 1 -> 1 | 59% -> 64% |
| compare-privacy-policy-against-hipaa-req | C-006 | resolved | against majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 67% -> 67% |
| compare-privacy-policy-against-hipaa-req | C-022 | resolved | against majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 67% -> 67% |
| compare-commercial-property-policy-form- | C-012 | resolved | with majority | 3 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 33% -> 0% |
