# Arbitration Agreement Markup — Summary of Review

**Deliverable:** `arbitration-agreement-markup.docx` — Castellan's June 2, 2025 proposed arbitration agreement with WIT's section-by-section markup: **181 tracked revisions** (insertions/deletions, author "Rachel Adebayo (Faulkner-Briggs LLP)", dated June 13, 2025) and **62 anchored margin comments** explaining the rationale for each change by reference to the LLC Agreement, the First Amendment, D. Ostrowski's May 28, 2025 memo, and Thornfield's May 20, 2025 patent analysis.

## Sources reviewed
- `proposed-arbitration-agreement.docx` (Castellan draft, 22 sections + Exhibit A)
- `castellan-counsel-cover-email.eml` (Strauss transmittal, incl. the six-month claims-window justification)
- `llc-agreement-excerpts.docx` (LLC Agreement §§ 1.1, 7.2–7.3, 9.1–9.4, 12.1–12.4, 15.1–15.7; First Amendment)
- `wit-internal-memo.docx` (WIT claims: $16.1M past due + $18.6M projected = $34.7M; 14 disputed patents; ranked priorities)
- `patent-ownership-summary.xlsx` (Thornfield: 8 sole-ownership patents, 6 joint; $58.4M total value; USPTO correction needs)

## Principal redlines (WIT priorities)
1. **Scope (§ 5.1, § 5.2)** — expanded from revenue-sharing-only to all disputes arising out of the LLC Agreement, the JV, and its dissolution, expressly including IP ownership/inventorship under §§ 9.3–9.4 (U.S. Patent Nos. 11,234,567–11,234,580); IP exclusion narrowed to third-party validity/enforceability.
2. **Damages cap (§ 14.2)** — deleted ($16.1M cap would exclude the $18.6M of claims accruing through Sept. 30, 2027, plus interest and patent damages); § 14.1 conformed to LLC Agreement § 12.3 (full legal and equitable remedies).
3. **Consequential damages (§ 14.3)** — punitive/exemplary waiver kept; consequential-damages waiver removed, with express language that § 7.2 revenue-sharing amounts, § 7.3 interest, and IP damages are direct damages.
4. **Joinder (§ 17.1, § 17.2)** — joinder of affiliates (incl. Castellan Robotics North America, Inc.) permitted on application; consolidation safety valve added.
5. **Interim relief (§ 11.2)** — made mutual (WIT may seek relief in W.D. Pa./S.D.N.Y. and state courts; Castellan in Stuttgart).
6. **Institution/seat/panel/law** — DIS → AAA (with SDNY fallback per § 12.1(c)); Zurich → New York seat (FAA); sole arbitrator → three arbitrators; Swiss law → Delaware law; arbitrator qualifications conformed to § 12.2 (civil-law admission and German-fluency requirements removed).
7. **Time bar (§ 19.1–19.2)** — six-month window kept for existing claims only; later-accruing revenue-sharing claims may be added as they accrue; absolute no-tolling rule replaced with written-agreement/good-cause standard.
8. **Discovery (§ 8.1)** — Bates-number-only production replaced with IBA Rules standard; deposition and expert limits given tribunal discretion; hearing length 5 → 10 days.
9. **Confidentiality (§ 10)** — carve-outs added for USPTO/patent-office filings (per § 9.4), insurers/affiliates, and award enforcement; 15-business-day notice reduced to 5.
10. **Fees (§ 16.1)** — loser-pays replaced with LLC Agreement § 12.4 standard (own fees absent bad faith; costs shared equally).
11. **Interest (§ 15.1)** — prime-rate cap replaced with the § 7.3 contractual rate (1.5%/month) surviving dissolution.
12. **Other** — notices conformed to § 15.7 as amended (email added; CRNA copy-to block added); entire-agreement clause revised to implement rather than supersede Article XII; new no-transfer representation (§ 20.1(e)); survival clause expanded (§ 22); new defined terms and Exhibit A updates (tracked table row insertions/deletions).

## Verification
- `validate.py`: ZIP integrity, XML well-formedness, content-type registration, relationship consistency — **passed**.
- LibreOffice PDF render: opens cleanly; deletions and insertions both display (track-changes view).
- Simulated accept-all/reject-all text extraction: revised language reads correctly; deleted sections (14.2, 14.4, "Damages Cap" definition) drop out cleanly.
- All 62 comment ranges matched 1:1 with comment references and `comments.xml` entries; all 181 revision IDs unique.
