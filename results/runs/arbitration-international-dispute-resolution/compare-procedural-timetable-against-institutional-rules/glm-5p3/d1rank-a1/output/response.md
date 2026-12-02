# Compliance Deviation Report — Procedural Order No. 1 (ICC Case No. 28341/JPA)

**Deliverable:** `output/compliance-deviation-report.docx` (25 pages, A4, validated)

## What was produced

A respondent-oriented (CPC) compliance deviation report on Procedural Order No. 1 (April 7, 2025), benchmarked line-by-line against the **2021 ICC Rules of Arbitration**, the ICC Note to Parties and Arbitral Tribunals, the IBA Rules on the Taking of Evidence (2020, adopted by PO1 ¶39 as guidelines), the IBA Guidelines on Conflicts of Interest (2024 rev.), and the Singapore International Arbitration Act / UNCITRAL Model Law as the law of the seat — and cross-referenced against all five case documents (Request, Answer, arbitration-clause extract, CMC minutes, PO1).

## Structure (as instructed by the partner)

1. **Executive summary** — three Critical deviations, seven Significant, plus the key practical point: PO1 ¶25's deemed-acceptance clause plus the Rules' waiver provision make **April 21, 2025 a hard preservation deadline**.
2. **Scope, methodology and citation conventions** — including a flagged verification note for pin cites affected by the 2017→2021 renumbering (marked `[†]`).
3. **Summary table** of 20 deviations/omissions with severity ratings (Critical / Significant / Minor / Standard), colour-coded, mapped to objections.
4. **Detailed analysis** (§4.1–4.11) — for each issue: governing provision, description of the deviation, severity assessment with rationale, and a recommendation with the specific relief to request.
5. **Provisions confirmed as standard practice** (§5) — the balanced "no objection" list (e.g., most-favoured privilege standard, chess clock, "narrow and specific" production standard, "no interlocutory appeal" language).
6. **Prioritized objections 1–12** for the April 21 submission, each drafted to be liftable into the filing, with legal basis.
7. **Client-attention items** for the April 16 Okafor call (budget exposure, counterclaim protection, award-challenge risk).
8. **Appendices** — (A) independent verification of every timetable date (all arithmetic consistent; ToR step absent); (B) 15-entry cross-document discrepancy log; (C) 2017→2021 renumbering map.

## Key findings

- **Critical 1 — Wrong Rules edition (¶17):** the clause is silent on edition; the Request was filed January 15, 2025; under Art. 1(2) the **2021 Rules** apply by default (both parties said so in their pleadings). PO1 designates the 2017 edition, producing stale cross-references (¶57's "Article 25(4)") and ignoring the 2021 virtual-hearing provision (Art. 25(1)) that bears directly on ¶62.
- **Critical 2 — Terms of Reference omitted:** mandatory under Art. 22; the two-month signature deadline (from the March 5, 2025 file transmission) expires ~May 5, 2025. Downstream: no operative six-month award time limit (¶72's "target" is not a substitute), an undefined new-claims cut-off, bypassed Court approval, and uncorrected record errors.
- **Critical 3 — Interim measures exclusivity (¶26):** "exclusively to the Tribunal and not to any state court" conflicts with the ICC Rules, Model Law Art. 9 and the IAA; the emergency arbitrator route is closed (tribunal constituted March 3, 2025), so court access is the only urgent-measures avenue left.
- **Significant:** ¶28's automatic suspension omits the Art. 20(2) substitution right and separate-award mechanism (counterclaim survival if NAM defaults); the Tribunal Secretary was appointed without consultation, with "legal research" duties and deliberations attendance exceeding ICC guidance; ¶29's one-line bifurcation refusal gives no reasons; ¶62's mandatory in-person hearing compounds ¶51's mandatory striking of unavailable witnesses' statements; the rebuttal sequence is inverted with a drafting gap in ¶56; the tiered confidentiality protocol agreed at the CMC was dropped; and there is no third-party funding disclosure requirement.
- **Minor:** record/citation corrections (CMC minutes misdate the contract and misdescribe the counterclaim; §22.1 vs §22.3 clause citations; Annex B/C vs Technical Schedule A; §14.2/14.3), Reply/Rejoinder intervals vs CPC's 8-week CMC proposal, ¶74's extension-notice rule, the one-technical-expert cap, no ESI protocol, ¶27 "Secretariat" vs Court.

## Method notes

- Built with pandoc + a custom legal-styled reference template (Georgia, navy headings, bordered tables with repeating header rows), then post-processed with python-docx for deterministic column widths, colour-coded severity ratings, a confidentiality footer with page fields, and document properties. Validated with the docx skill's `validate.py` (ZIP/XML/relationship checks pass) and visually QA'd via PDF rendering.
- Because the 2021 revision renumbered provisions relative to 2017, pin cites to renumbered mid-series articles are marked `[†]` with an express instruction to verify against the official 2021 text before filing — the honest approach for a draft prepared on the compressed timeline the partner described.
