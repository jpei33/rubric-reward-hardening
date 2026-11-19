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
