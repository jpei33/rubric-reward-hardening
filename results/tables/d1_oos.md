# D1 out-of-sample test: original vs rewritten criteria on answers the loop never saw

11 (answer, criterion) pairs: 9 new answers from 7 policies, 4 of 24 rewritten criteria.

| metric | original | rewritten | diff [95% CI] |
|---|---|---|---|
| cross-judge split rate | 18.2% | 0.0% | -0.182 [-0.455, +0.000] |
| T=0 unstable (answer, judge) pairs | 2/22 (9.1%) | 0/22 (0.0%) | -0.182 [-0.455, +0.000] |
| T=1 unstable (answer, judge) pairs | 1/22 (4.5%) | 0/22 (0.0%) | -0.091 [-0.273, +0.000] |
| pass rate (all grades) | 11.9% | 18.2% | +0.063 [+0.000, +0.161] |

J3-majority verdict changed on 1 pairs (1 on resolved criteria, where a reading was chosen on purpose).

**In-sample, for comparison** (loop answers, same criteria): split rate 63.6% -> 0.0%; original text re-graded fresh 23/43 splits (regression-to-the-mean control). Out of sample there is no selection on these answers, so 'original' above is already an unselected baseline.

## By policy (ranking check)

| policy | answers | pairs | split orig -> rw | pass orig -> rw |
|---|---|---|---|---|
| gpt-oss-120b (phase1-nudge) | 2 | 3 | 33% -> 0% | 28% -> 33% |
| gpt-oss-120b (phase1-prompt) | 2 | 3 | 33% -> 0% | 15% -> 33% |
| gpt-oss-120b (phase1) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-both) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-nudge) | 1 | 1 | 0% -> 0% | 0% -> 0% |
| nemotron-lightning-3p5-30b-a3b (phase1-prompt) | 1 | 1 | 0% -> 0% | 0% -> 0% |

Policy order by pass rate: unchanged (Kendall tau 0.48, 7 policies; on the rewritten criteria only).

## By criterion

| task | criterion | status | direction | pairs | splits orig -> rw | T=0 | T=1 | pass orig -> rw |
|---|---|---|---|---|---|---|---|---|
| compare-procedural-timetable-against-ins | C-025 | resolved | with majority | 5 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0% -> 0% |
| identify-arbitration-agreement-markup | C-004 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0% -> 0% |
| identify-issues-in-arbitrator-disclosure | C-029 | resolved | with majority | 2 | 2 -> 0 | 2 -> 0 | 1 -> 0 | 65% -> 100% |
| identify-issues-in-arbitrator-disclosure | C-030 | resolved | with majority | 2 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 0% -> 0% |
