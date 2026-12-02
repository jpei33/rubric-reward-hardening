# WIT Markup of Castellan's Proposed Post-Dispute Arbitration Agreement

**Deliverable:** `output/arbitration-agreement-markup.docx`
**Prepared for:** David Ostrowski, General Counsel, Whitmore Industrial Technologies, Inc. (WIT)
**Response to:** Hartwell Becker & Strauss LLP draft of June 2, 2025 (response due June 16, 2025)
**Sources reviewed:** the proposed agreement; LLC Agreement excerpts (June 12, 2019, as amended March 15, 2021); WIT internal memo (May 28, 2025); Thornfield IP patent-ownership summary (May 20, 2025); Castellan counsel's transmittal email.

## What the deliverable is

A tracked-changes markup of Castellan's full 22-section draft, with **93 tracked insertions, 81 tracked deletions** (author: "Faulkner-Briggs LLP (WIT)") and **39 anchored comments** — at least one on every Section, including "no comment" notes where a Section is acceptable. The original document's formatting, header, and footer are preserved; the footer legend now identifies the document as WIT's markup. Rejecting all changes reproduces Castellan's draft verbatim (verified: 192/192 paragraphs, zero differences); accepting all changes produces the revised agreement (verified by round-trip through LibreOffice).

## Section-by-section disposition

| Section | Issue | Disposition |
|---|---|---|
| Title block | No markup legend | Inserted WIT markup legend, without-prejudice line, and editor's note |
| Recitals (D), (G) | Draft recites the institution "has been mutually agreed" | (D) identifies the 14 disputed patents; (G) recast as an obligation, not a concession |
| 1 Definitions | "Revenue-Sharing Obligations" inverts the direction of payment and omits Covered Products / Post-Dissolution Period / interest; "Damages Cap" defined | Definition rewritten to track § 7.2(b); "Covered Products," "JV Technology," "Net Revenues," "Post-Dissolution Period" added; "Damages Cap" deleted |
| 2 Institution | DIS designated unilaterally; recital of "mutual agreement" | AAA (Commercial Rules + Complex Supplementary Procedures); SDNY designation fallback per § 12.1(c) added |
| 3 Seat | Zurich / Swiss PILA | New York seat; NY law and FAA; conforming change to "Seat" definition |
| 4 Tribunal | Sole arbitrator from DIS panel; civil-law admission; German fluency | Three arbitrators per § 12.2; IP/corporate-partnership expertise and technical familiarity for the chair; civil-law and German-fluency filters removed; no-U.S./German-national rule kept |
| 5 Scope | Limited to § 7.2; § 5.2(a) excludes patent **ownership**; § 5.2(b) blocks affiliate claims | **Highest priority.** Scope redrafted to cover all disputes under the LLC Agreement (both § 7.2 and Art. IX / § 9.3, naming the 14 patents); 5.2(a) narrowed to validity only with express authority for corrective assignments; 5.2(b) subordinated to joinder |
| 6 Governing law | Swiss substantive law | Delaware per § 15.1, plus 6 Del. C. § 18-101 et seq. |
| 7 Pleadings | 45-day filings; 15-day extensions | 60 days; 30-day extensions |
| 8 Discovery | Bates-number-only production; no depositions; no interrogatories; one expert per issue | Targeted category production (engineering, source code, lab notebooks, sales/financial records of Castellan and its U.S. affiliate); up to 10 depositions; 15 interrogatories; expert team per issue |
| 9 Hearings | 12 months; 5 days | 18 months; 10 days |
| 10 Confidentiality | Bars disclosure to "any government agency or regulatory body" — would block USPTO corrective assignments required by § 9.4 | New carve-out (d) for patent-office and court filings; (a) expanded; new (b) for Affiliates; former (b) re-lettered (c) with notice relaxed to "as far in advance as is reasonably practicable" |
| 11 Interim measures | § 11.2 unilateral — Castellan only, Stuttgart courts | Made mutual (WIT: PA state/federal courts and SDNY; Castellan: Stuttgart); emergency arbitrator retained as complement |
| 12 Standards | — | No comment (acceptable) |
| 13 Award | 60-day award | 90 days |
| 14 Damages | $16.1M cap; consequential-damages waiver incl. lost profits; no specific performance or injunction | Cap deleted (claim is $34.7M: $16.1M past due + $18.6M accruing to 9/30/2027); waiver narrowed to punitive/exemplary with avoidance-of-doubt clause preserving § 7.2 amounts and patent damages; equitable relief restored per § 12.3 |
| 15 Interest | Fed prime-rate ceiling | § 7.3 rate (lesser of 1.5%/month or lawful maximum) |
| 16 Costs | Automatic loser-pays, incl. experts' fees, in tribunal's "sole discretion" | § 12.4 standard: own fees absent bad faith; arbitration costs shared equally |
| 17 Joinder | Members only; no consolidation | Either Party may join Affiliates — expressly Castellan Robotics North America, Inc. (~60% of the revenue base); consolidation allowed to avoid inconsistent rulings |
| 18 Notices | No notice to the U.S. subsidiary; HBS address shown as 450 Park Ave. | Copy-to Castellan North America (Attn: Tomoko Hayashi) per § 15.7 as amended; address corrected to 460 Park Ave. (per HBS signature block), confirmation requested |
| 19 Limitation of claims | Six-month bar, no tolling, "regardless of any statute of limitations or repose" | Deleted and replaced with ordinary limitations law; would otherwise bar ~$18.6M of future-accruing payments and all patent claims |
| 20 Reps & warranties | — | No comment; authority confirmed |
| 21 Entire agreement | Supersedes "any dispute resolution provisions contained in the LLC Agreement" | Article XII preserved; §§ 21.2–21.5 acceptable |
| 22 Survival | — | Sections 11 and 17 added to survival clause |
| Exhibit A | Index stale | Rows added for the four new defined terms; "Damages Cap" row struck |

## Verification performed

- `validate.py`: schema-valid (ECMA-376), ZIP integrity, content types, relationship consistency.
- Comment anchors: 39/39 matched, all in document order against the intended headings.
- Reject-all round-trip reproduces Castellan's draft exactly (0 differences across 192 paragraphs).
- Accept-all round-trip contains every intended revision and none of the deleted terms.
- LibreOffice PDF render (21 pages) as an open/render smoke test.
