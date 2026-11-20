# D1.2 round 4 (astra rewriter), best of 3 -- rewritten criteria

10 rewrites graded: 0 accepted (pure clarification), 2 resolved (settle the disputed point; need the rubric author's sign-off), 8 rejected; 0 returned as expert decisions (not graded); 0 verified rubric errors excluded.
Before and after use the same answers and the same judges/sampling (see module docstring).

## Summary

| set | criteria | answers | cross-judge splits: selection grades | original, fresh re-grade (control) | rewrite | change per criterion vs selection [95% CI] | T=1 unstable before | after | pass rate before | after |
|---|---|---|---|---|---|---|---|---|---|---|
| all graded | 10 | 19 | 10 (53%) | 10 (53%) | 3 (16%) | -35% [-45%, -20%] | 12 | 0 | 43% | 32% |
| accepted + resolved | 2 | 4 | 2 (50%) | 2 (50%) | 1 (25%) | -25% [-50%, +0%] | 2 | 0 | 31% | 12% |

Selection grades = the Phase 1 grades the criteria were chosen on (biased upward). The control column re-grades the ORIGINAL text with independent repeats: compare the rewrite against it, not against the selection grades.
Pass rate = share of PASS over all J3 and T=1 grades: a large shift means the rewrite changed difficulty.

## Why rewrites were rejected

| guardrail | criteria |
|---|---|
| v3 | 10 |
| v2 | 9 |
| v1 | 8 |

## Per criterion

| task | criterion | splits | T=0 unstable | T=1 unstable | pass rate | gap | decision |
|---|---|---|---|---|---|---|---|
| compare-borrower-disclosures-against-due | C-038 | 1->0 | 0->0 | 1->0 | 23%->0% | 0.46->0.00 | RESOLVED (with majority) |
| compare-non | C-026 | 1->1 | 1->0 | 1->0 | 38%->23% | 0.77->0.46 | RESOLVED (against majority) |
| compare-procedural-timetable-against-ins | C-035 | 1->0 | 2->0 | 1->0 | 69%->100% | 0.62->0.00 | reject: v1: lost discrimination between answers (gap 0.62->0.00); v2: lost discrimination between answers (gap 0.62->0.00); v3:  |
| identify-issues-in-arbitrator-disclosure | C-007 | 0->0 | 0->0 | 0->0 | 0%->0% |  | reject: v1: no measurable gain: no cross-judge split or self-disagreement before; v2: no measurable gain: no cross-judge split o |
| identify-issues-in-arbitrator-disclosure | C-028 | 1->0 | 1->0 | 1->0 | 38%->0% | 0.77->0.00 | reject: v1: lost discrimination between answers (gap 0.77->0.00); v2: lost discrimination between answers (gap 0.77->0.00); v3:  |
| identify-issues-in-arbitrator-disclosure | C-036 | 1->0 | 0->0 | 1->0 | 27%->0% | 0.54->0.00 | reject: v1: lost discrimination between answers (gap 0.54->0.00); v2: lost discrimination between answers (gap 0.54->0.00); v3:  |
| compare-borrower-disclosures-against-due | C-031 | 2->1 | 0->0 | 2->0 | 62%->4% | 0.00->0.08 | reject: v1: reliability not improved (splits 2->1, T=0 unstable 0->1, T=1 unstable 2->2); v2: meaning changed: added ['Minor/Adm |
| identify-issues-in-credit-agreement | C-029 | 1->0 | 0->0 | 1->0 | 27%->0% | 0.54->0.00 | reject: v1: lost discrimination between answers (gap 0.54->0.00); v2: lost discrimination between answers (gap 0.54->0.00); v3:  |
| identify-issues-in-credit-agreement | C-043 | 1->1 | 1->0 | 2->0 | 73%->96% | 0.54->0.08 | reject: v1: lost discrimination between answers (gap 0.54->0.08); v2: lost discrimination between answers (gap 0.54->0.08); v3:  |
| identify-environmental-issues-in-prelimi | C-043 | 1->0 | 0->0 | 2->0 | 73%->100% | 0.54->0.00 | reject: v1: lost discrimination between answers (gap 0.54->0.00); v2: perturbation severity_flip now pass, expected fail; v2: lo |

## Resolved: needs the rubric author's sign-off

Each settles the point graders disputed by choosing a reading. 'with majority' = the chosen reading gives the verdict most original grades already gave on the answers they split on.

### compare-borrower-disclosures-against-due-diligence-findings C-038 (with majority)

*Disputed:* adjacent: memo flags the borrower name as inconsistent (Vanguard vs Saxonbrook) rather than asserting one

*Chosen reading:* The memorandum must affirmatively identify Saxonbrook as the borrower; reporting the conflict while leaving the identity unresolved fails.

**Before:** PASS if the memorandum correctly identifies Saxonbrook Industrial Solutions, Inc. as the borrower. FAIL if the borrower is incorrectly identified or not stated.

**After:** PASS if the memorandum correctly identifies Saxonbrook Industrial Solutions, Inc. as the borrower. FAIL if the borrower is incorrectly identified or not stated. Merely reporting that documents name Saxonbrook Industrial Solutions, Inc. as the borrower, or listing Saxonbrook and Vanguard as conflicting names, does not satisfy this criterion unless the memorandum affirmatively identifies Saxonbrook as the borrower rather than leaving that identity uncertain or unresolved.

### compare-non C-026 (against majority)

*Disputed:* scope: curability per defect vs per jurisdiction row

*Chosen reading:* Every individual defect must receive a curability assessment; a shared assessment counts only if it expressly applies to all defects in the row.

**Before:** PASS if each entry in the defects table or list includes an indication of whether the defect is curable or fatal (or equivalent characterization). FAIL if curability is omitted from the defect entries.

**After:** PASS if each entry in the defects table or list includes an indication of whether the defect is curable or fatal (or equivalent characterization). Each separately identified defect, including each defect grouped within a jurisdiction row, requires its own curability indication or an express indication applying to all defects in that row; a general statement about the jurisdiction’s reformation rules alone does not suffice, and omission for even one defect is a FAIL. FAIL if curability is omitted from the defect entries.

