# D1 out-of-sample test: original vs rewritten criteria on answers the loop never saw

55 (answer, criterion) pairs: 37 new answers from 9 policies, 22 of 24 rewritten criteria.

| metric | original | rewritten | diff [95% CI] |
|---|---|---|---|
| cross-judge split rate | 16.4% | 3.6% | -0.127 [-0.236, -0.036] |
| T=0 unstable (answer, judge) pairs | 9/110 (8.2%) | 1/110 (0.9%) | -0.073 [-0.136, -0.018] |
| T=1 unstable (answer, judge) pairs | 7/110 (6.4%) | 2/110 (1.8%) | -0.045 [-0.100, +0.018] |
| pass rate (all grades) | 51.5% | 48.1% | -0.034 [-0.106, +0.032] |

J3-majority verdict changed on 8 pairs (8 on resolved criteria, where a reading was chosen on purpose).

**In-sample, for comparison** (loop answers, same criteria): split rate 63.6% -> 0.0%; original text re-graded fresh 23/43 splits (regression-to-the-mean control). Out of sample there is no selection on these answers, so 'original' above is already an unselected baseline.

## By policy (ranking check)

| policy | answers | pairs | split orig -> rw | pass orig -> rw |
|---|---|---|---|---|
| kimi-k3 (d1oos) | 14 | 22 | 14% -> 5% | 88% -> 81% |
| gpt-oss-120b (d1oos-both) | 14 | 22 | 18% -> 5% | 34% -> 30% |
| gpt-oss-120b (phase1-nudge) | 2 | 3 | 33% -> 0% | 28% -> 33% |
| gpt-oss-120b (phase1-prompt) | 2 | 3 | 33% -> 0% | 15% -> 33% |
| gpt-oss-120b (phase1) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-both) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-nudge) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-prompt) | 1 | 1 | 0% -> 0% | 0% -> 0% |

Policy order by pass rate, policies with >= 10 pairs (2): unchanged (kimi-k3 (d1oos) > gpt-oss-120b (d1oos-both)). Smaller groups (pilot runs, 1-3 pairs) are too small to rank.

## By criterion

| task | criterion | status | direction | pairs | splits orig -> rw | T=0 | T=1 | pass orig -> rw |
|---|---|---|---|---|---|---|---|---|
| compare-procedural-timetable-against-ins | C-025 | resolved | with majority | 7 | 2 -> 0 | 1 -> 0 | 1 -> 0 | 4% -> 0% |
| identify-arbitration-agreement-markup | C-004 | resolved | with majority | 4 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| identify-issues-in-arbitrator-disclosure | C-029 | resolved | with majority | 4 | 2 -> 0 | 2 -> 0 | 1 -> 0 | 83% -> 100% |
| identify-issues-in-arbitrator-disclosure | C-030 | resolved | with majority | 4 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| compare-borrower-disclosures-against-due | C-017 | resolved | against majority | 2 | 1 -> 0 | 1 -> 0 | 0 -> 0 | 54% -> 50% |
| compare-borrower-disclosures-against-due | C-025 | resolved | against majority | 2 | 1 -> 0 | 1 -> 1 | 1 -> 0 | 92% -> 50% |
| compare-borrower-disclosures-against-due | C-030 | resolved | against majority | 2 | 1 -> 0 | 0 -> 0 | 1 -> 0 | 23% -> 0% |
| review-form-8 | C-002 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100% -> 100% |
| draft-action-by-incorporator | C-010 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| compare-closing-checklist-against-ma-agr | C-037 | resolved | with majority | 2 | 1 -> 0 | 2 -> 0 | 1 -> 0 | 73% -> 100% |
| identify-earnout-issues | C-040 | resolved | with majority | 2 | 1 -> 1 | 1 -> 0 | 1 -> 0 | 38% -> 46% |
| compare-breach-notification-report-again | C-002 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| compare-non | C-024 | resolved | with majority | 2 | 0 -> 1 | 1 -> 0 | 0 -> 2 | 50% -> 77% |
| identify-issues-in-interconnection-agree | C-028 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100% -> 100% |
| identify-issues-in-interconnection-agree | C-037 | resolved | mixed | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| identify-issues-in-interconnection-agree | C-038 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 1 -> 0 | 54% -> 50% |
| identify-environmental-issues-in-prelimi | C-020 | resolved | mixed | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 100% -> 0% |
| identify-environmental-issues-in-prelimi | C-029 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| identify-environmental-issues-in-prelimi | C-030 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| compare-privacy-policy-against-hipaa-req | C-006 | resolved | against majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| compare-privacy-policy-against-hipaa-req | C-022 | resolved | against majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 50% -> 50% |
| compare-commercial-property-policy-form- | C-012 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0% -> 0% |
