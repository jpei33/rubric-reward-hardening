# Discrepancy Memorandum — Summary

**Deliverable:** `discrepancy-memorandum.docx`

## What I did
I read and cross-referenced all four source documents:
1. **Borrower Disclosure Schedules** (delivered Feb. 14, 2025)
2. **Confidential Due Diligence Report** — Thornfield Whitaker LLP (Feb. 10, 2025)
3. **Officer's Certificate** — Patricia Langford, CFO (Feb. 14, 2025)
4. **Phase I / Limited Phase II ESA Summary Report** — Ridgeline Environmental Consulting (Feb. 5, 2025)

I then produced a formal, privileged discrepancy memorandum that states, for every inconsistency, the documents/sections implicated, the conflicting statements (quoted), the significance, and a recommended action — organized **by severity**.

## Findings at a glance
**34 discrepancies** identified: **6 Critical**, **8 Significant**, **20 Moderate**.

**Critical**
- C-1 Undisclosed foreign subsidiary (Vanguard/Saxonbrook de México)
- C-2 Undisclosed \$218,437 federal tax lien (IRS vs. Tooling & Design LLC)
- C-3 Undisclosed underground storage tank at the Dayton Plant
- C-4 Greystone MSA change-of-control termination right triggered by the lender's lien
- C-5 AS9100 certification imminent expiration (Apr. 15, 2025)
- C-6 Borrower's legal name inconsistency (Vanguard vs. Saxonbrook)

**Significant**
- S-1 Carter product-liability exposure understated; wrong venue in the OC
- S-2 Hawthorne Aerospace revenue overstated (\$24.2M vs. \$18.7M)
- S-3 CGL & Umbrella insurance expired; renewal premiums unpaid
- S-4 Brownfields land-use restriction not disclosed as a title encumbrance
- S-5 Intercompany demand note lacks required subordination
- S-6 Equity ownership structure (72%/28% vs. 100%; options outstanding)
- S-7 Keymark indebtedness balance (\$4,275,000 vs. \$3,825,000)
- S-8 Employee headcount (580 vs. 635 full-time)

**Moderate** — 20 items (dates, statutory cites, registered agent, subsidiary formation dates, lease terms, notice periods, address/facility errors, patent terms, acreage, etc.), presented in a consolidated table.

The memorandum also includes a "Matters Reviewed — No Discrepancy Identified" section, recommended next steps, and reservations/limitations.

## Method
- Built the memorandum in Markdown, converted to `.docx` with the docx skill (`pandoc`), and passed the skill's `validate.py` check (ZIP integrity, XML well-formedness, relationship consistency) — **valid**.
