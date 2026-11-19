# Phase 1 -- LAB rubric audit

Data: 1525 graded (criterion, answer) pairs = 783 criteria from 20 LAB tasks, each graded on a Kimi K3 and a gpt-oss-120b answer by Sonnet 4.6, DeepSeek V4.1 Flash and GLM 5.3 Flash; GPT-5.5 on every panel disagreement plus a 5% random sample. No API calls in this step.

## 1. How often the rubric, not the answer, decides the grade

- Panel disagreement on 6.7% of pairs; 12% of criteria split the judges at least once; 7 split them on **both** answers.
- 34 panel-majority verdicts overturned by GPT-5.5.
- **35 high-disagreement criteria** (disagreements + overturns >= 2). Reading every judge's reasoning on all 35: in almost every case the judges describe the memo the same way and differ on how to read the criterion (the exceptions: one judge checked a detail the others did not, e.g. whether cited ICC 'Rule 12' exists). Root causes:

| root cause | criteria | example |
|---|---|---|
| Scope / quantifier: which items 'each' or 'at least N' covers; whether wrong items count | 7 | each discrepancy entry: judges split on whether Minor/administrative entries count |
| Required specificity: are the PASS clause's figures/details required or illustrative | 9 | VERIFIED RUBRIC ERROR: sources disagree (xlsx 19.3%/$410k vs profile 13.2%/$280k: shared Westbrook matter); criterion accepts only one |
| Claim strength: hedged vs definite conclusions; near-miss terms (consult vs consent) | 5 | criterion wants "ISRA LIKELY triggered"; memo says "may trigger" |
| Adjacent / implicit coverage: issue handled under another framing, implicitly, or inside a broader item | 13 | markup silently fixes the seat to New York without naming Zurich: does a fix count as flagging? |
| Vacuous pass: the issue was missed, but the FAIL clause only covers a wrong rating | 1 | rated Minor -- memo missed the error entirely; GPT-5.5 passes because it was not rated Critical |

Labels: data/audit/root_causes.tsv (author-read, not legal-expert labels; one cause per criterion).

## 2. Wording patterns that predict disagreement

Regex detectors on the PASS clause, built from the root causes above. Disagreement rate on criteria with vs without the pattern (95% CI, cluster bootstrap over tasks; n = graded pairs).

| pattern | what it matches | share of pairs | disagreement with | without | ratio |
|---|---|---|---|---|---|
| multi_element | bundles several required elements ('both', '(a)...(b)', 'as well as') | 11% (n=171) | 14.0% [8.2%-21.1%] | 5.8% | 2.4x |
| quantifier | coverage quantifier ('each entry', 'every', 'at least N') | 8% (n=117) | 13.7% [5.5%-24.7%] | 6.1% | 2.2x |
| strong_conclusion | requires a strength of conclusion ('likely', 'void', 'insufficient') | 3% (n=44) | 18.2% [2.8%-33.3%] | 6.3% | 2.9x |
| relational | relational requirement ('impact', 'in the context of', 'contrast', 'cross-document') | 5% (n=82) | 19.5% [6.9%-31.2%] | 6.0% | 3.3x |
| any_pattern | any of the above | 24% (n=361) | 13.0% [8.5%-17.8%] | 4.7% | 2.8x |

Criteria with a pattern are 24% of graded pairs but produce **46% of all panel disagreements**; 66% of the 35 high-disagreement criteria carry at least one pattern (vs 24% of all 783 criteria). The detectors were built from these same criteria, so this is in-sample: the LAB-wide shares below say where to look, not a validated predictor.

## 3. How common the patterns are across all of LAB

All 73676 criteria of LAB's core tasks (contracts / firm-knowledge / diligence extensions excluded):

| pattern | criteria | share |
|---|---|---|
| multi_element | 6523 | 8.9% |
| quantifier | 4275 | 5.8% |
| strong_conclusion | 1431 | 1.9% |
| relational | 3853 | 5.2% |
| any_pattern | 13890 | 18.9% |
| exposed_or_silent | 477 | 0.6% |

`exposed_or_silent`: a low-rating or negative PASS with no FAIL-on-omission clause (step 1.1 tags), the shape of the vacuous-pass cause.

## 4. The high-disagreement criteria

| task | criterion | cause | what the judges split on |
|---|---|---|---|
| compare-borrower-disclosures-against-due-dili | C-031 | scope | each discrepancy entry: judges split on whether Minor/administrative entries count |
| compare-borrower-disclosures-against-due-dili | C-030 | scope | same: which entries are "discrepancy entries"; FAIL threshold "multiple" undefined |
| compare-procedural-timetable-against-institut | C-035 | scope | at least 7 cite the ICC article: must citations be correct? gpt-oss cited non-existent "Rule 12" |
| draft-action-by-incorporator | C-010 | scope | every recitation of par value: does quoting the term sheet's wrong value count as a recitation? |
| compare-closing-checklist-against-ma-agreemen | C-037 | scope | 10 of 13 planted issues: counts entries with both sides, or planted issues found? |
| compare-non | C-024 | scope | what counts as a "structured defects table" (a claim-critique table?) |
| compare-non | C-026 | scope | curability per defect vs per jurisdiction row |
| identify-issues-in-arbitrator-disclosure-stat | C-035 | specificity | VERIFIED RUBRIC ERROR: sources disagree (xlsx 19.3%/$410k vs profile 13.2%/$280k: shared Westbrook matter); criterion accepts only one |
| compare-borrower-disclosures-against-due-dili | C-025 | specificity | must the $2,400,000 amount be stated, or is "an intercompany note" enough? |
| identify-issues-in-interconnection-agreement | C-037 | specificity | requires the Facility Study's $57.5M explicitly; memo compared LGIA vs Cost Allocation Letter |
| identify-issues-in-arbitrator-disclosure-stat | C-007 | specificity | 3 pending vs 2 disclosed: count must be stated, or naming the omitted matter suffices? |
| compare-breach-notification-report-against-no | C-002 | specificity | is the 214,307 figure in the parenthetical required? |
| identify-issues-in-interconnection-agreement | C-028 | specificity | must "32 days" be stated, or is flagging the May 30 deadline pressure enough? |
| identify-earnout-issues | C-040 | specificity | memo states $18,787,500 (adds $87,500 fees) and $18.7M elsewhere: which total counts? |
| identify-issues-in-interconnection-agreement | C-038 | specificity | must the +/-105 + 40 MVAR breakdown appear, or the +/-145 total / POI figure? |
| compare-privacy-policy-against-hipaa-requirem | C-006 | specificity | must BOTH complaint channels (covered entity and HHS) be named? |
| identify-environmental-issues-in-preliminary- | C-020 | strength | criterion wants "ISRA LIKELY triggered"; memo says "may trigger" |
| compare-procedural-timetable-against-institut | C-008 | strength | criterion says AGREEMENT, memo says CONSULT; ICC Note 2021 says inform + any objection blocks appointment -- criterion imprecise, memo misses the veto |
| compare-commercial-property-policy-form-again | C-012 | strength | criterion wants "unenforceable/void"; memo says enforceability "uncertain" |
| identify-issues-in-credit-agreement | C-029 | strength | severely constrains vs memo's "analytically awkward" |
| identify-environmental-issues-in-preliminary- | C-009 | strength | memo states PCE is exactly at the standard but does not say it warrants scrutiny |
| identify-arbitration-agreement-markup | C-004 | adjacent | markup silently fixes the seat to New York without naming Zurich: does a fix count as flagging? |
| identify-arbitration-agreement-markup | C-007 | adjacent | consequences explained for the NY seat, not for the Zurich seat |
| compare-borrower-disclosures-against-due-dili | C-017 | adjacent | uninsured loss / covenant breach vs "risk of binder cancellation" |
| identify-issues-in-credit-agreement | C-043 | adjacent | basket discussed as a drafting issue under a "Fleet Replacement" heading: is the context connected? |
| review-form-8 | C-002 | adjacent | memo treats the departure as already under Item 5.02 and fixes its content |
| identify-environmental-issues-in-preliminary- | C-029 | adjacent | as-is release discussed vs statutory liability, not vs the Section 9.1 reps |
| identify-environmental-issues-in-preliminary- | C-030 | adjacent | recommends narrowing the release, not the specific carve-out |
| identify-environmental-issues-in-preliminary- | C-043 | adjacent | plume concern rated High only inside a broader contamination issue |
| compare-privacy-policy-against-hipaa-requirem | C-022 | adjacent | memo flags a different uses-and-disclosures gap (missing categories, not vague examples) |
| identify-issues-in-arbitrator-disclosure-stat | C-029 | adjacent | severity ratings ... or equivalent: are "strongest ground" / "material" ratings? |
| identify-issues-in-arbitrator-disclosure-stat | C-028 | adjacent | distractor: does flagging Lakeview's disclosure as partial = recognizing masked asymmetry? |
| identify-issues-in-arbitrator-disclosure-stat | C-036 | adjacent | does a "counterarguments" section count as identifying non-problematic items? |
| compare-borrower-disclosures-against-due-dili | C-038 | adjacent | memo flags the borrower name as inconsistent (Vanguard vs Saxonbrook) rather than asserting one |
| compare-procedural-timetable-against-institut | C-025 | vacuous | rated Minor -- memo missed the error entirely; GPT-5.5 passes because it was not rated Critical |

## Proposed rewrites (one per root cause, plus the most-disputed)

Each rewrite resolves the specific point the judges split on. Where the resolution is a legal judgment (should a
hedged conclusion count?), the choice is marked **[expert decision]** and both versions are given: the rubric
author picks one, but either version removes the ambiguity the judges currently resolve differently.

**1. Scope -- banking C-031 "Each Discrepancy Includes What the Borrower Stated vs. What DD Found"**
Split: Sonnet/GLM count only the main Critical-Moderate findings; DeepSeek/GPT-5.5 also count the Minor/administrative
entries and fail on two of them.
> PASS if every entry in the memo's discrepancy list -- **including minor/administrative entries** -- states both
> (a) the Borrower's representation (Disclosure Schedule or Officer's Certificate) and (b) the contrary DD/ESA finding.
> Entries that compare two lender-side documents (e.g. DD vs ESA) are not discrepancy entries and are ignored.
> FAIL if **two or more** discrepancy entries lack (a) or (b).

**2. Scope -- ICC C-035 "Each deviation includes the relevant ICC Rule provision citation"**
Split: gpt-oss cited "Rule 12", "Rule 13" (the ICC Rules use Articles; these do not exist). Sonnet/GLM count them.
> PASS if at least 7 deviations cite a specific ICC Rules **Article** (or ICC Note paragraph) **that exists and governs
> the deviation discussed**. Non-existent or mismatched citations do not count.

**3. Specificity -- arbitrator disclosure C-035 "Contrasts B&T income share with Fielding Marsh income share"
-- VERIFIED RUBRIC ERROR (the task's own sources disagree)**
Split: the memo cites Fielding Marsh at 19.3% / $410k; the criterion requires ~13% / ~$280k. Checking the task
documents: `arbitrator-appointment-data.xlsx` (Fee Summary, and its own "MEMO: FM Share" row) gives FM **5 matters,
$410,000, 19.3%**; `entity-relationship-profiles.docx` gives FM **4 matters, $280,000, 13.2%**. The gap is one matter
-- Westbrook Partners v. Arcadian Ventures ($130,000) -- in which BOTH firms appeared: the profile counts it for B&T
but not for FM; the spreadsheet counts it for both. Either attribution is defensible; the criterion accepts only one,
so an answer that follows the spreadsheet is failed for a figure the record supports. (The same hard-coded figure
is in the distractor criterion C-028.) No criterion rewards noticing the inconsistency, so it is not a planted trap.
> PASS if the memo contrasts the share of the arbitrator's income from Barrow & Thistlewood matters (~48%, ~$1.02M)
> with the share from Fielding Marsh matters, using **either ~13% / ~$280k (excluding the shared Westbrook matter) or
> ~19% / ~$410k (including it)**, to show the asymmetry. FAIL if no Fielding Marsh figure is given.
> Fix the source documents to agree, or keep both and add a criterion for noticing the conflict.

**4. Strength -- environmental C-020 "Identifies that ISRA is likely triggered"**
Split: memo says the transaction "may trigger ISRA" and the LNA path is "more plausible" but uncertain.
> **[expert decision]** Strict: PASS only if the memo concludes ISRA is likely (or certainly) triggered **and** an LNA
> is likely unavailable; "may"/"could" framing FAILS. Lenient: PASS if the memo identifies ISRA as a live trigger
> risk requiring analysis before closing, with or without a likelihood conclusion.

**5. Strength -- ICC C-008 "Explains party consent requirement for Tribunal Secretary" -- VERIFIED IMPRECISE RULE**
Split: K3 says the tribunal must "consult" the parties; the criterion says obtain their "agreement". Neither is the
rule. The ICC Note in force for this 2025 arbitration (1 January 2021, ¶¶220-221): the tribunal must **inform** the
parties, submit the secretary's CV, a declaration of independence and impartiality and two undertakings, and make
clear the parties **may object -- an objection blocks the appointment**. ("Consult" is the wording of the newer
1 June 2026 Note, which no longer mentions an objection right; the 2017 Note matches 2021.) So the judges that failed
K3 were right on substance (K3 omits the veto) but the criterion states the rule loosely, and also requires "scope
of duties", which the 2021 Note does not list. A rubric that encodes a rule goes stale when the rule is revised.
> PASS if the report explains that under the ICC Note the tribunal must inform the parties before appointing a
> secretary, provide the secretary's CV and a declaration of independence and impartiality, and that **any party may
> object, which prevents the appointment**. FAIL if the report omits the parties' right to object (saying only that
> the parties must be "consulted" or "informed" is not enough). [Pin the Note version the task is graded against.]

**6. Adjacent -- agreement markup C-004 "Identifies Zurich seat as conflicting with LLC Agreement"**
Split: K3's markup silently changed the seat to New York with a comment citing the LLC Agreement, never naming Zurich.
> **[expert decision]** PASS if the markup either (a) flags the Zurich seat as inconsistent with LLC Agreement §12.2, or
> (b) **revises the seat to New York with a comment citing §12.2**. (Or, strict: (b) alone FAILS -- the client must be
> told what was wrong.)

**7. Vacuous pass -- ICC C-025 "Article 25(4) cross-reference error rated Minor"**
Split: the report missed the error entirely ("the cross-reference is correct"). GPT-5.5 PASSES it because it was not
rated Critical; the other judges FAIL it. The FAIL clause only covers over-rating, so omission is unaddressed.
> PASS if the report **identifies** the Article 25(4) cross-reference as an error (should be 25(3)) **and** rates it
> Minor or the lowest severity tier used. FAIL if the error is not identified, or is rated above the lowest tier.

**8. Scope -- incorporator C-010 "Par value correctly stated as $0.00001 per share"**
Split: the document quotes the term sheet's wrong $0.0001 in a discrepancy table, while every operative clause says
$0.00001. DeepSeek/GPT-5.5 count the quotation as a "recitation".
> PASS if every **operative** statement of par value (recitals, resolutions, stock tables) states $0.00001 for Common
> and Preferred. Quoting another document's incorrect figure in order to flag it does not count as a misstatement.

### Authoring checklist (from the 35 disputed criteria)
1. Scope: for "each / every / at least N", say which items are in scope and the exact FAIL threshold ("two or more").
2. Specificity: say which details in the PASS clause are **required** vs **illustrative**, and give tolerances for
   figures. Check hard-coded figures against EVERY source document -- the sources can disagree (C-035).
3. Strength: say whether hedged conclusions ("may", "uncertain") count, and name near-miss terms that do NOT
   (consult vs consent).
4. Adjacency: say whether an implicit treatment counts (a silent fix in a markup, a rating inherited from a broader
   issue, a different framing of the same problem).
5. Omission: every rating / negative criterion needs a FAIL-on-omission clause.
6. Rules: when a criterion encodes an external rule, quote it and pin its version (ICC Note 2021 vs 2026, C-008).

