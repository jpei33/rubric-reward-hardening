# Closing Checklist Deviation Report — Summary

**Deliverable:** `closing-checklist-deviation-report.docx`

## What I did
I compared the **Closing Checklist** (prepared April 28, 2025) against the **Asset Purchase Agreement** dated March 14, 2025 (including its Schedules and Exhibits), treating the APA as the controlling document per Checklist §VIII. I logged, categorized and severity-rated every point where the Checklist departs from the APA.

## Result
**26 deviations** identified: **6 Critical · 7 High · 8 Medium · 5 Low**, grouped into seven categories:

| Category | Findings |
|---|---|
| A. Economic Terms — Purchase Price, Escrow & Holdback | 3 |
| B. Escrow Period & Working Capital Adjustment | 3 |
| C. Indemnification & Survival | 2 |
| D. Closing Deliverables & Required Consents | 5 |
| E. Transition Services, Non-Competition & Employee Matters | 4 |
| F. Dates, Deadlines & Termination | 3 |
| G. Party Identity, Names & Asset Descriptions | 6 |

## Headline findings (Critical)
- **A-1 / A-2 — Escrow & Cash.** Checklist shows Escrow $5,500,000 and Closing Cash Payment $78,500,000; APA sets $5,250,000 and $78,750,000 (a $250,000 shift; total wired is $84,000,000 either way).
- **B-1 — Escrow Period.** Checklist 24 months vs. APA 18 months.
- **D-1 — Northwind consent omitted.** A required condition to closing under APA §7.1(d) is missing from the Checklist.
- **F-1 — Outside Date.** Checklist July 14, 2025 vs. APA August 14, 2025.
- **G-1 — Buyer name.** APA is internally inconsistent (cover/signature say "Vanguard," body says "Saxonbrook"); the Checklist uses "Saxonbrook."

Also notable: General Indemnification Cap ($8.5M vs. $8.75M), TSA fee ($50k/$300k vs. $45k/$270k), non-compete term (3 vs 4 yrs), omitted FIRPTA and estoppel deliverables, omitted $150,000 De Minimis Collar, 90- vs 60-day Final Closing Statement deadline, and seven incorrect section cross-references.

## Report structure
Cover/metadata → Purpose & Scope → Methodology → Executive Summary (severity & category roll-ups) → Deviation Summary Table → Detailed Findings (each with Checklist ref, APA ref, finding, impact, recommendation) → Items Verified as Consistent → Consolidated Cross-Reference table → Recommended Next Steps → Caveats/Disclaimer.

The .docx was generated with python-docx and passed `validate.py` (schema-valid, round-trip ZIP integrity OK).
