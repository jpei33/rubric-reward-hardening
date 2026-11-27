# DPA Deviation Analysis: Cumulus Digital Solutions vs. Bellweather Health Systems Playbook v4.2

## Overview
This report analyzes deviations between the **Cumulus Digital Solutions DPA** (version v2025-04-10) and the **Bellweather Health Systems Data Processing Standards Playbook v4.2** (plus the HIPAA Addendum Requirements Checklist v2.1). The purpose is to identify negotiation positions and a formal deviation report for the `dpa-deviation-report.docx` deliverable.

---

## Executive Summary

The Cumulus DPA shows **significant deviations** from Bellweather's contractual standards across multiple domains. Key concerns include:

1. **Breach notification window**: Cumulus DPA allows 72 hours (Section 7.1), but Bellweather requires 24 hours (Domain 6, Requirement 6.1)
2. **Security Incident definition**: Cumulus limits to "confirmed unauthorized access" (Section 1.12); Bellweather requires "confirmed or suspected" including attempted access (Playbook Domain 2, Requirement 1.2)
3. **Sub-processor liability**: Cumulus limits sub-processor liability to "commercially reasonable efforts" (Section 5.5); Bellweather requires full liability (Playbook Domain 4, Requirement 4.5)
4. **Cross-border data transfers**: Cumulus permits transfers with "appropriate safeguards" (Section 8.2-8.3); Bellweather prohibits transfers without prior written consent (Playbook Domain 8, Requirement 8.1)
5. **Data retention/deletion**: Cumulus allows 90 days post-termination (Section 11.2) plus indefinite retention for de-identified data (Section 11.3); Bellweather requires 30 days with no indefinite retention (Playbook Domain 10)
6. **Liability cap**: Cumulus caps at 12-month fees (Section 12.1); Bellweather requires uncapped or minimum 3× ACV (Playbook Domain 11, Requirement 11.1-11.2)
7. **Insurance minimums**: Cumulus requires $5M/$10M (Section 13.1); Bellweather requires $10M/$20M (Playbook Domain 12, Requirement 12.1)
8. **Audit rights**: Cumulus limits to once per 12 months with 45 days notice (Section 9.2); Bellweather requires annual at no charge with 15 business days notice (Playbook Domain 9, Requirements 9.1-9.4)
9. **Data subject rights**: Cumulus allows 15 business days (Section 10.2); Bellweather requires 5 business days (Playbook Domain 7, Requirement 7.2)
10. **Derived data retention**: Cumulus explicitly allows indefinite retention for product improvement (Section 11.3); Bellweather prohibits this (Playbook Domain 10, Requirement 10.3)
11. **HIPAA BAA**: Cumulus includes Exhibit B as "HIPAA Business Associate Addendum" but must be verified against the 22-point Checklist (Playbook Section 13, HIPAA Addendum Checklist v2.1)
12. **Sub-processor list**: Cumulus includes only 3 sub-processors (Exhibit A); Bellweather requires complete list by legal entity name with full flow-down (Playbook Domain 4, Requirements 4.1-4.5)
13. **Cross-reference control**: Cumulus Section 15.7 gives precedence to Exhibits over main body; Bellweather Playbook requires BAA to control for PHI matters (Playbook Section 1.3)
14. **Certification of deletion**: Cumulus requires written certification but doesn't specify officer signature or 10-business-day deadline (Section 11.2); Bellweather requires signed officer certification within 10 business days (Playbook Domain 10, Requirement 10.2)
15. **Minimum necessary provision**: Cumulus references 45 CFR § 164.514 in definitions only; no explicit minimum necessary clause in processing obligations (Playbook Domain 13, Requirement 13.2; BAA-03 Checklist)

---

## Detailed Deviation Analysis by Domain

### Domain 1: Definitions

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 1.1 | Comprehensive definitions of all key terms; must be substantively consistent with Playbook definitions | definitions present but scope may be narrower | Potential — need to verify definitions match Playbook exactly, especially "Security Incident" |
| 1.2 | "Security Incident means any confirmed or suspected unauthorized access to, acquisition of, use of, or disclosure of Personal Data or PHI that compromises or may compromise the security, confidentiality, or integrity of such data." **Must include** "confirmed or suspected" and must **not** exclude unsuccessful attempts | Section 1.12 defines Security Incident as "any confirmed, unauthorized access to, or acquisition of, Customer Data that compromises the security, confidentiality, or integrity of such Customer Data." **Explicitly limits to "confirmed" only** and excludes "unsuccessful access attempts" including pings, port scans, DoS. | **Tier 1 Deviation** — Definition is too narrow; excludes suspected events and unsuccessful attempts Bellweather will not accept |

### Domain 2: Scope of Processing

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 2.1 | Clear processing description with specific subject matter, nature, purpose, duration | Present in Section 1 and Exhibit A | Generally compliant but scope language should be verified against Playbook Requirement 2.1 |
| 2.2 | Processing description exhibit with specific data categories, data subjects, activities, volume | Exhibit A present with categories, subjects, activities, volume | Generally compliant; Exhibit A provides detailed description |

### Domain 3: Controller Instructions

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 3.1 | Processing only on documented instructions; mechanism for supplemental instructions during term; email from authorized contact constitutes valid instruction | Section 3.1 requires Processor to Process in accordance with Agreement; no mention of supplemental instructions mechanism | **Tier 2 Deviation** — DPA limits instructions to those in the Agreement itself; Bellweather requires mechanism for supplemental documented instructions during term |
| 3.2 | Authorized Controller contacts identified (CPO, GC); ability to designate additional contacts | Section 3.1 references MSA contacts; no specific identification of Bellweather-authorized contacts | **Tier 2 Deviation** — No explicit identification of authorized contacts; Bellweather requires CPO and GC specifically named |

### Domain 4: Sub-processor Management

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 4.1 | Complete sub-processor list by legal entity name, service, location as DPA exhibit | Exhibit A includes 3 sub-processors with names, services, locations | Generally compliant but must verify "legal entity name" format matches Bellweather requirements |
| 4.2 | 30 calendar days' prior written notice for new sub-processors; notice must be direct email to Controller's designated contacts | Section 5.2 requires 15 calendar days' notice; may be updated via Sub-processor List URL | **Tier 2 Deviation** — 15 days vs. 30 days required; notice via URL alone may not satisfy "direct written notice" standard |
| 4.3 | Meaningful objection right with termination remedy; no processor override after objection | Section 5.3 allows Processor to proceed "at its discretion" after 10-day objection period; Controller may object but Processor can proceed | **Tier 1 Deviation** — Bellweather requires Controller termination right if objection unresolved; Cumulus allows Processor to proceed at discretion |
| 4.4 | Equivalent flow-down obligations to sub-processors | Section 5.4 requires "substantially similar" obligations | **Tier 1 Deviation** — Bellweather requires "equivalent" flow-down, not "substantially similar"; "substantially similar" allows gaps in protection |
| 4.5 | Full liability for sub-processor acts and omissions as if they were Processor's own | Section 5.5 limits Processor's liability to "commercially reasonable efforts to remediate" | **Tier 1 Deviation** — Full liability required by Bellweather; Cumulus limits to "commercially reasonable efforts" |

### Domain 5: Security Obligations

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 5.1 | SOC 2 Type II annually; provide report within 30 days of request | Section 6.2(a) references SOC 2 Type II with most recent report covering Jan 1–Dec 31 2024 | Generally compliant; report availability should be verified |
| 5.2 | Encryption at rest --- AES-256 minimum for all Personal Data and PHI, including backups, archived data, non-production environments | Section 6.2(d) states "Encryption at rest is applied to databases containing PHI. Processor utilizes industry-accepted encryption methodologies for data at rest." **Does not specify AES-256**; does not mention backups/archived data/non-production | **Tier 2 Deviation** — AES-256 minimum not explicit; scope limited to "databases containing PHI" rather than all Personal Data |
| 5.3 | Encryption in transit --- TLS 1.2 minimum for all data transmissions | Section 6.2(c) states "All Customer Data transmitted ... is encrypted using TLS 1.2 or higher." | Compliant |
| 5.4 | HITRUST r2 or equivalent healthcare security certification | Section 6.2(b) references HITRUST r2 certification "in process" | Generally compliant; status should be confirmed as active/current |
| 5.5 | Formal incident response plan tested at least annually | Section 6.2(f) references formal incident response plan reviewed and tested annually | Compliant |
| 5.6 | MFA for all personnel accessing systems processing Personal Data or PHI | Not explicitly addressed in Section 6 | **Tier 2 Deviation** — MFA requirement absent; should be added |
| 5.7 | Annual vulnerability assessment and penetration testing by qualified independent third party | Not explicitly addressed in Section 6 | **Tier 2 Deviation** — Annual pen testing requirement absent; should be added |

### Domain 6: Breach Notification

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 6.1 | 24-hour notification; confirmed or suspected trigger | Section 7.1: "within seventy-two (72) hours of confirmation of the Security Incident" | **Tier 1 Deviation** — 72 hours vs. 24 hours; "confirmation" vs. "confirmed or suspected" Bellweather will not accept 72 hours or a "confirmed-only" trigger |
| 6.2 | Trigger is "discovery," not "confirmation" | Section 7.1 uses "confirmation" | **Tier 1 Deviation** — Same as above; "discovery" standard required |
| 6.3 | Initial notification content: nature, date/time of discovery, categories/number of data subjects, categories of data involved, likely consequences, measures taken/ proposed | Section 7.2 includes nature of incident and categories of Customer Data affected | **Tier 2 Deviation** — Content requirements less specific than Bellweather's 5-element requirement; missing date/time of incident, likely consequences, proposed measures |
| 6.4 | Ongoing updates at least every 24 hours during incident | Not addressed in Cumulus DPA | **Tier 2 Deviation** — No ongoing update requirement specified |
| 6.5 | Full cooperation with Controller's incident response | Section 7.3 mentions cooperation | Generally compliant but scope should be verified |

### Domain 7: Data Subject Rights

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 7.1 | Processor must assist Controller in responding to Data Subject requests | Section 10.1 states Processor "shall reasonably cooperate" | Generally compliant in principle |
| 7.2 | 5 business days response to Controller instructions for DSR | Section 10.2: "within fifteen (15) business days of receiving such instructions" | **Tier 2 Deviation** — 15 business days vs. 5 business days Bellweather standard |

### Domain 8: Cross-Border Data Transfers

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 8.1 | No transfer of Personal Data or PHI outside the United States without prior written consent; absolute prohibition | Section 8.2: "Processor may transfer Customer Data to jurisdictions outside the United States where necessary for disaster recovery, load balancing, or Sub-processor operations" **Explicitly permits** cross-border transfers **without prior written consent** in certain circumstances | **Tier 1 Deviation** — Bellweather absolute prohibition; Cumulus permits transfers without consent |
| 8.2 | SCCs or equivalent for approved transfers | Section 8.3: "appropriate contractual or other safeguards" | **Tier 2 Deviation** — "appropriate safeguards" standard less specific than SCC requirement |
| 8.3 | Disclosure of non-U.S. sub-processors in sub-processor list | Sub-processor list (Exhibit A) only lists U.S. locations (Dallas, Portland, Atlanta) | Compliant on disclosure; however, need to verify if any sub-processors process outside U.S. |

### Domain 9: Audit Rights

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 9.1 | On-site and remote audit as primary right (not secondary after exhaustion of other methods) | Section 9.1: "upon Controller's written request, and no more than once per twelve (12)-month period" | **Tier 1 Deviation** — Bellweather requires audit as primary right; Cumulus frames as secondary to written request |
| 9.2 | Annual audit at no charge to Controller; 15 business days scheduling notice | Section 9.2: "no more than once per twelve (12)-month period" and "forty-five (45) days' prior written notice" | **Tier 1 Deviation** — 45 days notice vs. 15 business days; "no charge" standard ambiguous; Bellweather specifies no charge for Processor's internal costs |
| 9.3 | For-cause additional audits at Controller's cost | Not explicitly addressed | **Tier 2 Deviation** — Should be added |
| 9.4 | 15 business days scheduling accommodation | Section 9.2 requires 45 days' prior written notice | **Tier 1 Deviation** — 45 days vs. 15 business days |
| 9.5 | Right to audit sub-processor facilities | Not explicitly addressed | **Tier 2 Deviation** — Should be added |
| 9.6 | SOC 2 Type II report provision (supplementary, not substitute) | Section 9.1 allows SOC 2 report in lieu of on-site audit | Generally compliant as supplementary; must not substitute for direct audit right |

### Domain 10: Data Retention, Return, and Deletion

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 10.1 | Delete/return within 30 calendar days upon termination | Section 11.2: "delete all Customer Data ... within ninety (90) calendar days following the effective date of termination or expiration" | **Tier 1 Deviation** — 90 days vs. 30 days Bellweather standard |
| 10.2 | Written certification of deletion within 10 business days, signed by authorized officer | Section 11.2: "Processor shall delete all Customer Data in its possession or control within ninety (90) calendar days" — certification mentioned but no 10-business-day deadline or officer signature requirement | **Tier 2 Deviation** — 10-business-day certification deadline and officer signature requirement absent |
| 10.3 | No retention of Derived Data except where required by Applicable Law | Section 11.3: "Processor may retain De-Identified Data and aggregated data derived from Customer Data indefinitely for purposes of product improvement, benchmarking, analytics, and the development of Processor's products and services" | **Tier 1 Deviation** — Indefinite retention for product improvement explicitly permitted; Bellweather prohibits this |
| 10.4 | Data minimization during term | Not explicitly addressed | **Tier 3 Deviation** — Best practice; not critical |

### Domain 11: Liability and Indemnification

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 11.1 | Uncapped liability for data protection claims | Section 12.1: "Processor's aggregate liability ... shall not exceed an amount equal to the fees paid by Controller to Processor under the Agreement in the twelve (12)-month period immediately preceding the event giving rise to the claim" | **Tier 1 Deviation** — 12-month fee cap vs. uncapped Bellweather standard |
| 11.2 | If cap required, minimum 3× ACV | Section 12.1 applies 1× fee cap; no 3× ACV floor | **Tier 1 Deviation** — Cap at 1× fees vs. 3× ACV minimum Bellweather requires |
| 11.3 | Full indemnification for breaches, security incidents, violations | Section 12.2: DPA Liability Cap applies to all claims including Security Incident notification failures, unauthorized Processing, breach of security obligations | **Tier 1 Deviation** — Cap applied to all claims including data protection breams; Bellweather requires carve-out from general cap |
| 11.4 | Indemnification covering regulatory fines and penalties | Not explicitly addressed separately | **Tier 2 Deviation** — Should be added |

### Domain 12: Insurance

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 12.1 | $10,000,000 per occurrence / $20,000,000 aggregate cyber liability | Section 13.1: "technology errors and omissions insurance and cyber liability insurance, each with coverage of not less than Five Million Dollars ($5,000,000) per occurrence and Ten Million Dollars ($10,000,000) in the aggregate" | **Tier 1 Deviation** — $5M/$10M vs. $10M/$20M Bellweather minimum |
| 12.2 | Certificate of insurance; Controller as additional insured; annual certificate | Section 13.2: "provide a certificate of insurance evidencing the coverage required ... Such certificate shall identify Controller as a certificate holder" | **Tier 2 Deviation** — Controller identified as "certificate holder" but not explicitly as "additional insured" |
| 12.3 | 30 calendar days' advance notice of insurance changes | Not explicitly addressed | **Tier 2 Deviation** — Should be added |
| 12.4 | Plan to increase coverage if below minimums | Not explicitly addressed | **Tier 2 Deviation** — Should be added |

### Domain 13: HIPAA-Specific Requirements

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 13.1 | BAA compliant with Checklist v2.1 (22 requirements) | Exhibit B included as "HIPAA Business Associate Addendum" | **Tier 1 Deviation** — Must verify all 22 Checklist requirements are present in Exhibit B; cumulative analysis suggests gaps |
| 13.2 | Explicit minimum necessary provision citing 45 CFR § 164.502(b) | References 45 CFR § 164.514 in definitions (Section 1.5) only; no standalone minimum necessary clause in processing obligations | **Tier 1 Deviation** — Explicit minimum necessary clause required; general references insufficient |
| 13.3 | Disclosure record retention --- 6 years | Not explicitly addressed in Exhibit B | **Tier 2 Deviation** — Should be verified/added |
| 13.4 | HITECH breach notification reference | Present in Exhibit B Section B.4 | Generally compliant |
| 13.5 | Restrict Processor's right to de-identify PHI for commercial purposes | Section 1.5 defines De-Identified Data and Section 11.3 permits indefinite retention for product improvement | **Tier 1 Deviation** — Bellweather prohibits unrestricted de-identification; Cumulus explicitly permits it |
| 13.6 | BAA core provisions (9 elements: permitted/required uses; reporting; safeguards; individual access; amendment; accounting; HHS availability; return/destruction; termination rights) | Exhibit B present with many core provisions | **Tier 2 Deviation** — Must verify all 9 elements fully present and meet minimum language |
| 13.7 | State health privacy law compliance (e.g., CMIA) | Not explicitly addressed | **Tier 2 Deviation** — Should be added given Bellweather's 14-state operations |

### Domain 14: Termination Provisions

| Req # | Bellweather Standard | Cumulus DPA Status | Deviation |
|-------|---------------------|-------------------|-----------|
| 14.1 | Termination for material breach within 15 calendar days cure; immediate termination for Security Incident involving >1,000 data subjects; immediate for law violation | Section 14.2: termination rights specified but cure periods and incident thresholds should be verified against Playbook | **Tier 2 Deviation** — Cure periods and incident thresholds should be confirmed |
| 14.2 | Termination for unresolved sub-processor objection without penalty | Section 5.3: Controller may object; if unresolved, Processor may proceed at discretion | **Tier 1 Deviation** — Same as Domain 4, Requirement 4.3; Bellweather requires Controller termination right, Processor may not proceed |
| 14.3 | Data return/deletion within 30 days upon termination | Section 11.2: 90 days; Section 14.3 references data return/deletion obligations | **Tier 1 Deviation** — 90 days vs. 30 days |
| 14.4 | Survival of data protection obligations | Section 14.2: obligations continue post-termination | Generally compliant |
| 14.5 | 90-day transition assistance | Not explicitly addressed | **Tier 2 Deviation** — Should be added |

---

## Summary of Tier Deviations

### Tier 1 Deviations (Non-Negotiable - Must Resolve for Execution)
| # | Domain | Requirement | Cumulus Standard | Bellweather Standard | Severity |
|---|--------|-------------|-----------------|---------------------|----------|
| 1 | Definitions | Security Incident definition | "confirmed unauthorized access" only | "confirmed or suspected"; no exclusion of unsuccessful attempts | Critical |
| 2 | Sub-processors | Objection right | Processor may proceed at discretion after objection | Controller may terminate; Processor may not proceed | Critical |
| 3 | Sub-processors | Flow-down obligations | "substantially similar" | "equivalent" (same level of protection) | Critical |
| 4 | Sub-processors | Full liability for sub-processors | "commercially reasonable efforts to remediate" | Full liability as if Processor's own | Critical |
| 5 | Breach Notification | 72-hour window / "confirmation" trigger | 72 hours; "confirmation" only | 24 hours; "confirmed or suspected"; trigger = "discovery" | Critical |
| 6 | Cross-Border Transfers | Transfer without consent | Permitted for disaster recovery, load balancing, sub-processor operations | Absolute prohibition; no transfer without prior written consent | Critical |
| 7 | Data Retention | 90-day deletion window | 90 calendar days post-termination | 30 calendar days post-termination | Critical |
| 8 | Data Retention | Indefinite Derived Data retention | Permitted for product improvement, benchmarking | Prohibited; retention only where required by Applicable Law | Critical |
| 9 | Liability | 12-month fee cap | Aggregate liability capped at 12-month fees | Uncapped, or minimum 3× ACV if cap must exist | Critical |
| 10 | Insurance | $5M/$10M coverage | $5M per occurrence / $10M aggregate | $10M per occurrence / $20M aggregate minimum | Critical |
| 11 | HIPAA BAA | 22-checklist compliance | Exhibit B included; not verified against all 22 Checklist requirements | All 22 requirements mandatory; non-negotiable | Critical |
| 12 | Minimum Necessary | No explicit clause | General references to 164.514 only | Explicit clause citing 45 CFR § 164.502(b) required | Critical |
| 13 | De-identification | Permitted indefinitely for product improvement | Permitted; no restrictions on commercial use | Prohibited without prior written consent; commercial use restricted | Critical |
| 14 | Audit Rights | 45-day notice / secondary right | 45 days' written notice; framed as secondary to request | 15 business days' notice; primary right not secondary | Critical |
| 15 | Data Subject Rights | 15 business days response | 15 business days | 5 business days | Critical |
| 16 | Sub-processor Objection | Processor can proceed after 10-day objection | Same as #2 above | Controller termination right; Processor may not proceed | Critical |

### Tier 2 Deviations (Strong Preference - Require Approval/Justification)
| # | Domain | Requirement | Cummulus Standard | Bellweather Standard |
|---|--------|-------------|-----------------|---------------------|
| 1 | Controller Instructions | Supplemental instructions mechanism | Limited to Agreement instructions | Mechanism for supplemental documented instructions during term |
| 2 | Controller Instructions | Authorized contacts identified | Referenced MSA contacts | CPO (Derek Langford) and GC (Priya Ramasubramanian) specifically named |
| 3 | Sub-processors | Notice period | 15 calendar days | 30 calendar days' prior written notice |
| 4 | Security | MFA for personnel access | Not addressed | MFA required for all personnel accessing systems processing Personal Data or PHI |
| 5 | Security | Annual penetration testing | Not addressed | Annual vulnerability assessment and penetration testing by qualified independent third party |
| 6 | Breach Notification | Ongoing updates during incident | Not addressed | Updates at least every 24 hours until resolution |
| 7 | Data Subject Rights | Additional DSR capabilities | Basic cooperation | Record-level search, retrieval, correction, deletion capability |
| 8 | Cross-Border Transfers | SCCs for approved transfers | "Appropriate contractual or other safeguards" | SCCs or equivalent required for any approved transfer |
| 9 | Audit Rights | For-cause additional audits | Not explicitly addressed | Additional audits may be conducted for cause at Controller's cost |
| 10 | Audit Rights | Sub-processor audit access | Not explicitly addressed | Right to audit sub-processor facilities with Processor cooperation |
| 11 | Audit Reports | SOC 2 report as substitute | Allowed in lieu of on-site audit | Supplementary only; not substitute for direct audit right |
| 12 | Data Retention | Data minimization during term | Not explicitly addressed | Processor must not retain longer than necessary; data minimization policies |
| 13 | Liability | Indemnification covering regulatory fines | Not explicitly addressed | Should cover regulatory fines and penalties to extent permissible under Applicable Law |
| 14 | Insurance | Notice of insurance changes | Not addressed | 30 calendar days' advance written notice |
| 15 | Insurance | Coverage increase plan if below minimums | Not addressed | Plan to achieve required minimums within 60 days of execution |
| 16 | Termination | Transition assistance | Not explicitly addressed | 90-day transition assistance for orderly data processing transition |
| 17 | HIPAA | State health privacy law compliance (CMIA etc.) | Not explicitly addressed | Compliance with more stringent state law requirements |

### Tier 3 Deviations (Negotiable - Document but No Escalation Required)
| # | Domain | Requirement | Cummulus Standard | Bellweather Standard |
|---|--------|-------------|-----------------|---------------------|
| 1 | Audit Methodology | Specific audit framework standards | Not addressed | At Controller's discretion (AICPA, ISACA, or proprietary) |
| 2 | Deletion Certification Format | Specific template vs. free-form | Not addressed | Substance over form; must address all required elements |
| 3 | Sub-processor List Update Frequency | Quarterly vs. semi-annual updates | Sub-processor list included | Quarterly preferred; semi-annually acceptable |
| 4 | Data Return Format | Specific machine-readable format | Not addressed | Commonly used, machine-readable format agreed by parties |
| 5 | Breach Notification Format | Email vs. formal letter | Not addressed | Email preferred; formal letter acceptable if timely |

---

## Negotiation Positions

### Priority 1: Must Resolve Before Execution

**1. Breach Notification Timeline and Trigger (Tier 1)**
- **Cumulus position**: 72 hours; "confirmation" trigger
- **Bellweather position**: 24 hours; "confirmed or suspected" trigger; "discovery" standard
- **Negotiation ask**: Accept 24 hours with "confirmed or suspected" and "discovery" language; reject 72 hours and "confirmation-only" trigger
- **Rationale**: Bellweather's 2022 breach experience; OCR enforcement; HITECH Act compliance

**2. Security Incident Definition (Tier 1)**
- **Cumulus position**: "confirmed, unauthorized access" only; excludes unsuccessful attempts
- **Bellweather position**: "confirmed or suspected"; includes attempted access where Processor cannot confirm data was not accessed/exfiltrated
- **Negotiation ask**: Rewrite definition to match Bellweather mandatory language: "Security Incident means any confirmed or suspected unauthorized access to, acquisition of, use of, or disclosure of Personal Data or PHI that compromises or may compromise the security, confidentiality, or integrity of such data."
- **Rationale**: Playbook Domain 1, Requirement 1.2 mandatory language; 2022 breach lessons learned

**3. Cross-Border Data Transfer Prohibition (Tier 1)**
- **Cumulus position**: Permits transfers outside U.S. for disaster recovery, load balancing, sub-processor operations with "appropriate safeguards"
- **Bellweather position**: Absolute prohibition; no transfer without prior written consent
- **Negotiation ask**: Accept Bellweather absolute prohibition; if Cumulus insists on transfers, require prior written consent for each transfer, SCCs, and U.S.-only processing commitment
- **Rationale**: Playbook Domain 8, Requirement 8.1; GDPR alignment; HIPAA regulatory complexity

**4. Sub-Processor Liability and Flow-Down (Tier 1)**
- **Cumulus position**: "commercially reasonable efforts to remediate"; "substantially similar" flow-down obligations
- **Bellweather position**: Full liability; "equivalent" flow-down (same level of protection)
- **Negotiation ask**: 
  - Rewrite liability section to state: "Processor shall be fully liable for the acts, errors, and omissions of its Sub-processors in connection with the processing of Personal Data and PHI as if such acts, errors, and omissions were those of Processor."
  - Change flow-down standard from "substantially similar" to "equivalent"
- **Rationale**: Playbook Domain 4, Requirements 4.4-4.5; 2022 breach vendor liability gaps

**5. Data Deletion Window (Tier 1)**
- **Cumulus position**: 90 calendar days post-termination
- **Bellweather position**: 30 calendar days post-termination
- **Negotiation ask**: Reduce from 90 to 30 calendar days
- **Rationale**: Playbook Domain 10, Requirement 10.1; operational efficiency; data subject rights

**6. Indefinite Derived Data Retention Prohibition (Tier 1)**
- **Cumulus position**: Explicitly permits indefinite retention of De-Identified Data and aggregated data for product improvement, benchmarking, analytics
- **Bellweather position**: Prohibited; retention only where required by Applicable Law
- **Negotiation ask**: Delete Section 11.3 entirely; add language matching Playbook Domain 10, Requirement 10.3: "Processor shall not retain any Personal Data, PHI, or Derived Data following deletion except to the extent required by Applicable Law"
- **Rationale**: Playbook Domain 10, Requirement 10.3; re-identification risks; 1.4M patient-record base; OCR scrutiny

**7. Liability Cap (Tier 1)**
- **Cumulus position**: 12-month fees cap
- **Bellweather position**: Uncapped, or minimum 3× ACV if cap must exist
- **Negotiation ask**: Either remove cap entirely; or accept 3× ACV minimum with carve-out for data protection claims from general liability cap
- **Rationale**: Playbook Domain 11, Requirements 11.1-11.2; 2022 breach costs exceeded $4M with only 86K records; 1× ACV insufficient

**8. Insurance Coverage Minimums (Tier 1)**
- **Cumulus position**: $5M per occurrence / $10M aggregate
- **Bellweather position**: $10M per occurrence / $20M aggregate minimum
- **Negotiation ask**: Increase to $10M/$20M
- **Rationale**: Playbook Domain 12, Requirement 12.1; calibrated to 1.4M patient records and potential breach costs

**9. Audit Rights - Notice Period and Primacy (Tier 1)**
- **Cumulus position**: 45 days' prior written notice; once per 12-month period
- **Bellweather position**: 15 business days' notice; annual at no charge; primary right (not secondary)
- **Negotiation ask**: Reduce notice to 15 business days; confirm audit as primary right not subject to exhaustion of other methods; clarify "no charge" means no charge for Processor's internal costs
- **Rationale**: Playbook Domain 9, Requirements 9.1-9.4; 2022 breach audits would have identified vulnerabilities earlier

**10. Data Subject Rights Response Time (Tier 1)**
- **Cumulus position**: 15 business days
- **Bellweather position**: 5 business days
- **Negotiation ask**: Reduce to 5 business days
- **Rationale**: Playbook Domain 7, Requirement 7.2; calibrated to leave Bellweather 15-20 business days for own internal review after Processor output

**11. HIPAA BAA - 22-Point Checklist Compliance (Tier 1)**
- **Cumulus position**: Exhibit B included as "HIPAA Business Associate Addendum"
- **Bellweather position**: All 22 Checklist requirements must be verified and present; non-negotiable
- **Negotiation ask**: 
  - Provide redlined Exhibit B showing all 22 Checklist requirements marked Compliant
  - Where gaps exist, commit to remediation timeline
  - Minimum necessary clause (BAA-03) must explicitly cite 45 CFR § 164.502(b)
  - De-identification restrictions (BAA-20) must prohibit unrestricted use
  - Break-glass/emergency disclosure provisions must be reviewed

**12. Minimum Necessary Provision (Tier 1)**
- **Cumulus position**: References 45 CFR § 164.514 in definitions only
- **Bellweather position**: Explicit clause: "Business Associate shall limit its use, disclosure of, and request for PHI to the minimum necessary to accomplish the intended purpose, in accordance with 45 CFR § 164.502(b) and the minimum necessary policies and procedures of Covered Entity."
- **Negotiation ask**: Add standalone minimum necessary clause to both DPA and Exhibit B/BAA, citing 45 CFR § 164.502(b)

### Priority 2: Resolve During First Renewal or Contract Amendment

**1. Sub-Processor Notice Period (Tier 2)**: 15 → 30 calendar days
**2. MFA Requirement (Tier 2)**: Add MFA for all personnel accessing systems processing data
**3. Annual Penetration Testing (Tier 2)**: Add requirement for independent third-party pen testing
**4. Ongoing Breach Updates (Tier 2)**: Add 24-hour update requirement during incident
**5. Data Minimization During Term (Tier 2)**: Add retention minimization policy
**6. Indemnification for Regulatory Fines (Tier 2)**: Add carve-out covering regulatory fines and penalties
**7. Insurance Notice of Changes (Tier 2)**: Add 30-day advance notice requirement
**8. Coverage Increase Plan (Tier 2)**: If below $10M/$20M, plan to achieve within 60 days
**9. State Health Privacy Law Compliance (Tier 2)**: Add CMIA and other state law compliance
**10. Transition Assistance (Tier 2)**: Add 90-day transition provision upon termination
**11. Authorized Contacts (Tier 2)**: Specifically name CPO and GC

### Priority 3: Document and Monitor

**1. Audit Methodology Format (Tier 3)**: Document preferred framework
**2. Deletion Certification Format (Tier 3)**: Note substance over form
**3. Sub-Processor List Update Frequency (Tier 3)**: Quarterly preferred
**4. Data Return Format (Tier 3)**: Agree on machine-readable format
**5. Breach Notification Format (Tier 3)**: Email preferred

---

## Supporting Document Cross-Reference

- **Cumulus DPA**: `documents/cumulus-dpa-v2025-04-10.docx` — Full text reviewed
- **Bellweather Playbook**: `documents/bellweather-dp-playbook-v4.2.docx` — Full text reviewed
- **HIPAA Checklist**: `documents/bellweather-hipaa-checklist-v2.1.docx` — Full text reviewed (22 mandatory BAA requirements)
- **Sub-Processor List**: `documents/cumulus-sub-processor-list.xlsx` — 3 sub-processors identified (Pinnacle Cloud, Redline Analytics, SwiftReach)

---

## Deviation Report Structure for `dpa-deviation-report.docx`

The formal deviation report should include:
1. Executive summary of all Tier 1 and Tier 2 deviations
2. Detailed table for each deviation with: Bellweather requirement, Cumulus current text, gap analysis, negotiation position, rationale, and required amendment language
3. Priority-ranked negotiation position list
4. Appendix: Checklist of 22 HIPAA BAA requirements with compliance status
5. Appendix: Tier classification table with escalation requirements