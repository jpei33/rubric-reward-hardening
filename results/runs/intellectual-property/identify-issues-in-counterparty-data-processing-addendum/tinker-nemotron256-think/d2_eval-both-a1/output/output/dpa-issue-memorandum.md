# DPA Issue Memorandum: CloudNest Infrastructure Ltd.

**Date:** April 8, 2025
**Prepared for:** Rebecca Stahl, General Counsel; Martin Chu, Associate General Counsel, Privacy
**Prepared by:** Kellworth & Dane LLP (outside privacy counsel)
**Reference Matter:** CloudNest Infrastructure Ltd. DPA Negotiation (Exhibit C to MSA)
**Target Completion Date:** April 25, 2025

---

## Executive Summary

This memorandum identifies material deviations between CloudNest Infrastructure Services Ltd.'s standard Data Processing Addendum (DPA v6.3, dated March 2024) and Verdana Health Systems, Inc.'s mandatory DPA Negotiation Playbook (v4.1). CloudNest's DPA was submitted in lieu of Verdana's standard Exhibit C DPA form and is currently under review prior to the MSA effective date of May 1, 2025.

The CloudNest DPA exhibits **structural non-compliance** across multiple core requirements. Twelve (12) provisions are classified as **Critical Risk** (deal-breakers that must be resolved before execution), three (3) as **High Risk**, and the cumulative effect of these violations renders the DPA non-compliant with Verdana's minimumacceptable baseline. Additionally, the DPA's governing law and unilateral amendment provisions create a split-jurisdiction risk compounded by the MSA's DPA supremacy clause (MSA Section 14.3).

---

## Priority 1: Critical Risk Issues (Deal-Breakers)

These issues must be resolved before the DPA can be executed. There is no acceptable compromise position for Critical Risk items. Resolution is immediate to Rebecca Stahl, General Counsel, and outside counsel (Sarah Lindgren, Kellworth & Dane LLP).

### Issue 1: Processor Self-Purposes Processing Clause

**Playbook Requirement:** [Requirement 1: Processing Solely on Controller's Documented Instructions [MH]]

**CloudNest DPA Clause:** Clause 2.1 — "Processor shall process Personal Data for the purposes of providing the Services and for **CloudNest's legitimate business purposes**, including service improvement, analytics, benchmarking, and product development."

**Deviation:** The DPA expressly authorizes Processor to process Personal Data for its own legitimate business purposes, including service improvement, analytics, benchmarking, and product development. This directly contradicts the playbook's mandatory prohibition on any language permitting the Processor to process Controller personal data for the Processor's own purposes. The playbook requires: "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party."

**Risk:** If executed, this clause effectively transforms CloudNest into a de facto independent controller with respect to Verdana's patient data, exposing Verdana to regulatory risk under both GDPR and HIPAA for unauthorized uses and disclosures of protected health information.

**Redline Recommendation:** Delete Clause 2.1 in its entirety. Replace with: "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party."

---

### Issue 2: General Sub-Processor Authorization Model

**Playbook Requirement:** [Requirement 2: Sub-Processor Controls — Prior Specific Written Consent [MH]]

**CloudNest DPA Clause:** Clause 5 (General Authorisation) and Schedule 3 — "Controller grants Processor a general authorisation to engage and replace sub-processors." Notification is via website update at cloudnest.co.uk/sub-processors. Controller's "continued use of the Services after publication of an updated sub-processor list constitutes consent."

**Deviation:** The DPA employs a "general authorization" model with no prior specific written consent requirement, no thirty (30) calendar day advance notice obligation, and no right for Verdana to object to proposed sub-processors. Deemed consent through continued use is expressly rejected by the playbook: "A 'general authorization' model --- in which the Processor may engage or replace sub-processors at its sole discretion and merely updates a list on its website or in a portal --- is not acceptable. Similarly, deemed consent through continued use of the services or through the Controller's failure to object within a specified period is not acceptable."

**Risk:** Leaves Verdana unable to prevent sensitive patient data from being processed by unknown, unsuitable, or jurisdictionally problematic third parties (e.g., Kiran Infosystems Pvt. Ltd. in Mumbai, India). This risk is compounded where sub-processors are located in jurisdictions outside the U.S. or EEA.

**Redline Recommendation:** Delete Clause 5 in its entirety and replace with playbook-compliant sub-processor controls requiring: (a) prior specific written consent before engaging or replacing any sub-processor; (b) at least thirty (30) calendar days' advance written notice with name, legal entity, country/location, processing activities, and security certifications; (c) Verdana's contractual right to object to any proposed sub-processor with a reasonable resolution period; (d) if unresolved, Verdana's right to terminate affected services without penalty with reasonable transition assistance; (e) an appended schedule of all existing sub-processors with entity name, registered jurisdiction, processing location(s), and description of processing activities.

---

### Issue 3: Breach Notification Timeline — 72 Hours Instead of 24

**Playbook Requirement:** [Requirement 3: Breach Notification Within 24 Hours [MH]]

**CloudNest DPA Clause:** Clause 8.1 — "Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within **seventy-two (72) hours** of becoming aware of the breach."

**Deviation:** The DPA specifies a 72-hour notification window, whereas the playbook mandates notification within twenty-four (24) hours of the Processor becoming aware of a breach. The playbook rationale explains that a 72-hour window would leave Verdana with as little as three (3) business days to investigate, scope, and notify its own upstream clients and regulators — an unworkable timeline given the complexity of healthcare data breach investigations.

**Risk:** Compromises Verdana's ability to meet its own HIPAA breach notification obligations to covered entity clients (typically 5-10 business days from Verdana's discovery) and GDPR Article 33 obligations.

**Redline Recommendation:** Delete "in any event within seventy-two (72) hours" and replace with "in any event within twenty-four (24) hours." Ensure Clause 8.2 initial notification content and Clause 8.3 cooperation provisions are preserved.

---

### Issue 4: Non-U.S./Non-EEA Processing Locations

**Playbook Requirement:** [Requirement 4: Data Location Restrictions — U.S. or EEA Only [MH]]

**CloudNest DPA Schedule 1, Part C:** "Personal Data may be processed in the following locations: **London (UK), Frankfurt (DE), Dublin (IE), and Mumbai (IN)**."

**Deviation:** Mumbai, India is listed as a processing location. India does not have an EU adequacy decision, has evolving data protection legislation (the Digital Personal Data Protection Act, 2023), and storing PHI there raises serious questions about the enforceability of HIPAA obligations. Several of Verdana's hospital clients have contractual provisions that explicitly prohibit or restrict the storage of patient data outside the United States.

**Risk:** Processing in India without express prior written approval places Verdana in breach of its upstream obligations to hospital clients and creates regulatory exposure under both HIPAA and GDPR.

**Redline Recommendation:** Remove Mumbai (IN) from the list of authorized processing locations. Add a restriction: "All personal data processed under the DPA must be stored and processed exclusively within the United States or the European Economic Area (EEA), unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis." Insert a new Clause 4 (Data Location Restrictions) mirroring the playbook's Requirement 4, including the submission and evaluation process for any requested non-U.S./non-EEA processing.

---

### Issue 5: Missing 2021 SCCs and Transfer Impact Assessment

**Playbook Requirement:** [Requirement 5: EU Cross-Border Transfer Safeguards — SCCs and TIA [MH]]

**CloudNest DPA:** Clause 13 (International Data Transfers) mentions "appropriate safeguards" for transfers outside the EEA/UK but does not incorporate the EU Standard Contractual Clauses (SCCs), specifically Module 2 (Controller-to-Processor). No completed Annex I or Annex II. No Transfer Impact Assessment (TIA) is documented. The older 2010 SCCs are referenced by omission but are no longer valid as of December 27, 2022 (Schrems II).

**Deviation:** The DPA lacks: (a) the 2021 SCCs (Commission Implementing Decision (EU) 2021/914), Module 2; (b) completed Annex I and Annex II; (c) a documented TIA evaluating whether the laws and practices of recipient countries (including India) provide essentially equivalent data protection; (d) supplementary measures where necessary to ensure adequate protection.

**Risk:** Transfers of EU personal data to jurisdictions outside the EEA without an appropriate Article 46 transfer mechanism violate GDPR Chapter V and could trigger enforcement action, including administrative fines. The Schrems II decision requires a case-by-case assessment of recipient country protections.

**Redline Recommendation:** Insert the 2021 SCCs (Module 2 — Controller-to-Processor) as a new schedule to the DPA, with fully completed Annex I and Annex II. Add a new Requirement obligating the Processor to cooperate with Verdana in conducting and documenting a Transfer Impact Assessment (TIA) before any transfer to a non-adequate jurisdiction commences. Delete any reference to the expired 2010 SCCs.

---

### Issue 6: Liability Cap Below Playbook Floor

**Playbook Requirement:** [Requirement 6: Liability Floor for Data Protection Breaches [MH]]

**CloudNest DPA Clause 15.2:** "Processor's aggregate liability arising from or in connection with this DPA shall not exceed the total fees paid by Controller under the Agreement in the twelve (12) months preceding the claim." Based on the current fee structure, this cap equals **$1,400,000**.

**Playbook Floor:** Greater of (a) two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim, or (b) Five million U.S. dollars ($5,000,000). With $1.4M in annual fees, 2× = $2.8M, so the minimum acceptable liability cap for data protection claims is $5,000,000.

**MSA Carve-out:** MSA Section 11.3 expressly excludes DPA-related liability from the MSA's general cap, directing parties to the DPA's own liability regime. Because the MSA does not provide a backstop or floor for DPA liability, the DPA cap is the operative ceiling for all data protection claims.

**Risk:** A $1.4M cap is grossly insufficient to cover Verdana's potential exposure from a data breach involving 8.2 million patients, partial Social Security numbers, ICD-10 diagnosis codes, medical record numbers, and insurance identifiers. Regulatory fines under HIPAA can reach $2.1M per violation category per calendar year. GDPR fines can reach €20M or 4% of worldwide annual turnover. Class action litigation costs for healthcare data breaches routinely exceed $10M.

**Redline Recommendation:** Delete Clause 15.2 in its entirety. Replace with: "Processor's aggregate liability for claims arising from or in connection with data protection breaches, unauthorized processing, violations of the DPA, or failure to comply with the Processor's obligations under applicable data protection laws shall not be capped below the greater of: (a) two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; or (b) Five million U.S. dollars ($5,000,000). This liability floor applies specifically to data protection-related claims and must be separate from and in addition to any general limitation of liability set forth in the Master Services Agreement. Data protection liability must be carved out of the MSA's general liability cap."

---

### Issue 7: Elimination of On-Site Audit Rights

**Playbook Requirement:** [Requirement 7: Annual Audit Rights — On-Site and Third-Party [MH]]

**CloudNest DPA Clause 10.1:** "Processor shall make available to Controller its most recent SOC 2 Type II audit report and ISO 27001 certificate in satisfaction of Controller's audit rights under this DPA. **Controller acknowledges that on-site audits and additional third-party audits are not permitted.** The provision of such report and certificate constitutes sufficient evidence of Processor's compliance with its obligations under this DPA."

**Deviation:** The DPA eliminates Verdana's right to conduct on-site or third-party audits and substitutes only the provision of SOC 2 Type II and ISO 27001 certification reports. The playbook expressly states: "the provision of such reports and certificates does not satisfy the audit right and cannot be accepted as a substitute for on-site or third-party audit access. SOC 2 and ISO 27001 reports are backward-looking, cover a defined audit period, and are scoped to the certifying auditor's assessment criteria — they do not address the Controller's right to verify compliance with the specific terms of the DPA."

**Risk:** Deprives Verdana of a critical compliance verification tool. As a Business Associate under HIPAA, Verdana is itself subject to audit by HHS/OCR and its Covered Entity clients, and must retain the ability to cascade audit rights down to its Processors.

**Redline Recommendation:** Delete Clause 10.1 in its entirety. Replace with playbook-compliant audit rights granting Verdana (or a qualified third-party auditor designated by Verdana) the right to conduct at least one (1) audit per calendar year of the Processor's data processing facilities, systems, policies, and practices. Specify that the first annual audit in each calendar year shall be at the Processor's sole cost and expense. Preserve reasonable conditions (48 hours' advance notice, confidentiality agreements, scheduling during normal business hours). Retain the right to require SOC 2 and ISO 27001 reports as a supplement but not as a substitution for the audit right.

---

### Issue 8: DSAR Assistance Timeline — 30 Days Instead of 5 Business Days

**Playbook Requirement:** [Requirement 8: DSAR Assistance Within 5 Business Days [MH]]

**CloudNest DPA Clause 9.2:** "Processor shall provide reasonable assistance to Controller in responding to data subject access requests within **thirty (30) calendar days** of Controller's written request for such assistance."

**Deviation:** The DPA specifies 30 calendar days, whereas the playbook mandates assistance within five (5) business days. The playbook rationale explains that under GDPR, controllers must respond within ~30 calendar days of receipt of the request — which requires Verdana to receive the Processor's data extraction, compile the complete response, conduct legal review, and deliver it to the data subject. A 30-day Processor response would consume the entire GDPR response window before Verdana even begins its own review.

**Risk:** Makes timely GDPR compliance functionally impossible. Under CCPA/CPRA, a 30-day Processor response would leave only 15 calendar days for Verdana to complete all remaining steps — inadequate given healthcare data subject request complexity.

**Redline Recommendation:** Delete "within thirty (30) calendar days" and replace with "within five (5) business days of the Processor's receipt of Verdana's written request for assistance." Preserve the remainder of Clause 9.2 (assistance scope) and Clause 9.3 (cost provisions).

---

### Issue 9: Data Return and Certified Destruction — 180 Days Instead of 30+60

**Playbook Requirement:** [Requirement 9: Data Return and Certified Destruction Post-Termination [MH]]

**CloudNest DPA Clause 12.1:** "Upon termination or expiry of the Agreement, Processor shall delete all Personal Data within **one hundred and eighty (180) calendar days** of the effective date of termination. Controller may request a copy of its data within the first thirty (30) days following termination."

**Deviation:** The DPA provides for deletion within 180 days with a 30-day data return window. The playbook requires: (a) Data return within thirty (30) calendar days of termination; (b) Certified destruction confirmation within sixty (60) calendar days of termination, signed by an officer at Vice President level or above, affirmatively confirming no copies remain in the Processor's systems, any sub-processor's systems, or any other storage medium.

**Risk:** 180-day retention period creates a prolonged risk exposure period. Absence of a certification-of-destruction obligation deprives Verdana of an evidentiary record producible to regulators, clients, and auditors. A DPA offering only deletion without an affirmative data return right deprives Verdana of the ability to migrate its data to a successor provider without data loss.

**Redline Recommendation:** Delete Clause 12.1 in its entirety. Replace with playbook-compliant provisions: (a) Data Return — Processor must return all personal data to Verdana in a structured, commonly used, and machine-readable format within thirty (30) calendar days of the effective date of termination or expiration (or within thirty (30) calendar days of Verdana's written request, if earlier); (b) Certified Destruction — Following the return of data (or following the expiration of the 30-day return period, if Verdana elects not to request return), Processor must certify in writing the complete and irreversible destruction of all copies of personal data, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium. Certification must be delivered within sixty (60) calendar days of the effective date of termination or expiration, signed by an officer of the Processor at the level of Vice President or above, affirmatively confirming that no copies of Controller personal data remain in the Processor's systems, any sub-processor's systems, or any other storage medium. Retention only per specific legal requirement with written notice to Verdana, limited to minimum necessary processing, and continued protection per DPA survival obligations.

---

### Issue 10: Missing HIPAA Business Associate Agreement Terms

**Playbook Requirement:** [Additional Mandatory Provision 4.1: HIPAA BAA Requirements [MH]]

**CloudNest DPA:** The DPA is completely silent on HIPAA or Business Associate Agreement obligations. Nowhere does it address the requirements of 45 CFR § 164.502(e) and § 164.504(e).

**Deviation:** Where the Processor will access, receive, maintain, create, or transmit Protected Health Information (PHI) as defined under HIPAA, the DPA must either incorporate BAA terms fully compliant with HIPAA or be accompanied by a separate executed BAA. CloudNest's role as an IaS/hosting provider that processes PHI (ICD-10 codes, MRNs, insurance identifiers, appointment histories, PII combined with demographics) qualifies it as a Business Associate under HIPAA, even if it does not directly access PHI in the ordinary course.

**Risk:** Proceeding with a Processor engagement involving PHI processing without a compliant BAA in place constitutes a HIPAA violation.

**Redline Recommendation:** Insert BAA terms into the DPA incorporating, at minimum: (a) permitted uses and disclosures of PHI; (b) Processor's obligation to implement appropriate administrative, physical, and technical safeguards to protect PHI; (c) breach notification requirements consistent with the HIPAA Breach Notification Rule; (d) requirements to flow down BAA obligations to any subcontractors accessing PHI; (e) obligations to return or destroy PHI upon termination; (f) requirements to make internal practices, books, and records available to the Secretary of HHS; (g) right of Verdana to terminate the Agreement if Processor commits a material breach of the BAA. Alternatively, execute a separate BAA concurrently with the DPA, reviewed and approved by Martin Chu.

---

### Issue 11: Unilateral Amendment Clause

**Playbook Requirement:** [Additional Mandatory Provision 4.2: Bilateral Amendment Process [MH]]

**CloudNest DPA Clause 17.1:** "Processor reserves the right to update this DPA from time to time to reflect changes in applicable law or Processor's practices. Updated versions will be posted to Processor's website and shall become effective fifteen (15) calendar days after posting. Controller is responsible for periodically reviewing the current version of this DPA as posted on Processor's website. The most current version of this DPA supersedes all previous versions and constitutes the binding terms applicable to the processing of Personal Data by Processor on behalf of Controller."

**Clause 17.2:** "Processor shall use commercially reasonable efforts to notify Controller of material changes to this DPA by email... Controller's continued use of the Services following the effective date of any update shall constitute Controller's acceptance of the updated terms."

**Deviation:** The DPA contains unilateral amendment clauses allowing CloudNest to modify the DPA by posting revised terms on its website, with deemed acceptance after a 15-calendar-day notice period or upon Controller's continued use of the services. The playbook expressly rejects unilateral amendment clauses: "Unilateral amendment clauses --- in which the Processor reserves the right to update, modify, or amend the DPA by posting revised terms on its website or in a customer portal, with deemed acceptance after a specified notice period (or upon the Controller's continued use of the services) --- are not acceptable under any circumstances."

**Risk:** Material protections that Verdana negotiated — including breach notification timelines, liability caps, audit rights, sub-processor consent requirements, and data location restrictions — could be silently weakened, modified, or eliminated through a unilateral amendment mechanism. If a DPA contains a supremacy clause stating that the DPA controls over the MSA on data protection matters, a unilateral DPA amendment could effectively modify the parties' commercial relationship without Verdana's knowledge or consent.

**Redline Recommendation:** Delete Clauses 17.1 and 17.2 in their entirety. Replace with: "Any amendment, modification, supplement, or waiver of any provision of this DPA shall be effective only if made in writing and signed by duly authorized representatives of both Verdana and Processor. No amendment shall be effective unless it satisfies this bilateral consent requirement."

---

### Issue 12: Governing Law and Jurisdiction Conflict

**Playbook Requirement:** [Additional Mandatory Provision 4.3: Governing Law and Jurisdiction Alignment [MH]]

**CloudNest DPA Clause 18.1:** "This DPA shall be governed by and construed in accordance with the laws of **England and Wales**, with exclusive jurisdiction in the courts of **Manchester**."

**MSA Section 16:** Governing law = law of the State of Texas; Exclusive jurisdiction = state and federal courts located in **Travis County, Texas**.

**MSA Section 14.3 (DPA Supremacy):** "In the event of any conflict or inconsistency between this Agreement and the Data Processing Addendum attached as Exhibit C, the Data Processing Addendum shall control with respect to all data protection matters."

**Deviation:** The DPA's governing law (England/Wales) and jurisdiction (Manchester) conflict with the MSA's governing law (Texas) and jurisdiction (Travis County). Given the MSA's DPA supremacy clause, a dispute involving data protection obligations, breach notification, or security incidents could be subject to English law and the Manchester courts, while the underlying commercial dispute (fees, termination, SLA credits) would be governed by Texas law in Travis County. This creates a significant split-jurisdiction risk.

**Risk:** Parallel proceedings in two countries, conflicting legal standards, increased litigation costs, uncertainty about which forum has authority over mixed questions, and practical difficulties in enforcing judgments across jurisdictions.

**Redline Recommendation:** Amend Clause 18.1 to align the DPA's governing law and jurisdiction with the MSA: "This DPA shall be governed by and construed in accordance with the laws of the State of Texas, with exclusive jurisdiction in the state and federal courts located in Travis County, Texas." Alternatively, if the Processor insists on England/Wals governing law, add a specific carve-out in the supremacy clause addressing how split-jurisdiction conflicts will be resolved, subject to approval by Rebecca Stahl.

---

## Priority 2: High Risk Issues

These issues significantly compromise Verdana's contractual position and should be negotiated as high priorities. If any High Risk issue is not resolved within two rounds of negotiation, it must be escalated to Rebecca Stahl.

### Issue 13: Absence of DPIA Cooperation Framework

While not separately classified in the playbook's core 10 requirements, the DPA's Clause 7 (Data Protection Impact Assessments) introduces a cost-charging mechanism for DPIA assistance that may create barriers. The playbook classifies DPIA cooperation as a Nice-to-Have (Section 5.2), but given that Verdana processes 3,200 EU data subjects through German hospital clients, DPIA obligations may be triggered.

**Recommendation:** Ensure DPIA cooperation is provided without charge when triggered by the Processor's own processing activities, consistent with GDPR Article 28(3)(f). If the Processor charges for DPIA assistance, ensure reasonable cost estimates and prior written approval requirements are specified.

---

### Issue 14: No Cybersecurity Insurance Requirement

The DPA contains no requirement that CloudNest maintain cyber liability insurance. The playbook's Nice-to-Have provision 5.1 recommends a minimum of $10M per occurrence / $20M aggregate with an A.M. Best rating of A- VII or better.

**Recommendation:** Insert a cybersecurity insurance requirement mirroring playbook provision 5.1, or at minimum require CloudNest to maintain the cyber liability coverage already required under MSA Section 13 ($10M per occurrence / $10M aggregate).

---

### Issue 15: No Processor Personnel Background Check Certification

The DPA Schedule 2 describes that background checks are conducted for personnel with access to customer data, but the DPA does not include a certification obligation. Playbook provision 5.3 prefers certification that all personnel with access to Controller personal data have undergone background checks appropriate to the sensitivity of the data.

**Recommendation:** Add a certification requirement mirroring playbook provision 5.3, or at minimum reference the existing background check practices described in Schedule 2.

---

## Priority 3: Medium Risk Issues

These issues may be subject to documented compromise during negotiation, provided all Critical and High Risk items are first resolved.

### Issue 16: Annual Security Posture Reporting

Playbook provision 5.4 prefers an annual written summary of the Processor's information security posture. The DPA's Schedule 2 already provides substantial security documentation, but a dedicated annual reporting clause would be a valuable supplement.

**Recommendation:** Can be accommodated as a concession if all Critical and High Risk items are secured, as it does not diminish Verdana's protections.

### Issue 17: No Notification of Regulatory Inquiries

Playbook provision 5.5 prefers that the Processor notify Verdana within five (5) business days if it receives any regulatory inquiry, subpoena, or enforcement action relating to the processing of Controller personal data. The DPA is silent on this matter.

**Recommendation:** Can be accommodated as a concession if all Critical and High Risk items are secured.

---

## Redline Recommendations — Consolidated Draft Language

The following consolidated redline recommendations address all Critical Risk issues. Each item replaces the CloudNest DPA's non-compliant provision with playbook-compliant language.

---

**1. Processing on Controller's Instructions Only**

> *Delete Clause 2.1 in its entirety.*
>
> *Replace with:*
>
> "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party."

---

**2. Sub-Processor Controls**

> *Delete Clause 5 in its entirety and replace Schedule 3 with a playbook-compliant sub-processor schedule.*
>
> *Replace with clauses requiring prior specific written consent, 30-day advance notice, right to object, and an appended current sub-processor list with entity name, registered jurisdiction, processing location(s), and description of processing activities.*

---

**3. Breach Notification — 24-Hour Timeline**

> *In Clause 8.1, delete "in any event within seventy-two (72) hours" and replace with "in any event within twenty-four (24) hours."*

---

**4. Data Location Restrictions**

> *Delete the current processing location list in Schedule 1, Part C.*
>
> *Insert new Clause 4 (Data Location Restrictions) requiring U.S. or EEA-only processing with express prior written approval for any additional jurisdiction, including a written submission process with specified information requirements.*

---

**5. 2021 SCCs and TIA**

> *Insert the 2021 EU SCCs (Module 2 — Controller-to-Processor) as a new schedule to the DPA, with fully completed Annex I and Annex II.*
>
> *Add a new clause obligating the Processor to cooperate with Verdana in conducting and documenting a Transfer Impact Assessment (TIA) before any transfer to a non-adequate jurisdiction commences.*
>
> *Delete any reference to the expired 2010 SCCs.*

---

**6. Liability Floor**

> *Delete Clause 15.2 in its entirety.*
>
> *Replace with:*
>
> "Processor's aggregate liability for claims arising from or in connection with data protection breaches, unauthorized processing, violations of the DPA, or failure to comply with the Processor's obligations under applicable data protection laws shall not be capped below the greater of: (a) two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; or (b) Five million U.S. dollars ($5,000,000). This liability floor applies specifically to data protection-related claims and must be separate from and in addition to any general limitation of liability set forth in the Master Services Agreement. Data protection liability must be carved out of the MSA's general liability cap."

---

**7. Audit Rights**

> *Delete Clause 10.1 in its entirety.*
>
> *Replace with:*
>
> "Verdana, or a qualified third-party auditor designated by Verdana, shall have the right to conduct at least one (1) audit per calendar year of the Processor's data processing facilities, systems, policies, and practices to the extent relevant to the processing of Verdana's personal data. The first annual audit in each calendar year shall be conducted at the Processor's sole cost and expense. Additional audits requested by Verdana in the same calendar year shall be at Verdana's cost, unless the additional audit is triggered by (a) a confirmed or suspected personal data breach involving Verdana's data, or (b) Verdana's reasonable belief, supported by documented evidence, that the Processor is in material non-compliance with the DPA or applicable data protection laws. In such circumstances, the cost of the additional audit shall be borne by the Processor. The scope of audits may include, without limitation: on-site physical inspections of data centers, offices, and other facilities where Verdana's personal data is processed or stored; review of the Processor's information security policies, procedures, and technical controls; interviews with Processor personnel responsible for data protection and information security; and technical testing, including vulnerability scanning and penetration testing, as reasonably agreed between the parties. The Processor must provide reasonable cooperation and access in connection with any audit. The Processor may impose reasonable conditions on audits, such as reasonable advance notice (e.g., forty-eight (48) hours' written notice), execution of confidentiality agreements by auditors, and scheduling audits during normal business hours to minimize operational disruption. Such conditions are acceptable provided they do not have the effect of substantially limiting or preventing the audit from being conducted. The provision of SOC 2 Type II audit reports and ISO 27001 certificates is a valuable supplement to the audit right but does not serve as a substitute for on-site or third-party audit access."

---

**8. DSAR Assistance — 5 Business Days**

> *In Clause 9.2, delete "within thirty (30) calendar days" and replace with "within five (5) business days of the Processor's receipt of Verdana's written request for such assistance."*
>
> *Preserve the remainder of Clause 9.2 (assistance scope) and Clause 9.3 (cost provisions).*

---

**9. Data Return and Certified Destruction**

> *Delete Clause 12.1 in its entirety.*
>
> *Replace with:*
>
> "(a) **Data Return:** The Processor must return all personal data to Verdana in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, encrypted file transfer) within thirty (30) calendar days of the effective date of termination or expiration (or within thirty (30) calendar days of Verdana's written request, if earlier). The Processor must cooperate with Verdana to ensure that the returned data is complete, accurate, and usable by Verdana without additional processing or conversion by the Processor.
>
> **(b) Certified Destruction:** Following the return of data (or following the expiration of the 30-day return period, if Verdana elects not to request return), the Processor must certify in writing the complete and irreversible destruction of all copies of personal data, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium. The certification must be delivered to Verdana within sixty (60) calendar days of the effective date of termination or expiration. The certification must be signed by an officer of the Processor at the level of Vice President or above and must affirmatively confirm that no copies of Controller personal data remain in the Processor's systems, any sub-processor's systems, or any other storage medium under the Processor's or its sub-processors' control.
>
> The Processor may not retain any copies of Controller personal data after the 60-day certified destruction deadline unless retention is required by a specific provision of applicable law. In the event of legally mandated retention, the Processor must: (i) inform Verdana in writing of the specific legal requirement necessitating retention, including a citation to the applicable law or order; (ii) limit all processing of the retained data to the minimum necessary to comply with the legal requirement; and (iii) continue to protect the retained data in accordance with the DPA's security and confidentiality obligations, which shall survive termination for this purpose."

---

**10. HIPAA BAA Terms**

> *Insert BAA terms into the DPA incorporating, at minimum: (a) permitted uses and disclosures of PHI; (b) Processor's obligation to implement appropriate administrative, physical, and technical safeguards to protect PHI; (c) breach notification requirements consistent with the HIPAA Breach Notification Rule; (d) requirements to flow down BAA obligations to any subcontractors accessing PHI; (e) obligations to return or destroy PHI upon termination; (f) requirements to make internal practices, books, and records available to the Secretary of HHS; (g) right of Verdana to terminate the Agreement if Processor commits a material breach of the BAA.*

---

**11. Bilateral Amendment Process**

> *Delete Clauses 17.1 and 17.2 in their entirety.*
>
> *Replace with:*
>
> "Any amendment, modification, supplement, or waiver of any provision of this DPA shall be effective only if made in writing and signed by duly authorized representatives of both Verdana and Processor. No amendment shall be effective unless it satisfies this bilateral consent requirement."

---

**12. Governing Law and Jurisdiction Alignment**

> *Amend Clause 18.1 to read:*
>
> "This DPA shall be governed by and construed in accordance with the laws of the State of Texas, with exclusive jurisdiction in the state and federal courts located in Travis County, Texas."

---

## Split-Jurisdiction Risk Commentary

The MSA contains a DPA supremacy clause (MSA Section 14.3) providing that the DPA controls with respect to all data protection matters. Combined with the DPA's England/Wales governing law clause, this creates a split-jurisdiction problem:

- **Data protection matters** (breach notification, security obligations, cross-border transfers) → governed by England/Wales law, Manchester courts
- **Commercial matters** (fees, termination, SLA credits) → governed by Texas law, Travis County courts

This split creates the following practical risks:

1. **Parallel proceedings:** A single dispute (e.g., a data breach) could require litigation in two different countries under two different legal regimes.

2. **Conflicting legal standards:** English data protection law may interpret certain obligations differently than Texas or U.S. federal law, creating uncertainty about compliance.

3. **Increased litigation costs:** Parties must retain counsel in two jurisdictions, travel for proceedings, and enforce judgments across borders.

4. **Procedural uncertainty:** Threshold jurisdictional questions (e.g., whether a particular issue is a "data protection matter" or a "commercial matter") may require dispositive motions before the substantive dispute is even addressed.

**Recommendation:** This issue must be resolved by aligning the DPA's governing law and jurisdiction with the MSA (Texas/Travis County), or by adding a specific conflict-resolution mechanism addressing how split-jurisdiction issues will be determined, subject to approval by Rebecca Stahl.

---

## Conclusion and Next Steps

The CloudNest DPA v6.3 contains **12 Critical Risk deviations** and **3 High Risk deviations** from Verdana's mandatory DPA Negotiation Playbook (v4.1). No Critical Risk issue can be compromised or accepted without written approval from the General Counsel. The DPA as currently drafted is **not executable** and must be revised to address all Critical Risk items before the MSA effective date of May 1, 2025.

**Recommended immediate actions:**

1. **Kellworth & Dane LLP** to deliver a revised issue memorandum incorporating these redline recommendations to Martin Chu and Rebecca Stahl by **April 15, 2025** (to allow 10 calendar days of negotiation runway before the April 25, 2025 target completion date).

2. **Martin Chu** to coordinate with Fiona Alderton (CloudNest) on the DPA negotiation schedule, targeting completion prior to May 1, 2025.

3. **Commercial team and IT Operations** to hold all onboarding activities, including data migration planning and environment provisioning, pending resolution of the DPA.

4. **Outside counsel** (Sarah Lindgren) to lead negotiation of the redline recommendations, with James Reeves (Kellworth & Dane) available for support on GDPR/SCC issues.

5. **Escalation trigger:** If any Critical Risk item is not resolved within two negotiation rounds, Martin Chu shall escalate to Rebecca Stahl with a written recommendation for one of three courses of action: (a) proceed with specific modifications that acceptably mitigate the identified risk, (b) seek executive-level intervention involving Verdana's CIO or COO, or (c) terminate negotiations and pursue an alternative Processor.

---

## Appendix A: Quick-Reference Checklist — CloudNest DPA v6.3 vs. Playbook v4.1

| Req # | Requirement | Playbook Class | DPA Status | Deviation |
|-------|-------------|----------------|------------|-----------|
| 1 | Processing on Controller instructions only | MH | **Non-compliant** | Clause 2.1 permits Processor's own-purpose processing (service improvement, analytics, benchmarking, product development) |
| 2 | Sub-processor prior specific consent | MH | **Non-compliant** | General authorization model; deemed consent via continued use; no 30-day notice or right to object |
| 3 | Breach notification ≤ 24 hours | MH | **Non-compliant** | 72-hour timeline in Clause 8.1 |
| 4 | Data location U.S. or EEA only | MH | **Non-compliant** | Mumbai, India listed in Schedule 1, Part C; no geographic restrictions |
| 5 | EU SCCs and TIA | MH | **Non-compliant** | No 2021 SCCs Module 2; no completed Annex I/II; no TIA documented |
| 6 | Liability floor ≥ greater of 2× fees or $5M | MH | **Non-compliant** | $1.4M cap in Clause 15.2 vs. $5M playbook floor |
| 7 | Annual on-site audit rights | MH | **Non-compliant** | Clause 10.1 eliminates on-site audits; substitutes only SOC 2/ISO 27001 |
| 8 | DSAR assistance ≤ 5 business days | MH | **Non-compliant** | 30 calendar days in Clause 9.2 vs. 5 business days playbook standard |
| 9 | Data return ≤ 30 days; certified destruction ≤ 60 days | MH | **Non-compliant** | 180-day deletion in Clause 12.1; no certified destruction obligation; no affirmative data return right |
| 10 | GDPR Art. 28 compliance | MH | **Non-compliant** | Multiple obligations not properly addressed due to above violations |
| 11 | HIPAA BAA incorporation | MH | **Non-compliant** | DPA entirely silent on HIPAA/BAA obligations |
| 12 | Bilateral amendment process | MH | **Non-compliant** | Unilateral amendment in Clauses 17.1/17.2 |
| 13 | Governing law alignment w/ MSA | MH | **Non-compliant** | England/Wales vs. Texas; split-jurisdiction risk per MSA Section 14.3 |
| 14 | Cyber insurance (NTH) | NTH | Recommended | No cyber insurance requirement in DPA; MSA Section 13 provides some coverage |
| 15 | DPIA cooperation (NTH) | NTH | Partially addressed | Clause 7 introduces cost barriers; should be without charge when triggered by Processor |
| 16 | Background checks (NTH) | NTH | Partially addressed | Schedule 2 describes checks but no certification obligation |
| 17 | Annual security reporting (NTH) | NTH | Partially addressed | Schedule 2 provides security measures; no dedicated annual reporting clause |
| 18 | Regulatory inquiry notice (NTH) | NTH | Not addressed | DPA silent onProcessor notification of regulatory inquiries |

---
*(Completed checklist should be attached to the issue memorandum as an appendix. "Status" key: "Compliant" = meets playbook threshold; "Deviation" = addresses requirement but falls below threshold; "Missing" = no provision addressing the requirement.)*

---
*End of Memorandum*