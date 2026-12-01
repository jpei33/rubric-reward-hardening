# D1 noise budget: where a judge's re-grade noise comes from

39 answers (Kimi K3, gpt-oss-120b) on 20 LAB tasks, 783 criteria (39 per task). Disputed = the 35 criteria the Phase 1 panel split on (4.5% of criteria, in 15 tasks, 2.3 per task, max 5).

| judge | temp | gradings per answer | re-grade disagrees, disputed criterion | re-grade disagrees, other criterion | re-grade of an answer changes >= 1 verdict | ... involving a disputed criterion | ... only other criteria |
|---|---|---|---|---|---|---|---|
| claude-sonnet-4-6 | T1 | 4 | 5.7% | 0.68% | 26% | 10% | 16% |
| deepseek-v4p1-flash | T0 | 4 | 13.3% | 0.96% | 37% | 19% | 18% |
| deepseek-v4p1-flash | T1 | 5 | 16.9% | 1.10% | 48% | 25% | 23% |
| glm-5p3-flash | T0 | 4 | 3.7% | 0.85% | 31% | 6% | 25% |
| glm-5p3-flash | T1 | 5 | 8.4% | 0.91% | 37% | 14% | 23% |

Re-grade disagrees = share of pairs of gradings of the same (answer, criterion) with different verdicts. The last three columns are over pairs of gradings of the same answer (all its criteria).
