# Direction 1: rubric-author sign-off sheet

24 rewrites survived the loop (guardrails + confirmation on fresh repeats); 1 was reverted after the out-of-sample test, so 23 are proposed. Every one SETTLES A DISPUTED READING (none is a pure clarification), so each needs a rubric author's yes/no. Priority: rows flagged *against judge majority*, *mixed direction* or *big difficulty change*.

- **Direction**: on answers the judges split on, does the rewrite's verdict match what most of the original grades said? *against majority* = the rewrite makes LAB stricter/looser than the judges were.
- **Pass in-sample**: all panel grades on the loop's K3 + gpt-oss answers. **Pass out of sample**: on new answers (K3, gpt-oss, MiniMax M3 second rollouts + pilot runs); n = answers.
- Full texts: `data/d1/round<R>/decisions_astra.jsonl` (`original_match_criteria` -> `match_criteria`).

## Review first

| # | task | criterion | flags | the reading the rewrite chose |
|---|---|---|---|---|
| 1 | compare-borrower-disclosures-against-due-diligence-findings | C-017 | against judge majority; big difficulty change | The required showing is the risk that non-payment of the renewal premium could cause cancellation or equivalent termination of the binder/temporary coverage; uninsured-loss exposure or covenant breach alone are insufficient unless tied to that risk. |
| 2 | compare-borrower-disclosures-against-due-diligence-findings | C-025 | against judge majority; big difficulty change | The $2,400,000 amount and both party identities are required; a generic intercompany note is insufficient. |
| 3 | compare-borrower-disclosures-against-due-diligence-findings | C-030 | against judge majority; big difficulty change | Discrepancy entries are separately presented findings asserting inconsistency/omission/other discrepancy (including minor/admin and DD/env-only findings, excluding no-discrepancy confirmations/duplicates); 'multiple' means two or more omissions, so exactly one omission passes. |
| 4 | compare-non | C-024 | REVERTED (failed out of sample); big difficulty change; split remains | A claim-critique table or jurisdiction-organized enforceability scorecard qualifies as a structured defects listing, and jurisdiction may be shown in the entry text/assessment or row label rather than a separate column. |
| 5 | compare-non | C-026 | against judge majority; split remains; not tested out of sample | Every individual defect must receive a curability assessment; a shared assessment counts only if it expressly applies to all defects in the row. |
| 6 | identify-issues-in-interconnection-agreement | C-037 | mixed direction; big difficulty change | Requires explicit Facility Study $57.5M finding and all three findings; comparing only LGIA and Cost Allocation Letter does not pass. |
| 7 | identify-environmental-issues-in-preliminary-assessment-report | C-020 | mixed direction; big difficulty change | The criterion requires ISRA triggering and LNA unavailability to be concluded as likely or stronger, not merely 'may'/'could' apply or uncertain. |
| 8 | compare-privacy-policy-against-hipaa-requirements | C-006 | against judge majority; big difficulty change | Both complaint channels must be named/identifiable: the covered entity and the Secretary/HHS. |
| 9 | compare-privacy-policy-against-hipaa-requirements | C-022 | against judge majority; big difficulty change | The required uses-and-disclosures gap is the vague/inadequate TPO description plus missing TPO examples, not missing permissible-use/disclosure categories or an incomplete disclosure-purpose list. |
| 10 | compare-commercial-property-policy-form-against-state-regulatory-requirements | C-012 | big difficulty change | The unenforceability or voidness conclusion is required; hedged concerns and implicit vulnerability to invalidity do not suffice. |

## All rewrites

| task | criterion | round | disputed point | direction | pass in-sample | pass out of sample (n) | splits out of sample | flags | sign-off |
|---|---|---|---|---|---|---|---|---|---|
| compare-procedural-timetable-against-institutional-rules | C-025 | 2 | vacuous: rated Minor -- memo missed the error entirely; GPT-5.5 passes because it was not rated Critical | with majority | 4% → 0% | 16% → 12% (8) | 2 → 0 | – | ☐ |
| identify-arbitration-agreement-markup | C-004 | 1 | adjacent: markup silently fixes the seat to New York without naming Zurich: does a fix count as flagging? | with majority | 88% → 100% | 60% → 60% (5) | 0 → 0 | – | ☐ |
| identify-issues-in-arbitrator-disclosure-statement | C-029 | 2 | adjacent: severity ratings ... or equivalent: are "strongest ground" / "material" ratings? | with majority | 54% → 54% | 83% → 100% (5) | 3 → 0 | – | ☐ |
| identify-issues-in-arbitrator-disclosure-statement | C-030 | 2 | not recorded -- infer it from where the two versions differ | with majority | 85% → 100% | 60% → 60% (5) | 0 → 0 | – | ☐ |
| compare-borrower-disclosures-against-due-diligence-findings | C-017 | 1 | adjacent: uninsured loss / covenant breach vs "risk of binder cancellation" | against majority | 77% → 50% | 69% → 67% (3) | 1 → 0 | against judge majority; big difficulty change | ☐ |
| compare-borrower-disclosures-against-due-diligence-findings | C-025 | 2 | specificity: must the $2,400,000 amount be stated, or is "an intercompany note" enough? | against majority | 77% → 50% | 95% → 67% (3) | 1 → 0 | against judge majority; big difficulty change | ☐ |
| compare-borrower-disclosures-against-due-diligence-findings | C-030 | 1 | scope: same: which entries are "discrepancy entries"; FAIL threshold "multiple" undefined | against majority | 54% → 50% | 28% → 0% (3) | 2 → 0 | against judge majority; big difficulty change | ☐ |
| compare-borrower-disclosures-against-due-diligence-findings | C-038 | 4 | adjacent: memo flags the borrower name as inconsistent (Vanguard vs Saxonbrook) rather than asserting one | with majority | 23% → 0% | – → – (0) | – | not tested out of sample | ☐ |
| review-form-8 | C-002 | 1 | adjacent: memo treats the departure as already under Item 5.02 and fixes its content | with majority | 58% → 50% | 100% → 100% (3) | 0 → 0 | – | ☐ |
| draft-action-by-incorporator | C-010 | 2 | scope: every recitation of par value: does quoting the term sheet's wrong value count as a recitation? | with majority | 77% → 100% | 67% → 67% (3) | 0 → 0 | – | ☐ |
| compare-closing-checklist-against-ma-agreement | C-037 | 2 | scope: 10 of 13 planted issues: counts entries with both sides, or planted issues found? | with majority | 88% → 100% | 82% → 100% (3) | 1 → 0 | – | ☐ |
| identify-earnout-issues | C-040 | 1 | specificity: memo states $18,787,500 (adds $87,500 fees) and $18.7M elsewhere: which total counts? | with majority | 27% → 50% | 59% → 64% (3) | 1 → 1 | split remains | ☐ |
| compare-breach-notification-report-against-notification-threshold-guidance | C-002 | 1 | specificity: is the 214,307 figure in the parenthetical required? | with majority | 88% → 100% | 67% → 67% (3) | 0 → 0 | – | ☐ |
| compare-non | C-024 | 2 | scope: what counts as a "structured defects table" (a claim-critique table?) | with majority | 96% → 100% | 51% → 82% (3) | 1 → 2 | REVERTED (failed out of sample); big difficulty change; split remains | ☐ |
| compare-non | C-026 | 4 | scope: curability per defect vs per jurisdiction row | against majority | 38% → 23% | – → – (0) | – | against judge majority; split remains; not tested out of sample | ☐ |
| identify-issues-in-interconnection-agreement | C-028 | 1 | specificity: must "32 days" be stated, or is flagging the May 30 deadline pressure enough? | with majority | 77% → 100% | 100% → 100% (3) | 0 → 0 | – | ☐ |
| identify-issues-in-interconnection-agreement | C-037 | 1 | specificity: requires the Facility Study's $57.5M explicitly; memo compared LGIA vs Cost Allocation Letter | mixed | 35% → 0% | 67% → 67% (3) | 0 → 0 | mixed direction; big difficulty change | ☐ |
| identify-issues-in-interconnection-agreement | C-038 | 3 | specificity: must the +/-105 + 40 MVAR breakdown appear, or the +/-145 total / POI figure? | with majority | 65% → 50% | 69% → 67% (3) | 0 → 0 | – | ☐ |
| identify-environmental-issues-in-preliminary-assessment-report | C-020 | 1 | strength: criterion wants "ISRA LIKELY triggered"; memo says "may trigger" | mixed | 62% → 0% | 100% → 33% (3) | 0 → 0 | mixed direction; big difficulty change | ☐ |
| identify-environmental-issues-in-preliminary-assessment-report | C-029 | 2 | adjacent: as-is release discussed vs statutory liability, not vs the Section 9.1 reps | with majority | 42% → 50% | 67% → 67% (3) | 0 → 0 | – | ☐ |
| identify-environmental-issues-in-preliminary-assessment-report | C-030 | 2 | adjacent: recommends narrowing the release, not the specific carve-out | with majority | 38% → 50% | 59% → 64% (3) | 1 → 0 | – | ☐ |
| compare-privacy-policy-against-hipaa-requirements | C-006 | 1 | specificity: must BOTH complaint channels (covered entity and HHS) be named? | against majority | 88% → 50% | 67% → 67% (3) | 0 → 0 | against judge majority; big difficulty change | ☐ |
| compare-privacy-policy-against-hipaa-requirements | C-022 | 1 | adjacent: memo flags a different uses-and-disclosures gap (missing categories, not vague examples) | against majority | 85% → 50% | 67% → 67% (3) | 0 → 0 | against judge majority; big difficulty change | ☐ |
| compare-commercial-property-policy-form-against-state-regulatory-requirements | C-012 | 2 | strength: criterion wants "unenforceable/void"; memo says enforceability "uncertain" | with majority | 31% → 0% | 33% → 0% (3) | 0 → 0 | big difficulty change | ☐ |

Length: originals average 290 characters, rewrites 1136 (3.9x). The rewrites get their reliability by listing edge cases; that costs judge tokens and maintenance.
