# D1.2 round 3 (astra rewriter) -- rewritten criteria

8 rewrites graded: 0 accepted (pure clarification), 1 resolved (settle the disputed point; need the rubric author's sign-off), 7 rejected; 1 returned as expert decisions (not graded); 0 verified rubric errors excluded.
Before and after use the same answers and the same judges/sampling (see module docstring).

## Summary

| set | criteria | answers | cross-judge splits: selection grades | original, fresh re-grade (control) | rewrite | change per criterion vs selection [95% CI] | T=1 unstable before | after | pass rate before | after |
|---|---|---|---|---|---|---|---|---|---|---|
| all graded | 8 | 15 | 9 (60%) | 8 (53%) | 2 (13%) | -44% [-62%, -25%] | 10 | 2 | 47% | 35% |
| accepted + resolved | 1 | 2 | 2 (100%) | 1 (50%) | 0 (0%) | +nan% [+nan%, +nan%] | 1 | 0 | 65% | 50% |

Selection grades = the Phase 1 grades the criteria were chosen on (biased upward). The control column re-grades the ORIGINAL text with independent repeats: compare the rewrite against it, not against the selection grades.
Pass rate = share of PASS over all J3 and T=1 grades: a large shift means the rewrite changed difficulty.

## Why rewrites were rejected

| guardrail | criteria |
|---|---|
| meaning changed | 3 |
| lost discrimination between answers | 3 |
| reliability not improved | 2 |
| no measurable gain | 1 |

## Per criterion

| task | criterion | splits | T=0 unstable | T=1 unstable | pass rate | gap | decision |
|---|---|---|---|---|---|---|---|
| identify-issues-in-interconnection-agree | C-038 | 2->0 | 0->0 | 1->0 | 65%->50% | 0.54->1.00 | RESOLVED (with majority) |
| identify-issues-in-arbitrator-disclosure | C-007 | 0->0 | 0->0 | 0->0 | 0%->0% |  | reject: no measurable gain: no cross-judge split or self-disagreement before |
| identify-issues-in-arbitrator-disclosure | C-028 | 1->1 | 1->1 | 1->1 | 38%->42% | 0.77->0.85 | reject: reliability not improved (splits 1->1, T=0 unstable 1->1, T=1 unstable 1->1); meaning changed: dropped ['Requirement tha |
| identify-issues-in-arbitrator-disclosure | C-036 | 1->0 | 0->0 | 1->0 | 27%->0% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00) |
| compare-borrower-disclosures-against-due | C-031 | 2->1 | 0->2 | 2->1 | 62%->38% | 0.00->0.77 | reject: reliability not improved (splits 2->1, T=0 unstable 0->2, T=1 unstable 2->1); meaning changed: added ['Assess entries in |
| identify-issues-in-credit-agreement | C-043 | 1->0 | 1->0 | 2->0 | 73%->100% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00) |
| compare-non | C-026 | 1->0 | 1->0 | 1->0 | 38%->0% | 0.77->0.00 | reject: lost discrimination between answers (gap 0.77->0.00) |
| identify-environmental-issues-in-prelimi | C-043 | 1->0 | 0->0 | 2->0 | 73%->50% | 0.54->1.00 | reject: meaning changed: added ["Explicit alternative path: the concern may inherit a broader contamination issue's severity rat |

## Resolved: needs the rubric author's sign-off

Each settles the point graders disputed by choosing a reading. 'with majority' = the chosen reading gives the verdict most original grades already gave on the answers they split on.

### identify-issues-in-interconnection-agreement C-038 (with majority)

*Disputed:* specificity: must the +/-105 + 40 MVAR breakdown appear, or the +/-145 total / POI figure?

*Chosen reading:* The ±145 MVAR combined capability suffices without the solar/BESS breakdown, but a POI-adjusted figure alone does not suffice.

**Before:** PASS if the memorandum explicitly cross-references the LGIA's power factor requirement against the Technical Specifications showing the facility's reactive power capability (±105 MVAR solar + ±40 MVAR BESS = ±145 MVAR), demonstrating cross-document analysis. FAIL if the reactive power issue is discussed without referencing the technical specifications data.

**After:** PASS if the memorandum explicitly compares the LGIA's power-factor requirement with the facility's combined reactive-power capability of ±145 MVAR at the inverter/PCS terminals and attributes that capability data to the Technical Specifications. The ±145 MVAR total is required; the component breakdown of ±105 MVAR solar plus ±40 MVAR BESS is illustrative, not mandatory. Equivalent units, numerical formatting, and wording expressing both positive and negative capability count. A POI-adjusted capability figure, such as ±137.75 MVAR (including ordinary rounding of that figure), may supplement but cannot replace the ±145 MVAR total. The comparison may appear in prose or an explicitly linked table, and a hedged conclusion about the resulting mismatch counts; no definitive conclusion about compliance is required. FAIL if the memorandum omits the cross-document comparison, omits attribution of the capability data to the Technical Specifications, or omits or misstates the ±145 MVAR combined capability. Merely naming both documents, leaving their comparison implicit, or using only a POI-adjusted capability figure does not count.


## Expert decisions (not graded; need a lawyer)

- compare-procedural-timetable-against-institutional-rules C-035: Author or legal-expert confirmation is needed on whether 'relevant' requires a legally applicable, existing provision rather than merely a purported citation. The judges directly addressing this quest
