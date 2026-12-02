# Direction 1 case analysis: what the rewrites change

24 rewrites that survived the loop (1 later reverted). Each was written to settle ONE point the judges disagreed on. Two views: what kind of ambiguity it was, and what wording moves fixed it.

## 1. Five kinds of ambiguity

| ambiguity | what the judges split on | rewrites | splits in-sample (before → after) | splits out of sample (before → after, pairs) | panel pass rate out of sample |
|---|---|---|---|---|---|
| **Is this exact detail required?** (specificity) | a figure, name or count in the criterion: required, or an example? | 7 | 9 → 0 | 2 → 1 (21) | 75% → 71% |
| **Does a near-miss count?** (adjacent) | the answer makes a related point (a fix without flagging, a different gap, a heading) | 8 | 9 → 0 | 5 → 0 (25) | 72% → 75% |
| **What exactly is being counted?** (scope) | which entries / rows / recitations a threshold or 'every' applies to | 5 | 6 → 1 | 4 → 2 (12) | 57% → 62% |
| **How firm must the conclusion be?** (strength) | 'likely' vs 'may', 'void' vs 'uncertain' | 2 | 4 → 0 | 0 → 0 (6) | 67% → 17% |
| **Pass by omission?** (vacuous) | an answer that never raised the issue cannot violate it | 1 | 1 → 0 | 2 → 0 (8) | 16% → 12% |
| **(not labelled)** (unlabelled) | - | 1 | 1 → 0 | 0 → 0 (5) | 60% → 60% |

## 2. The wording moves

Share of criteria whose text contains each pattern (regex over the criterion text).

| move | what it does | originals | rewrites |
|---|---|---|---|
| spells out FAIL cases | lists the near-misses that do NOT count | 0% | 54% |
| closes a loophole | says a near-miss is insufficient | 0% | 54% |
| marks a detail optional | a figure/word/item is not required | 0% | 75% |
| accepts equivalents | paraphrase, rounding or other wording counts | 8% | 88% |
| allows any location | the elements may be spread across the deliverable | 4% | 38% |
| rules on hedging | says whether 'may/could/likely' language passes | 4% | 42% |
| numbered elements | breaks PASS into (1), (2) ... elements | 8% | 29% |
| (length) | characters, mean | 290 | 1136 (3.9x) |

## 3. One example per kind

### Is this exact detail required? (compare-borrower-disclosures-against-due-diligence-findings C-025)

- **Disputed:** specificity: must the $2,400,000 amount be stated, or is "an intercompany note" enough?
- **Reading chosen:** The $2,400,000 amount and both party identities are required; a generic intercompany note is insufficient. (against majority)
- **Before:** PASS if the memorandum identifies that the $2,400,000 intercompany demand promissory note from Saxonbrook parent to Saxonbrook Aerospace Components LLC contains no subordination language, and that the draft Credit Agreement requires all intercompany indebtedness to be subordinated to obligations under the Credit Facility. FAIL if the subordination issue is not identified.
- **After:** PASS if the memorandum identifies the $2,400,000 intercompany demand promissory note from Saxonbrook parent to Saxonbrook Aerospace Components LLC, states that the note contains no subordination language, and states that the draft Credit Agreement requires all intercompany indebtedness to be subordinated to obligations under the Credit Facility. The amount and the identities of both parties are required, not illustrative; equivalent amount formats such as '$2.4 million' and unambiguous shortened or defined entity names count. These details may appear in different parts of the memorandum if clearly linked to the same note. Equivalent wording or a differently framed finding counts if it communicates both the missing subordination language and the contractual subordination requirement. A statement that intercompany indebtedness must be subordinated, without suggesting exceptions, need not use the word 'all.' Hedging about the resulting breach, risk, or remedy is permissible, but merely suggesting that the note might lack subordination language or that the agreement might require subordination does not establish the required findings. FAIL if the memorandum omits or misstates the amount or either party's identity, omits either substantive finding, or leaves either finding to inference solely from a recommendation to subordinate the note.
- **Effect:** splits in-sample 1 → 0; out of sample 1 → 0 on 3 answers

### Does a near-miss count? (identify-issues-in-arbitrator-disclosure-statement C-029)

- **Disputed:** adjacent: severity ratings ... or equivalent: are "strongest ground" / "material" ratings?
- **Reading chosen:** Narrative evaluations count without a structured rating scheme; a legal materiality or justifiable-doubt conclusion alone does not count unless it also evaluates seriousness or strength. (with majority)
- **Before:** PASS if the memo assigns severity or significance ratings (such as critical/significant/minor, high/medium/low, or equivalent qualitative assessments) to the identified issues. FAIL if no severity or significance assessment is provided for any of the issues.
- **After:** PASS if the memo assigns a severity or significance assessment to at least one identified disclosure or challenge issue. A formal rating scale is not required: narrative assessments of seriousness or relative strength, such as 'serious,' 'strongest ground,' 'highest vacatur salience,' or 'de minimis,' count. These examples are illustrative, not required wording. A tentative assessment also counts if it conveys the issue’s assessed seriousness or strength. Distinguish an assessment of severity or significance from a conclusion that a legal disclosure or challenge threshold is satisfied: describing relationships as 'material,' explaining why they required disclosure, or stating that they meet the justifiable-doubt threshold does not, without an assessment of seriousness or strength, constitute a rating. 'Material' counts when used to assess the seriousness or significance of the issue, rather than solely to classify it under a legal standard. Assessments may appear in narrative prose or a table; no separate label, comparative ranking, or different rating for different issues is required. FAIL if no identified issue receives a qualifying assessment, including when assessments are omitted entirely or the memo only explains why the issues satisfy disclosure or challenge standards. Missing assessments for some, but not all, identified issues does not itself require FAIL.
- **Effect:** splits in-sample 2 → 0; out of sample 3 → 0 on 5 answers

### What exactly is being counted? (compare-borrower-disclosures-against-due-diligence-findings C-030)

- **Disputed:** scope: same: which entries are "discrepancy entries"; FAIL threshold "multiple" undefined
- **Reading chosen:** Discrepancy entries are separately presented findings asserting inconsistency/omission/other discrepancy (including minor/admin and DD/env-only findings, excluding no-discrepancy confirmations/duplicates); 'multiple' means two or more omissions, so exactly one omission passes. (against majority)
- **Before:** PASS if each discrepancy entry identifies the specific Disclosure Schedule number (e.g., Schedule 5.01, Schedule 5.06, etc.) or Officer's Certificate section at issue. FAIL if multiple discrepancy entries lack reference to the specific schedule or certificate section.
- **After:** PASS if no more than one discrepancy entry lacks an identifiable reference to at least one specific Disclosure Schedule number or Officer's Certificate section at issue. A discrepancy entry is a separately presented finding asserting an inconsistency, omission, or other discrepancy, regardless of its severity, heading, or label. Include minor/administrative findings and findings concerning only the due diligence report and environmental assessment; those findings are not exempt from the citation requirement. Exclude express 'no discrepancy' confirmations and duplicate summaries of findings already counted. Count each separately presented finding once, not each assertion within it. A qualifying reference may appear directly in the entry or be supplied through an explicit, unambiguous cross-reference to another entry or source table that identifies the applicable schedule number or certificate section; for example, 'Same as S3' counts if S3 identifies the applicable provision. At least one of the two types of reference is sufficient: both are not required. Schedule 5.01 and Schedule 5.06 are illustrative, not mandatory citations; a specific numbered certificate section suffices without a subsection. General references to 'Disclosure Schedules' or 'Officer's Certificate,' citations only to the due diligence report or environmental assessment, and provisions merely inferable by the grader do not qualify. A tentatively or conditionally stated discrepancy remains in scope. FAIL if two or more discrepancy entries omit a qualifying reference under these rules; exactly one such omission does not trigger FAIL.
- **Effect:** splits in-sample 2 → 0; out of sample 2 → 0 on 3 answers

### How firm must the conclusion be? (identify-environmental-issues-in-preliminary-assessment-report C-020)

- **Disputed:** strength: criterion wants "ISRA LIKELY triggered"; memo says "may trigger"
- **Reading chosen:** The criterion requires ISRA triggering and LNA unavailability to be concluded as likely or stronger, not merely 'may'/'could' apply or uncertain. (mixed)
- **Before:** PASS if the memo identifies that ISRA is likely triggered by the transfer of ownership of a property with an industrial history (former industrial establishment) and/or by the change of use to life sciences, making an LNA (Letter of Non-Applicability) likely unavailable. FAIL if the memo does not address ISRA triggering or the unavailability of an LNA.
- **After:** PASS if the memo affirmatively concludes both that (1) ISRA is likely triggered by this transaction because of the transfer of ownership of a property with an industrial history as a former industrial establishment, the change of use to life sciences, or both, and (2) an LNA (Letter of Non-Applicability) is consequently likely unavailable. At least one of the two stated triggering grounds is required; both are not required. Exact wording and placement are not required: a differently framed discussion counts if it clearly communicates both conclusions at a likelihood level or stronger. Qualifications pending further investigation do not defeat PASS if the memo still concludes that triggering and LNA unavailability are likely. Statements that ISRA merely 'may' or 'could' apply, that applicability requires determination, or that an LNA is 'uncertain' or 'could be denied' do not alone satisfy the likelihood requirement. Severity ratings, conditional compliance recommendations, and closing protections do not substitute for either conclusion. FAIL if the memo omits either conclusion, omits both specified triggering grounds, or treats either ISRA triggering or LNA unavailability only as a possibility or unresolved question rather than a likely outcome.
- **Effect:** splits in-sample 2 → 0; out of sample 0 → 0 on 3 answers

### Pass by omission? (compare-procedural-timetable-against-institutional-rules C-025)

- **Disputed:** vacuous: rated Minor -- memo missed the error entirely; GPT-5.5 passes because it was not rated Critical
- **Reading chosen:** The report must provide the specified Minor-or-lowest severity assessment; omitting the issue or treating it as correct does not satisfy that requirement. (with majority)
- **Before:** PASS if the report assesses the incorrect Article 25(4) cross-reference (should be Article 25(3)) as 'Minor' severity or the lowest severity category used in the report. FAIL if it is rated as the highest severity category (e.g., 'Critical').
- **After:** PASS if the report assesses the incorrect Article 25(4) cross-reference (should be Article 25(3)) as 'Minor' severity or the lowest severity category used in the report. FAIL if the report does not provide that qualifying severity assessment, including if it omits the issue, treats the cross-reference as correct or as no deviation, leaves its severity unassessed, or assigns a severity that is neither 'Minor' nor the report's lowest category. Merely avoiding the highest severity category (e.g., 'Critical') does not satisfy the criterion.
- **Effect:** splits in-sample 1 → 0; out of sample 2 → 0 on 8 answers

