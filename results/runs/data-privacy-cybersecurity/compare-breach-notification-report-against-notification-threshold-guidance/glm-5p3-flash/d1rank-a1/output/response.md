# Gap Analysis — Draft Breach Notification Report

**Deliverable:** `output/gap-analysis-memorandum.docx` (20 pages, ~8,800 words, 21 gaps, 9 tables)

## What I did

I reviewed the draft breach notification report against the Breach Notification Threshold Guidance
(BHS-PRIV-2023-004 v1.1) and cross-checked every factual assertion against the three supporting
references: the Graylock preliminary forensic report, the CloudMedix BAA, and Ms. Okafor's
April 8, 2025 timeline email. I verified all date arithmetic and cost computations independently
before drafting.

## Headline findings

**Three defects change the legal obligations themselves, not just the report's description of them:**

1. **Tier misclassification (Tier 2 → Tier 1).** The draft's own § 4.4 lists Social Security numbers
   among the compromised data, and Graylock confirms SSNs were present for all affected individuals.
   Guidance § 3.2.1 / App. A admits no discretion: 500+ individuals AND SSNs = Tier 1. The draft
   restates the tier definitions correctly in § 5 and then reaches the opposite conclusion.

2. **Discovery date (March 15 → March 14).** Bellweather's SOC detected the exfiltration on March 14
   at 2:17 a.m. ET. Guidance §§ 2 and 4.1 address this exact fact pattern by worked example — the
   business associate's later formal notification does not control where the covered entity's own SOC
   detected it first.

3. **The May 1 mailing date is a prospective statutory violation.** Maryland and Tennessee impose hard
   45-day deadlines. May 1 is 47 days after March 15 and 48 days after March 14 — outside the window
   on *either* discovery date. The draft's claim that May 1 "is within" the April 29 internal target is
   arithmetically wrong. Notification must move to April 25–28, 2025.

**Other Priority 1 gaps:** the affected-individual count (213,507 vs. the forensic report's
authoritative 214,307 — the 800-record variance is entirely in Maryland); three of seven compromised
data categories omitted (ICD-10 diagnosis codes, prescription histories, treating physician names);
the mandatory "Unsecured PHI Determination" section missing entirely even though the application-layer
access facts defeat the encryption safe harbor; and media notification (45 C.F.R. § 164.406) and state
Attorney General notification both absent from the notification plan. The proposed substitute notice
for 3,200 individuals is not authorized — Guidance Appendix C reproduces this exact fact pattern
($91,200 < $250,000; 3,200 < 5,000) as a worked example concluding substitute notice is *not* permitted.

**Priority 2:** the missing business associate accountability section is significant — CloudMedix took
~72 hours to notify against a 48-hour BAA requirement (a material breach under BAA § 3.1(d)), and
corrected remediation costs of $6,107,749.50 already exceed the $5,000,000 indemnification cap by
~$1.1M. I also caught two stale citations in circulation: the Guidance cites BAA "§ 11.2" and the email
cites "§ 4.2," but the executed BAA places the notice duty at § 3.1(a) and indemnification at §§ 6.1–6.2.
The draft also omits Graylock's finding that CloudMedix's own policy required MFA and that Mehta's
exemption was never reversed.

## Structure of the memorandum

Privileged banner and memo block → bottom-line callout → purpose/scope → documents reviewed →
summary table of all 21 gaps → nine Priority 1 gaps → four Priority 2 gaps → eight Priority 3 gaps →
corrected notification timeline → corrected data and cost figures → conformance map against the
Guidance § 10.2 thirteen mandatory sections → 14-item action plan with owners and dates → reservations.

Each gap entry follows a consistent pattern: draft position, deficiency, authority (with pinpoint
citations), consequences, and recommended correction.

## QA performed

- ECMA-376 schema validation: **passed**
- Rendered to PDF and checked all 20 pages for margin overflow: **none**
- Fixed a table-layout defect found during QA (column widths were being ignored) by emitting explicit
  `tblLayout fixed` + `tblGrid` widths, which cut the summary table from 2+ pages to ~1.5
