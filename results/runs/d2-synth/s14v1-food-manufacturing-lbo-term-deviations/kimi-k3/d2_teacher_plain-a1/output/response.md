# Task Summary

**Deliverable:** `term-deviation-report.docx` — a risk-ranked term deviation report cross-checking the Equity Purchase Agreement (EPA), the Red Mesa/Cedarline debt commitment letter (CL), the Blue Prairie financial summary workbook (WB), and the deal-team email chain.

## Method
Read all four sources in full, extracted every operative term (price formula, debt/equity amounts, conditions, dates, schedules), and reconciled them numerically and textually against one another and against the deal team's stated instructions.

## Key findings (8 High / 8 Medium / 5 Low, each with pin citations and proposed fixes)
- **H-1:** EPA §7.2(f) contains a debt financing condition, contradicting the deal team's instruction that the EPA is "clean on no debt financing condition."
- **H-2:** CL commitments expire June 12, 2026 — 18 days before the EPA's June 30, 2026 Outside Date.
- **H-3:** EPA Exhibit C assumes a $12.0M closing revolver draw that CL §1.4 prohibits.
- **H-4:** Funded-debt schedules are irreconcilable — EPA Schedule 4.15/Exhibit D ($46.8M gross / $41.9M net; Red Mesa, Keystone, Ironridge) vs. WB ($41.9M gross; Texas Commerce, Lone Star); the shared "$41.9M" figure means different things in each document.
- **H-5:** Finance leases ($3.6M vs. $4.2M) and LCs ($2.4M vs. $1.8M) are excluded from Exhibit D net debt despite the EPA's own "Indebtedness" definition including them.
- **H-6:** Target NWC is $22.6M in the EPA but $28.5M in the WB — a $5.9M price swing missed by the Feb 4 email.
- **H-7:** The CL requires audited FY2024 financials that do not exist (reviewed only) and audited FY2025 financials not yet complete; EPA §7.2(d) separately gates closing on the FY2025 audit.
- **H-8:** The WB sources-and-uses totals $330.9M vs. the EPA's $275.0M and balances only via a $58.3M unexplained plug; Exhibit C itself omits the cash addback and fees required by the EPA price formula.
- Medium items cover rollover value/counting ($18.0M vs. $12.5M), the 55% change-of-control vs. co-invest/rollover/pool structure, the lender MAE lookback (12/31/2024 vs. 2/3/2026), the Ironridge "Permitted Lien" vs. first-priority collateral conflict, seller-expense double counting, cash discrepancy ($4.9M vs. $6.5M), the SAAR definition mismatch, and escrow mechanics.
- The report also documents verified alignments (correcting two mischaracterizations in the Feb 4 email: the CL is Texas-governed, and its limited-conditionality architecture is intact), open confirmations, and a consolidated list of proposed document changes.

## Validation
Generated via Pandoc through the docx skill; `validate.py` passed (ZIP integrity, XML well-formedness, ECMA-376 schema, content types, relationships); key figures and citations verified present in the final .docx.
