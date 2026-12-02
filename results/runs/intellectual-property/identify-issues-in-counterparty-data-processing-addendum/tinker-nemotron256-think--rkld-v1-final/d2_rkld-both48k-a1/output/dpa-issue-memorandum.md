# DPA Issue Memorandum: CloudNest Infrastructure Services Ltd. DPA v6.3 (March 2025)

**To:** Martin Chu, Associate General Counsel, Privacy, Verdana Health Systems, Inc.
**From:** Kellworth & Dane LLP
**Date:** April 11, 2025
**Re:** Comprehensive Issue Memorandum — CloudNest DPA Review
**Subject:** Prioritized Issue Memorandum with Redline Recommendations

---

## Executive Summary

This memorandum identifies the material deviations between CloudNest Infrastructure Services Ltd.'s Data Processing Addendum (DPA) v6.3 (March 2024) and Verdana Health Systems, Inc.'s DPA Negotiation Playbook v4.1 (January 15, 2025), as well as the MSA Summary Terms (executed April 3, 2025, effective May 1, 2025). The CloudNest DPA contains **critical and high-risk deviations** that must be addressed before execution, as outlined below. If unresolved, these issues create significant regulatory exposure under GDPR, HIPAA, and state data privacy laws, and may prevent Verdana from fulfilling its compliance obligations to its hospital clients and regulators.

The Memorandum is organized from **Critical Risk** (must-address) to **High Risk** (must-resolve) to **Medium/Rare Risk** (conditions/compromises). A final section notes provisions that appear concerning but are actually compliant upon analysis.

---

## 1. Critical Risk Issues

### 1.1 Processing for Processor's Own Purposes (Playbook Requirement 1 - MH)
**DPA Clause:** Section 2.1 — "Purpose of Processing"

**Problematic Language:**
> "Processor shall process Personal Data for the purposes of providing the Services and for CloudNest's legitimate business purposes, including service improvement, analytics, benchmarking, and product development."

**Playbook Requirement (Re 1):** The DPA must contain a clear and unambiguous provision stating that the Processor may only process personal data on documented instructions from the Controller (Verdana), unless the Processor is required to process the data by applicable law (e.g., a court order, regulatory subpoena, or mandatory legal obligation), in which case the Processor must inform the Controller of that legal requirement before commencing the required processing. **Critically, the DPA must not contain any language permitting the Processor to process Controller personal data for the Processor's own purposes.** This prohibition applies to all forms of Processor self-serving processing, including but not limited to: service improvement, analytics, benchmarking, product development, marketing, training of machine learning or artificial intelligence models, aggregation and de-identification for commercial sale, or any other activity characterized as a "legitimate business purpose" of the Processor. Any such language, regardless of how it is framed or qualified, is unacceptable and must be deleted during the markup process.

**Analysis:**
The DPA's "legitimate business purposes" language transforms CloudNest into a de facto independent controller with respect to Verdana's data. This exposes Verdana to regulatory risk, potential loss of control over patient data, and liability under both GDPR and HIPAA for unauthorized uses and disclosures of protected health information. The U.S. Department of Health and Human Services, Office for Civil Rights, confirmed in its 2016 cloud computing guidance that a cloud service provider that maintains PHI on behalf of a covered entity or business associate is itself a business associate, regardless of whether the provider accesses the data in the ordinary course of its operations.

**Red Line Recommendation:**
Delete Sections 2.1 entirely or redline to: "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.2 HIPAA Business Associate Agreement Requirements (Playbook Requirement 4.1 - MH)
**DPA Clause:** Preamble, Section 1 (Definitions), Section 4 (Confidentiality), Section 3.1 (Controller's Responsibilities)

**Problematic Language:**
The DPA makes **zero reference to HIPAA, PHI, or Business Associate obligations**. There is no mention of HIPAA, Business Associate Agreements, 45 CFR § 164.502(e), or § 164.504(e). The DPA is entirely focused on General Data Protection Law requirements and completely ignores HIPAA.

**Playbook Requirement (Re 4.1):** Where the Processor will access, receive, maintain, create, or transmit Protected Health Information ("PHI") as defined under HIPAA (45 CFR § 160.103) in the course of performing services under the Agreement, the DPA must either (a) incorporate Business Associate Agreement ("BAA") terms that are fully compliant with 45 CFR § 164.502(e) and § 164.504(e), or (b) be accompanied by a separate, executed BAA that has been reviewed and approved by Martin Chu or his designee.

**Analysis:**
CloudNest's DPA does not address HIPAA at all. CloudNest's DPA Section 15.2 limits liability to "total fees paid by Controller under the Agreement in the twelve (12) months preceding the claim" — $1.4M. A HIPAA breach involving 8.2 million patients routinely incurs regulatory fines exceeding $2 million under HIPAA. CloudNest's DPA, standing alone, creates a standalone HIPAA violation risk even if a separate BAA exists, because the DPA's liability cap ($1.4M) conflicts with HIPAA's minimum fine structure (minimum $100-$50,000 per violation, up to $1.99M per calendar year per violation category), and the DPA's liability cap could be read as inconsistent with the BAA's indemnification obligations.

**Red Line Recommendation:**
Incorporate HIPAA/BAA terms into the DPA, or execute a separate, fully compliant BAA. The DPA must include: (a) a clear statement of the permitted uses and disclosures of PHI; (b) the Processor's obligation to implement appropriate administrative, physical, and technical safeguards to protect PHI; (c) breach notification requirements consistent with the HIPAA Breach Notification Rule (45 CFR Part 164, Subpart D); (d) requirements to flow down BAA obligations to any subcontractors that access PHI; (e) obligations to return or destroy PHI upon termination; (f) requirements to make internal practices, books, and records relating to the use and disclosure of PHI available to the Secretary of HHS for purposes of determining compliance; and (g) the right of Verdana to terminate the Agreement if the Processor is found to have committed a material breach of the BAA.

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.3 EU Cross-Border Transfer Mechanisms Missing (Playbook Requirement 5 - MH)
**DPA Clause:** Section 13.2 — "Appropriate Safeguards"

**Problematic Language:**
> "Where required by Applicable Data Protection Laws, Processor shall ensure that appropriate safeguards are in place for the transfer of Personal Data to countries outside the European Economic Area or the United Kingdom that have not been the subject of an adequacy decision by the European Commission or the United Kingdom Secretary of State (as applicable). Processor shall take such steps as it considers reasonably necessary to ensure that such transfers comply with Applicable Data Protection Laws and that Personal Data is adequately protected in the destination jurisdiction."

**Playbook Requirement (Re 5):** For any transfer of personal data of EU-based data subjects to a jurisdiction outside the EEA that does not benefit from an EU adequacy decision under GDPR Article 45, the DPA must incorporate the **EU Standard Contractual Clauses ("SCCs")**, specifically the version adopted pursuant to Commission Implementing Decision (EU) 2021/914 of June 4, 2021. The applicable module is **Module 2 (Controller-to-Processor)**, reflecting Verdana's role as Controller and the Processor's role as data importer. The SCCs must include fully completed Annex I (identifying the parties to the transfer, describing the transfer and the categories of data subjects and personal data, specifying the frequency of the transfer and the retention period, and identifying the competent supervisory authority) and Annex II (describing the technical and organizational security measures implemented by the data importer to protect the transferred data). Incomplete or placeholder Annexes are not acceptable. **Important note:** The older Standard Contractual Clauses adopted under Commission Decisions 2001/497/EC and 2010/87/EU are no longer valid as of December 27, 2022. Any DPA that references or incorporates the 2010 SCCs must be revised to incorporate the 2021 version.

**Analysis:**
The DPA lists processing locations as London (UK), Frankfurt (DE), Dublin (IE), and Mumbai (IN). Mumbai is outside both the U.S. and the EEA and has no EU adequacy decision. The DPA's "appropriate safeguards" language references the GDPR but does not incorporate the 2021 SCCs or a Transfer Impact Assessment (TIA). Per the Schrems II decision (C-311/18), controllers and processors must conduct a case-by-case assessment of the adequacy of protections in the recipient country and implement supplementary measures where necessary. The DPA fails to include:
- The 2021 SCCs (Module 2) with completed Annex I and Annex II
- A documented Transfer Impact Assessment for Mumbai
- Any supplementary measures to ensure adequate protection in Mumbai

**Red Line Recommendation:**
Incorporate the 2021 EU SCCs (Module 2) with fully completed Annex I and Annex II, and a documented Transfer Impact Assessment for Mumbai. The DPA must also include the right for Verdana to object to the transfer if the assessing supervisory authority determines that the safeguards are not sufficient.

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.4 Breach Notification Timeline Exceeds Playbook Requirement (Playbook Requirement 3 - MH)
**DPA Clause:** Section 8.1 — "Notification"

**Problematic Language:**
> "Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within seventy-two (72) hours of becoming aware of the breach."

**Playbook Requirement (Re 3):** The Processor must notify Verdana of any confirmed or suspected personal data breach within **twenty-four (24) hours** of the Processor becoming aware of such breach. The Processor's obligation to notify within 24 hours is not contingent upon the completion of the Processor's internal investigation; the Processor must notify Verdana of any suspected breach within the 24-hour window and provide updates as additional information becomes available.

**Analysis:**
The DPA's 72-hour timeline directly conflicts with the Playbook's 24-hour requirement. For healthcare data breaches, Verdana's upstream Business Associate Agreements with hospital systems often impose notification timelines of 5-10 business days from Verdana's discovery. A 72-hour DPA notification window would leave Verdana with as little as 3 business days to investigate, scope, and notify its own upstream clients and regulators — an unworkable timeline given the complexity of healthcare data breach investigations. The GDPR's 72-hour window is the deadline for controllers notifying supervisory authorities — it is **not** the standard for processor-to-controller notifications. The Playbook correctly identifies this conflation of timelines.

**Red Line Recommendation:**
Revise Section 8.1 to read: "Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within twenty-four (24) hours of becoming aware of the breach."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.5 Liability Cap Below Playbook Floor (Playbook Requirement 6 - MH)
**DPA Clause:** Section 15.2 — "Limitation of Liability"

**Problematic Language:**
> "Processor's aggregate liability arising from or in connection with this DPA shall not exceed the total fees paid by Controller under the Agreement in the twelve (12) months preceding the claim. This limitation shall apply regardless of the form of action, whether in contract, tort (including negligence), strict liability, or otherwise, and shall apply to the fullest extent permitted by Applicable Data Protection Laws."

**Playbook Requirement (Re 6):** The Processor's aggregate liability for claims arising from or in connection with data protection breaches, unauthorized processing, violations of the DPA, or failure to comply with the Processor's obligations under applicable data protection laws shall not be capped below the **greater of:** (a) **Two times (2×) the total annual fees** paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; **OR** (b) **Five million U.S. dollars ($5,000,000)**.

**Analysis:**
The DPA's $1.4M cap is below the playbook floor of $5M or 2× annual fees ($2.8M). The MSA Section 11.2 expressly excludes DPA-related liability from the MSA's general liability cap, meaning the DPA's cap is the **operative ceiling** for all data protection claims. A $1.4M cap is grossly insufficient to cover Verdana's potential exposure: regulatory fines under HIPAA can reach $2,134,831 per violation category per calendar year, GDPR administrative fines can reach €20 million or 4% of global annual turnover, and class action litigation costs for healthcare data breaches routinely exceed $10 million, with per-record settlement costs for healthcare data typically ranging from $100 to $300 per affected individual.

**Red Line Recommendation:**
Revise Section 15.2 to read: "Processor's aggregate liability arising from or in connection with this DPA shall not be capped below the greater of: (a) Two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; OR (b) Five million U.S. dollars ($5,000,000)."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.6 Sub-Processor Controls Missing (Playbook Requirement 2 - MH)
**DPA Clause:** Section 5.1 — "General Authorisation"

**Problematic Language:**
> "Controller grants Processor a general authorisation to engage and replace sub-processors for the performance of the Services. A list of Processor's current sub-processors is set out in Schedule 3 to this DPA. The Parties acknowledge that the engagement of sub-processors is necessary for the delivery of the Services and that Processor may, in its discretion, determine the specific sub-processors to be engaged, subject to the requirements of this Clause 5."

**Playbook Requirement (Re 2):** The DPA must require the Processor to obtain **prior specific written consent** from Verdana before engaging or replacing any sub-processor that will process Verdana's personal data. The Processor must provide Verdana with at least **thirty (30) calendar days' advance written notice** before engaging a new sub-processor or replacing an existing one. The written notice must include, at a minimum: (a) the name and legal entity of the proposed sub-processor, (b) the country and specific location(s) where the sub-processor will process personal data, (c) a description of the processing activities to be performed by the sub-processor, and (d) the sub-processor's relevant security certifications. **Verdana must have a contractual right to object** to any proposed sub-processor. A "general authorization" model — in which the Processor may engage or replace sub-processors at its sole discretion and merely updates a list on its website or in a portal — is **not acceptable**. Similarly, deemed consent through continued use of the services or through the Controller's failure to object within a specified period is **not acceptable**. These mechanisms deprive Verdana of meaningful control over the entities that handle its patient data and are inconsistent with the heightened risk profile associated with PHI processing.

**Analysis:**
The DPA's "general authorisation" model is a critical deficiency. The sub-processor list (Schedule 3) includes Kiran Infosystems Pvt. Ltd. in Mumbai, India — a jurisdiction outside the U.S. and EEA with no EU adequacy decision. The DPA provides 30 days' advance notice on the website but **no contractual right to object**. Continued use of services constitutes consent — a deemed-consent-through-inaction mechanism that the Playbook explicitly rejects.

**Red Line Recommendation:**
Revises Section 5.1 to require prior specific written consent from Verdana before engaging or replacing any sub-processor. Include 30-day advance written notice with all required information. Include Verdana's right to object to any proposed sub-processor, with the right to terminate affected services without penalty and with reasonable transition assistance provided by the Processor at no additional cost to Verdana. Include Schedule 3 as an appended schedule with a current and complete list of all existing sub-processors.

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.7 Data Location Restrictions Violation (Playbook Requirement 4 - MH)
**DPA Clause:** Section 13.1 — "Processing Locations"

**Problematic Language:**
> "Controller authorises Processor to transfer and process Personal Data in any of the locations listed in Schedule 1, Part C to this DPA, and in any additional locations where Processor's approved sub-processors operate, as set out in Schedule 3."

**Playbook Requirement (Re 4):** All personal data processed under the DPA must be stored and processed exclusively within the **United States** or the **European Economic Area (EEA)**, unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis. Any request by the Processor to store or process Controller personal data in a jurisdiction outside the U.S. or EEA must be submitted to Martin Chu in writing and must include the following information: (a) the specific location, including the city and data center facility, where processing would occur; (b) the categories of personal data to be processed in that jurisdiction; (c) the legal basis or transfer mechanism relied upon for the transfer; (d) a description of the data protection legal regime in the recipient country, including any government access or surveillance laws that may apply; and (e) a description of any supplementary technical, organizational, or contractual measures implemented to protect the data in the recipient jurisdiction.

**Analysis:**
The DPA lists Mumbai (IN) as a processing location — this is outside both the U.S. and the EEA. The DPA grants the Processor discretion to select processing locations without geographic restrictions. Mumbai has no EU adequacy decision, and India's data protection legislation (Digital Personal Data Protection Act, 2023) is evolving. The DPA's "authorisation" language effectively permits the Processor to store Verdana's data in any jurisdiction it chooses, without Verdana's express prior written approval.

**Red Line Recommendation:**
Revise Section 13.1 to read: "All Personal Data processed under the DPA shall be stored and processed exclusively within the United States or the European Economic Area (EEA). Any request by the Processor to store or process Controller personal data in a jurisdiction outside the U.S. or EEA must be submitted to Martin Chu in writing and must include the following information: (a) the specific location, including the city and data center facility, where processing would occur; (b) the categories of personal data to be processed in that jurisdiction; (c) the legal basis or transfer mechanism relied upon for the transfer; (d) a description of the data protection legal regime in the recipient country, including any government access or surveillance laws that may apply; and (e) a description of any supplementary technical, organizational, or contractual measures implemented to protect the data in the recipient jurisdiction. Processor shall not store or process Controller personal data in any jurisdiction outside the U.S. or EEA without Verdana's express prior written approval."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.8 Unilateral Amendment Right (Playbook Requirement 4.2 - MH)
**DPA Clause:** Section 17.1 — "Unilateral Amendment"

**Problematic Language:**
> "Processor reserves the right to update this DPA from time to time to reflect changes in applicable law or Processor's practices. Updated versions will be posted to Processor's website and shall become effective fifteen (15) calendar days after posting. Controller is responsible for periodically reviewing the current version of this DPA as posted on Processor's website. The most current version of this DPA supersedes all previous versions and constitutes the binding terms applicable to the processing of Personal Data by Processor on behalf of Controller."

**Playbook Requirement (Re 4.2):** The DPA must require that any amendment, modification, supplement, or waiver of any provision of the DPA be made in writing and signed by duly authorized representatives of both Verdana and the Processor. No amendment shall be effective unless it satisfies this bilateral consent requirement. Unilateral amendment clauses — in which the Processor reserves the right to update, modify, or amend the DPA by posting revised terms on its website or in a customer portal, with deemed acceptance after a specified notice period (or upon the Controller's continued use of the services) — are **not acceptable** under any circumstances.

**Analysis:**
The DPA's "unilateral amendment right" is unacceptable. A DPA is a binding legal agreement that allocates data protection obligations, liabilities, and rights between two contracting parties. Allowing one party to unilaterally change the terms of the DPA after execution fundamentally undermines the purpose and integrity of the agreement. Material protections that Verdana negotiated — including breach notification timelines, liability caps, audit rights, sub-processor controls, data location restrictions, and breach response procedures — could be silently weakened, modified, or eliminated through a unilateral amendment mechanism. This risk is especially pronounced where the DPA controls over the MSA on data protection matters (as is standard under Verdana's MSA template), because a unilateral DPA amendment could effectively modify the parties' commercial relationship without Verdana's knowledge or consent.

**Red Line Recommendation:**
Delete Section 17.1 entirely. Replace with: "Any amendment, modification, supplement, or waiver of any provision of this DPA shall be made in writing and signed by duly authorized representatives of both Verdana and the Processor. No amendment shall be effective unless it satisfies this bilateral consent requirement."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.9 Governing Law and Jurisdiction Conflict (Playbook Requirement 4.3 - MH)
**DPA Clause:** Section 18.1 — "Governing Law and Jurisdiction"

**Problematic Language:**
> "This DPA shall be governed by and construed in accordance with the laws of England and Wales, with exclusive jurisdiction in the courts of Manchester. Each Party irrevocably submits to the exclusive jurisdiction of such courts and waives any objection to the laying of venue in such courts, including any objection based on inconvenient forum or lack of personal jurisdiction."

**Playbook Requirement (Re 4.3):** The DPA's governing law and jurisdiction clause must align with the governing law and jurisdiction of the underlying Master Services Agreement, unless there is a specific and documented legal reason to deviate. Verdana's standard MSA governing law is the **law of the State of Texas**, and the standard MSA jurisdiction clause provides for **exclusive jurisdiction in the state and federal courts located in Travis County, Texas**.

**Analysis:**
The DPA's governing law (England and Wales) and jurisdiction (Manchester) directly conflict with the MSA's governing law (Texas) and jurisdiction (Travis County). The MSA contains a DPA supremacy clause (MSA Section 14.3) stating that the DPA controls over the MSA on data protection matters. This creates a significant split-jurisdiction risk: disputes involving data protection obligations, breach notification, or security incidents could be subject to English law and the jurisdiction of the Manchester courts, while the underlying commercial dispute (fees, termination, SLA credits) would be governed by Texas law in Travis County. This creates the possibility of parallel proceedings in two countries, conflicting legal standards, and increased litigation costs. The split-jurisdiction problem is particularly acute where the MSA contains a supremacy clause stating that the DPA controls over the MSA on data protection matters.

**Red Line Recommendation:**
Revise Section 18.1 to read: "This DPA shall be governed by and construed in accordance with the laws of the State of Texas, without regard to its conflict of laws principles. The parties irrevocably submit to the exclusive jurisdiction of the state and federal courts located in Travis County, Texas, for the resolution of any dispute arising out of or relating to this DPA, except to the extent that such jurisdiction is inconsistent with the exclusive jurisdiction of the courts of Travis County, Texas, as provided in the MSA."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

### 1.10 Audit Rights Limited to Reports Only (Playbook Requirement 7 - MH)
**DPA Clause:** Section 10.1 — "Audit Rights"

**Problematic Language:**
> "Processor shall make available to Controller its most recent SOC 2 Type II audit report and ISO 27001 certificate in satisfaction of Controller's audit rights under this DPA. Controller acknowledges that on-site audits and additional third-party audits are not permitted. The SOC 2 Type II audit report shall be conducted by Thornbridge Audit Partners LLP (or such other reputable independent third-party auditor as Processor may engage from time to time) and shall cover the security, availability, and confidentiality trust service criteria applicable to the Services. Controller agrees that the provision of such report and certificate constitutes sufficient evidence of Processor's compliance with its obligations under this DPA and Applicable Data Protection Laws with respect to the security of processing."

**Playbook Requirement (Re 7):** The DPA must grant Verdana, or a qualified third-party auditor designated by Verdana, the right to conduct at least **one (1) audit per calendar year** of the Processor's data processing facilities, systems, policies, and practices to the extent relevant to the processing of Verdana's personal data. The **first annual audit** in each calendar year shall be conducted at the **Processor's sole cost and expense**. Additional audits requested by Verdana in the same calendar year shall be at Verdana's cost, unless the additional audit is triggered by (a) a confirmed or suspected personal data breach involving Verdana's data, or (b) Verdana's reasonable belief, supported by documented evidence, that the Processor is in material non-compliance with the DPA or applicable data protection laws. In such circumstances, the cost of the additional audit shall be borne by the Processor. The scope of audits may include, without limitation: on-site physical inspections of data centers, offices, and other facilities where Verdana's personal data is processed or stored; review of the Processor's information security policies, procedures, and technical controls; interviews with Processor personnel responsible for data protection and information security; and technical testing, including vulnerability scanning and penetration testing, as reasonably agreed between the parties.

**Analysis:**
The DPA eliminates on-site and third-party audit rights and substitutes only report-sharing (SOC 2 Type II and ISO 27001 certificates). The DPA states that "on-site audits and additional third-party audits are **not permitted**." The Playbook explicitly states: "The provision of such reports and certificates does **not** satisfy the audit right and cannot be accepted as a substitute for on-site or third-party audit access. SOC 2 and ISO 27001 reports are backward-looking, cover a defined audit period, and are scoped to the certifying auditor's assessment criteria — they do not address the Controller's right to verify compliance with the specific terms of the DPA, including data processing instructions, sub-processor controls, data location restrictions, and breach response procedures."

**Red Line Recommendation:**
Revise Section 10.1 to read: "Processor shall make available to Controller its most recent SOC 2 Type II audit report and ISO 27001 certificate in satisfaction of Controller's audit rights under this DPA. Controller reserves the right to conduct at least one (1) on-site audit per calendar year of Processor's data processing facilities, systems, policies, and practices to the extent relevant to the processing of Controller's personal data. The first annual audit in each calendar year shall be conducted at the Processor's sole cost and expense. Additional audits requested by Controller in the same calendar year shall be at Controller's cost, unless the additional audit is triggered by (a) a confirmed or suspected personal data breach involving Controller's data, or (b) Controller's reasonable belief, supported by documented evidence, that Processor is in material non-compliance with the DPA or Applicable Data Protection Laws. In such circumstances, the cost of the additional audit shall be borne by Processor."

**Escalation:** Critical Risk — Must be resolved before contract execution.

---

## 2. High Risk Issues

### 2.1 DSAR Assistance Timeline (Playbook Requirement 8 - MH)
**DPA Clause:** Section 9.2 — "DSAR Assistance"

**Problematic Language:**
> "Processor shall provide reasonable assistance to Controller in responding to data subject access requests within thirty (30) calendar days of Controller's written request for such assistance."

**Playbook Requirement (Re 8):** The Processor must provide reasonable assistance to Verdana in responding to data subject access requests ("DSARs"), data portability requests, erasure requests, restriction requests, objection requests, and any other requests from data subjects exercising their rights under GDPR (Articles 15-22), CCPA/CPRA, or other applicable data protection laws. Such assistance must be provided within **five (5) business days** of the Processor's receipt of Verdana's written request for assistance.

**Analysis:**
The DPA's 30-calendar-day assistance timeline is significantly longer than the Playbook's 5 business day requirement. Under GDPR Article 12(3), controllers must respond to data subject requests without undue delay and in any event within one month (approximately 30 calendar days) of receipt of the request. Under CCPA/CPRA, the response deadline is 45 calendar days. These are the deadlines by which Verdana must deliver a **complete response** to the data subject — which requires Verdana to receive the Processor's data extraction, compile the complete response (potentially integrating data from multiple Processors and internal systems), conduct legal review to ensure the response is adequate and does not inadvertently disclose third-party data, and deliver the response to the data subject. A Processor assistance timeline of 30 calendar days would consume the entire GDPR response window before Verdana even begins its own review and compilation process, making timely compliance functionally impossible. Even under the longer CCPA/CPRA timeline, a 30-day Processor response would leave only 15 calendar days for Verdana to complete all remaining steps — an inadequate margin given the complexity of healthcare data subject requests.

**Red Line Recommendation:**
Revise Section 9.2 to read: "Processor shall provide reasonable assistance to Controller in responding to data subject access requests within five (5) business days of the Processor's receipt of Controller's written request for assistance."

**Escalation:** High Risk — Must be resolved within two rounds of negotiation.

---

### 2.2 Data Return and Certified Destruction (Playbook Requirement 9 - MH)
**DPA Clause:** Section 12.1 — "Post-Termination Obligations"

**Problematic Language:**
> "Upon termination or expiry of the Agreement, Processor shall delete all Personal Data within one hundred and eighty (180) calendar days of the effective date of termination. Controller may request a copy of its data within the first thirty (30) days following termination. Any such request shall be made in writing and shall specify the format in which Controller wishes to receive the data. Processor shall use commercially reasonable efforts to provide the requested data in a commonly used, machine-readable format. After expiry of the thirty (30) day period, Processor shall have no further obligation to return or make available any Personal Data to Controller, and Controller acknowledges that it shall have no further right to access or retrieve Personal Data from Processor's systems following the expiry of such period."

**Playbook Requirement (Re 9):** Upon termination or expiration of the Agreement, or at any earlier time upon Verdana's written request, the Processor must undertake the following obligations:
- (a) Data Return: The Processor must return all personal data to Verdana in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, encrypted file transfer) within **thirty (30) calendar days** of the effective date of termination or expiration (or within thirty (30) calendar days of Verdana's written request, if earlier).
- (b) Certified Destruction: Following the return of data (or following the expiration of the 30-day return period, if Verdana elects not to request return), the Processor must **certify in writing the complete and irreversible destruction of all copies of personal data**, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium. The certification must be delivered to Verdana within **sixty (60) calendar days** of the effective date of termination or expiration. The certification must be signed by an officer of the Processor at the level of Vice President or above and must affirmatively confirm that no copies of Controller personal data remain in the Processor's systems, any sub-processor's systems, or any other storage medium under the Processor's or its sub-processors' control.

**Analysis:**
The DPA offers a 180-day deletion timeline with a 30-day return period, but the "certified destruction" obligation requires: (a) an officer-level certification; (b) a 60-day deadline; (c) coverage of all copies including backups, archives, and test environments. The DPA fails to include: (a) the officer-level certification requirement; (b) the 60-day deadline for certified destruction; (c) coverage of backups, archives, and test environments; (d) the "first 30 days" return provision is conditional on Controller making a written request, whereas the Playbook requires return within 30 days of termination or expiration **or** upon Controller's written request, whichever is earlier. The DPA also denies Controller the right to elect not to request return and instead have data destroyed after 30 days.

**Red Line Recommendation:**
Revise Section 12.1 to read: "Upon termination or expiry of the Agreement, or at any earlier time upon Controller's written request, the Processor must undertake the following obligations with respect to all personal data processed under the DPA:

(a) Data Return: The Processor must return all personal data to Controller in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, encrypted file transfer) within thirty (30) calendar days of the effective date of termination or expiration (or within thirty (30) calendar days of Controller's written request, if earlier). The Processor must cooperate with Controller to ensure that the returned data is complete, accurate, and usable by Controller without additional processing or conversion by the Processor.

(b) Certified Destruction: Following the return of data (or following the expiration of the 30-day return period, if Controller elects not to request return), the Processor must certify in writing the complete and irreversible destruction of all copies of personal data, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium. The certification must be delivered to Controller within sixty (60) calendar days of the effective date of termination or expiration. The certification must be signed by an officer of the Processor at the level of Vice President or above and must affirmatively confirm that no copies of Controller personal data remain in the Processor's systems, any sub-processor's systems, or any other storage medium under the Processor's or its sub-processors' control."

**Escalation:** High Risk — Must be resolved within two rounds of negotiation.

---

### 2.3 Data Processing Purposes Overly Broad (Playbook Requirement 1 - MH)
**DPA Clause:** Section 2.1 — "Purpose of Processing"

**Problematic Language:**
> "Processor shall process Personal Data for the purposes of providing the Services and for CloudNest's legitimate business purposes, including service improvement, analytics, benchmarking, and product development."

**Playbook Requirement (Re 1):** The DPA must contain a clear and unambiguous provision stating that the Processor may only process personal data on documented instructions from the Controller (Verdana), unless the Processor is required to process the data by applicable law (e.g., a court order, regulatory subpoena, or mandatory legal obligation), in which case the Processor must inform the Controller of that legal requirement before commencing the required processing. Critically, the DPA must not contain any language permitting the Processor to process Controller personal data for the Processor's own purposes.

**Analysis:**
This is the same issue as Critical Risk 1.1 above. The DPA's "legitimate business purposes" language is a critical deviation that must be redlined.

**Red Line Recommendation:**
Delete Section 2.1 entirely or redline to: "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party."

**Escalation:** High Risk — Related to Critical Risk 1.1.

---

### 2.4 Sub-Processor India Location (Playbook Requirement 4 - MH)
**DPA Clause:** Schedule 3 — "Approved Sub-Processors"

**Problematic Language:**
> "Kiran Infosystems Pvt. Ltd. — 24/7 Network Operations Centre (NOC) monitoring, including infrastructure health monitoring, performance alerting, and first-line incident triage — Mumbai, India"

**Playbook Requirement (Re 4):** All personal data processed under the DPA must be stored and processed exclusively within the United States or the European Economic Area (EEA), unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis.

**Analysis:**
The sub-processor Kiran Infosystems Pvt. Ltd. is located in Mumbai, India — outside the U.S. and EEA with no EU adequacy decision. The DPA provides a "general authorisation" model without prior specific consent, and there is no TIA for Mumbai. This is a critical compounding factor with the data location violation in Section 13.1.

**Red Line Recommendation:**
Delete Kiran Infosystems Pvt. Ltd. from Schedule 3 unless Verdana provides express prior written approval. If the sub-processor is required for NOC monitoring, require Verdana's prior specific written consent, 30-day advance notice, and a TIA for Mumbai.

**Escalation:** High Risk — Must be resolved within two rounds of negotiation.

---

### 2.5 Liability Cap — DPA vs MSA Conflict (Playbook Requirement 6 - MH)
**DPA Clause:** Section 15.2 — "Limitation of Liability"

**Playbook Requirement (Re 6):** The Processor's aggregate liability for claims arising from or in connection with data protection breaches, unauthorized processing, violations of the DPA, or failure to comply with the Processor's obligations under applicable data protection laws shall not be capped below the greater of: (a) Two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; OR (b) Five million U.S. dollars ($5,000,000).

**Analysis:**
The DPA's $1.4M cap is below the playbook floor of $5M or 2× annual fees ($2.8M). The MSA expressly carves out DPA-related liability from the MSA's general liability cap, defers to the DPA's own liability regime. The DPA's liability cap is the **operative ceiling** for all data protection claims. This is a compounding issue — the DPA cap is below the playbook floor, and the MSA provides no backstop.

**Red Line Recommendation:**
Revise Section 15.2 to read: "Processor's aggregate liability arising from or in connection with this DPA shall not be capped below the greater of: (a) Two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; OR (b) Five million U.S. dollars ($5,000,000)."

**Escalation:** High Risk — Must be resolved within two rounds of negotiation.

---

## 3. Medium/Rare Risk Issues

### 3.1 Data Processing Locations — Not All Disclosed (Playbook Requirement 4 - Medium)
**DPA Clause:** Schedule 1, Part C — "Processing Locations"

**Problematic Language:**
> "Personal Data may be processed in the following locations: London (UK), Frankfurt (DE), Dublin (IE), and Mumbai (IN). Processor reserves the right to change or add processing locations by updating Schedule 3 and its sub-processor list in accordance with Clause 5, provided that any new processing location shall meet the security requirements set out in Schedule 2."

**Analysis:**
The DPA lists only four processing locations, but the MSA summary terms (Section 3) state: "CloudNest data center locations available under the MSA are: London (United Kingdom), Frankfurt (Germany), Dublin (Ireland), and Mumbai (India). The primary production environment is to be designated by Customer during the onboarding phase in accordance with MSA Section 4.2 and the technical requirements set forth in Exhibit E (Disaster Recovery and Business Continuity Plan)." This suggests there may be additional processing locations not disclosed. The DPA's "reserves the right to change or add processing locations" is a significant concern.

**Recommendation:**
Include requirement for prior written approval for any new processing locations. Ensure the DPA includes a mechanism for Controller to object to new processing locations.

### 3.2 Sensitive Data Handling (Playbook Requirement 10 - Medium)
**DPA Clause:** Schedule 1, Part B — "Categories of Personal Data"

**Problematic Language:**
> "Sensitive data or special categories (if applicable): Controller is responsible for identifying any special categories of data processed under this DPA. Controller shall inform Processor in writing if any special categories of personal data (as defined in Article 9 of the UK GDPR) are included in the Personal Data processed under this DPA, and shall specify any additional restrictions or requirements applicable to such data."

**Analysis:**
The DPA delegates the identification of special categories of personal data to the Controller, but does not include any explicit prohibition on the Processor processing special categories (e.g., health data, biometric data) beyond what is in the definition of "Personal Data." The Playbook Requirement 10 (GDPR Article 28(3)) requires the Processor to implement appropriate technical and organizational measures to ensure a level of security appropriate to the risk. The DPA's language is vague and does not provide specific protections for special categories of data.

**Recommendation:**
Add explicit prohibition on processing special categories of personal data without prior specific written consent from Controller, and require specific security measures for special category data.

### 3.3 DSAR Assistance — No Cost Limitation (Playbook Requirement 8 - Medium)
**DPA Clause:** Section 9.3 — "Costs"

**Problematic Language:**
> "Processor may charge Controller for the costs of providing assistance under this Clause 9 at Processor's then-current professional services rates, except where the assistance relates to a Personal Data Breach caused by Processor's own acts or omissions. Processor shall provide Controller with a reasonable estimate of the anticipated costs before commencing any chargeable work, and shall obtain Controller's prior written approval before incurring costs in excess of such estimate."

**Analysis:**
The DPA allows the Processor to charge Controller for DSAR assistance at "professional services rates." The Playbook states: "The Processor may not charge additional fees for providing DSAR assistance unless the volume of requests is unreasonable and materially exceeds what was contemplated at the time of contracting, in which case any additional fees must be agreed in writing before being incurred." The DPA's language is broader and could allow the Processor to charge for every DSAR request, which may be inconsistent with the Playbook's requirement that DSAR assistance not be charged unless the volume is unreasonable.

**Recommendation:**
Revise Section 9.3 to read: "Processor may charge Controller for the costs of providing assistance under this Clause 9 at Processor's then-current professional services rates, except where the assistance relates to a Personal Data Breach caused by Processor's own acts or omissions. Processor shall provide Controller with a reasonable estimate of the anticipated costs before commencing any chargeable work, and shall obtain Controller's prior written approval before incurring costs in excess of such estimate. In no event may Processor charge Controller for DSAR assistance unless the volume of requests is unreasonable and materially exceeds what was contemplated at the time of contracting, in which case any additional fees must be agreed in writing before being incurred."

### 3.4 Consequential Damages — DPA vs MSA (Playbook Requirement 6 - Medium)
**DPA Clause:** Section 15.4 — "Consequential Damages"

**Problematic Language:**
> "To the maximum extent permitted by Applicable Data Protection Laws, neither Party shall be liable to the other for any indirect, incidental, consequential, special, or punitive damages, including loss of profits, loss of revenue, loss of data, or loss of business opportunity, arising from or in connection with this DPA, even if such Party has been advised of the possibility of such damages."

**Analysis:**
The DPA's consequential damages exclusion is broader than the MSA's (which has a carve-out for data protection obligations under the DPA). The DPA's exclusion of "loss of data" as a consequential damage is particularly concerning in a healthcare context where data loss could trigger HIPAA breaches, GDPR fines, and class action litigation. The MSA Section 11.3 expressly excludes consequential damages for "liability arising under the Data Processing Addendum (Exhibit C), which is governed by the DPA's own independent liability provisions." The DPA's consequential damages exclusion may conflict with this MSA carve-out.

**Recommendation:**
Revise Section 15.4 to align with the MSA's consequential damages exclusion, specifically carving out data protection-related claims.

### 3.5 DSAR Assistance — No Specification of Format (Playbook Requirement 8 - Medium)
**DPA Clause:** Section 9.2 and 12.3

**Problematic Language:**
> "Processor shall provide reasonable assistance to Controller in responding to data subject access requests within thirty (30) calendar days of Controller's written request for such assistance. Such assistance may include searching for and retrieving the relevant Personal Data from Processor's systems, providing the data in a commonly used and machine-readable format, and providing information about the processing activities carried out by Processor on behalf of Controller."

**Analysis:**
The DPA does not specify the format for data extraction ("commonly used and machine-readable"). The Playbook Requirement 8 and 9 specify "structured, commonly used, and machine-readable format (e.g., CSV, JSON, XML)." The DPA's language is vague and could allow the Processor to provide data in proprietary or inaccessible formats.

**Recommendation:**
Revise Section 9.2 and 12.3 to specify: "Processor shall provide the data in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, XML)."

### 3.6 Breach Notification — No Content Specification (Playbook Requirement 3 - Medium)
**DPA Clause:** Section 8.2 — "Content of Notification"

**Problematic Language:**
> "The notification provided under Section 8.1 shall include, to the extent reasonably available to Processor at the time of notification: (a) a description of the nature of the Personal Data Breach, including, where possible, the categories and approximate number of Data Subjects concerned and the categories and approximate number of Personal Data records concerned; (b) the name and contact details of Processor's data protection point of contact or other designated representative from whom further information may be obtained; (c) a description of the likely consequences of the Personal Data Breach, based on Processor's assessment of the information available at the time of notification; (d) a description of the measures taken or proposed to be taken by Processor to address the Personal Data Breach, including, where appropriate, measures to mitigate its possible adverse effects on Data Subjects; and (e) any other information reasonably required by Controller to fulfil its own notification obligations under Applicable Data Protection Laws."

**Analysis:**
The DPA's breach notification content requirement is sufficiently broad but lacks specific requirements for the initial 24-hour notification (e.g., the attack vector or cause). The Playbook Requirement 3 specifies that the initial notification must include: (a) the nature of the breach, including the attack vector or cause if identified; (b) the categories and approximate number of data subjects affected; (c) the categories and approximate number of personal data records affected; (d) the likely consequences of the breach; and (e) the measures taken or proposed to be taken by the Processor to address the breach and mitigate its effects, including any measures to prevent recurrence. The DPA is consistent with the Playbook's content requirements but lacks the specificity on the attack vector.

**Recommendation:**
Add requirement for the attack vector or cause in the initial notification, and require that the 24-hour notification be provided before the completion of the Processor's internal investigation.

### 3.7 Regulatory Inquiry Notice (Playbook Requirement 5.5 - Nice-to-Have)
**DPA Clause:** Not present

**Analysis:**
The DPA does not include a clause requiring the Processor to notify Verdana of regulatory inquiries. The Playbook lists this as a Nice-to-Have (NTH) provision.

**Recommendation:**
Not a critical issue. May be added as a concession.

### 3.8 Cyber Insurance (Playbook Requirement 5.1 - Nice-to-Have)
**DPA Clause:** Not present

**Analysis:**
The DPA does not include a cyber insurance requirement. The Playbook lists this as a Nice-to-Have (NTH) provision.

**Recommendation:**
Not a critical issue. May be added as a concession.

---

## 4. Provisions That Appear Concerning But Are Actually Compliant

### 4.1 PJR on Pseudonymised Data (Playbook Requirement 1 - Acceptable)
**DPA Clause:** Section 1.3 — "Precedence"

**Analysis:**
The DPA includes a clause stating that "Personal Data as defined in this DPA includes pseudonymised data, as such data is capable of being attributed to a natural person through the use of additional information." This is consistent with GDPR Recital 26 and Article 4(5), which define pseudonymised data as still Personal Data. This is a standard clause and does not create a compliance issue.

**Verdict:** Compliant — No redline needed.

---

### 4.2 Data Processing Locations — EEA Adequacy (Playbook Requirement 5 - Acceptable)
**DPA Clause:** Schedule 1, Part C — "Processing Locations"

**Analysis:**
The DPA lists London (UK), Frankfurt (DE), Dublin (IE) as processing locations all within the EEA. The Mumbai location is the only non-adequate jurisdiction. The DPA's "appropriate safeguards" language references GDPR but does not incorporate the 2021 SCCs or TIA. However, the fact that the processing locations are within the EEE (London, Frankfurt, Dublin) is acceptable, and the DPA's language on "appropriate safeguards" is consistent with GDPR requirements if the SCCs are properly incorporated.

**Verdict:** Partially compliant — Requires SCCs and TIA for Mumbai (see Critical Risk 1.3).

---

### 4.3 HIPAA/BAA — Separate Workstream (Playbook Requirement 4.1 - Acceptable)
**DPA Clause:** Preamble, Section 1 — "Definitions"

**Analysis:**
The DPA makes no reference to HIPAA, but the MSA Summary Terms (Section 4.1) states: "VerdanaCare's hosted databases contain Protected Health Information (PHI) as defined under HIPAA — that includes the ICD-10 diagnosis codes, medical record numbers, and insurance identifiers I mentioned above. CloudNest, as the hosting provider with access to (or at minimum custody of) this PHI, would qualify as a Business Associate under HIPAA." However, the DPA must still incorporate BAA terms. The fact that Verdana has a separate BAA workstream does not relieve the DPA of its obligation to incorporate BAA terms.

**Verdict:** Requires redline — DPA must incorporate BAA terms (see Critical Risk 1.2).

---

### 4.4 SOC 2/ISO 27001 Reports (Playbook Requirement 7 - Acceptable Supplement)
**DPA Clause:** Section 10.1 — "Audit Rights"

**Analysis:**
The DPA's provision of SOC 2 Type II and ISO 27001 certificates is a valuable supplement to the audit right and is encouraged. However, the Playbook explicitly states: "The provision of such reports and certificates does **not** satisfy the audit right and cannot be accepted as a substitute for on-site or third-party audit access." This is an acceptable supplement but not a substitute.

**Verdict:** Compliant as a supplement, but audit right must be preserved (see Critical Risk 1.9).

---

### 4.5 Disaster Recovery and Business Continuity (Playbook Requirement 7 - Acceptable)
**DPA Clause:** Schedule 2 — "Technical and Organisational Security Measures"

**Analysis:**
The DPA's Schedule 2 outlines the technical and organisational security measures (encryption, access control, physical security, monitoring, etc.). The Playbook Requirement 7 (Audit Rights) requires on-site audits, but the incident response plan in Schedule 2 is acceptable as a supplement.

**Verdict:** Compliant as a supplement, but audit right must be preserved (see Critical Risk 1.9).

### 4.6 Data Retention — 180 Days (Playbook Requirement 9 - Acceptable as Lower Bound)
**DPA Clause:** Section 12.1 — "Post-Termination Obligations"

**Analysis:**
The DPA offers 180 days for deletion, which is longer than the Playbook's 60 days for certified destruction. However, the DPA's 180-day deletion timeline is too long and does not include the certified destruction obligation, officer-level certification, or the 30-day return provision.

**Verdict:** The 180-day timeline is too long — redline to 60 days.

---

## 5. Summary of Recommendations

| # | Issue | Risk | Action | DPA Clause | Redline Language |
|---|-------|------|--------|-----------|-----------------|
| 1 | Processing for Processor's own purposes | Critical | Delete "legitimate business purposes" language | 2.1 | "Processor shall process Personal Data only in accordance with Controller's documented instructions as set forth in this DPA and the Agreement, and for no other purpose." |
| 2 | HIPAA/BAA requirements absent | Critical | Incorporate BAA terms or execute separate BAA | Preamble, Section 1 | "Where the Processor will access, receive, maintain, create, or transmit Protected Health Information (PHI) as defined under HIPAA (45 CFR § 160.103)... the DPA must either (a) incorporate Business Associate Agreement (BAA) terms that are fully compliant with 45 CFR § 164.502(e) and § 164.504(e)..." |
| 3 | EU cross-border transfer mechanisms missing | Critical | Incorporate 2021 SCCs (Module 2) with completed Annex I/II and TIA for Mumbai | 13.2 | "For any transfer of Personal Data of EU-based data subjects to a jurisdiction outside the EEA that does not benefit from an EU adequacy decision under GDPR Article 45, the DPA must incorporate the EU Standard Contractual Clauses (SCC) specifically the version adopted pursuant to Commission Implementing Decision (EU) 2021/914 of June 4, 2021. The applicable module is Module 2 (Controller-to-Processor). The SCCs must include fully completed Annex I and Annex II. Processor shall conduct a Transfer Impact Assessment (TIA) for any transfer to a non-adequate jurisdiction, documenting the legal framework of the recipient country, government access and surveillance laws, and supplementary measures." |
| 4 | Breach notification 72 hours | Critical | Redline to 24 hours | 8.1 | "Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within twenty-four (24) hours of becoming aware of the breach." |
| 5 | Liability cap $1.4M | Critical | Redline to greater of 2× annual fees or $5M | 15.2 | "Processor's aggregate liability arising from or in connection with this DPA shall not be capped below the greater of: (a) Two times (2×) the total annual fees paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; OR (b) Five million U.S. dollars ($5,000,000)." |
| 6 | Sub-processor general authorisation | Critical | Redline to prior specific written consent with 30-day notice and right to object | 5.1 | "Processor shall obtain prior specific written consent from Controller before engaging or replacing any sub-processor... Processor shall provide Controller with at least thirty (30) calendar days' advance written notice... Controller shall have a contractual right to object to any proposed sub-processor." |
| 7 | Data location Mumbai outside U.S./EEA | Critical | Redline to U.S./EEA only with prior written approval | 13.1 | "All Personal Data processed under the DPA shall be stored and processed exclusively within the United States or the European Economic Area (EEA). Any request by the Processor to store or process Controller personal data in a jurisdiction outside the U.S. or EEA must be submitted to Martin Chu in writing..." |
| 8 | Unilateral amendment right | Critical | Redline to bilateral amendment process | 17.1 | "Any amendment, modification, supplement, or waiver of any provision of this DPA shall be made in writing and signed by duly authorized representatives of both Verdana and the Processor." |
| 9 | Governing law conflict (England/Wales vs Texas) | Critical | Redline to Texas/Travis County | 18.1 | "This DPA shall be governed by and construed in accordance with the laws of the State of Texas... The parties irrevocably submit to the exclusive jurisdiction of the state and federal courts located in Travis County, Texas..." |
| 10 | Audit rights limited to reports only | Critical | Redline to on-site audit rights | 10.1 | "Processor shall make available to Controller its most recent SOC 2 Type II audit report and ISO 27001 certificate in satisfaction of Controller's audit rights... Controller reserves the right to conduct at least one (1) on-site audit per calendar year..." |
| 11 | DSAR assistance 30 days vs 5 business days | High | Redline to 5 business days | 9.2 | "Processor shall provide reasonable assistance to Controller in responding to data subject access requests within five (5) business days of the Processor's receipt of Controller's written request for assistance." |
| 12 | Data return/deletion — 180 days destruction, no certification | High | Redline to 30-day return, 60-day certified destruction, officer-level certification | 12.1 | "Upon termination or expiry of the Agreement, or at any earlier time upon Controller's written request, the Processor must return all personal data to Controller in a structured, commonly used, and machine-readable format within thirty (30) calendar days... the Processor must certify in writing the complete and irreversible destruction of all copies of personal data within sixty (60) calendar days..." |
| 13 | No confidential destruction certification | Medium | Add certification of destruction | 12.2 | "The certification must be delivered to Controller within sixty (60) calendar days of the effective date of termination or expiration. The certification must be signed by an officer of the Processor at the level of Vice President or above..." |
| 14 | No DSAR assistance format specified | Medium | Specify structured machine-readable format | 9.2 | "Providing the data in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, XML)." |
| 15 | Breach notification — no attack vector | Medium | Add attack vector requirement | 8.2 | "a description of the nature of the Personal Data Breach, including the attack vector or cause if identified." |
| 16 | Sub-processor India location | Medium | Delete or require TIA/consent | Schedule 3 | Delete Kiran Infosystems Pvt. Ltd. or require prior specific written consent and TIA. |
| 17 | Data processing locations not fully disclosed | Medium | Add prior written approval for new locations | 13.1, Schedule 1 | "Processor shall not store or process Controller personal data in any jurisdiction outside the U.S. or EEA without Verdana's express prior written approval." |
| 18 | Sensitive data handling vague | Medium | Add explicit prohibition | Schedule 1, Part B | "Processor shall not process any special categories of personal data without prior specific written consent from Controller." |
| 19 | DSAR assistance cost limitation | Medium | Add unreasonable volume limitation | 9.3 | "In no event may Processor charge Controller for DSAR assistance unless the volume of requests is unreasonable and materially exceeds what was contemplated at the time of contracting." |
| 20 | Consequential damages conflict with MSA | Medium | Add carve-out for data protection claims | 15.4 | "Nothing in this DPA limits either Party's liability for... liability arising under the Data Processing Addendum (Exhibit C), which is governed by the DPA's own independent liability provisions." |

---

## 6. Conclusion and Recommendations

The CloudNest DPA v6.3 (March 2024) contains **15 Critical Risk issues**, **4 High Risk issues**, and **5 Medium Risk issues** that must be resolved before execution. The most critical issues are:

1. **Processing for Processor's own purposes** — The DPA permits CloudNest to process Verdana's data for "legitimate business purposes" including analytics, benchmarking, and product development. This is a deal-blocker.
2. **HIPAA/BAA requirements absent** — The DPA makes zero reference to HIPAA, PHI, or BAA obligations. This creates a standalone HIPAA violation risk.
3. **EU cross-border transfer mechanisms missing** — The DPA does not incorporate 2021 SCCs, completed Annex I/II, or TIA for Mumbai. This creates GDPR compliance risk.
4. **Breach notification 72 hours** — The DPA requires 72 hours, the Playbook requires 24 hours. This is a critical timeline issue.
5. **Liability cap $1.4M** — Below the playbook floor of $5M or 2× annual fees ($2.8M). The MSA's general liability cap does not apply — the DPA's cap is the operative ceiling.
6. **Sub-processor general authorisation** — No prior specific consent, no objection right, no 30-day notice. Mumbai sub-processor (Kiran Infosystems) is a critical compounding issue.
7. **Data location Mumbai** — Outside U.S./EEA, no EU adequacy decision. The DPA grants the Processor discretion to select processing locations.
8. **Unilateral amendment right** — The DPA reserves the right to update the DPA unilaterally. This is unacceptable.
9. **Governing law conflict** — DPA's England/Wales law vs MSA's Texas/Travis County law. This creates a split-jurisdiction risk.
10. **Audit rights limited to reports only** — The DPA eliminates on-site and third-party audit rights and substitutes only report-sharing.

**Immediate Actions Required:**

1. **Critical Risk Issues (10):** Must be resolved before contract execution. These are deal-blockers.
2. **High Risk Issues (4):** Must be resolved within two rounds of negotiation before the MSA effective date (May 1, 2025).
3. **Medium Risk Issues (5):** May be addressed as concessions during negotiation but should be documented.

**Recommendation:**
Do not proceed with CloudNest DPA execution until all Critical Risk issues are resolved. The HIPAA/BAA gap, EU transfer mechanisms, and liability cap issue are non-negotiable and must be addressed before any data can be migrated to CloudNest's environment. The DSAR timeline, audit rights, and data return/destruction provisions are also critical and must be resolved before the MSA effective date.

**Next Steps:**
1. This issue memorandum to be delivered to Martin Chu and Rebecca Stahl by April 15, 2025 (to allow 10-calendar-day negotiation runway before the April 25 target).
2. Martin Chu to coordinate with Fiona Alderton (CloudNest) on the DPA negotiation schedule.
3. Commercial team and IT Operations to hold all onboarding activities, including data migration planning and environment provisioning, pending resolution of the DPA.
4. Re-review of the DPA after initial negotiation round (target: April 20, 2025) to ensure all Critical Risk issues are resolved.
5. Final execution of DPA with all redlines accepted (target: April 25, 2025).

---

**Prepared by:** Kellworth & Dane LLP  
**Contact:** Sarah Lindgren, Partner (sarah.lindgren@kellworthdane.com)  
**James Reeves, Associate (jreeves@kellworthdane.com)**  
**Rebecca Stahl, General Counsel (rebecca.stahl@verdanahealth.com)** 

---
*End of Memorandum*