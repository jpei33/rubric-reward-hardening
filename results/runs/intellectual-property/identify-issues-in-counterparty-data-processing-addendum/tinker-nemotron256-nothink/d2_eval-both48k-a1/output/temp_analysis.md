# DPA Issue Memorandum

**Date:** April 4, 2025  
**To:** Martin Chu, Associate General Counsel, Privacy; Rebecca Stahl, General Counsel; Sarah Lindgren, Kellworth & Dane LLP; James Reeves, Kellworth & Dane LLP  
**From:** DPA Review Team  
**Re:** CloudNest DPA v6.3 — Issue Analysis and Redline Recommendations versus Verdana Playbook v4.1 and MSA Summary Terms  
**Priority:** URGENT — Target completion prior to MSA effective date of May 1, 2025  

---

## Executive Summary

The CloudNest Infrastructure Services Ltd. Data Processing Addendum (DPA v6.3, dated March 2024) contains **thirteen critical deal-blocker deficiencies** against Verdana Health Systems, Inc.'s DPA Negotiation Playbook v4.1 and creates a **fundamental split-jurisdiction risk** with the Master Services Agreement. Thirteen of the playbook's Must-Have requirements are violated, and the DPA's governing law/jurisdiction provisions directly conflict with the MSA terms.

The DPA must be redlined and renegotiated before the MSA effective date of May 1, 2025. No personal data may be transferred to CloudNest's environment until the DPA is finalized and executed (MSA Section 5.3).

---

## 1. Processing on Controller's Documented Instructions [MH — REQUIRED REDLINE]

**Current DPA Clause 2.1 (Purpose of Processing):**
> "Processor shall process Personal Data for the purposes of providing the Services and for CloudNest's legitimate business purposes, including service improvement, analytics, benchmarking, and product development."

**Playbook Requirement 1 [MH]:** Processor may only process personal data on documented instructions from the Controller (Verdana), unless required by applicable law. **Must-not** contain any language permitting the Processor to process Controller personal data for the Processor's own purposes, including "legitimate business purposes," service improvement, analytics, benchmarking, product development, marketing, AI/ML training, or aggregation and de-identification for commercial sale.

**Redline Recommendation:** Delete the entirety of Clause 2.1 in its current form. Replace with:

> **"2.1 Purpose of Processing.** Processor shall process Personal Data solely for the purpose of providing the Services as described in the Agreement and in accordance with Controller's documented instructions as set forth in this DPA. Processor shall not process Personal Data for Processor's own purposes or for the benefit of any third party. Any processing outside the scope of providing the Services requires prior written consent from Controller."

**Rationale:** GDPR Article 28(3)(a) mandates that the Processor shall process personal data "only on documented instructions from the controller." The current Clause 2.1 explicitly permits processing for CloudNest's "legitimate business purposes" including service improvement, analytics, benchmarking, and product development — transforming CloudNest into a de facto independent controller with respect to the affected data and exposing Verdana to regulatory risk under both GDPR and HIPAA.

---

## 2. Sub-Processor Controls — Prior Specific Written Consent [MH — REQUIRED REDLINE]

**Current DPA Clauses 5.1–5.2 (General Authorisation and Notification):**

- **Clause 5.1:** "Controller grants Processor a general authorisation to engage and replace sub-processors for the performance of the Services."
- **Clause 5.2:** "Processor shall maintain an up-to-date list of sub-processors on its website at cloudnest.co.uk/sub-processors. Controller's continued use of the Services after publication of an updated sub-processor list constitutes consent to the engagement of the new or replacement sub-processor."

**Playbook Requirement 2 [MH]:** Requires prior specific written consent, 30-calendar-day advance notice, right to object, and appended schedule of current sub-processors. A "general authorization" model with deemed consent through inaction is **not acceptable**.

**Redline Recommendation:** Replace Clauses 5.1–5.2 with:

> **"5.1 General Authorisation.** Controller grants Processor a general authorisation to engage and replace sub-processors for the performance of the Services, subject to the following conditions:
>
> (a) Prior to engaging or replacing any sub-processor that will process Personal Data, Processor shall obtain prior specific written consent from Controller.
>
> (b) Processor shall provide Controller with at least thirty (30) calendar days' advance written notice of any proposed sub-engagement or replacement, including: (i) the name and legal entity of the proposed sub-processor; (ii) the country and specific location(s) where Personal Data will be processed; (iii) a description of the processing activities to be performed by the sub-processor; and (iv) the sub-processor's relevant security certifications (e.g., SOC 2 Type II, ISO 27001).
>
> (c) Controller shall have the right to object to any proposed sub-processor within thirty (30) calendar days of receipt of the notice. If Controller objects and the parties are unable to resolve the objection within a reasonable period (not to exceed thirty (30) additional calendar days), Controller shall have the right to terminate the affected services without penalty and with reasonable transition assistance provided by Processor at no additional cost to Controller.
>
> (d) Processor shall maintain an up-to-date list of sub-processors on its website at cloudnest.co.uk/sub-processors for informational purposes, and such list shall be supplemented by a current and complete appended schedule specifying for each sub-processor: the entity name, registered jurisdiction, processing location(s), and description of processing activities performed.
>
> **5.2 Sub-Processor Obligations.** Processor shall ensure that each sub-processor is bound by a written agreement imposing data protection obligations no less protective than those set out in this DPA, including obligations with respect to the confidentiality, security, and lawful processing of Personal Data. Processor shall remain fully liable to Controller for the acts and omissions of its sub-processors to the same extent as Processor would be liable for its own acts and omissions under this DPA."

**Rationale:** The playbook explicitly rejects general authorization with no advance notice and no objection right, noting that such mechanisms "deprive Verdana of meaningful control over the entities that handle its patient data and are inconsistent with the heightened risk profile associated with PHI processing." The current DPA's deemed consent through continued use is particularly problematic for PHI data.

---

## 3. Breach Notification Timeline [MH — REQUIRED REDLINE]

**Current DPA Clause 8.1 (Notification):**
> "Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within seventy-two (72) hours of becoming aware of the breach."

**Playbook Requirement 3 [MH]:** Processor must notify Verdana within **twenty-four (24) hours** of becoming aware of any confirmed or suspected personal data breach. A 72-hour period is "not acceptable" as it "conflates the Processor-to-Controller notification timeline with the Controller-to-regulator notification timeline under GDPR Article 33(1)."

**Redline Recommendation:** Amend Clause 8.1 to read:

> **"8.1 Notification.** Processor shall notify Controller of a Personal Data Breach without undue delay and in any event within **twenty-four (24) hours** of becoming aware of the breach. For purposes of this requirement, "becoming aware" means the point at which Processor has a reasonable degree of certainty that a security incident has resulted in, or is reasonably likely to have resulted in, unauthorized access to, acquisition of, use of, or disclosure of Personal Data.**

> **8.2 Content of Notification.** The notification provided under Section 8.1 shall include, to the extent reasonably available at the time of notification: (a) the nature of the Personal Data Breach, including the attack vector or cause if identified; (b) the categories and approximate number of Data Subjects concerned and the categories and approximate number of Personal Data records concerned; (c) the name and contact details of Processor's data protection point of contact or other designated representative; (d) a description of the likely consequences of the Personal Data Breach, based on Processor's assessment of the information available at the time of notification; and (e) a description of the measures taken or proposed to be taken by Processor to address the Personal Data Breach, including measures to mitigate its possible adverse effects on Data Subjects. Where it is not possible to provide all of the information set out above at the time of the initial notification, Processor shall provide such information in phases without further undue delay as it becomes reasonably available."

**Rationale:** The 72-hour period would leave Verdana with as little as three business days to investigate, scope, and notify its own upstream clients and regulators — "an unworkable timeline given the complexity of healthcare data breach investigations." Verdana's upstream BAAs with hospital systems typically impose notification timelines of 5 to 10 business days from Verdana's discovery of the breach.

---

## 4. Data Location Restrictions [MH — REQUIRED REDLINE]

**Current DPA Schedule 1, Part C (Processing Locations):**
> "Personal Data may be processed in the following locations: London (UK), Frankfurt (DE), Dublin (IE), and **Mumbai (IN)**."

**Playbook Requirement 4 [MH]:** All personal data stored/processed exclusively within the **United States** or the **European Economic Area (EEA)** only, unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis. India does not have an EU adequacy decision.

**Redline Recommendation:** Amend Schedule 1, Part C to read:

> **"Part C: Processing Locations.** Personal Data may be processed in the following locations: London (UK), Frankfurt (DE), and Dublin (IE). Processing of Personal Data in any jurisdiction outside the United States or the European Economic Area (EEA) is prohibited unless Verdana provides express prior written approval for a specific additional jurisdiction on a case-by-case basis. Any such request must be submitted to Associate General Counsel, Privacy in writing and must include: (a) the specific location, including the city and data center facility, where processing would occur; (b) the categories of Personal Data to be processed in that jurisdiction; (c) the legal basis or transfer mechanism relied upon for the transfer; (d) a description of the data protection legal regime in the recipient country, including any government access or surveillance laws that may apply; and (e) a description of any supplementary technical, organizational, or contractual measures implemented to protect the data in the recipient jurisdiction. Processor shall not store or process Personal Data in any jurisdiction not listed in this Schedule 1, Part C, or approved in writing by Controller in advance of such processing."

**Rationale:** The inclusion of Mumbai (IN) as a default processing location is a deal-breaker. India does not have an EU adequacy decision, and storing PHI there raises serious questions about HIPAA obligations. Several of Verdana's hospital clients have contractual provisions explicitly prohibiting or restricting storage of patient data outside the United States.

---

## 5. EU Cross-Border Transfer Safeguards — SCCs and TIA [MH — REQUIRED REDLINE]

**Current DPA Clauses 13.2–13.3 (Appropriate Safeguards and Cooperation):**

- **Clause 13.2:** References "appropriate safeguards" generically for transfers outside EEA/UK without adequacy decisions.
- **Clause 13.3:** "Processor shall use commercially reasonable efforts to provide such information to Controller."

**Playbook Requirement 5 [MH]:** Must incorporate **EU Standard Contractual Clauses (SCCs)**, specifically the version adopted pursuant to Commission Implementing Decision (EU) 2021/914 of June 4, 2021, Module 2 (Controller-to-Processor). Must include **completed Annex I and Annex II**. Must cooperate on a **Transfer Impact Assessment (TIA)** evaluating whether the laws and practices of the recipient country provide essentially equivalent protection to that guaranteed within the EEA. The older 2010 SCCs are no longer valid as of December 27, 2022.

**Redline Recommendation:** Replace Clauses 13.2–13.3 with full SCC Module 2 framework and TIA obligation:

> **"13.1 Processing Locations.** [See Schedule 1, Part C regarding permitted processing locations.]**
>
> **"13.2 Appropriate Safeguards for Transfers Outside the EEA.** For any transfer of Personal Data of EU-based data subjects to a jurisdiction outside the EEA that does not benefit from an EU adequacy decision under GDPR Article 45, Processor shall ensure that the EU Standard Contractual Clauses ("SCCs") are in place, specifically the version adopted pursuant to Commission Implementing Decision (EU) 2021/914 of June 4, 2021. The applicable module is **Module 2 (Controller-to-Processor)**, reflecting Verdana's role as Controller and Processor's role as data importer. The SCCs must include fully completed **Annex I** (identifying the parties to the transfer, describing the transfer and the categories of data subjects and Personal Data, specifying the frequency of the transfer and the retention period, and identifying the competent supervisory authority) and **Annex II** (describing the technical and organizational security measures implemented by the data importer to protect the transferred data). Incomplete or placeholder Annexes are not acceptable.
>
> **"13.3 Transfer Impact Assessment.** In addition to the SCCs, Processor must cooperate with Verdana in conducting and documenting a **Transfer Impact Assessment ("TIA")** that evaluates whether the laws and practices of the recipient country provide a level of data protection that is essentially equivalent to that guaranteed within the EEA. The TIA must consider, among other factors: (a) the legal framework of the recipient country, including government access and surveillance powers; (b) the existence and effectiveness of independent supervisory authorities; (c) the availability of legal remedies for data subjects; and (d) any supplementary measures that may be necessary to ensure adequate protection. The TIA must be completed and documented before any transfer of EU Personal Data to the recipient country commences. Processor shall provide Verdana with all information reasonably necessary to complete the TIA.
>
> **"13.4 Cooperation.** Where Controller reasonably requires additional information regarding the safeguards in place for any international transfer of Personal Data, Processor shall provide such information to Controller subject to Processor's confidentiality obligations to third parties."

**Rationale:** The DPA lists Mumbai (IN) as a processing location — India has no EU adequacy decision. The Schrems II ruling (C-311/18) requires case-by-case assessment of recipient country protections. The generic "appropriate safeguards" formulation does not satisfy GDPR Chapter V (Articles 44–49) obligations and creates direct regulatory exposure for Verdana's German hospital clients.

---

## 6. Liability Floor for Data Protection Breaches [MH — REQUIRED REDLINE]

**Current DPA Clause 15.2 (Limitation of Liability):**
> "Processor's aggregate liability arising from or in connection with this DPA shall not exceed the total fees paid by Controller under the Agreement in the twelve (12) months preceding the claim."

**Playbook Requirement 6 [MH]:** Processor's aggregate liability for data protection claims shall not be capped below the **greater of**: (a) **2× the total annual fees** paid or payable by Verdana under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; **OR** (b) **Five million U.S. dollars ($5,000,000)**. This liability floor must be **separate from and in addition to** any general limitation of liability set forth in the MSA. Data protection liability must be carved out of the MSA's general liability cap.

**Redline Recommendation:** Replace Clause 15.2 with:

> **"15.2 Liability Cap for Data Protection Claims.** Processor's aggregate liability arising from or in connection with data protection breaches, unauthorized processing, violations of this DPA, or failure to comply with Processor's obligations under applicable data protection laws shall not be capped below the **greater of**: (a) **two times (2×) the total annual fees** paid or payable by Controller under the Agreement in the twelve (12) months immediately preceding the event giving rise to the claim; **OR** (b) **Five million U.S. dollars ($5,000,000)**. This liability floor applies specifically to data protection-related claims and must be **separate from and in addition to** any general limitation of liability set forth in the Master Services Agreement ("MSA"). Data protection liability must be carved out of the MSA's general liability cap. The trailing twelve (12)-month fee figure under the current pricing structure is $1,400,000.00; therefore, the minimum acceptable liability cap for data protection claims under the current fee structure is $5,000,000 (since $5,000,000 is greater than 2×$1,400,000 = $2,800,000)."

**Rationale:** The potential exposure from a data breach involving Verdana's data set — which includes PHI, partial Social Security numbers, ICD-10 diagnosis codes, medical record numbers, and insurance identifiers for up to 8.2 million patients — vastly exceeds typical contract values. HIPAA regulatory fines can reach $2,134,831 per violation category per calendar year; GDPR administrative fines for violations of Article 28 or Chapter V transfer obligations can reach €20 million or 4% of worldwide annual turnover; class action litigation costs for healthcare data breaches in the United States routinely exceed $10 million, with per-record settlement costs typically ranging from $100 to $300 per affected individual. A liability cap set at the trailing 12-month fees is "grossly insufficient to cover even a fraction of Verdana's potential exposure and provides no meaningful deterrent against Processor negligence."

---

## 7. Annual Audit Rights — On-Site and Third-Party [MH — REQUIRED REDLINE]

**Current DPA Clauses 10.1–10.4 (Audit Rights):**

- **Clause 10.1:** "Processor shall make available to Controller its most recent SOC 2 Type II audit report and ISO 27001 certificate in satisfaction of Controller's audit rights."
- **Clause 10.2:** Reports available "no more than once per calendar year, upon Controller's written request."
- **Clause 10.3:** Audits require "not less than forty-eight (48) hours' advance written notice."
- **Clause 10.4:** "Controller shall treat all audit reports, certificates, and related materials provided by Processor under this Clause 10 as Confidential Information of Processor."

**Playbook Requirement 7 [MH]:** DPA must grant Verdana, or a qualified third-party auditor designated by Verdana, the right to conduct at least **one (1) audit per calendar year** of Processor's data processing facilities, systems, policies, and practices. **First annual audit** at Processor's **sole cost and expense**. Additional audits at Verdana's cost unless triggered by (a) a confirmed or suspected personal data breach involving Verdana's data, or (b) Verdana's reasonable belief, supported by documented evidence, that Processor is in material non-compliance with the DPA or applicable data protection laws. Provision of SOC 2/ISO 27001 reports does **not** satisfy the audit right and cannot be accepted as a substitute for on-site or third-party audit access.

**Redline Recommendation:** Replace Clauses 10.1–10.4 with:

> **"10.1 Audit Rights.** Verdana, or a qualified third-party auditor designated by Verdana, shall have the right to conduct at least one (1) audit per calendar year of Processor's data processing facilities, systems, policies, and practices to the extent relevant to the processing of Verdana's Personal Data. The first annual audit in each calendar year shall be conducted at Processor's sole cost and expense. Additional audits requested by Verdana in the same calendar year shall be at Verdana's cost, unless the additional audit is triggered by: (a) a confirmed or suspected Personal Data Breach involving Verdana's Data, or (b) Verdana's reasonable belief, supported by documented evidence, that Processor is in material non-compliance with this DPA or applicable data protection laws. In such circumstances, the cost of the additional audit shall be borne by Processor.
>
> **"10.2 Scope of Audits.** The scope of audits may include, without limitation: on-site physical inspections of data centers, offices, and other facilities where Verdana's Personal Data is processed or stored; review of Processor's information security policies, procedures, and technical controls; interviews with Processor personnel responsible for data protection and information security; and technical testing, including vulnerability scanning and penetration testing, as reasonably agreed between the parties.
>
> **"10.3 Audit Conditions.** Processor may impose reasonable conditions on audits, such as reasonable advance notice (e.g., forty-eight (48) hours' written notice), execution of confidentiality agreements by auditors, and scheduling audits during normal business hours to minimize operational disruption. Such conditions are acceptable provided they do not have the effect of substantially limiting or preventing the audit from being conducted.
>
> **"10.4 Processor Cooperation.** Processor shall provide reasonable cooperation and access in connection with any audit. The provision of SOC 2 Type II audit reports and ISO 27001 certificates is a valuable supplement to the audit right and is encouraged. However, such reports and certificates do **not** satisfy the audit right and cannot be accepted as a substitute for on-site or third-party audit access. SOC 2 and ISO 27001 reports are backward-looking, cover a defined audit period, and are scoped to the certifying auditor's assessment criteria — they do not address the Controller's right to verify compliance with the specific terms of this DPA, including data processing instructions, sub-processor controls, data location restrictions, and breach response procedures.
>
> **"10.5 Confidentiality of Audit Materials."** Controller shall treat all audit reports, certificates, and related materials provided by Processor under this Clause 10 as Confidential Information of Processor, subject to the proviso that such materials may be disclosed to applicable supervisory authorities, as required by law, or as ordered by a court of competent jurisdiction."

**Rationale:** GDPR Article 28(3)(h) requires that the Processor "make available to the controller all information necessary to demonstrate compliance with the obligations laid down in this Article and allow for and contribute to audits, including inspections, conducted by the controller or another auditor mandated by the controller." A DPA that eliminates on-site and third-party audit rights and substitutes only report-sharing fails to meet this mandatory obligation and deprives Verdana of a critical compliance verification tool, especially given that Verdana processes PHI and is itself subject to audit by HHS/OCR and its Covered Entity clients.

---

## 8. DSAR Assistance Within 5 Business Days [MH — REQUIRED REDLINE]

**Current DPA Clauses 6.1–6.3 (Data Subject Rights):**

- **Clause 6.1:** "Processor shall, taking into account the nature of the processing, assist Controller by appropriate technical and organisational measures, insofar as this is possible, for the fulfilment of Controller's obligation to respond to requests from Data Subjects exercising their rights under Applicable Data Protection Laws."
- **Clause 6.2:** "If Processor receives a request from a Data Subject directly... Processor shall promptly redirect the request to Controller and shall not respond to the Data Subject directly unless instructed to do so by Controller in writing."
- **Clause 6.3:** "Where Processor makes available self-service tools or administrative interfaces that enable Controller to access, modify, export, or delete Personal Data, Controller shall use such tools as the primary means of responding to Data Subject requests before requesting additional assistance from Processor under this Clause 6."

**Playbook Requirement 8 [MH]:** Processor must provide reasonable assistance within **five (5) business days** of receiving Verdana's written request for assistance. A 30-calendar-day assistance period is "specifically rejected as incompatible with Verdana's regulatory obligations" because it "would consume the entire GDPR response window before Verdana even begins its own review and compilation process."

**Redline Recommendation:** Add new Clause 6.1–6.3 with specific timeline:

> **"6.1 DSAR Assistance.** Processor shall provide reasonable assistance to Verdana in responding to data subject access requests ("DSARs"), data portability requests, erasure requests, restriction requests, objection requests, and any other requests from data subjects exercising their rights under GDPR (Articles 15–22), CCPA/CPRA, or other applicable data protection laws. Such assistance must be provided within **five (5) business days** of Processor's receipt of Verdana's written request for assistance.
>
> **"6.2 Meaning of Reasonable Assistance."** "Reasonable assistance" includes, without limitation: promptly searching Processor's systems for the relevant data subject's Personal Data; extracting and providing the data to Verdana in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, XML); implementing erasure or restriction instructions as directed by Verdana; and providing written confirmation that the requested action has been completed. The Processor may not charge additional fees for providing DSAR assistance unless the volume of requests is unreasonable and materially exceeds what was contemplated at the time of contracting, in which case any additional fees must be agreed in writing before being incurred.
>
> **"6.3 Self-Service Tools.** Where Processor makes available self-service tools or administrative interfaces that enable Controller to access, modify, export, or delete Personal Data, Controller shall use such tools as the primary means of responding to Data Subject requests. Processor shall make such self-service tools available within ten (10) business days of a written request from Controller and shall provide reasonable training to Controller's personnel on the use of such tools."

**Rationale:** Under GDPR Article 12(3), controllers must respond to data subject requests within approximately 30 calendar days of receipt. Under CCPA/CPRA, the response deadline is 45 calendar days. These are the deadlines by which Verdana must deliver a **complete response** to the data subject — which requires Verdana to receive the Processor's data extraction, compile the complete response (potentially integrating data from multiple Processors and internal systems), conduct legal review, and deliver the response. A Processor assistance timeline of 30 calendar days would "consume the entire GDPR response window before Verdana even begins its own review and compilation process, making timely compliance functionally impossible."

---

## 9. Data Return and Certified Destruction Post-Termination [MH — REQUIRED REDLINE]

**Current DPA Clauses 12.1–12.3 (Data Return and Deletion):**

- **Clause 12.1:** "Upon termination or expiry of the Agreement, Processor shall delete all Personal Data within **one hundred and eighty (180) calendar days** of the effective date of termination. Controller may request a copy of its data within the first thirty (30) days following termination."
- **Clause 12.2:** "Processor may retain Personal Data to the extent required by Applicable Data Protection Laws or where retention is necessary for the establishment, exercise, or defence of legal claims."
- **Clause 12.3:** "Processor shall determine the method and format of data return and deletion in its reasonable discretion, unless otherwise agreed by the Parties in writing."

**Playbook Requirement 9 [MH]:** Upon termination/expiration, or at any earlier time upon Verdana's written request:
  - (a) **Data Return:** Processor must return all Personal Data to Verdana in a structured, commonly used, and machine-readable format within **thirty (30) calendar days** of the effective date of termination or expiration (or within thirty (30) calendar days of Verdana's written request, if earlier).
  - (b) **Certified Destruction:** Following return of data (or following expiration of the 30-day return period if Verdana elects not to request return), Processor must **certify in writing** the complete and irreversible destruction of all copies of Personal Data, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium. Certification must be delivered within **sixty (60) calendar days** of the effective date of termination or expiration. Certification must be signed by an officer of Processor at the level of Vice President or above and must affirmatively confirm that no copies of Controller Personal Data remain in Processor's systems, any sub-processor's systems, or any other storage medium under Processor's or its sub-processors' control.
  - Processor may not retain any copies beyond 60 days unless required by specific provision of applicable law. In the event of legally mandated retention, Processor must: (i) inform Verdana in writing of the specific legal requirement; (ii) limit all processing of retained data to the minimum necessary; and (iii) continue to protect retained data in accordance with DPA's security and confidentiality obligations, which shall survive termination for this purpose.

**Redline Recommendation:** Replace Clauses 12.1–12.3 with:

> **"12.1 Data Return Upon Termination.** Upon termination or expiration of the Agreement, or at any earlier time upon Verdana's written request, Processor must return all Personal Data to Verdana in a structured, commonly used, and machine-readable format (e.g., CSV, JSON, encrypted file transfer) within **thirty (30) calendar days** of the effective date of termination or expiration (or within thirty (30) calendar days of Verdana's written request, if earlier). Processor must cooperate with Verdana to ensure that the returned data is complete, accurate, and usable by Verdana without additional processing or conversion by Processor.
>
> **"12.2 Certified Destruction."** Following the return of data (or following the expiration of the 30-day return period, if Verdana elects not to request return), Processor must **certify in writing** the complete and irreversible destruction of all copies of Personal Data, including copies residing in backups, archives, disaster recovery environments, test environments, and any other storage medium. The certification must be delivered to Verdana within **sixty (60) calendar days** of the effective date of termination or expiration. The certification must be signed by an officer of Processor at the level of Vice President or above and must affirmatively confirm that no copies of Controller Personal Data remain in Processor's systems, any sub-processor's systems, or any other storage medium under Processor's or its sub-processors' control.
>
> **"12.3 Retention Exceptions."** Processor may not retain any copies of Controller Personal Data after the 60-day certified destruction deadline unless retention is required by a specific provision of applicable law (e.g., a statutory recordkeeping obligation, a litigation hold, or a regulatory preservation order). In the event of legally mandated retention, Processor must: (i) inform Verdana in writing of the specific legal requirement necessitating retention, including a citation to the applicable law or order; (ii) limit all processing of the retained data to the minimum necessary to comply with the legal requirement; and (iii) continue to protect the retained data in accordance with this DPA's security and confidentiality obligations, which shall survive termination for this purpose."

**Rationale:** The current DPA's 180-day deletion period exceeds the playbook's 30-day return / 60-day destruction floor and, more critically, makes **deletion the default obligation** rather than return. The playbook requires an affirmative data return right. The absence of a certified destruction requirement with officer-level signature is a significant gap. Extended retention periods create a prolonged period of risk exposure during which data remains in Processor's custody without active oversight or operational justification. The officer-level certification of destruction provides Verdana with an evidentiary record that can be produced to regulators, clients, and auditors.

---

## 10. GDPR Article 28 Compliance [MH — REQUIRED REDLINE]

**Current DPA Status:** Multiple Clauses partially address Article 28(3) obligations but all fall below the playbook's Must-Have standard (see individual redlines above).

**Playbook Requirement 10 [MH]:** For any DPA covering Personal Data of EU-based data subjects, the DPA must contain **all mandatory processor obligations** set out in GDPR Article 28(3)(a)–(h), including:
  - (a) Processing on documented instructions only
  - (b) Confidentiality of authorized persons
  - (c) Technical and organizational security measures (GDPR Article 32)
  - (d) Sub-processor controls (Article 28(2) and (4))
  - (e) Assistance with data subject rights
  - (f) Assistance with security, breach notification, DPIAs, and prior consultation (Articles 32–36)
  - (g) Data return and deletion post-termination
  - (h) Information and audit rights

**Redline Recommendation:** Given that the individual redlines above (Requirements 1–9) address each of the Article 28(3)(a)–(h) obligations, the comprehensive redline of the entire DPA per the recommendations in this memorandum will bring the DPA into full compliance with GDPR Article 28(3). No additional redline is required beyond the consolidated changes specified in this memorandum, provided all ten prior redlines are implemented.

**Rationale:** The Schrems II decision requires that controllers and processors conduct a case-by-case assessment of the adequacy of protections in the recipient country and implement supplementary measures where necessary. A DPA that omits any of the foregoing Article 28(3) obligations with respect to EU Personal Data places Verdana in breach of its upstream contractual obligations and creates direct regulatory exposure under the GDPA. Given that Verdana processes data of approximately 3,200 EU-based data subjects through two hospital clients that operate facilities in Germany, these clients have contractually required Verdana to ensure full GDPR Article 28 compliance in all downstream processing arrangements involving their patients' Personal Data.

---

## 11. HIPAA Business Associate Agreement Requirements [MH — GAP FLAG]

**Current DPA Status:** The DPA does not appear to incorporate Business Associate Agreement (BAA) terms compliant with 45 CFR § 164.502(e) and § 164.504(e), or a separate executed BAA.

**Playbook Requirement 11 [MH]:** Where the Processor will access, receive, maintain, create, or transmit Protected Health Information (PHI) as defined under HIPAA, the DPA must either incorporate BAA terms fully compliant with HIPAA, or be accompanied by a separate executed BAA reviewed and approved by Martin Chu or his designee.

**Analysis:** VerdanaCare's production environment contains PHI (ICD-10 diagnosis codes, medical record numbers, insurance identifiers, appointment histories). Per the 2016 HIPAA cloud computing guidance, any cloud hosting provider that maintains PHI on behalf of a covered entity or business associate is itself a Business Associate, regardless of whether the provider accesses the data in the ordinary course of its operations.

**Redline Recommendation:** Either:
  - (a) Incorporate BAA terms into the DPA itself, addressing at minimum: permitted uses and disclosures of PHI; Processor's obligation to implement appropriate administrative, physical, and technical safeguards; HIPAA breach notification requirements; flow-down of BAA obligations to subcontractors; requirements to return or destroy PHI upon termination; requirements to make internal practices, books, and records available to the Secretary of HHS; and the right of Verdana to terminate the Agreement if Processor is found to have committed a material breach of the BAA; OR
  - (b) Confirm that a separate BAA is being negotiated concurrently by Martin Chu and provide a status update, but **do not assume** the gap will be addressed in a separate workstream. All gaps in the DPA itself must be documented in the issue memorandum regardless.

**Rationale:** A cloud hosting provider that hosts an application or database containing PHI qualifies as a "Business Associate" under HIPAA even if it does not directly access, view, or use the PHI in the ordinary course of its operations. Proceeding with a Processor engagement that involves the processing of PHI without a compliant BAA in place — whether incorporated into the DPA or executed as a separate agreement — is prohibited and constitutes a HIPAA violation.

---

## 12. Bilateral Amendment Process [MH — REQUIRED REDLINE]

**Current DPA Clauses 17.1–17.2 (Unilateral Amendment):**

- **Clause 17.1:** "Processor reserves the right to update this DPA from time to time to reflect changes in applicable law or Processor's practices. Updated versions will be posted to Processor's website and shall become effective fifteen (15) calendar days after posting. Controller is responsible for periodically reviewing the current version of this DPA as posted on Processor's website. The most current version of this DPA supersedes all previous versions and constitutes the binding terms applicable to the processing of Personal Data by Processor on behalf of Controller."
- **Clause 17.2:** "Processor shall use commercially reasonable efforts to notify Controller of material changes to this DPA by email to the address associated with Controller's account. However, Processor's failure to provide such notification shall not affect the validity or enforceability of the updated DPA, and Controller's continued use of the Services following the effective date of any update shall constitute Controller's acceptance of the updated terms."

**Playbook Requirement 12 [MH]:** DPA must require that any amendment, modification, supplement, or waiver of any provision of the DPA be made in writing and signed by duly authorized representatives of both Verdana and the Processor. **No unilateral amendment clauses** — unilaterial amendment clauses are "not acceptable under any circumstances."

**Redline Recommendation:** Replace Clauses 17.1–17.2 with:

> **"17.1 Amendments.** Any amendment, modification, supplement, or waiver of any provision of this DPA must be made in writing and signed by duly authorized representatives of both Controller and Processor. No amendment shall be effective unless it satisfies this bilateral consent requirement."
>
> **"17.2 Unilateral Amendment Prohibited.** Neither Party may unilaterally amend, modify, or supplement the terms of this DPA. Any provision attempting to condition the effectiveness of DPA amendments on anything other than mutual written consent, including but not limited to deemed acceptance through continued use of the Services, posting of revised terms on a website, or notice periods unilaterally determined by one Party, is hereby declared void."

**Rationale:** A DPA is a binding legal agreement that allocates data protection obligations, liabilities, and rights between two contracting parties. Allowing one party to unilaterally change the terms of the DPA after execution fundamentally undermines the purpose and integrity of the agreement. Material protections that Verdana negotiated — including breach notification timelines, liability caps, audit rights, sub-processor controls, data location restrictions, and breach response procedures — could be silently weakened, modified, or eliminated through a unilateral amendment mechanism. This risk is especially pronounced where the DPA controls over the MSA on data protection matters (as is standard under Verdana's MSA template), because a unilateral DPA amendment could effectively modify the parties' commercial relationship without Verdana's knowledge or consent.

---

## 13. Governing Law and Jurisdiction Alignment [MH — REQUIRED REDLINE]

**Current DPA Clause 18.1 (Governing Law and Jurisdiction):**
> "This DPA shall be governed by and construed in accordance with the laws of England and Wales, with exclusive jurisdiction in the courts of Manchester."

**Current MSA Terms (Sections 16.1–16.2):**
- **MSA Section 16.1:** "This Agreement shall be governed by and construed in accordance with the laws of the State of Texas, without regard to its conflict of laws principles."
- **MSA Section 16.2:** "The parties irrevocably submit to the exclusive jurisdiction of the state and federal courts located in Travis County, Texas."

**Playbook Requirement 13 [MH]:** DPA's governing law and jurisdiction clause must align with the governing law and jurisdiction of the underlying MSA, unless there is a specific and documented legal reason to deviate. A DPA governed by a different jurisdiction creates a split-jurisdiction problem with significant practical and legal consequences.

**Redline Recommendation:** Amend DPA Clause 18.1 to align with the MSA:

> **"18.1 Governing Law and Jurisdiction.** This DPA shall be governed by and construed in accordance with the laws of the State of Texas, without regard to its conflict of laws principles. The parties irrevocably submit to the exclusive jurisdiction of the state and federal courts located in Travis County, Texas, for the resolution of any dispute arising out of or relating to this DPA, except that the DPA's supremacy clause in Section 14.3 (DPA control over data protection matters) shall not be construed to extend the DPA's jurisdictional reach beyond the contractual relationship between the Parties, and any controversy involving both commercial and data protection dimensions shall be heard in the courts of Travis County, Texas, having jurisdiction over the MSA, with such court applying the applicable data protection standards set forth herein to the extent relevant to the data protection claims presented.**

Alternatively, if CloudNest insists on England and Wales governing law, the DPA must include a documented legal justification reviewed and approved by Martin Chu explaining why the governing law divergence is required (e.g., regulatory requirement for SCCs), and the MSA's DPA supremacy clause (Section 14.3) must be revised to clarify that jurisdictional alignment follows the MSA terms for all matters, including data protection.

**Rationale:** The split-jurisdiction problem is significant: MSA = Texas law/Travis County courts; DPA = England & Wales/Manchester courts. The MSA contains a DPA supremacy clause stating that "the DPA shall control with respect to all data protection matters." This creates uncertainty about which court has jurisdiction to determine whether a particular issue is a "data protection matter" (subject to the DPA's jurisdiction clause) or a "commercial matter" (subject to the MSA's jurisdiction clause). Parallel proceedings in two countries under different substantive laws increase litigation costs, delay resolution, and create uncertainty about forum authority on mixed questions. This issue must be addressed in DPA negotiations.

---

## Split Jurisdiction Risk Analysis

**Critical Structural Issue:** MSA Section 14.3 (DPA Supremacy) states: "In the event of any conflict or inconsistency between this Agreement and the Data Processing Addendum attached as Exhibit C, the Data Processing Addendum shall control with respect to all data protection matters, including but not limited to the processing of personal data, security obligations, breach notification, and cross-border data transfers."

**Consequences of Current Configuration:**
- Data protection disputes could be litigated in Manchester (England) while commercial disputes (fees, termination, SLA credits) are litigated in Travis County (Texas)
- Parallel proceedings in two countries under different substantive laws are possible
- Conflicting legal standards on identical facts
- Increased litigation costs and delayed resolution
- Uncertainty about which forum decides "data protection matter" vs "commercial matter"

**Recommended Resolution:** Align DPA governing law and jurisdiction with the MSA (Texas/Travis County), as recommended in Requirement 13 above. If CloudNest insists on England and Wales governing law, a documented legal justification reviewed and approved by Martin Chu is required, and the MSA's DPA supremacy clause must be revised to clarify jurisdictional alignment.

---

## Summary of All Deal-Blocker Issues (Must-Have Violations)

| # | Playbook Requirement | Current DPA Deficiency | Redline Priority |
|---|---|---|---|
| 1 | Req 1: Processing on Controller's instructions | Clause 2.1 permits "legitimate business purposes," service improvement, analytics, benchmarking, product development | PRIORITY 1 |
| 2 | Req 2: Sub-processor prior specific written consent | General authorisation; deemed consent through continued use; no 30-day notice; no right to object | PRIORITY 1 |
| 3 | Req 3: Breach notification within 24 hours | 72-hour notification period | PRIORITY 1 |
| 4 | Req 4: Data location U.S. or EEA only | Mumbai (IN) listed as default processing location; no case-by-case approval mechanism | PRIORITY 1 |
| 5 | Req 5: EU SCCs and TIA | No 2021 SCCs (Module 2) with completed Annex I/II; no TIA framework | PRIORITY 1 |
| 6 | Req 6: Liability floor | Cap at 12-month fees only; no greater of 2× annual fees or $5M data protection floor | PRIORITY 1 |
| 7 | Req 7: Annual audit rights | SOC 2/ISO reports substitute for on-site audit rights; no annual audit right at Processor's sole cost | PRIORITY 2 |
| 8 | Req 8: DSAR assistance within 5 business days | No specific timeline; "insofar as this is possible" standard insufficient | PRIORITY 1 |
| 9 | Req 9: Data return and certified destruction | 180-day deletion; no data return right; no certified destruction with officer signature; broad retention exceptions | PRIORITY 2 |
| 10 | Req 10: GDPR Art. 28 compliance | Multiple mandatory obligations missing or inadequate across all clauses | PRIORITY 3 |
| 11 | Req 11: HIPAA BAA | BAA obligations completely absent from DPA | PRIORITY 3 |
| 12 | Req 12: Bilateral amendment | Unilateral amendment clauses (Clauses 17.1–17.2) | PRIORITY 1 |
| 13 | Req 13: Governing law alignment | England/Wales vs. Texas/Travis County conflict; split-jurisdiction risk | PRIORITY 4 |

**Nice-to-Have Gaps (non-deal-blockers but should be addressed):**
- 5.1 Processor cybersecurity insurance minimum
- 5.2 DPIA cooperation
- 5.3 Processor personnel background checks
- 5.4 Annual security posture reporting
- 5.5 Notification of regulatory inquiries

---

## Recommended Negotiation Strategy and Timeline

**Target:** Complete DPA negotiation and execution prior to MSA effective date of May 1, 2025.

**Current Status:** As of April 4, 2025, the MSA has been fully executed but Exhibit C (DPA) remains under review.

**Negotiation Runway:** Target completion prior to April 25, 2025 (per internal summary), allowing a minimum of ten (10) calendar days for negotiation runway before the target completion date.

**Priority Negotiation Order:**
1. **Critical Risk items** (must resolve before contract execution): Requirements 1–6, 8, 12 (processing instructions, sub-processor consent, breach notification, data location, SCCs/TIA, liability floor, DSAR timeline, bilateral amendments)
2. **High Risk items** (escalate to Rebecca Stahl if not resolved within two negotiation rounds): Requirements 7, 9 (audit rights, data return/destruction)
3. **Medium Risk items** (may be subject to documented compromise): Nice-to-Have provisions 5.1–5.5

**Escalation Path:**
- Step 1: Reviewing attorney prepares comprehensive issue memorandum (this document)
- Step 2: Circulate to Martin Chu for initial review, validation of risk classifications, and prioritization
- Step 3: Martin Chu conducts initial negotiation round with CloudNest's designated legal contact (Fiona Alderton, Senior Legal Counsel, fiona.alderton@cloudnest.co.uk)
- Step 4: If any Must-Have items remain unresolved after two rounds, escalate to Rebecca Stahl, General Counsel, with written recommendation
- Step 5: Outside counsel issue memorandum serves as Step 1; Martin Chu proceeds from Step 2

**CloudNest Legal Contact:** Fiona Alderton, Senior Legal Counsel  
**Email:** fiona.alderton@cloudnest.co.uk  
**Phone:** To be determined during negotiation  

---

## Conclusion

The CloudNest DPA v6.3 contains **thirteen Must-Have deficiencies** against Verdana's DPA Negotiation Playbook v4.1, spanning every core data protection obligation category. Additionally, the DPA creates a **critical split-jurisdiction risk** by governing law and jurisdiction clause that directly conflicts with the MSA terms. **No personal data may be transferred to CloudNest's environment until the DPA is finalized and executed.**

The redline recommendations in this memorandum, if implemented, would bring the DPA into full compliance with the playbook's Must-Have requirements and resolve the split-jurisdiction risk. The negotiation target is April 25, 2025, with execution required before the MSA effective date of May 1, 2025.

---

**Distribution:** R. Stahl (General Counsel), M. Chu (Associate GC, Privacy), S. Lindgren (Kellworth & Dane LLP), J. Reeves (Kellworth & Dane LLP), IT Operations, Finance

**Prepared by:** DPA Review Team  
**Date:** April 4, 2025  
**Classification:** CONFIDENTIAL — ATTORNEY-CLIENT PRIVILEGED / WORK PRODUCT  
