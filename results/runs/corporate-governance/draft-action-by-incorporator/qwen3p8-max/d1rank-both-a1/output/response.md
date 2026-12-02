# Deliverable: `action-by-incorporator.docx`

A single, execution-ready Word document (16 pages, Times New Roman, validated against ECMA-376) containing:

1. **Cover memorandum** (pp. 1–5) — privileged memo from Daniel Koresh to Sarah K. Whitfield, dated January 14, 2025, transmitting the draft and flagging cross-document discrepancies (the memo instructs removal before execution so only the Action goes into the minute book).
2. **Action by Written Consent of the Sole Incorporator** of Meridian Autonomous Systems, Inc. (pp. 6–15) — dated and effective **January 14, 2025**, signed by Sarah K. Whitfield as sole incorporator, structured under **DGCL § 108** (the Certificate names no initial directors).
3. **Exhibit A placeholder page** (p. 16) for the Bylaws (full draft lives on the firm's shared drive; only the TOC was provided).

## The Action — coverage

Recitals recite all formation details (File No. 7834291, filed 09:00 AM 01/14/2025; Capitol Registered Agents, LLC, 1301 Market Street, Wilmington, DE 19801, New Castle County; principal office at 840 Harbor Technology Drive, Suite 310, San Diego, CA 92101; 15,000,000 Common / 5,000,000 Preferred / 20,000,000 total, par value **$0.00001** — five decimal places, verified in every instance). Thirteen resolutions cover all instructed items:

| # | Resolution | Key terms |
|---|---|---|
| 1 | Adopt Bylaws | Substantially in form of Exhibit A; sequenced before stock issuance per DGCL § 109(a) |
| 2 | Fix directors at two; appoint initial Board | Dr. James R. Nakamura; Priya S. Chandrasekaran (per Cert. § 6.2) |
| 3 | Elect Officers | Nakamura — President/CEO/Treasurer; Chandrasekaran — CTO/Secretary (multi-office holding confirmed per DGCL § 142, Bylaws § 4.10) |
| 4 | Founder stock | 4,500,000 shares / $45.00 and 3,000,000 shares / $30.00 at $0.00001 per share (7,500,000 total / $75.00); RSPAs; 4-year vesting, 1-year cliff, monthly thereafter; § 83(b) 30-day advisory notice + acknowledgment; securities-law compliance |
| 5 | 2025 Equity Incentive Plan | Reserve 1,500,000 shares; submission to Board for approval per term sheet § 3.3 |
| 6 | Bank account | Coastal Commerce Bank, San Diego; both founders as authorized signatories |
| 7 | SAFE financing | Up to $4,000,000 aggregate; YC post-money form; $15,000,000 cap, no discount; compliance proviso re term sheet §§ 7/10; adoption of pre-formation term sheet |
| 8 | Foreign qualification | California + any other necessary jurisdictions |
| 9 | Indemnification agreements | Each director/officer; form to be approved by the Board |
| 10 | Fiscal year | December 31; first FYE December 31, 2025 |
| 11 | Organizational expenses | Pay/ratify incorporation, legal, and filing fees |
| 12 | EIN | Form SS-4 authority |
| 13 | General authorization | Omnibus officer authority; ratification; relate-back board approval mechanism; minute-book filing |

## Cross-document discrepancies flagged in the cover memo

1. **Par value** — term sheet § 3.1 says "$0.0001" (4 decimals); filed Certificate says **$0.00001** (5 decimals). Action follows the Certificate; founder math ($45/$30) ties to $0.00001. Recommend written confirmation from Tideline that § 3.1 is satisfied (scrivener's error).
2. **$4M SAFE authorization vs. term sheet** — § 2 makes Tideline the "$3,500,000 sole investor"; § 10 (binding exclusivity through Feb 15, 2025) and § 7(d) (no convertible-securities issuances without Tideline consent) bar the $500K angel headroom during those periods. Authorization kept at $4M per instructions, with a compliance proviso in Resolution 7. Also flags that the term sheet was signed pre-formation and the Company is not a signatory (Resolution 7 adopts/ratifies it).
3. **Option pool** — instructed 1,500,000-share reserve ≈ 16.7% of fully-diluted capitalization (pre-SAFE) vs. term sheet § 3.3's "up to 10%" (~833,333–1,125,000 shares); excess dilution falls entirely on founders because the post-money cap includes the pool. § 3.3's "Board approval" condition addressed via Resolution 5 + recommended Jan 21 board consent.
4. **§ 108 scope of the single-document approach** — board-level items included per instructions, with a recommended belt-and-suspenders initial board consent (target January 21, 2025).
5. **§ 3.1(c) "protective provisions"** — Certificate lacks preferred-specific protective provisions (customary at SAFE stage); confirm satisfaction with Tideline.
6. **§ 3.4(d)** — confirm Coastal Commerce Bank is FDIC-insured ("federally insured depository institution").
7. **Bylaws housekeeping** — attach full draft as Exhibit A; TOC consistent with incorporator adoption, officer structure, and Certificate.

The memo also confirms the items that **are** consistent across documents (names, addresses, capitalization totals, 60/40 founder split, vesting, board size/composition, fiscal year, Feb 15 target closing) and closes with a 6-item execution checklist.

**QA performed:** ECMA-376 schema validation passed; regex audit confirmed zero stray `$0.0001` in the Action and exactly four correct `$0.00001` instances; PDF render check confirmed clean pagination (memo pp. 1–5; Action begins fresh on p. 6; signature block p. 15; Exhibit A p. 16).
