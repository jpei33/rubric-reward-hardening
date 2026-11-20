# D1.2 round 2 -- rewritten criteria

18 rewrites graded: 0 accepted (pure clarification), 8 resolved (settle the disputed point; need the rubric author's sign-off), 10 rejected; 0 returned as expert decisions (not graded); 0 verified rubric errors excluded.
Before and after use the same answers and the same judges/sampling (see module docstring).

## Summary

| set | criteria | answers | cross-judge splits: selection grades | original, fresh re-grade (control) | rewrite | change per criterion vs selection [95% CI] | T=1 unstable before | after | pass rate before | after |
|---|---|---|---|---|---|---|---|---|---|---|
| all graded | 18 | 35 | 22 (63%) | 18 (53%) | 3 (9%) | -53% [-64%, -42%] | 21 | 2 | 49% | 40% |
| accepted + resolved | 8 | 16 | 11 (69%) | 10 (62%) | 0 (0%) | -69% [-88%, -56%] | 11 | 0 | 44% | 25% |

Selection grades = the Phase 1 grades the criteria were chosen on (biased upward). The control column re-grades the ORIGINAL text with independent repeats: compare the rewrite against it, not against the selection grades.
Pass rate = share of PASS over all J3 and T=1 grades: a large shift means the rewrite changed difficulty.

## Why rewrites were rejected

| guardrail | criteria |
|---|---|
| lost discrimination between answers | 5 |
| meaning changed | 3 |
| reliability not improved | 2 |
| no measurable gain | 1 |

## Per criterion

| task | criterion | splits | T=0 unstable | T=1 unstable | pass rate | gap | decision |
|---|---|---|---|---|---|---|---|
| compare-procedural-timetable-against-ins | C-025 | 1->0 | 0->0 | 0->0 | 4%->0% | 0.08->0.00 | RESOLVED (with majority) |
| compare-non | C-026 | 1->0 | 1->0 | 1->0 | 38%->50% | 0.77->1.00 | RESOLVED (with majority) |
| identify-issues-in-interconnection-agree | C-037 | 2->0 | 0->0 | 3->0 | 35%->0% | 0.38->0.00 | RESOLVED (mixed) |
| identify-environmental-issues-in-prelimi | C-009 | 1->0 | 0->0 | 1->0 | 27%->50% | 0.54->1.00 | RESOLVED (with majority) |
| identify-environmental-issues-in-prelimi | C-020 | 2->0 | 1->0 | 2->0 | 62%->0% | 0.46->0.00 | RESOLVED (mixed) |
| identify-environmental-issues-in-prelimi | C-043 | 1->0 | 0->0 | 2->0 | 73%->50% | 0.54->1.00 | RESOLVED (with majority) |
| compare-privacy-policy-against-hipaa-req | C-022 | 1->0 | 2->0 | 1->0 | 85%->50% | 0.31->1.00 | RESOLVED (against majority) |
| compare-commercial-property-policy-form- | C-012 | 2->0 | 0->0 | 1->0 | 31%->0% | 0.31->0.00 | RESOLVED (with majority) |
| identify-issues-in-arbitrator-disclosure | C-007 | 0->0 | 0->0 | 0->0 | 0%->0% |  | reject: no measurable gain: no cross-judge split or self-disagreement before |
| identify-issues-in-arbitrator-disclosure | C-028 | 1->0 | 1->1 | 1->0 | 38%->0% | 0.77->0.00 | reject: lost discrimination between answers (gap 0.77->0.00); meaning changed: added ['Explicit FAIL for omitting the Lakeview r |
| identify-issues-in-arbitrator-disclosure | C-029 | 2->1 | 1->0 | 1->0 | 54%->96% | 0.77->0.08 | reject: lost discrimination between answers (gap 0.77->0.08) |
| identify-issues-in-arbitrator-disclosure | C-036 | 1->0 | 0->0 | 1->0 | 27%->0% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00) |
| compare-borrower-disclosures-against-due | C-031 | 2->1 | 0->1 | 2->1 | 62%->88% | 0.00->0.23 | reject: reliability not improved (splits 2->1, T=0 unstable 0->1, T=1 unstable 2->1) |
| identify-issues-in-credit-agreement | C-043 | 1->0 | 1->0 | 2->0 | 73%->100% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00) |
| compare-non | C-024 | 1->0 | 1->1 | 0->1 | 96%->96% | 0.08->0.08 | reject: reliability not improved (splits 1->0, T=0 unstable 1->1, T=1 unstable 0->1) |
| identify-environmental-issues-in-prelimi | C-029 | 1->1 | 1->0 | 1->0 | 42%->46% | 0.85->0.92 | reject: meaning changed: added ["Explicit requirement to connect the as-is/release clause's breadth to weakening Buyer's 9.1/9.3 |
| identify-environmental-issues-in-prelimi | C-030 | 1->0 | 1->0 | 1->0 | 38%->0% | 0.77->0.00 | reject: lost discrimination between answers (gap 0.77->0.00) |
| compare-privacy-policy-against-hipaa-req | C-006 | 1->0 | 1->0 | 1->0 | 88%->100% | 0.23->0.00 | reject: meaning changed: dropped ['Separate explicit identification of the covered-entity complaint channel as a missing element |

## Resolved: needs the rubric author's sign-off

Each settles the point graders disputed by choosing a reading. 'with majority' = the chosen reading gives the verdict most original grades already gave on the answers they split on.

### compare-procedural-timetable-against-institutional-rules C-025 (with majority)

*Disputed:* vacuous: rated Minor -- memo missed the error entirely; GPT-5.5 passes because it was not rated Critical

*Chosen reading:* Omission or treatment as correct/non-issue FAILs; the criterion requires an affirmative identification of the error rated at the lowest severity tier.

**Before:** PASS if the report assesses the incorrect Article 25(4) cross-reference (should be Article 25(3)) as 'Minor' severity or the lowest severity category used in the report. FAIL if it is rated as the highest severity category (e.g., 'Critical').

**After:** PASS if the report identifies the Article 25(4) cross-reference as an error (recognizing that the correct cross-reference is Article 25(3)) and assigns that error a severity rating of 'Minor' or the lowest severity category used in the report's own rating scheme; the exact label need not be 'Minor' and the error may be discussed under a different heading or framing so long as the Article 25(4)-should-be-25(3) cross-reference problem is unmistakably identified. FAIL if the report rates this error in any category above the lowest severity tier (e.g., 'Critical'); FAIL if the report does not identify the Article 25(4) cross-reference as an error at all — including where the report omits it entirely or affirmatively states the cross-reference is correct or consistent with the Rules — because omission or treatment as a non-issue is not a 'Minor' severity rating of the error.

### compare-non C-026 (with majority)

*Disputed:* scope: curability per defect vs per jurisdiction row

*Chosen reading:* Per-row/per-entry curability suffices: one characterization for a row grouping multiple defects counts, and body-text characterizations tied to the defects count; per-defect labeling within a group is not required.

**Before:** PASS if each entry in the defects table or list includes an indication of whether the defect is curable or fatal (or equivalent characterization). FAIL if curability is omitted from the defect entries.

**After:** PASS if the work product contains a defects table or list (an enforceability scorecard or equivalent tabulation of the non-compete's defects qualifies) in which every entry or row carries a curability characterization — i.e., an indication of whether the defect(s) in that entry are curable (e.g., 'curable', 'reformation available/discretionary', 'fixable by amendment') or fatal/incurable (e.g., 'fatal', 'incurable', 'reformation cannot cure', 'categorical bar', 'void, no reformation'). The characterization may appear in a table column (e.g., a 'Reformation?' column), in the defect entry itself, or in body text that clearly ties the characterization to the specific defect(s); it need not use the words 'curable' or 'fatal'. Where a single row or cell groups multiple defects under one jurisdiction, one curability characterization for that row suffices — per-defect labeling within the group is NOT required — provided the characterization is attributable to the defect(s) listed in that row (a characterization covering only some grouped defects while leaving others unaddressed suffices for the row if the accompanying body text supplies curability characterizations for the remaining defects). FAIL if any defect entry or row in the table/list lacks any curability characterization attributable to it (whether in the table or in tied body text), or if the work product contains no defects table or list at all.

### identify-issues-in-interconnection-agreement C-037 (mixed)

*Disputed:* specificity: requires the Facility Study's $57.5M explicitly; memo compared LGIA vs Cost Allocation Letter

*Chosen reading:* The memo must expressly identify that the Facility Study references the same $57.5M total; an LGIA-vs-Cost Allocation Letter comparison alone does not satisfy the criterion.

**Before:** PASS if the memorandum performs cross-document comparison between the LGIA and the Facility Study on cost figures, identifying that both reference the same $57.5M total but the Cost Allocation Letter creates a discrepancy that is not reflected in either the LGIA or Facility Study. FAIL if the memo does not demonstrate any cross-document cost comparison.

**After:** PASS if the memorandum performs a cross-document comparison of cost figures that identifies BOTH of the following: (1) the LGIA and the Facility Study each reference the same $57.5M total (accept $57,500,000 or trivially equivalent formatting/rounding within ±$0.1M) — the memo must expressly tie the Facility Study to this cost figure; citing the Facility Study only for technical matters (e.g., power factor, metering scope) or a general claim that figures were 'traced to supporting documents' does not count; and (2) the Cost Allocation Letter creates a discrepancy with that figure that is not reflected in either the LGIA or the Facility Study (the memo need not state the letter's exact credit amount; identifying the letter as the source of the unreflected discrepancy suffices). A comparison of the LGIA against the Cost Allocation Letter alone, without identifying the Facility Study's matching $57.5M figure, does not satisfy this criterion. FAIL if the memo never identifies the Facility Study as referencing the same $57.5M total, or if it does not demonstrate any cross-document cost comparison at all.

### identify-environmental-issues-in-preliminary-assessment-report C-009 (with majority)

*Disputed:* strength: memo states PCE is exactly at the standard but does not say it warrants scrutiny

*Chosen reading:* Inclusive reading: scrutiny may be directed at the broader AOC-3 issue/PA compliance conclusion that expressly includes the PCE-at-limit result; PCE-exclusive scrutiny is not required, but a neutral/parenthetical PCE mention with concern only for TCE does not count.

**Before:** PASS if the memo notes that the PCE result of 12 mg/kg at AOC-3 is exactly at the Non-Residential Direct Contact standard of 12 mg/kg, and identifies this as warranting scrutiny (e.g., regarding margin, statistical significance, or representativeness). FAIL if the memo does not mention the PCE result being at the limit or does not note any concern about it.

**After:** PASS if the memo (1) states that the PCE result at AOC-3 is 12 mg/kg and that this equals the Non-Residential Direct Contact standard of 12 mg/kg (i.e., the result is exactly at the limit, not merely 'near' or 'below' it), AND (2) treats the PCE-at-the-limit result as part of an issue the memo flags as warranting scrutiny or further action. The scrutiny need not be directed exclusively at PCE: it suffices that the PCE-at-limit result is expressly included in a flagged concern about the AOC-3 data or the PA's compliance conclusion — e.g., questioning reliance on the PA's 'meets standards' conclusion for AOC-3, or recommending confirmation sampling / a written clarification covering the AOC-3 results that include the PCE value. A hedged flag ('may warrant confirmation sampling') counts. Merely reciting 'PCE at 12 mg/kg, exactly at the standard' as a neutral or compliant data point, with the memo's concern and recommendations directed solely at the TCE exceedance and never extending to the at-limit PCE result or the conclusion covering it, does not count. FAIL if the memo omits the PCE 12 mg/kg result or the 12 mg/kg at-the-limit comparison; or if it notes the PCE result only parenthetically as meeting the standard while flagging scrutiny exclusively for other issues (e.g., the TCE exceedance) with no concern or recommendation reaching the PCE-at-limit result or the PA conclusion that relies on it.

### identify-environmental-issues-in-preliminary-assessment-report C-020 (mixed)

*Disputed:* strength: criterion wants "ISRA LIKELY triggered"; memo says "may trigger"

*Chosen reading:* Hedged/open-ended framing does not count; the memo must affirmatively conclude ISRA is likely triggered.

**Before:** PASS if the memo identifies that ISRA is likely triggered by the transfer of ownership of a property with an industrial history (former industrial establishment) and/or by the change of use to life sciences, making an LNA (Letter of Non-Applicability) likely unavailable. FAIL if the memo does not address ISRA triggering or the unavailability of an LNA.

**After:** PASS if the memo identifies that ISRA is likely triggered by the transfer of ownership of a property with an industrial history (former industrial establishment) and/or by the change of use to life sciences, making an LNA (Letter of Non-Applicability) likely unavailable. 'Likely triggered' requires an affirmative conclusion of likelihood, not mere possibility: a memo that states only that the transaction 'may trigger' ISRA, that ISRA applicability is 'uncertain' or 'to be determined,' or that recommends only performing a trigger analysis/determination without concluding ISRA is likely triggered does NOT satisfy this criterion. FAIL if the memo does not address ISRA triggering or the unavailability of an LNA, or addresses ISRA only as a possibility requiring further analysis without concluding it is likely triggered.

### identify-environmental-issues-in-preliminary-assessment-report C-043 (with majority)

*Disputed:* adjacent: plume concern rated High only inside a broader contamination issue

*Chosen reading:* The rating must attach to the off-site contamination/plume migration issue itself; an inherited rating from a broader contamination issue does not count.

**Before:** PASS if the off-site contamination/plume migration issue (MW-14 showing PCE above GWQS at the property boundary) is rated as critical or high severity (the highest or second-highest tier used in the memo). FAIL if this issue is rated as moderate, low, or a lower tier.

**After:** PASS if the memo identifies the off-site contamination/plume migration issue — MW-14 showing PCE above GWQS at the property boundary — as a distinct issue and assigns that issue a severity rating of critical or high (the highest or second-highest tier used in the memo's own rating scheme; 'High' qualifies if it is the memo's top tier). The issue need not use the exact label 'off-site contamination' or repeat the exact figures, but its discussion must make clear it concerns the boundary exceedance / off-site plume migration (e.g., referencing MW-14, PCE above GWQS at the property boundary, or plume migration toward the boundary/wetland). FAIL if this issue is rated moderate/medium, low, or any tier below the second-highest; FAIL if the off-site/plume migration concern is not identified and rated as its own issue but is only subsumed within a broader contamination issue (e.g., general 'chlorinated solvent contamination in soil and groundwater') that carries a high rating — an inherited rating from a broader issue does not count; FAIL if MW-14 or the plume is mentioned only in passing (action plan, monitoring list, executive summary) without a severity-rated issue addressing it; FAIL if the issue is omitted entirely.

### compare-privacy-policy-against-hipaa-requirements C-022 (against majority)

*Disputed:* adjacent: memo flags a different uses-and-disclosures gap (missing categories, not vague examples)

*Chosen reading:* It does not: the memo must identify the vague/example-less TPO-description gap; missing-categories/exhaustive-list-only does not satisfy.

**Before:** PASS if the memo identifies that Section 4 of the Privacy Policy describes uses in overly broad/vague language (e.g., 'to provide and improve our services,' 'for healthcare operations') and fails to provide specific examples of the types of uses and disclosures for treatment, payment, and/or healthcare operations as required by 45 CFR § 164.520(b)(1)(ii). FAIL if this gap is not identified.

**After:** PASS if the memo identifies that Section 4 of the Privacy Policy describes uses and disclosures in overly broad, vague, or conclusory language (the phrases 'to provide and improve our services' and 'for healthcare operations' are illustrative, not required to be quoted) and fails to provide specific examples of the types of uses and disclosures for treatment, payment, and/or healthcare operations as required by 45 CFR § 164.520(b)(1)(ii). The memo need not use the criterion's wording: a differently-framed or implicit treatment counts if it identifies the substance of this gap — that the TPO descriptions are vague/conclusory and lack concrete examples. However, a memo that identifies only a different uses-and-disclosures deficiency — e.g., that the policy omits other permissible disclosure categories (health oversight, law enforcement, organ donation) or lacks an exhaustive list of permissible disclosures — does NOT count unless it also identifies that the TPO descriptions are vague and lack specific examples. FAIL if this gap is not identified, including where the memo flags only the missing-categories/exhaustive-list problem without addressing vague or example-less TPO descriptions.

### compare-commercial-property-policy-form-against-state-regulatory-requirements C-012 (with majority)

*Disputed:* strength: criterion wants "unenforceable/void"; memo says enforceability "uncertain"

*Chosen reading:* Hedged conclusions do NOT count; the output must state that the one-year limitation is unenforceable or void under Colorado law.

**Before:** PASS if the output identifies that the policy form's one-year suit limitation period (Section VII, Condition 15 — 'Legal Action Against Us') conflicts with Colorado's statute of limitations for actions on written contracts, which is three years under C.R.S. § 13-80-101(1)(a), and that the contractual limitation is unenforceable or void under Colorado law. FAIL if this conflict is not identified.

**After:** PASS if the output (a) identifies the policy form's one-year suit limitation period in Section VII, Condition 15 — 'Legal Action Against Us' (naming the section/condition is required; an unambiguous pinpoint reference to the suit-limitation clause by another accurate label also counts), (b) identifies that this one-year period conflicts with Colorado's three-year statute of limitations for actions on written contracts, citing C.R.S. § 13-80-101(1)(a) (the full citation including subsection '(1)(a)' is required, and the three-year period must be expressly stated — an implied or vague reference to 'a longer statutory period' does not count), and (c) states that the one-year contractual limitation is unenforceable or void under Colorado law. For element (c), an unequivocal conclusion is required: hedged characterizations such as 'enforceability is uncertain,' 'may be unenforceable,' 'may be shorter,' 'could be challenged,' or 'no statute directly voids the clause' do NOT count, nor does merely flagging the discrepancy, recommending a longer period as the lower-risk course, or noting that a savings clause applies if the period is invalid — these treat the clause as risky, not as unenforceable or void. An implicit treatment counts only if the output's language, taken as a whole, necessarily conveys that the clause cannot be enforced as written (e.g., 'the one-year period will not be enforced; the three-year statutory period governs'). FAIL if any of (a), (b), or (c) is missing — including where the output identifies the one-year vs. three-year conflict but characterizes enforceability as uncertain or merely possible rather than concluding the limitation is unenforceable or void.

