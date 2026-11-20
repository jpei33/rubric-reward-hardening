# D1.2 -- rewrite loop hill-climb

State after each round = latest accepted rewrite per criterion, else the original (round 0 = LAB as is). Rates over (criterion, answer) pairs on the K3 and gpt-oss answers; self-disagreement over (pair, judge).

## Targeted criteria (34 criteria)

| arm | set | round | rewrites in use | inter-judge | self T=0 | self T=1 | pass_gpt-oss-120b | pass_kimi-k3 |
|---|---|---|---|---|---|---|---|---|
| astra | accepted | 0 | 0 | 59.7% | 16.3% | 28.7% | 35% | 77% |
| astra | accepted+resolved | 0 | 0 | 59.7% | 16.3% | 28.7% | 35% | 77% |
| astra | accepted | 1 | 0 | 59.7% | 16.3% | 28.7% | 35% | 77% |
| astra | accepted+resolved | 1 | 11 | 38.8% | 9.6% | 16.9% | 31% | 73% |
| astra | accepted | 2 | 0 | 59.7% | 16.3% | 28.7% | 35% | 77% |
| astra | accepted+resolved | 2 | 20 | 22.4% | 5.9% | 12.5% | 31% | 74% |
| astra | accepted | 3 | 0 | 59.7% | 16.3% | 28.7% | 35% | 77% |
| astra | accepted+resolved | 3 | 21 | 19.4% | 5.9% | 11.8% | 30% | 74% |
| astra | accepted | 4 | 0 | 59.7% | 16.3% | 28.7% | 35% | 77% |
| astra | accepted+resolved | 4 | 23 | 17.9% | 5.2% | 10.3% | 30% | 71% |

## Every criterion of the targeted tasks (603 criteria)

| arm | set | round | rewrites in use | inter-judge | self T=0 | self T=1 | pass_gpt-oss-120b | pass_kimi-k3 |
|---|---|---|---|---|---|---|---|---|
| astra | accepted | 0 | 0 | 6.6% | 2.5% | 3.5% | 38% | 94% |
| astra | accepted+resolved | 0 | 0 | 6.6% | 2.5% | 3.5% | 38% | 94% |
| astra | accepted | 1 | 0 | 6.6% | 2.5% | 3.5% | 38% | 94% |
| astra | accepted+resolved | 1 | 11 | 5.5% | 2.1% | 2.8% | 38% | 94% |
| astra | accepted | 2 | 0 | 6.6% | 2.5% | 3.5% | 38% | 94% |
| astra | accepted+resolved | 2 | 20 | 4.6% | 1.9% | 2.6% | 38% | 94% |
| astra | accepted | 3 | 0 | 6.6% | 2.5% | 3.5% | 38% | 94% |
| astra | accepted+resolved | 3 | 21 | 4.4% | 1.9% | 2.5% | 38% | 94% |
| astra | accepted | 4 | 0 | 6.6% | 2.5% | 3.5% | 38% | 94% |
| astra | accepted+resolved | 4 | 23 | 4.3% | 1.9% | 2.4% | 38% | 94% |

Pass-rate columns are guardrails, not targets: they should stay roughly flat. A climb that moves them a lot changed what the benchmark measures.
