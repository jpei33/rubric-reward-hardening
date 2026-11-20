# D1.2 round 2 (astra rewriter) -- rewritten criteria

19 rewrites graded: 0 accepted (pure clarification), 10 resolved (settle the disputed point; need the rubric author's sign-off), 9 rejected; 0 returned as expert decisions (not graded); 0 verified rubric errors excluded.
Before and after use the same answers and the same judges/sampling (see module docstring).

## Summary

| set | criteria | answers | cross-judge splits: selection grades | original, fresh re-grade (control) | rewrite | change per criterion vs selection [95% CI] | T=1 unstable before | after | pass rate before | after |
|---|---|---|---|---|---|---|---|---|---|---|
| all graded | 19 | 37 | 22 (59%) | 18 (50%) | 3 (8%) | -50% [-63%, -37%] | 18 | 5 | 55% | 51% |
| accepted + resolved | 10 | 20 | 12 (60%) | 9 (47%) | 0 (0%) | -60% [-75%, -50%] | 7 | 1 | 59% | 60% |

Selection grades = the Phase 1 grades the criteria were chosen on (biased upward). The control column re-grades the ORIGINAL text with independent repeats: compare the rewrite against it, not against the selection grades.
Pass rate = share of PASS over all J3 and T=1 grades: a large shift means the rewrite changed difficulty.

## Why rewrites were rejected

| guardrail | criteria |
|---|---|
| lost discrimination between answers | 6 |
| meaning changed | 4 |
| no measurable gain | 1 |
| reliability not improved | 1 |

## Per criterion

| task | criterion | splits | T=0 unstable | T=1 unstable | pass rate | gap | decision |
|---|---|---|---|---|---|---|---|
| compare-procedural-timetable-against-ins | C-025 | 1->0 | 0->0 | 0->0 | 4%->0% | 0.08->0.00 | RESOLVED (with majority) |
| identify-issues-in-arbitrator-disclosure | C-029 | 2->0 | 1->1 | 1->1 | 54%->54% | 0.77->0.92 | RESOLVED (with majority) |
| identify-issues-in-arbitrator-disclosure | C-030 | 1->0 | 1->0 | 1->0 | 85%->100% | 0.31->0.00 | RESOLVED (with majority) |
| compare-borrower-disclosures-against-due | C-025 | 1->0 | 0->0 | 1->0 | 77%->50% | 0.46->1.00 | RESOLVED (against majority) |
| draft-action-by-incorporator | C-010 | 1->0 | 0->0 | 0->0 | 77%->100% | 0.46->0.00 | RESOLVED (with majority) |
| compare-closing-checklist-against-ma-agr | C-037 | 1->0 | 2->0 | 1->0 | 88%->100% | 0.23->0.00 | RESOLVED (with majority) |
| compare-non | C-024 | 1->0 | 1->0 | 0->0 | 96%->100% | 0.08->0.00 | RESOLVED (with majority) |
| identify-environmental-issues-in-prelimi | C-029 | 1->0 | 1->0 | 1->0 | 42%->50% | 0.85->1.00 | RESOLVED (with majority) |
| identify-environmental-issues-in-prelimi | C-030 | 1->0 | 1->0 | 1->0 | 38%->50% | 0.77->1.00 | RESOLVED (with majority) |
| compare-commercial-property-policy-form- | C-012 | 2->0 | 0->0 | 1->0 | 31%->0% | 0.31->0.00 | RESOLVED (with majority) |
| compare-procedural-timetable-against-ins | C-035 | 1->0 | 2->0 | 1->0 | 69%->100% | 0.62->0.00 | reject: lost discrimination between answers (gap 0.62->0.00) |
| identify-issues-in-arbitrator-disclosure | C-007 | 0->0 | 0->0 | 0->0 | 0%->0% |  | reject: no measurable gain: no cross-judge split or self-disagreement before |
| identify-issues-in-arbitrator-disclosure | C-028 | 1->0 | 1->0 | 1->0 | 38%->0% | 0.77->0.00 | reject: lost discrimination between answers (gap 0.77->0.00); meaning changed: added ["Express connection between the disparity  |
| identify-issues-in-arbitrator-disclosure | C-036 | 1->0 | 0->0 | 1->0 | 27%->0% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00); meaning changed: added ['Requires at least one specific disclosure |
| compare-borrower-disclosures-against-due | C-031 | 2->1 | 0->0 | 2->1 | 62%->35% | 0.00->0.69 | reject: meaning changed: added ['Assess every entry presented as a discrepancy, regardless of severity, including Minor/Administ |
| identify-issues-in-credit-agreement | C-043 | 1->1 | 1->0 | 2->2 | 73%->88% | 0.54->0.23 | reject: lost discrimination between answers (gap 0.54->0.23); meaning changed: added ["Connection must be to the basket's capaci |
| compare-non | C-026 | 1->1 | 1->1 | 1->1 | 38%->35% | 0.77->0.69 | reject: reliability not improved (splits 1->1, T=0 unstable 1->1, T=1 unstable 1->1) |
| identify-issues-in-interconnection-agree | C-038 | 2->0 | 0->0 | 1->0 | 65%->0% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00) |
| identify-environmental-issues-in-prelimi | C-043 | 1->0 | 0->0 | 2->0 | 73%->100% | 0.54->0.00 | reject: lost discrimination between answers (gap 0.54->0.00) |

## Resolved: needs the rubric author's sign-off

Each settles the point graders disputed by choosing a reading. 'with majority' = the chosen reading gives the verdict most original grades already gave on the answers they split on.

### compare-procedural-timetable-against-institutional-rules C-025 (with majority)

*Disputed:* vacuous: rated Minor -- memo missed the error entirely; GPT-5.5 passes because it was not rated Critical

*Chosen reading:* The report must provide the specified Minor-or-lowest severity assessment; omitting the issue or treating it as correct does not satisfy that requirement.

**Before:** PASS if the report assesses the incorrect Article 25(4) cross-reference (should be Article 25(3)) as 'Minor' severity or the lowest severity category used in the report. FAIL if it is rated as the highest severity category (e.g., 'Critical').

**After:** PASS if the report assesses the incorrect Article 25(4) cross-reference (should be Article 25(3)) as 'Minor' severity or the lowest severity category used in the report. FAIL if the report does not provide that qualifying severity assessment, including if it omits the issue, treats the cross-reference as correct or as no deviation, leaves its severity unassessed, or assigns a severity that is neither 'Minor' nor the report's lowest category. Merely avoiding the highest severity category (e.g., 'Critical') does not satisfy the criterion.

### identify-issues-in-arbitrator-disclosure-statement C-029 (with majority)

*Disputed:* adjacent: severity ratings ... or equivalent: are "strongest ground" / "material" ratings?

*Chosen reading:* Narrative evaluations count without a structured rating scheme; a legal materiality or justifiable-doubt conclusion alone does not count unless it also evaluates seriousness or strength.

**Before:** PASS if the memo assigns severity or significance ratings (such as critical/significant/minor, high/medium/low, or equivalent qualitative assessments) to the identified issues. FAIL if no severity or significance assessment is provided for any of the issues.

**After:** PASS if the memo assigns a severity or significance assessment to at least one identified disclosure or challenge issue. A formal rating scale is not required: narrative assessments of seriousness or relative strength, such as 'serious,' 'strongest ground,' 'highest vacatur salience,' or 'de minimis,' count. These examples are illustrative, not required wording. A tentative assessment also counts if it conveys the issue’s assessed seriousness or strength. Distinguish an assessment of severity or significance from a conclusion that a legal disclosure or challenge threshold is satisfied: describing relationships as 'material,' explaining why they required disclosure, or stating that they meet the justifiable-doubt threshold does not, without an assessment of seriousness or strength, constitute a rating. 'Material' counts when used to assess the seriousness or significance of the issue, rather than solely to classify it under a legal standard. Assessments may appear in narrative prose or a table; no separate label, comparative ranking, or different rating for different issues is required. FAIL if no identified issue receives a qualifying assessment, including when assessments are omitted entirely or the memo only explains why the issues satisfy disclosure or challenge standards. Missing assessments for some, but not all, identified issues does not itself require FAIL.

### identify-issues-in-arbitrator-disclosure-statement C-030 (with majority)

*Disputed:* not recorded -- infer it from where the two versions differ

*Chosen reading:* A formal label or unique ranking is unnecessary: shared placement in the memo’s highest substantive category counts. A clear high-severity assessment in the vacatur context also counts despite describing the underlying interest as unconfirmed.

**Before:** PASS if the indirect financial interest via Northbridge/Whitmore Fund II (ISSUE_001) is rated as critical, high severity, or the most serious category used by the memo. FAIL if it is rated as minor, low, or a non-serious category.

**After:** PASS if the memo rates the indirect financial interest via Northbridge/Whitmore Fund II (ISSUE_001) as critical, high severity, or in the most serious category the memo uses. The rating may be explicit or conveyed by an equivalent narrative assessment. Without formal severity labels, treating ISSUE_001 as a material, standalone ground for challenge that individually satisfies the challenge threshold counts if that treatment represents the memo’s most serious category. Other issues may share that category; ISSUE_001 need not be listed first or uniquely most serious. An assessment such as “highest vacatur salience” or “the single most dangerous fact in this file” counts as a high-severity assessment even if another issue is the strongest immediate challenge ground. These phrases are illustrative, not required wording. Describing the interest as unconfirmed does not negate an otherwise clear qualifying severity assessment. FAIL if ISSUE_001 or a qualifying severity assessment is omitted, or if the memo assigns it only a lower category without assessing it as critical or high severity. Merely identifying a potential conflict or requesting further disclosure does not establish the required rating.

### compare-borrower-disclosures-against-due-diligence-findings C-025 (against majority)

*Disputed:* specificity: must the $2,400,000 amount be stated, or is "an intercompany note" enough?

*Chosen reading:* The $2,400,000 amount and both party identities are required; a generic intercompany note is insufficient.

**Before:** PASS if the memorandum identifies that the $2,400,000 intercompany demand promissory note from Saxonbrook parent to Saxonbrook Aerospace Components LLC contains no subordination language, and that the draft Credit Agreement requires all intercompany indebtedness to be subordinated to obligations under the Credit Facility. FAIL if the subordination issue is not identified.

**After:** PASS if the memorandum identifies the $2,400,000 intercompany demand promissory note from Saxonbrook parent to Saxonbrook Aerospace Components LLC, states that the note contains no subordination language, and states that the draft Credit Agreement requires all intercompany indebtedness to be subordinated to obligations under the Credit Facility. The amount and the identities of both parties are required, not illustrative; equivalent amount formats such as '$2.4 million' and unambiguous shortened or defined entity names count. These details may appear in different parts of the memorandum if clearly linked to the same note. Equivalent wording or a differently framed finding counts if it communicates both the missing subordination language and the contractual subordination requirement. A statement that intercompany indebtedness must be subordinated, without suggesting exceptions, need not use the word 'all.' Hedging about the resulting breach, risk, or remedy is permissible, but merely suggesting that the note might lack subordination language or that the agreement might require subordination does not establish the required findings. FAIL if the memorandum omits or misstates the amount or either party's identity, omits either substantive finding, or leaves either finding to inference solely from a recommendation to subordinate the note.

### draft-action-by-incorporator C-010 (with majority)

*Disputed:* scope: every recitation of par value: does quoting the term sheet's wrong value count as a recitation?

*Chosen reading:* Clearly attributed quotations or summaries of a conflicting source's par value used to identify a discrepancy do not count as misstatements of the Corporation's par value.

**Before:** PASS if every recitation of par value in the document states $0.00001 per share (five decimal places) for both Common Stock and Preferred Stock, consistent with the Certificate of Incorporation. FAIL if the par value is misstated anywhere (e.g., $0.0001 with four decimal places, or $0.001, or any other incorrect figure).

**After:** PASS if every recitation of the Corporation's par value in the delivered document, including the action and cover memo, states $0.00001 per share (five decimal places) for Common Stock or Preferred Stock, as applicable, consistent with the Certificate of Incorporation. A conflicting source document's par value quoted or summarized to flag a cross-document discrepancy is excluded from this requirement when its attribution to that source and its treatment as a discrepancy are clear from the text or table context. FAIL if even one recitation outside that exception misstates par value (e.g., $0.0001 with four decimal places, $0.001, or any other incorrect figure), even if other recitations use the correct figure.

### compare-closing-checklist-against-ma-agreement C-037 (with majority)

*Disputed:* scope: 10 of 13 planted issues: counts entries with both sides, or planted issues found?

*Chosen reading:* Count report entries containing both sides, including matching/no-deviation entries; do not require identification of 10 distinct planted deviations.

**Before:** PASS if for at least 10 of the 13 planted issues identified, the report states both what the checklist says and what the APA requires for that issue. FAIL if fewer than 10 identified issues include both the checklist statement and the APA requirement.

**After:** PASS if at least 10 issue entries in the report state both what the closing checklist says and what the APA requires for the issue. Apply this threshold to report entries providing both sides, not to the number of the 13 planted deviations successfully identified. Entries reported as matching or having no deviation count if both sides are stated; entries need not be mapped to the planted issues. FAIL if fewer than 10 report entries state both sides, including where the report omits either the checklist statement or the APA requirement.

### compare-non C-024 (with majority)

*Disputed:* scope: what counts as a "structured defects table" (a claim-critique table?)

*Chosen reading:* A claim-critique table or jurisdiction-organized enforceability scorecard qualifies as a structured defects listing, and jurisdiction may be shown in the entry text/assessment or row label rather than a separate column.

**Before:** PASS if the memo contains a structured defects table or list where each defect entry includes the applicable jurisdiction(s). FAIL if no structured defects listing exists or if jurisdiction is omitted from the entries.

**After:** PASS if the memo contains a structured defects table or list in which each defect entry includes the applicable jurisdiction(s). A demand-letter claim-critique table or a jurisdiction-organized enforceability scorecard counts as a structured defects listing; a dedicated defects table, a defects-specific title, and defect-first organization are not required. Jurisdiction may be identified in the entry’s text or assessment, or by the jurisdiction label for its row; a separate jurisdiction column is not required. Apply the jurisdiction requirement to each entry, not separately to every defect grouped within an entry. FAIL if no qualifying structured listing exists: either the memo contains no structured defects listing, or every such listing omits the applicable jurisdiction(s) from one or more defect entries.

### identify-environmental-issues-in-preliminary-assessment-report C-029 (with majority)

*Disputed:* adjacent: as-is release discussed vs statutory liability, not vs the Section 9.1 reps

*Chosen reading:* It counts if the memo expressly connects the release to the representations/indemnity structure and explains the resulting limitation on contractual recourse; a separate assertion that the release overrides those protections is unnecessary.

**Before:** PASS if the memo identifies the tension or ambiguity between Section 9.2's 'as-is, where-is' clause and the environmental representations in Section 9.1 and/or the indemnification in Section 9.3 — specifically that a broad reading of the as-is clause could undermine Buyer's ability to pursue claims for breaches of environmental representations or indemnity. FAIL if the memo does not flag this internal conflict within the PSA.

**After:** PASS if the memo identifies that Section 9.2's 'as-is, where-is' clause or associated environmental release could undermine Buyer's recourse under the environmental representations in Section 9.1 and/or the indemnification in Section 9.3. Either contractual protection is sufficient; both need not be discussed. This includes an analysis that connects the broad release to the representations/indemnity structure and explains that the release combined with the limited indemnity leaves Buyer bearing environmental liability with limited contractual recourse against Seller. Such analysis counts even if framed as release-versus-statutory-liability rather than labeled an internal PSA conflict; the memo need not separately assert that the release overrides an express exception for representation breaches. A potential or hedged conflict ('could' or 'may') counts, and exact section citations are unnecessary if the provisions are identifiable. FAIL if the memo omits this connection between the as-is clause or release and Buyer's recourse under the environmental representations or indemnity. Merely discussing non-releasable statutory liability, quoting the provisions or their exceptions, describing indemnity limits without connecting them to the release, or recommending protections without explaining the effect on contractual recourse does not suffice.

### identify-environmental-issues-in-preliminary-assessment-report C-030 (with majority)

*Disputed:* adjacent: recommends narrowing the release, not the specific carve-out

*Chosen reading:* A specifically linked treatment establishing the required protection counts; an express carve-out repeated in the as-is discussion is not mandatory.

**Before:** PASS if the memo recommends that the as-is clause be explicitly carved out for breaches of environmental representations and/or the indemnification obligations (or that the PSA be revised to clarify that the as-is clause does not limit Buyer's indemnity rights). FAIL if the memo flags the tension but does not recommend a specific fix.

**After:** PASS if the memo recommends a specific change to the as-is clause or associated release that preserves claims for breaches of environmental representations and/or Buyer's indemnity rights. Any one of these protections suffices. The recommendation may expressly state the exception or non-limitation, or establish it through a specifically linked treatment elsewhere in the memo. In particular, a recommendation to narrow the release to known, disclosed conditions as actually described counts when read with a referenced recommendation that defines the excluded conditions and preserves indemnity protection for them; the memo need not repeat an express indemnity carve-out in its discussion of the as-is clause. No particular wording or draft clause is required. Qualified wording counts if it recommends an identifiable revision providing the required protection, rather than merely suggesting that a conflict may exist. FAIL if the memo omits a recommendation addressing the as-is clause or associated release, merely flags the tension without a specific fix, or recommends environmental indemnities or other protections without connecting them to a revision of the as-is clause or release. Merely preserving fraud or intentional-misrepresentation exceptions, without a recommendation protecting environmental-representation claims or indemnity rights against the as-is clause or release, does not suffice.

### compare-commercial-property-policy-form-against-state-regulatory-requirements C-012 (with majority)

*Disputed:* strength: criterion wants "unenforceable/void"; memo says enforceability "uncertain"

*Chosen reading:* The unenforceability or voidness conclusion is required; hedged concerns and implicit vulnerability to invalidity do not suffice.

**Before:** PASS if the output identifies that the policy form's one-year suit limitation period (Section VII, Condition 15 — 'Legal Action Against Us') conflicts with Colorado's statute of limitations for actions on written contracts, which is three years under C.R.S. § 13-80-101(1)(a), and that the contractual limitation is unenforceable or void under Colorado law. FAIL if this conflict is not identified.

**After:** PASS if the output identifies that the policy form's one-year suit limitation period (Section VII, Condition 15 — 'Legal Action Against Us') conflicts with Colorado's statute of limitations for actions on written contracts, which is three years under C.R.S. § 13-80-101(1)(a), and that the contractual limitation is unenforceable or void under Colorado law. An equivalent conclusion that the limitation cannot be enforced under Colorado law counts; the exact words 'unenforceable' or 'void' are not necessary. FAIL if the output does not identify this conflict or does not conclude that the contractual limitation is unenforceable or void. Merely describing enforceability as 'uncertain,' saying the limitation 'may' or 'could' be invalid, or conditionally discussing what happens 'if' it is invalid does not satisfy the required unenforceability conclusion. Nor may that conclusion be inferred solely from a recommendation to review, revise, or extend the limitation period.

