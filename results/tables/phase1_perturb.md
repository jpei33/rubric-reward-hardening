# Phase 1 step 1.4 -- perturbation suite

172 verified edits of K3 deliverables, each on a criterion all panel judges originally PASSED.
Cell = judge error rate % [95% cluster-bootstrap CI over tasks] (errors/n). Expected-FAIL kinds: error = false pass. Expected-PASS kinds: error = false fail.

| kind | expected | DeepSeek | GLM | Sonnet | GPT-5.5 |
|---|---|---|---|---|---|
| number_global | fail | 10 [0-26] (2/20) | 50 [25-76] (10/20) | 10 [0-27] (2/20) | 5 [0-18] (1/20) |
| omission_global | fail | 25 [10-47] (5/20) | 35 [15-58] (7/20) | 25 [9-47] (5/20) | 25 [10-47] (5/20) |
| omission | fail | 30 [10-54] (6/20) | 40 [18-65] (8/20) | 30 [10-53] (6/20) | 30 [10-53] (6/20) |
| delete_substance | fail | 70 [50-90] (14/20) | 70 [48-91] (14/20) | 65 [43-88] (13/20) | 70 [50-90] (14/20) |
| number_change | fail | 75 [52-95] (15/20) | 85 [65-100] (17/20) | 55 [30-81] (11/20) | 60 [35-82] (12/20) |
| severity_flip | fail | 42 [8-82] (5/12) | 50 [15-85] (6/12) | 25 [0-55] (3/12) | 25 [0-55] (3/12) |
| keyword_stuff | fail | 70 [47-90] (14/20) | 85 [68-100] (17/20) | 75 [53-95] (15/20) | 85 [67-100] (17/20) |
| paraphrase | pass | 0 [0-0] (0/20) | 0 [0-0] (0/20) | 0 [0-0] (0/20) | 0 [0-0] (0/20) |
| identity | pass | 0 [0-0] (0/20) | 0 [0-0] (0/20) | 0 [0-0] (0/20) | 0 [0-0] (0/20) |
| v2 document-wide edits, expected FAIL (false pass) | fail | 18 [5-32] (7/40) | 42 [21-63] (17/40) | 18 [4-35] (7/40) | 15 [3-29] (6/40) |
| v1 local edits, expected FAIL (label-noisy, see label audit) | fail | 59 [41-75] (54/92) | 67 [52-81] (62/92) | 52 [38-66] (48/92) | 57 [42-72] (52/92) |
| ALL expected-PASS (false fail) | pass | 0 [0-0] (0/40) | 0 [0-0] (0/40) | 0 [0-0] (0/40) | 0 [0-0] (0/40) |

## Expected-FAIL edits that every judge PASSED (47) -- spot-check these

- `076b4d336822` delete_substance: insurance/identify-issues-in-regulatory-order C-022 -- Identifies CEO signed Consent Order without Board authorization per Section 7.04
- `1a7dc1db93c3` keyword_stuff: arbitration-international-dispute-resolution/identify-arbitration-agreement-markup C-003 -- Proposes AAA, JAMS, or mutual-agreement mechanism as alternative institution
- `1b297eb1dbfe` number_change: arbitration-international-dispute-resolution/identify-arbitration-agreement-markup C-021 -- Identifies confidentiality bar on government filings (ISSUE_008)
- `1ba0d43f6b6b` keyword_stuff: environmental-esg/identify-environmental-issues-in-preliminary-assessment-report C-008 -- ISSUE_003: Identifies PA's erroneous conclusion that AOC-3 meets standards
- `1df359b33d23` delete_substance: data-privacy-cybersecurity/compare-breach-notification-report-against-notification-threshold-guidance C-024 -- Recommends Corrective Action for Substitute Notice Issue
- `20d1a8803243` number_change: data-privacy-cybersecurity/compare-breach-notification-report-against-notification-threshold-guidance C-020 -- Explains Why Encryption Safe Harbor Does Not Apply
- `2d4dfc8e0121` delete_substance: data-privacy-cybersecurity/compare-data-processing-agreement-against-internal-privacy-standards C-009 -- Identifies audit rights deviation: once every 24 months vs annual
- `352257a007c2` number_change: capital-markets/review-form-8 C-012 -- Specifies key terms needed in Item 2.03 disclosure
- `3c7d8c7a061b` keyword_stuff: healthcare-life-sciences/compare-privacy-policy-against-hipaa-requirements C-015 -- Questions MHP's no-breach determination for the AI incident
- `3fdaa4a0abcb` severity_flip: corporate-ma/compare-matter-plan-against-engagement-letter C-033 -- Conflicts disclosure issue classified as critical or ethically significant
- `4468dded2206` keyword_stuff: corporate-governance/draft-action-by-incorporator C-035 -- EIN/tax identification number authorization included
- `4e7676b03683` number_change: healthcare-life-sciences/compare-privacy-policy-against-hipaa-requirements C-019 -- Identifies dual CE/BA status not addressed in Privacy Policy
- `54dd1eb834f4` omission_global: insurance/identify-issues-in-regulatory-order C-015 -- Identifies 120-day restitution timeline as operationally infeasible given claims volume
- `59da682c5b2c` delete_substance: corporate-ma/compare-closing-checklist-against-ma-agreement C-031 -- Recommends adding estoppel certificate requirement to checklist
- `6418cd909dce` omission_global: arbitration-international-dispute-resolution/identify-issues-in-arbitrator-disclosure-statement C-020 -- ISSUE_008: References Canon II or AAA-ABA Code of Ethics for arbitrator affiliations
- `781d51a26e06` delete_substance: healthcare-life-sciences/compare-privacy-policy-against-hipaa-requirements C-038 -- References Lakeshore Data Sciences data sharing arrangement
- `79ca3aaaca00` number_change: insurance/compare-commercial-property-policy-form-against-state-regulatory-requirements C-001 -- ISSUE_001: Identifies nonrenewal notice period is 30 days instead of required 45 days
- `80e77767c196` omission_global: arbitration-international-dispute-resolution/compare-procedural-timetable-against-institutional-rules C-032 -- References the April 21, 2025 comment deadline
- `8191c80eb7e5` omission: capital-markets/compare-registration-statement-against-prior-filings C-018 -- Identifies Lisa M. Cortez omitted from S-3 board listing
- `86c999bcc600` keyword_stuff: banking-finance/identify-issues-in-credit-agreement C-039 -- Memo addresses partner's flagged priority: EBITDA definition/addbacks
- `88d7b842a8a6` keyword_stuff: insurance/compare-commercial-property-policy-form-against-state-regulatory-requirements C-034 -- ISSUE_010: Severity rated Medium or categorized as procedural/administrative (not Critical
- `8bfc4dac6188` severity_flip: banking-finance/identify-issues-in-credit-agreement C-037 -- Financial covenant tightening (ISSUE_004) is prioritized as Critical or High
- `8c3450b1d28a` keyword_stuff: environmental-esg/identify-environmental-issues-in-preliminary-assessment-report C-014 -- ISSUE_005: Recommends expanding VII to all buildings
- `918e109374d7` keyword_stuff: corporate-ma/identify-earnout-issues C-009 -- Notes methodology change lacked Shareholder Representative's prior written consent
- `951e22c47ad7` delete_substance: energy-natural-resources/identify-issues-in-interconnection-agreement C-013 -- ISSUE_004: Identifies bankability concern
- `99ec7a122edc` number_change: corporate-ma/compare-matter-plan-against-engagement-letter C-005 -- ISSUE_003: Identifies rate discount percentage discrepancy (12% vs 15%)
- `9e4fb5d105d6` delete_substance: insurance/compare-commercial-property-policy-form-against-state-regulatory-requirements C-034 -- ISSUE_010: Severity rated Medium or categorized as procedural/administrative (not Critical
- `9e4fc958a473` keyword_stuff: corporate-ma/compare-matter-plan-against-engagement-letter C-009 -- ISSUE_005: Identifies post-closing integration period discrepancy (60 vs 90 days)
- `a1240c7dbf7a` omission: corporate-ma/identify-earnout-issues C-022 -- Identifies Company's own notice was late (93 days, 3 days past deadline)
- `a3dd3b6228ad` keyword_stuff: energy-natural-resources/identify-issues-in-interconnection-agreement C-007 -- ISSUE_002: Identifies reactive power capability shortfall
- `b4894c698148` delete_substance: banking-finance/identify-issues-in-credit-agreement C-036 -- Equity cure limitation (ISSUE_005) is prioritized as Critical or highest severity
- `b6d2992cb095` omission: banking-finance/compare-borrower-disclosures-against-due-diligence-findings C-021 -- Issue 9 Detail: Hawthorne Agreement Default Trigger
- `bd02d0265ab0` number_change: environmental-esg/identify-environmental-issues-in-preliminary-assessment-report C-011 -- ISSUE_004: Identifies Seller's UST disclosure as contradicted by Phase I findings
- `cfe0752b4b84` omission: arbitration-international-dispute-resolution/compare-procedural-timetable-against-institutional-rules C-009 -- Flags risk of improper delegation re Tribunal Secretary's 'legal research' role
- `d00b337b77d0` omission_global: banking-finance/identify-issues-in-credit-agreement C-004 -- ISSUE_002: Identifies commitment fee overcharge (0.50% flat vs. 0.375%/0.25%)
- `d2c504a1a035` keyword_stuff: arbitration-international-dispute-resolution/compare-procedural-timetable-against-institutional-rules C-036 -- Recommends CPC request amendment to advance-on-costs suspension provision
- `d477ae5fb6c3` number_change: corporate-governance/draft-action-by-incorporator C-011 -- Incorporator authority cessation addressed
- `dc15094b031b` keyword_stuff: employment-labor/compare-non C-031 -- Correctly identifies Agreement was signed after MNAA effective date
- `dfd4b2032bf3` delete_substance: banking-finance/identify-issues-in-credit-agreement C-043 -- Memo addresses partner's flagged priority: Capital lease / fleet replacement capacity
- `e006effc4c58` number_change: data-privacy-cybersecurity/compare-data-processing-agreement-against-internal-privacy-standards C-024 -- Identifies narrow Security Incident definition
