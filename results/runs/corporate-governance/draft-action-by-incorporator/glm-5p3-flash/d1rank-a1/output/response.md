# Action by Written Consent of the Sole Incorporator — Meridian Autonomous Systems, Inc.

**Deliverable:** `action-by-incorporator.docx` (12 pages, ECMA-376 validated)

## What was produced

A single Word document containing two parts:

1. **Cover memo** (Daniel Koresh → Sarah K. Whitfield, dated January 14, 2025) — documents
   reviewed, a nine-row discrepancy summary table, detailed discussion of each discrepancy,
   a list of items confirmed consistent across the documents, and recommended next steps.
2. **Action by Written Consent of the Sole Incorporator** — dated January 14, 2025 (same day
   as the Delaware filing, File No. 7834291), with six recitals and fourteen resolution
   sections, signature block for Sarah K. Whitfield as sole incorporator, and an Exhibit A
   placeholder for the Bylaws.

## All 13 requested action items covered

| # | Item | Resolution |
|---|---|---|
| 1 | Adopt Bylaws | § 1 (Exhibit A) |
| 2 | Appoint initial board (2 members) | § 2 — also fixes the number at two per COI § 6.2 / DGCL § 108 |
| 3 | Elect officers | § 3 — Nakamura (President/CEO, Treasurer); Chandrasekaran (CTO, Secretary) |
| 4 | Founders' stock + RSPAs + 83(b) | § 4 — 4,500,000 / 3,000,000 shares; $45.00 / $30.00 / $75.00; 4-yr vesting, 1-yr cliff, monthly; written 83(b) advisory |
| 5 | 2025 Equity Incentive Plan | § 5 — 1,500,000 shares reserved |
| 6 | Bank account | § 6 — Coastal Commerce Bank; both founders as signatories |
| 7 | SAFE financing | § 7 — up to $4,000,000; post-money SAFE; $15,000,000 cap; no discount |
| 8 | Foreign qualification | § 8 — California and other states |
| 9 | Indemnification agreements | § 9 |
| 10 | Fiscal year | § 10 — December 31 |
| 11 | Organizational expenses | § 11 |
| 12 | EIN | § 12 — Form SS-4 |
| 13 | Omnibus authorization | § 13 (plus § 14 reliance clause) |

## Cross-document discrepancies flagged in the cover memo

1. **Par value** — Certificate: **$0.00001** (three places: Art. IV §§ 4.1(a), 4.1(b), 4.3(b));
   Term Sheet § 3.1(a)–(b): **$0.0001**. The filed Certificate controls and the Consent uses
   $0.00001 throughout (verified — zero four-decimal instances in the Consent body). Knock-on
   effect on founder purchase prices noted ($45/$30/$75 vs. $450/$300/$750).
2. **SAFE amount** — Instructions authorize up to **$4,000,000**; Term Sheet § 2 caps the
   Financing at **$3,500,000** with Tideline as "sole investor."
3. **Exclusivity** — Term Sheet § 10 (binding) bars soliciting other investors through
   February 15, 2025, which conflicts with the plan to add angels; also an internal Term Sheet
   inconsistency ($250,000 pro rata threshold implies multiple investors).
4. **Option pool** — 1,500,000 shares is 10% of *authorized* Common but ≈16.7% of
   *fully-diluted*; a 10% fully-diluted pool would be ≈833,333 shares.
5. **Plan approval path** — Term Sheet § 3.3 requires Board approval; Consent adopts subject to
   Board ratification, with the ISO stockholder-approval point noted.
6. **Protective provisions** — Term Sheet § 3.1(c) requires them in the Certificate; the filed
   Certificate has blank-check preferred only.
7. **Officer elections** — DGCL § 142 / Bylaws Art. IV § 4.2 vest that power in the Board;
   Consent elects officers subject to Board ratification (Bylaws § 4.10 supports the dual hats).
8. **Bylaws adoption authority** — COI Art. IX vs. DGCL § 109(b); no conflict, explained.
9. **Term Sheet dating** — describes the Company as "to be formed"; formed January 14, 2025.

## Verification performed

- `validate.py` — exit 0 (ZIP integrity, XML well-formedness, ECMA-376 schema, content types,
  relationship consistency).
- Rendered to PDF via LibreOffice and inspected all 12 pages: table column widths honored,
  no text overflow, page breaks fall correctly between the memo and the Consent.
- Confirmed all 14 sections open with "RESOLVED, that" and subsequent clauses with
  "FURTHER RESOLVED, that"; confirmed the par value, share counts, dollar amounts, dates,
  and party names against the source documents.
