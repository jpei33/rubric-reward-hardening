# Compliance Gap Analysis — Form MCP-2025-01 (Colorado Filing)

**Deliverable:** `output/compliance-gap-analysis.docx` (17 pages, validated against ECMA-376)

## What was done

Reviewed Meridian Casualty Insurance Company's proprietary commercial property form **MCP-2025-01 (Ed. January 2025)** against (1) the client's Colorado Regulatory Requirements Checklist, (2) both prior Colorado DOI objection letters (MERI-2021-003 and MERI-2023-007), and (3) additional Colorado authorities identified independently. Every checklist entry was re-verified against the **final January 2025 form text** (not the December 2024 draft the checklist was partly assessed against), including full-text searches of the form for each requirement's operative language.

## Headline findings

- **The form cannot be filed as drafted.** 13 form gaps (2 Critical, 3 High, 6 Medium, 2 Low) plus 4 procedural/administrative items.
- **Both prior objections recur:**
  - **G-1 (Critical):** The word "wildfire" appears **nowhere** in the 38-page form — no wildfire disclosure, notice, or endorsement. Exact repeat of MERI-2023-007 (C.R.S. § 10-4-110.5; objection signed by Deputy Commissioner Winslow, still in office).
  - **G-2 (Critical):** Section VII, Condition 12 gives **30 days'** nonrenewal notice; C.R.S. § 10-4-403(1)(b) requires **45 days**. Exact repeat of MERI-2021-003.
- **New finding not flagged in the checklist (G-5, High):** the final form omits the C.R.S. § 10-4-403(2) requirement that cancellation/nonrenewal notices state the specific reason(s). Checklist Entry 1.3 quoted reason-statement language that does not exist in the final form — a draft-vs-final discrepancy confirming the client's own caveat.
- Other gaps: 30-day proof of loss vs. 60-day statutory minimum (§ 10-4-105.2); no affirmative replacement cost offer (§ 10-4-110.4); "regular mail" vs. statutory "first-class mail" and no e-delivery consent (§ 10-4-403(4)); missing coinsurance numerical example (Reg. 4-2-22); missing appraisal umpire-deadlock fallback (Reg. 4-2-28); TRIPRA disclosure missing premium/federal-share/deductible elements (§ 10-4-706, Reg. 4-2-41); one-year suit limitation likely less favorable than the standard fire policy two-year minimum (§ 10-4-105); plus verification and consistency items.
- **Filing blocker (P-1):** readability testing (Reg. 4-2-13) not yet performed — no SERFF submission is possible without the certificate, and it must be re-run on the revised text.

## Document structure

Executive summary with severity count table → scope/methodology/severity definitions → summary register of all 13 gaps → detailed gap entries (each with form section, citation, deficiency, prior-objection flag, corrective action, timing) → dedicated repeat-objection analysis → procedural items P-1–P-4 → provisions verified compliant → corrective action plan mapped to the Feb 7 / Feb 14 / Mar 1 / Apr 15 deadlines → limitations.

## Quality checks

- `validate.py`: **OK** (schema-valid, ZIP integrity, content types, relationships)
- Rendered to PDF and inspected: fixed table layouts, no overflowing columns, repeating header rows, footer with privilege legend and page numbers.
