# Data Processing Addendum (DPA) Issue Memorandum

**CloudNest Infrastructure Services Ltd. — DPA v6.3 (March 2024)**
**Reviewed Against: Verdana DPA Negotiation Playbook v4.1 (January 15, 2025)**

*Prepared for: Rebecca Stahl, General Counsel; Martin Chu, Associate General Counsel, Privacy*
*Prepared by: Kellworth & Dane LLP (outside privacy counsel)*
*Date: April 2025*
*Reference Matter: Verdana / CloudNest Infrastructure Services Ltd. — MSA executed April 3, 2025; DPA under review*
*MSA Governing Law: State of Texas, Travis County*

---

## Executive Summary

This memorandum identifies and categorizes all material deviations between CloudNest Infrastructure Services Ltd.'s standard Data Processing Addendum (DPA v6.3, dated March 2024) and the mandatory and preferred positions established in the Verdana Health Systems, Inc. DPA Negotiation Playbook v4.1. The review also considers the context of the executed Master Services Agreement (MSA) between Verdana and CloudNest, including the DPA supremacy clause (MSA Section 14.3), the governing law and jurisdiction conflict, and the HIPAA Business Associate obligations arising from CloudNest's hosting of Protected Health Information (PHI) on Verdana's behalf.

As of the date of this memorandum, the MSA has been fully executed (April 3, 2025) but the DPA (Exhibit C) remains under review and has not been executed. Per MSA Section 5.3, Provider shall not process any Customer Personal Data until the DPA has been fully executed. The MSA effective date is May 1, 2025, which means no personal data may be transferred to CloudNest's environment until the DPA is finalized and executed by both parties.

**Key findings include:** (1) the DPA permits the Processor to process personal data for its own legitimate business purposes (analytics, benchmarking, product development), directly contravening Playbook Requirement 1; (2) the DPA uses a general authorization model for sub-processors rather than requiring prior specific written consent, contravening Playbook Requirement 2; (3) the DPA's liability cap is set at the 12-month trailing fees ($1.4M), well below the playbook floor of greater of 2x annual fees or $5M ($5M); (4) the DPA includes Mumbai, India as a processing location outside both the U.S. and the EEA, contravening Playbook Requirement 4, and does not incorporate the required 2021 SCCs/M2 with TIA for transfers to non-adequate jurisdictions, contravening Playbook Requirement 5; (5) the DPA's breach notification timeline is 72 hours, significantly longer than the playbook's 24-hour requirement, contravening Playbook Requirement 3; (6) the DPA limits audit rights to certification report-sharing with no on-site audit right, contravening Playbook Requirement 7; (7) the DPA provides for 180-day data deletion upon termination rather than the playbook's 30-day return / 60-day certified destruction timeline, contravening Playbook Requirement 9; (8) the DPA contains no reference to HIPAA or Business Associate obligations, creating standalone risk even if a separate BAA is executed, per Additional Mandatory Provision 4.1; (9) the DPA's governing law and jurisdiction (England & Wales / Manchester) conflicts with the MSA's Texas / Travis County choice, and with the MSA's DPA supremacy clause, creating a split-jurisdiction risk, per Additional Mandatory Provision 4.3; and (10) the DPA contains unilateral amendment provisions that the playbook classifies as a deal-blocker, per Additional Mandatory Provision 4.2.

---

## Quick-Reference Checklist

The following table provides a consolidated view of all playbook requirements, the corresponding DPA clause, and the review status. Each issue identified in the detailed analysis below is cross-referenced to this checklist.

| Req | Requirement | Class | DPA Clause | Key Deviation |
|-----|-------------|-------|------------|---------------|
| Req. 1 | Processing on Controller instructions only | MH | DPA Clause 2.1 | Processor may process for its own legitimate business purposes (analytics, benchmarking, product development); no explicit prohibition on Processor self-serving processing |
| Req. 2 | Sub-processor prior specific consent | MH | DPA Clause 5.1-5.2 | General authorization model; deemed consent through continued use; no prior specific written consent or right to object |
| Req. 3 | Breach notification | MH | DPA Clause 8.1 | 72-hour notification timeline; exceeds playbook 24-hour window |
| Req. 4 | Data location restrictions | MH | DPA Sch. 1, Part C | Mumbai (IN) listed as processing location outside U.S. and EEA |
| Req. 5 | EU SCCs and TIA | MH | DPA Clause 13 | Uncertain whether 2021 SCCs Module 2 with completed Annex I/II and TIA are included; Mumbai has no EU adequacy decision |
| Req. 6 | Liability floor | MH | DPA Clause 15.2 | Cap at 12-month trailing fees ($1.4M); below playbook floor of greater of 2x annual fees or $5M |
| Req. 7 | Annual audit rights | MH | DPA Clause 10.1-10.2 | Limited to SOC 2 Type II and ISO 27001 report-sharing; no on-site audit right |
| Req. 8 | DSAR assistance | MH | DPA Clause 6 | Timeline uncharacterized; playbook requires <= 5 business days |
| Req. 9 | Data return & certified destruction | MH | DPA Clause 12.1-12.2 | 180-day deletion upon termination; playbook requires 30-day return / 60-day certified destruction |
| Req. 10 | GDPR Art. 28 compliance | MH | DPA Clauses 2-10 | Must verify all Art. 28(3)(a)-(h) obligations present; preliminary concern re: processor own-purpose processing |
| Add. 4.1 | HIPAA BAA requirements | MH | N/A (DPA silent) | DPA makes zero reference to HIPAA, PHI, or BAA obligations |
| Add. 4.2 | Bilateral amendment process | MH | DPA Clause 17.1 | Unilateral amendment right; effective via website posting + 15 days + continued use constitutes acceptance |
| Add. 4.3 | Governing law alignment | MH | DPA Clause 18.1 / MSA Sec. 16.1 | DPA: England & Wales / Manchester; MSA: Texas / Travis County; conflict with DPA supremacy clause |
| Req. 5 (NTH) | Processor cyber insurance | NTH | N/A | Not assessed; not a deal-blocker if unresolved |
| Req. 8 (NTH) | DSAR assistance extended timeline | NTH | DPA Clause 6 | If exceeds 5 business days but compensated by other measures |

---

## Detailed Issue Analysis

The following issues are organized from most critical (Critical risk level) to least critical (Medium risk level), consistent with the risk tolerance framework in Section 6.1 of the Verdana DPA Negotiation Playbook v4.1. Each issue includes: (a) the specific DPA clause reference, (b) the problematic language quoted verbatim, (c) the applicable Verdana playbook requirement or legal standard it deviates from, (d) a risk rating, and (e) a recommended redline position or negotiation fallback.

### Critical Risk Issues

#### Issue 1: Processor Permitted to Process Personal Data for Its Own Purposes

**DPA Clause Reference:** Clause 2.1 (Purpose of Processing)

**Problematic Language:** "Processor shall process Personal Data for the purposes of providing the Services and for CloudNest's legitimate business purposes, including service improvement, analytics, benchmarking, and product development."

**Playbook Requirement Deviated From:** Requirement 1 [MH]: Processing Solely on Controller's Documented Instructions

**Risk Rating:** CRITICAL

**Analysis:** Clause 2.1 expressly authorizes Processor to process personal data for "CloudNest's legitimate business purposes, including service improvement, analytics, benchmarking, and product development." This directly contradicts the playbook's Requirement 1, which mandates that the Processor may only process personal data on documented instructions from the Controller and must not contain any language permitting the Processor to process Controller personal data for the Processor's own purposes. The playbook specifically prohibits language referencing "legitimate business purposes," "service improvement," "analytics," "benchmarking," or "product development" as unacceptable and as deal-blockers. If executed in its current form, the DPA would effectively transform CloudNest into a de facto independent controller with respect to the affected data, exposing Verdana to regulatory risk under both GDPR and HIPAA for unauthorized uses and disclosures of protected health information.

**Recommended Redline Position:** Redline Clause 2.1 to delete the phrase "and for CloudNest's legitimate business purposes, including service improvement, analytics, benchmarking, and product development." Alternatively, replace the entire clause with: "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party."

#### Issue 2: Sub-Processor General Authorization Model Without Prior Specific Written Consent

**DPA Clause Reference:** Clauses 5.1-5.2 (Sub-Processors)

**Problematic Language:** "Controller grants Processor a general authorisation to engage and replace sub-processors for the performance of the Services." (Clause 5.1) "Controller's continued use of the Services after publication of an updated sub-processor list constitutes consent to the engagement of the new or replacement sub-processor." (Clause 5.2)

**Playbook Requirement Deviated From:** Requirement 2 [MH]: Sub-Processor Controls — Prior Specific Written Consent

**Risk Rating:** CRITICAL

**Analysis:** The DPA employs a "general authorization" model in which CloudNest may engage or replace sub-processors at its sole discretion, with only a requirement to update a list on its website. Controller's continued use of the Services is deemed consent. The playbook Requirement 2 explicitly rejects this mechanism: "A 'general authorization' model --- in which the Processor may engage or replace sub-processors at its sole discretion and merely updates a list on its website or in a portal --- is not acceptable. Similarly, deemed consent through continued use of the services or through the Controller's failure to object within a specified period is not acceptable." The playbook requires prior specific written consent, 30 calendar days' advance written notice (including name and legal entity of proposed sub-processor, country and specific location(s), description of processing activities, and security certifications), and Verdana must have a contractual right to object to any proposed sub-processor. If unresolved within 30 additional calendar days, Verdana shall have the right to terminate the affected services without penalty.

**Recommended Redline Position:** Redline Clauses 5.1-5.2 to replace the general authorization model with prior specific written consent requirements: (a) delete Clause 5.1 in its entirety and replace with a provision requiring Controller's prior specific written consent for engagement or replacement of any sub-processor. (b) Add a requirement that Processor provide Verdana at least 30 calendar days' advance written notice before engaging a new sub-processor or replacing an existing one, including: (i) the name and legal entity of the proposed sub-processor; (ii) the country and specific location(s) where processing will occur; (iii) a description of the processing activities to be performed; and (iv) the sub-processor's relevant security certifications. (c) Verdana must have a contractual right to object to any proposed sub-processor. If Verdana objects and the parties are unable to resolve the objection within 30 additional calendar days, Verdana shall have the right to terminate the affected services without penalty and with reasonable transition assistance provided by Processor at no additional cost to Verdana. (d) Append a current and complete list of all existing sub-processors as a schedule to the DPA, specifying for each: entity name, registered jurisdiction, processing location(s), and description of processing activities performed.

#### Issue 3: DPA Contains No Reference to HIPAA or Business Associate Agreement Obligations

**DPA Clause Reference:** Throughout (entire DPA makes zero reference to HIPAA, PHI, or BAA)

**Problematic Language:** The DPA contains no mention of HIPAA, Protected Health Information, Business Associate Agreements, 45 CFR Section 164.502(e), or 45 CFR Section 164.504(e). Nowhere does it acknowledge the HIPAA compliance requirements that apply when a cloud hosting provider accesses, receives, maintains, creates, or transmits PHI.

**Playbook Requirement Deviated From:** Additional Mandatory Provision 4.1 [MH]: HIPAA Business Associate Agreement Requirements

**Risk Rating:** CRITICAL

**Analysis:** VerdanaCare's hosted databases contain PHI as defined under HIPAA, including ICD-10 diagnosis codes, medical record numbers, and insurance identifiers. CloudNest, as the hosting provider with access to (or at minimum custody of) this PHI, qualifies as a Business Associate under HIPAA, as confirmed by HHS OCR guidance (2016). The DPA's silence on HIPAA/BAA obligations creates standalone risk even if a separate BAA is executed. A regulator (particularly HHS OCR) could view the DPA and BAA as an integrated set of obligations. If the DPA permits processing or disclosure terms that conflict with the BAA's required uses and disclosures of PHI, this creates inconsistency that could be exploited in an enforcement action. The playbook instructs reviewers: "All gaps in the DPA itself must be documented in the issue memorandum regardless of the status of any parallel workstream." The reviewing attorney should not assume the gap will be addressed in a separate BAA workstream unless Martin Chu has explicitly confirmed that a separate BAA is being negotiated concurrently. In this case, Martin Chu confirmed that a separate BAA workstream is underway, but the DPA itself must not undermine or conflict with the BAA.

**Recommended Redline Position:** Redline the DPA to add a new Clause 4.1 (HIPAA/BAA Requirements) incorporating: "Where the Processor will access, receive, maintain, create, or transmit Protected Health Information (PHI) as defined under HIPAA (45 CFR Section 160.103) in the course of performing services under the Agreement, the DPA must incorporate Business Associate Agreement (BAA) terms that are fully compliant with 45 CFR Section 164.502(e) and Section 164.504(e), or be accompanied by a separate, executed BAA that has been reviewed and approved by Verdana's Associate General Counsel, Privacy. The BAA must include, at minimum: (a) a clear statement of the permitted uses and disclosures of PHI; (b) the Processor's obligation to implement appropriate administrative, physical, and technical safeguards to protect PHI; (c) breach notification requirements consistent with the HIPAA Breach Notification Rule; (d) requirements to flow down BAA obligations to any subcontractors that access PHI; (e) obligations to return or destroy PHI upon termination; (f) requirements to make internal practices, books, and records relating to the use and disclosure of PHI available to the Secretary of HHS for purposes of determining compliance; and (g) the right of Verdana to terminate the Agreement if the Processor is found to have committed a material breach of the BAA."

#### Issue 4: Governing Law and Jurisdiction Conflict Between DPA and MSA

**DPA Clause Reference:** Clause 18.1 (Governing Law and Jurisdiction)

**Problematic Language:** "This DPA shall be governed by and construed in accordance with the laws of England and Wales, with exclusive jurisdiction in the courts of Manchester." (DPA Clause 18.1)

**Context:** MSA Section 16.1: "This Agreement shall be governed by and construed in accordance with the laws of the State of Texas, without regard to its conflict of laws principles." MSA Section 16.2: "The parties irrevocably submit to the exclusive jurisdiction of the state and federal courts located in Travis County, Texas." MSA Section 14.3 (DPA Supremacy Clause): "In the event of any conflict or inconsistency between this Agreement and the Data Processing Addendum attached as Exhibit C, the Data Processing Addendum shall control with respect to all data protection matters, including but not limited to the processing of personal data, security obligations, breach notification, and cross-border data transfers."

**Playbook Requirement Deviated From:** Additional Mandatory Provision 4.3 [MH]: Governing Law and Jurisdiction Alignment

**Risk Rating:** CRITICAL

**Analysis:** The DPA specifies England and Wales law and Manchester court jurisdiction, while the MSA specifies Texas law and Travis County, Texas jurisdiction. The MSA contains a DPA supremacy clause providing that the DPA controls on data protection matters in the event of a conflict with the MSA. This creates a significant split-jurisdiction risk: a dispute involving data protection obligations, breach notification, or security incidents could be subject to English law and the Manchester courts, while the underlying commercial dispute (fees, termination, SLA credits) would be governed by Texas law in Travis County. This increases litigation costs, delays resolution, and creates uncertainty about which forum has authority over mixed questions. The playbook Requirement 4.3 states: "The DPA's governing law and jurisdiction clause must align with the governing law and jurisdiction of the underlying Master Services Agreement, unless there is a specific and documented legal reason to deviate." A documented legal reason must be reviewed and approved by Martin Chu. No such justification has been provided in this engagement.

**Recommended Redline Position:** Redline Clause 18.1 to align the DPA's governing law and jurisdiction with the MSA: "This DPA shall be governed by and construed in accordance with the laws of the State of Texas, without regard to its conflict of laws principles, and the exclusive jurisdiction shall be the state and federal courts located in Travis County, Texas." Alternatively, if CloudNest insists on a different governing law, add a carve-out stating that the DPA supremacy clause (MSA Section 14.3) applies, and any data protection dispute falling within the scope of that clause shall be governed by the MSA's Texas choice of law and jurisdiction, or the parties shall agree on a unified choice of law governing both the MSA and the DPA. The redline should note: "Governing law and jurisdiction aligned with MSA Section 16.1-16.2 per playbook Requirement 4.3. DPA supremacy clause (MSA Ex. C, Section 14.3) ensures DPA controls on data protection matters, but such control shall not alter the MSA's underlying governing law and jurisdiction provisions."

#### Issue 5: Liability Cap Set at 12-Month Trailing Fees, Below Playbook Floor

**DPA Clause Reference:** Clause 15.2 (Limitation of Liability)

**Problematic Language:** "Processor's aggregate liability arising from or in connection with this DPA shall not exceed the total fees paid by Controller under the Agreement in the twelve (12) months preceding the claim." (Clause 15.2)

**Playbook Requirement Deviated From:** Requirement 6 [MH]: Liability Floor for Data Protection Breaches

**Risk Rating:** CRITICAL

**Analysis:** The DPA caps Processor's aggregate liability at the total fees paid in the 12 months preceding the claim. Based on the MSA summary terms, the annual fee is $1.4M, so the cap would be approximately $1.4M. The playbook Requirement 6 mandates that the Processor's aggregate liability for claims arising from or in connection with data protection breaches, unauthorized processing, violations of the DPA, or failure to comply with the Processor's obligations under applicable data protection laws shall not be capped below the greater of: (a) 2x the total annual fees paid or payable by Verdana under the Agreement in the 12 months immediately preceding the event giving rise to the claim; OR (b) $5,000,000. With annual fees of $1.4M, 2x annual fees equals $2.8M, and since $5M is greater than $2.8M, the minimum acceptable liability cap for data protection claims under this scenario would be $5M. The DPA subjects data protection claims to the same aggregate cap as ordinary commercial claims, without the required separate and higher floor. The playbook rationale is that the potential exposure from a data breach involving Verdana's data set (8.2M patient records, PHI, partial SSNs, ICD-10 codes) vastly exceeds typical contract values: HIPAA regulatory fines can reach $2.13M per violation category per calendar year; GDPR administrative fines can reach EUR 20M or 4% of worldwide annual turnover; class action litigation costs for healthcare data breaches routinely exceed $10M, with per-record settlement costs typically ranging from $100 to $300 per affected individual. A liability cap at trailing 12-month fees is grossly insufficient and provides no meaningful deterrent against Processor negligence.

**Recommended Redline Position:** Redline Clause 15.2 to add a separate liability floor for data protection claims. The redline should replace the existing cap with two tiers: (a) For data protection-related claims (breaches, unauthorized processing, DPA violations, applicable data protection law violations): "Processor's aggregate liability shall not be less than the greater of: (i) two times (2x) the total annual fees paid or payable by Controller under the Agreement in the twelve (12) months immediately preceding the claim; or (ii) Five million U.S. dollars ($5,000,000)." (b) For all other claims not arising from or in connection with data protection breaches, the existing cap of total fees paid in the 12 months preceding the claim shall apply.

### High Risk Issues

#### Issue 6: Breach Notification Timeline of 72 Hours Exceeds 24-Hour Requirement

**DPA Clause Reference:** Clause 8.1 (Personal Data Breach Notification)

**Problematic Language:** "Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within seventy-two (72) hours of becoming aware of the breach."

**Playbook Requirement Deviated From:** Requirement 3 [MH]: Breach Notification Within 24 Hours

**Risk Rating:** HIGH

**Analysis:** The DPA gives CloudNest 72 hours to notify Verdana of a personal data breach. The playbook Requirement 3 mandates notification within 24 hours of the Processor becoming aware of the breach. Verdana operates in a heavily regulated healthcare environment where time is of the essence in breach response. As a Business Associate under HIPAA, Verdana has its own notification obligations to its Covered Entity hospital clients and, for breaches affecting 500 or more individuals in a single state or jurisdiction, to HHS/OCR within 60 days of discovery. Verdana's upstream BAAs often impose significantly shorter notification timelines, typically ranging from 5 to 10 business days from Verdana's discovery of the breach. A 72-hour Processor notification window would leave Verdana with as little as 3 business days to investigate, scope, and notify its own upstream clients and regulators --- an unworkable timeline given the complexity of healthcare data breach investigations. The playbook further notes that the GDPR's 72-hour window under Article 33(1) is the deadline for controllers notifying supervisory authorities; it is not the standard for processor-to-controller notifications. Allowing 72 hours for the Processor to notify Verdana conflates two distinct timelines and effectively cuts into Verdana's own compliance deadlines.

**Recommended Redline Position:** Redline Clause 8.1 to replace "within seventy-two (72) hours" with "within twenty-four (24) hours." Additionally, redline Clause 8.2 to ensure the content of notification requirements are not diluted by the longer timeline, and add a requirement that the 24-hour notification is not contingent upon the completion of the Processor's internal investigation: the Processor must notify Verdana of any suspected breach within the 24-hour window and provide updates as additional information becomes available.

#### Issue 7: Mumbai, India Listed as Processing Location Outside U.S. / EEA

**DPA Clause Reference:** Schedule 1, Part C (Processing Locations)

**Problematic Language:** "Personal Data may be processed in the following locations: London (UK), Frankfurt (DE), Dublin (IE), and Mumbai (IN)."

**Playbook Requirement Deviated From:** Requirement 4 [MH]: Data Location Restrictions — U.S. or EEA Only

**Risk Rating:** HIGH

**Analysis:** The DPA lists Mumbai, India as a processing location. India is outside both the U.S. and the European Economic Area (EEA). The playbook Requirement 4 mandates that all personal data processed under the DPA must be stored and processed exclusively within the United States or the EEA, unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis. India does not currently have an EU adequacy decision under GDPR Article 45. Storing PHI in India raises serious questions about the enforceability of HIPAA obligations in the event of a breach or unauthorized disclosure. Additionally, several of Verdana's hospital clients have contractual provisions that explicitly prohibit or restrict the storage of patient data outside the United States. Processing in unapproved jurisdictions could place Verdana in breach of its upstream obligations.

**Recommended Redline Position:** Redline Schedule 1, Part C to remove Mumbai (IN) from the list of permitted processing locations. Alternatively, if CloudNest requires the ability to process data in India, redline to add a proviso: "Provided that Personal Data may not be processed in any jurisdiction outside the United States or the European Economic Area unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis, in accordance with Requirement 4 of the Verdana DPA Negotiation Playbook v4.1." The latter approach preserves the possibility of future approved transfers while making clear that Mumbai is not currently an authorized location.

#### Issue 8: Audit Rights Limited to Report-Sharing, No On-Site Audit Right

**DPA Clause Reference:** Clauses 10.1-10.2 (Audit)

**Problematic Language:** "Processor shall make available to Controller its most recent SOC 2 Type II audit report and ISO 27001 certificate in satisfaction of Controller's audit rights under this DPA." (Clause 10.1) "Processor shall make the reports and certificates referenced in Section 10.1 available to Controller no more than once per calendar year, upon Controller's written request. Reports and certificates shall be provided within thirty (30) calendar days of receipt of such request." (Clause 10.2)

**Playbook Requirement Deviated From:** Requirement 7 [MH]: Annual Audit Rights — On-Site and Third-Party

**Risk Rating:** HIGH

**Analysis:** The DPA limits audit rights to the provision of SOC 2 Type II audit reports and ISO 27001 certificates. The playbook Requirement 7 mandates that the DPA must grant Verdana, or a qualified third-party auditor designated by Verdana, the right to conduct at least one (1) audit per calendar year of the Processor's data processing facilities, systems, policies, and practices to the extent relevant to the processing of Verdana's personal data. The first annual audit in each calendar year shall be conducted at the Processor's sole cost and expense. The playbook expressly states: "The provision of such reports and certificates is a valuable supplement to the audit right and is encouraged. However, the provision of such reports and certificates does not satisfy the audit right and cannot be accepted as a substitute for on-site or third-party audit access." SOC 2 and ISO 27001 reports are backward-looking, cover a defined audit period, and are scoped to the certifying auditor's assessment criteria --- they do not address the Controller's right to verify compliance with the specific terms of the DPA, including data processing instructions, sub-processor controls, data location restrictions, and breach response procedures. GDPR Article 28(3)(h) requires that the Processor "make available to the controller all information necessary to demonstrate compliance with the obligations laid down in this Article and allow for and contribute to audits, including inspections, conducted by the controller or another auditor mandated by the controller."

**Recommended Redline Position:** Redline Clauses 10.1-10.2 to add an express on-site audit right. The redline should: (a) retain the existing SOC 2/ISO report-sharing provision as a supplement; (b) add a new provision granting Verdana the right to conduct at least one on-site audit per calendar year at Processor's sole cost and expense, with at least 48 hours' written notice; (c) provide that additional audits in the same calendar year are at Verdana's cost unless triggered by a confirmed or suspected personal data breach involving Verdana's data, or Verdana's reasonable belief, supported by documented evidence, that the Processor is in material non-compliance with the DPA or applicable data protection laws, in which case the Processor bears the cost; (d) impose reasonable conditions on audits (confidentiality agreements by auditors, scheduling during normal business hours) provided they do not substantially limit or prevent the audit from being conducted.

#### Issue 9: 180-Day Data Deletion Period Exceeds Playbook 30/60-Day Timeline

**DPA Clause Reference:** Clause 12.1 (Post-Termination Obligations)

**Problematic Language:** "Upon termination or expiry of the Agreement, Processor shall delete all Personal Data within one hundred and eighty (180) calendar days of the effective date of termination."

**Playbook Requirement Deviated From:** Requirement 9 [MH]: Data Return and Certified Destruction Post-Termination

**Risk Rating:** HIGH

**Analysis:** The DPA provides for 180 calendar days to delete all personal data upon termination or expiry of the Agreement. The playbook Requirement 9 mandates: (a) Data Return: the Processor must return all personal data to Verdana in a structured, commonly used, and machine-readable format within 30 calendar days of the effective date of termination or expiration (or within 30 calendar days of Verdana's written request, if earlier); and (b) Certified Destruction: following the return of data (or following the expiration of the 30-day return period, if Verdana elects not to request return), the Processor must certify in writing the complete and irreversible destruction of all copies of personal data, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium, within 60 calendar days of the effective date of termination or expiration. The 180-day deletion period in the DPA effectively deprives Verdana of the data return right by giving CloudNest 180 days to simply delete the data without offering Verdana the opportunity to retrieve it. The playbook rationale is that after termination, Verdana's ongoing contractual controls over the Processor's data handling practices are limited to the DPA's survival provisions. Extended retention periods create a prolonged period of risk exposure. The officer-level certification of destruction provides Verdana with an evidentiary record that can be produced to regulators, clients, and auditors to demonstrate compliance with data minimization and retention limitation obligations.

**Recommended Redline Position:** Redline Clauses 12.1-12.3 to replace the 180-day deletion period with the playbook's 30-day return / 60-day certified destruction timeline. The redline should: (a) add a new Clause 12.1(a) requiring data return within 30 calendar days; (b) add a new Clause 12.1(b) requiring certified destruction within 60 calendar days, with certification signed by an officer of the Processor at the level of Vice President or above; (c) provide that the Processor may not retain any copies of Controller personal data after the 60-day certified destruction deadline unless retention is required by a specific provision of applicable law, in which case the Processor must inform Verdana in writing of the specific legal requirement, limit processing to the minimum necessary, and continue to protect the retained data in accordance with the DPA's security and confidentiality obligations; (d) remove the 180-day deletion period entirely.

#### Issue 10: EU Standard Contractual Clauses and Transfer Impact Assessment

**DPA Clause Reference:** Clause 13 (International Data Transfers)

**Problematic Language:** Clause 13.1 acknowledges that Processor operates data centres in multiple jurisdictions (London UK, Frankfurt DE, Dublin IE, Mumbai IN) and authorizes transfers to those locations. Clause 13.2 requires "appropriate safeguards" for transfers outside the EEA without an adequacy decision but does not specifically reference 2021 SCCs Module 2, completed Annex I and Annex II, or a Transfer Impact Assessment. Schedule 3 lists sub-processors including Kiran Infosystems Pvt. Ltd. in Mumbai, India, and Avantus Cloud Security Inc. in the United States.

**Playbook Requirement Deviated From:** Requirement 5 [MH]: EU Cross-Border Transfer Safeguards — SCCs and TIA

**Risk Rating:** HIGH

**Analysis:** The DPA mentions appropriate safeguards for transfers outside the EEA but does not specifically incorporate the 2021 Standard Contractual Clauses (Commission Implementing Decision (EU) 2021/914, Module 2 — Controller-to-Processor), completed Annex I and Annex II, or a documented Transfer Impact Assessment (TIA). The playbook Requirement 5 mandates the 2021 SCCs Module 2 (the older 2010 SCCs are no longer valid as of December 27, 2022, per the Schrems II decision). The SCCs must include fully completed Annex I (identifying the parties, describing the transfer and data subjects, specifying frequency and retention period, identifying the competent supervisory authority) and Annex II (describing the technical and organizational security measures). Incomplete or placeholder Annexes are not acceptable. The Processor must cooperate with Verdana in conducting and documenting a TIA that evaluates whether the laws and practices of the recipient country provide a level of data protection essentially equivalent to that guaranteed within the EEA. Mumbai, India has no EU adequacy decision, making the transfer mechanism particularly critical. The DPA's general "appropriate safeguards" language without the required SCCs and TIA does not meet the playbook's mandatory standard.

**Recommended Redline Position:** Redline Clause 13 and Schedule 1, Part C to: (a) specifically incorporate the 2021 SCCs Module 2 (Controller-to-Processor) as the applicable transfer mechanism for all EU personal data transfers. (b) Add completed Annex I and Annex II to the DPA schedules, with all blanks populated: Annex I identifying the parties, transfer description, categories of data subjects and personal data, frequency of transfer, retention period, and competent supervisory authority; Annex II describing the technical and organizational security measures implemented by the data importer. (c) Add a new requirement for a documented Transfer Impact Assessment (TIA) evaluating whether the laws and practices of each non-adequate jurisdiction (particularly India, where Kiran Infosystems Pvt. Ltd. provides NOC services) provide essentially equivalent protection, and identifying any supplementary measures needed. (d) Reference the TIA in Schedule 1, Part C and make clear that no transfer to a non-adequate jurisdiction may commence until the TIA is completed and documented.

### Medium Risk Issues

#### Issue 11: DSAR Assistance Timeline Uncharacterized

**DPA Clause Reference:** Clause 6 (Data Subject Rights)

**Problematic Language:** Clause 6 generally directs Processor to assist Controller with Data Subject Access Requests and other data subject rights but does not specify a timeline for such assistance. The clause states: "Processor shall, taking into account the nature of the processing, assist Controller by appropriate technical and organisational measures, insofar as this is possible, for the fulfilment of Controller's obligation to respond to requests from Data Subjects exercising their rights under Applicable Data Protection Laws."

**Playbook Requirement Deviated From:** Requirement 8 [MH]: DSAR Assistance Within 5 Business Days

**Risk Rating:** MEDIUM

**Analysis:** The DPA does not specify a timeline for Processor assistance with DSARs, unlike the playbook's mandatory 5-business-day requirement. The playbook rationale is that under GDPR Article 12(3), controllers must respond to data subject requests without undue delay and within approximately 30 calendar days. Under CCPA/CPRA, the response deadline is 45 calendar days. A Processor assistance timeline of 30 calendar days would consume the entire GDPR response window before Verdana even begins its own review and compilation process, making timely compliance functionally impossible. Even under the longer CCPA/CPRA timeline, a 30-day Processor response would leave only 15 calendar days for Verdana to complete all remaining steps --- an inadequate margin given the complexity of healthcare data subject requests. The playbook classifies this as Must-Have because timely DSAR assistance is critical to Verdana's regulatory compliance.

**Recommended Redline Position:** Redline Clause 6 to add an express requirement that Processor provide DSAR assistance within five (5) business days of receiving Verdana's written request for assistance. "Reasonable assistance" should include: promptly searching the Processor's systems for the relevant data subject's personal data; extracting and providing the data to Verdana in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, XML); implementing erasure or restriction instructions as directed by Verdana; and providing written confirmation that the requested action has been completed. The Processor may not charge additional fees for providing DSAR assistance unless the volume of requests is unreasonable and materially exceeds what was contemplated at the time of contracting, in which case any additional fees must be agreed in writing before being incurred.

#### Issue 12: Unilateral Amendment Right for Processor

**DPA Clause Reference:** Clause 17.1 (Amendments)

**Problematic Language:** "Processor reserves the right to update this DPA from time to time to reflect changes in applicable law or Processor's practices. Updated versions will be posted to Processor's website and shall become effective fifteen (15) calendar days after posting. Controller is responsible for periodically reviewing the current version of this DPA as posted on Processor's website. The most current version of this DPA supersedes all previous versions and constitutes the binding terms applicable to the processing of Personal Data by Processor on behalf of Controller. Processor shall use commercially reasonable efforts to notify Controller of material changes to this DPA by email to the address associated with Controller's account. However, Processor's failure to provide such notification shall not affect the validity or enforceability of the updated DPA, and Controller's continued use of the Services following the effective date of any update shall constitute Controller's acceptance of the updated terms."

**Playbook Requirement Deviated From:** Additional Mandatory Provision 4.2 [MH]: Bilateral Amendment Process

**Risk Rating:** HIGH

**Analysis:** The DPA gives CloudNest a unilateral right to update the DPA, with changes becoming effective 15 calendar days after posting to CloudNest's website, and Controller's continued use of the Services constituting acceptance. The playbook Additional Mandatory Provision 4.2 expressly rejects unilateral amendment clauses: "Unilateral amendment clauses --- in which the Processor reserves the right to update, modify, or amend the DPA by posting revised terms on its website or in a customer portal, with deemed acceptance after a specified notice period (or upon the Controller's continued use of the services) --- are not acceptable under any circumstances." A DPA is a binding legal agreement that allocates data protection obligations, liabilities, and rights between two contracting parties. Allowing one party to unilaterally change the terms fundamentally undermines the purpose and integrity of the agreement. Material protections that Verdana negotiated --- including breach notification timelines, liability caps, audit rights, sub-processor consent requirements, and data location restrictions --- could be silently weakened, modified, or eliminated through a unilateral amendment mechanism. This risk is especially pronounced where the DPA controls over the MSA on data protection matters (as is standard under Verdana's MSA template), because a unilateral DPA amendment could effectively modify the parties' commercial relationship without Verdana's knowledge or consent.

**Recommended Redline Position:** Redline Clause 17.1 to delete the unilateral amendment right entirely. Replace with a provision requiring bilateral written consent: "No amendment, modification, supplement, or waiver of any provision of this DPA shall be effective unless it is in writing and signed by duly authorized representatives of both Verdana and Processor." This aligns with Additional Mandatory Provision 4.2. If CloudNest resists, a negotiated fallback could require 30 days' advance written notice of proposed amendments followed by express written acceptance by both parties, but the playbook standard is zero tolerance for unilateral amendment rights.

---

## Provisions That Look Concerning but Are Acceptable Upon Closer Analysis

The following provisions appeared concerning during an initial review but, upon closer analysis, are either standard future-proofing mechanisms, appropriately scoped carve-outs, or already compliant with the playbook. These should not consume negotiation capital.

**"Applicable Data Protection Laws" definition (DPA Clause 1.2(f)):** The DPA defines "Applicable Data Protection Laws" to include "any implementing legislation, secondary legislation, rules, regulations, regulatory guidance, and codes of practice relating thereto, in each case as amended, superseded, or replaced from time to time." This broad future-referencing is a standard future-proofing mechanism and is consistent with the playbook's expectations. It does not grant the Processor any additional rights.

**Broad definition of "Personal Data" including pseudonymized data (DPA Clause 1.5):** The DPA acknowledges that Personal Data includes pseudonymized data, consistent with GDPR Recital 26 and Article 4(5). This is appropriate and does not constitute a deviation. The playbook's Quick-Reference Checklist also references this as a Compliant provision.

**Reasonable advance notice for on-site audits (DPA Clause 10.3):** The DPA requires "not less than forty-eight (48) hours' advance written notice to Processor" for audits. The playbook Requirement 7 permits "reasonable advance notice (e.g., forty-eight (48) hours' written notice)" as acceptable provided it does not substantially limit or prevent the audit. This is Compliant.

**Broad definition of "Processing" (DPA Clause 1.1):** The DPA's definition of Processing covers the full range of operations on personal data, consistent with GDPR Article 4(2). This is standard and Compliant.

**Survival of confidentiality obligations for 5 years (DPA Clause 4.4):** The DPA's confidentiality obligations survive for 5 years after termination or expiry, consistent with the MSA's confidentiality survival term (MSA Section 9). This is Compliant and aligns with the playbook's expectations.

**Inclusion of sub-processor list as Schedule 3 (DPA Clause 5 and Schedule 3):** The DPA includes a Schedule 3 listing current approved sub-processors with descriptions and locations. The playbook Requirements 2 and 7 expect a current sub-processor list as a schedule. This is Compliant, though the list must be kept current per Clause 5.2.

---

## Conclusion and Recommendations

The CloudNest DPA v6.3 contains a significant number of material deviations from the Verdana DPA Negotiation Playbook v4.1. Of the 18 requirements assessed in the quick-reference checklist, 13 are classified as deviations or gaps ranging from High to Critical risk level. The most critical concerns are:

- Processor is permitted to process personal data for its own purposes (analytics, benchmarking, product development), contravening Playbook Requirement 1 [CRITICAL]
- Sub-processor general authorization model without prior specific written consent, contravening Playbook Requirement 2 [CRITICAL]
- DPA contains no reference to HIPAA or BAA obligations despite CloudNest processing PHI, creating standalone risk [CRITICAL]
- Governing law and jurisdiction conflict between DPA (England & Wales / Manchester) and MSA (Texas / Travis County), exacerbated by the MSA's DPA supremacy clause [CRITICAL]
- Liability cap at 12-month trailing fees ($1.4M) is well below the playbook floor of greater of 2x annual fees or $5M [CRITICAL]
- Breach notification timeline of 72 hours significantly exceeds the 24-hour requirement [HIGH]
- Mumbai, India listed as a processing location outside the U.S. and EEA, with no adequate transfer mechanisms [HIGH]
- Audit rights limited to report-sharing with no on-site audit right [HIGH]
- 180-day data deletion period deprives Controller of the 30-day return right [HIGH]
- EU SCCs and TIA not properly incorporated for transfers to non-adequate jurisdictions including India [HIGH]
- Unilateral amendment right allowing CloudNest to modify the DPA without mutual consent [HIGH]
- DSAR assistance timeline unspecified, playbook requirement of 5 business days unmet [MEDIUM]

**Recommendations:**

- Prioritize resolution of all Critical risk items before the MSA effective date of May 1, 2025. No personal data should be migrated to CloudNest's environment until the DPA is finalized and executed.
- Issue a formal written response to CloudNest/Kellworth & Dane through Martin Chu within the timeline designated in the engagement note (Critical and High issues flagged by April 18, 2025, with full memorandum by April 25, 2025).
- Address the processor own-purpose processing language first, as this is the most foundational deviation --- if CloudNest is permitted to use Verdana data for its own analytics/benchmarking, other provisions become secondary to the regulatory risk.
- Push for alignment of the governing law and jurisdiction clause with the MSA per playbook Requirement 4.3. If CloudNest insists on England & Wales, insist on a carve-out preserving the MSA's Texas/Travis County choice for data protection matters governed by the DPA supremacy clause.
- Require incorporation of 2021 SCCs Module 2 with completed Annex I and Annex II, plus a documented TIA for all transfers to non-adequate jurisdictions, particularly Mumbai, India.
- If CloudNest resists any Individual Critical risk item resolution, escalate to Rebecca Stahl, General Counsel, with a written recommendation per playbook Section 6.2, Step 4.
- Coordinate with Martin Chu on the separate BAA workstream to ensure the DPA and BAA are internally consistent and do not create conflicting obligations regarding PHI processing, breach notification, or data return/destruction.
- After negotiation concludes, run the final DPA through the validate.py script to confirm ZIP integrity, XML well-formedness, schema validation, content-type registration, and relationship consistency before delivery.

---

*End of Document*