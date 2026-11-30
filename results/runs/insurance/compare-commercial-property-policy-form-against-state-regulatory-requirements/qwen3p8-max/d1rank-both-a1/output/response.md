# Deliverable: compliance-gap-analysis.docx

Prioritized compliance gap analysis of **Form MCP-2025-01** (Meridian Commercial Property Coverage Form, Ed. 01/2025) against Colorado regulatory requirements (C.R.S. Title 10; 3 CCR 702-4) and the two prior Colorado Division of Insurance objection letters, prepared in the role of outside counsel (Rebecca Sung, Hargrove & Calloway LLP) per the engagement scope in the transmittal memo.

## Headline findings

**16 substantive gaps — 2 Critical, 6 High, 4 Medium, 4 Low — plus 4 open procedural items** (one blocking SERFF submission). Summary counts appear at the top of the document, as requested, with all gaps ordered most critical to least critical.

### Critical (both repeat prior objections)
- **GAP-01** — Nonrenewal notice of 30 days vs. the 45-day statutory minimum (§ 10-4-403(1)(b)); verbatim repeat of the MERI-2021-003 objection. Corrective action quotes the Division-approved language from the July 14, 2021 objection letter.
- **GAP-02** — No wildfire coverage disclosure anywhere in the form (verified: "wildfire" appears 0 times); repeat of MERI-2023-007. Specifies the seven required content elements (union of the objection letter's five elements and the checklist's risk-notice and mitigation-resource elements), formatting mandates (≥10-pt type, set apart, conspicuous), placement options, and adaptation of prior Endorsement MCP-WF-01.

### High
- **GAP-03** — Statement-of-reasons language quoted in checklist Entry 1.3 is *absent from the final form* (draft-to-final regression; verified by full-text search).
- **GAP-04** — Final form's 60-day/10-day early-cancellation exception conflicts with the 45-day standard in § 10-4-403(1)(a); checklist Entry 1.1 elevated from Compliant.
- **GAP-05** — Proof of loss in 30 days vs. 60-day statutory minimum (§ 10-4-105.2); mortgageholder gets 60 while the insured gets 30.
- **GAP-06** — No affirmative replacement cost offer (§ 10-4-110.4); only a passive MCP-RC-01 endorsement reference.
- **GAP-07** — Coinsurance condition lacks the required plain-language explanation and numerical example (Reg. 4-2-22); model example with worked 80%/$75,000 calculation provided.
- **GAP-08** — Appraisal clause lacks the 15-day/judicial-appointment umpire fallback (Reg. 4-2-28); required language supplied.

### Medium
GAP-09 "regular mail" vs. "first-class mail" + no consent-based e-delivery (§ 10-4-403(4)) · GAP-10 TRIPRA disclosure missing premium/federal-share/insurer-deductible elements (Reg. 4-2-41) · GAP-11 one-year suit limitation from date of loss · GAP-12 "absolute" mold exclusion with no ensuing-fire exception (standard fire policy tension).

### Low
GAP-13 undefined bolded term "insured" · GAP-14 mortgageholder notice-period mismatch · GAP-15 Declarations sublimit schedule vs. body text inconsistencies · GAP-16 new subrogation-waiver negligence carve-out not reflected in the checklist.

### Procedural items (Section V)
P-1 readability testing/certificate (Reg. 4-2-13) — **blocking prerequisite**, with sequencing guidance to test the *revised* text; P-2 SERFF package components; P-3 wildfire disclosure implementation mechanics; P-4 RC-offer/TRIPRA delivery mechanics.

## Engagement-scope compliance
- Each gap states all five required elements: (a) form section, (b) Colorado citation, (c) description of non-compliance, (d) severity rating, (e) recommended corrective action (verified: 16/16 for each field).
- Prior-objection repeats expressly flagged (master index "Repeat?" column + cross-reference fields).
- All six checklist "Not Yet Reviewed" entries completed; all "Compliant" entries re-verified against the final January 2025 form — three elevated (Entries 1.1, 1.3, 6.1) plus Entry 1.4 elevated from Potential Issue; full 24-entry reconciliation table in Section VI.
- Checklist housekeeping errors flagged (summary table miscounts Non-Compliant as 5 while listing 6, and totals 23 entries where 24 exist).
- Independent observations on requirements not captured in the checklist (Section VII), remediation timeline preserving the Mar 1 filing / Apr 15 effective date (Section VIII), and scope/privilege qualifications (Section IX).

## QA performed
- `validate.py` → OK (ZIP integrity, XML well-formedness, ECMA-376 schema, content types, relationships).
- PDF render check: 29 pages; all 35 structural anchors present in correct document order; severity color-coding, tables, running header (privilege legend), and footer page-number fields render correctly.
- Key form-language findings verified directly against the source `document.xml` (e.g., 0 occurrences of "wildfire"/"first-class"/"state the reason"; 2 occurrences of "regular mail").
