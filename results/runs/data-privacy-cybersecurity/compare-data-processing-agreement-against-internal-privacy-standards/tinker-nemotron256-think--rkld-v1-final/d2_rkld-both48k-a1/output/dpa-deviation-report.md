**[BELLWEATHER HEALTH SYSTEMS, INC. - DATA PROCESSING AGREEMENT DEVIATION REPORT]**

**[Bellweather DPA Deviation Report — Vendor DPA: Cumulus Digital Solutions, LLC (cumulus-dpa-v2025-04-10.docx)]**
**[Review Date: April 2025]**
**[Reviewer: Bellweather Privacy Office & Legal Department]**

***

**[EXECUTIVE SUMMARY]**

This report identifies and documents all material deviations between the Cumulus Digital Solutions, LLC Data Processing Agreement (DPA) (version dated April 10, 2025) and Bellweather Health Systems, Inc.'s Data Processing Standards Playbook (Version 4.2, adopted January 15, 2025).

The review was conducted in accordance with the Bellweather Playbook's tiered risk classification framework (Domains 1–14). All engagements involving the processing of Protected Health Information (PHI) trigger automatic Tier 1 classification for HIPAA-specific requirements (Playbook Section 4.2).

The cumulative deviation analysis reveals **16 Tier 1 deviations** and **3 Tier 2 deviations** in the DPA. The most critical violations relate to:

- Breach notification timelines (72 hours vs. 24 hours; "confirmation" vs. "discovery" trigger)
- Data deletion window (90 days vs. 30 days)
- Liability cap ($1× ACV vs. 3× ACV minimum; uncapped preferred)
- Insurance coverage ($5M/$10M vs. $10M/$20M required)
- Cross-border data transfers (permitted without consent vs. prohibited without written consent)
- Derived Data retention (indefinite vs. prohibited)
- Security Incident definition (excludes attempted access vs. includes attempted access)
- Audit rights (questionnaire/SOC 2 only vs. on-site and remote audit as primary right)
- Data Subject Rights (15 business days vs. 5 business days)
- Documented instructions (no mechanism for supplemental instructions vs. required)
- Sub-processor flow-down ("substantially similar" vs. "equivalent")
- Sub-processor liability (limited to "commercially reasonable efforts" vs. full liability)
- Security measures (encryption at rest not AES-256; MFA not implemented)
- De-identification restrictions (unrestricted vs. restricted without Controller consent)

Given the PHI engagement context (1.4 million active patient-user accounts), all Tier 1 deviations are non-negotiable absent written approval from the Chief Privacy Officer (CPO) and General Counsel (GC). Two Tier 2 deviations are elevated to Tier 1 due to PHI engagement and high-volume data processing (>500,000 data subjects).

***

**[METHODOLOGY]**

This deviation report was produced by systematically comparing the Cumulus DPA (including main body, Exhibit A, and Exhibit B/HIPAA BAA) against the Bellweather Data Processing Standards Playbook v4.2 and the HIPAA Addendum Requirements Checklist v2.1 (adopted March 1, 2025).

The review framework included:

1. **Playbook Domain Mapping**: Each DPA section was mapped to the corresponding Playbook domain and requirement number.
2. **Tier Classification**: All deviations were classified as Tier 1 (Critical), Tier 2 (High, Strong Preference), or Tier 3 (Medium, Negotiable) per Playbook Section 3.
3. **HIPAA Elevation**: All HIPAA-specific requirements were automatically classified as Tier 1 per Playbook Section 4.2 ("Elevated Review for PHI Engagements").
4. **High-Volume/High-Value Elevation**: Engagements involving >500,000 data subjects (>50% of Bellweather's 1.4M patient-user base) automatically elevate all Tier 2 requirements to Tier 1 per Playbook Section 4.2.

For each deviation, this report identifies:
- The specific Playbook domain and requirement number
- The mandatory language from the Playbook
- The DPA language that creates the deviation
- The risk level tier and rationale
- The negotiation position (mandatory minimum, fallback position)
- The risk to Bellweather if the deviation remains uncorrected

All regulatory references are to the HIPAA Privacy Rule (45 CFR Part 164), the HITECH Act (42 USC §§ 17921–17954), and applicable state privacy laws.

***

**[SECTION 1: ALL DEVIATIONS BY PLAYBOOK DOMAIN]**

***[Domain 1: Definitions (Tier 1 — Critical)]***

**Requirement 1.1**: Comprehensive definitions of all key terms.
- **Playbook Mandatory Language**: Definitions of Personal Data, Protected Health Information, Processor, Controller, Sub-processor, Data Subject, Security Incident, Documented Instructions, Derived Data, and Applicable Law must be substantively consistent with Bellweather's Playbook definitions (Section 2) and must not narrow the scope of protection intended by Bellweather's standards.
- **DPA Deviation**: DPA Section 1.17 defines "Security Incident" as "any confirmed, unauthorized access to, or acquisition of, Customer Data that compromises the security, confidentiality, or integrity of such Customer Data. For the avoidance of doubt, 'Security Incident' does not include (a) unsuccessful access attempts, including pings, port scans, denial-of-service attacks, or other network-level attacks on firewalls or networked systems; or (b) routine security testing or scanning activity conducted by or on behalf of Processor."
- **Risk**: Severely narrows the definition of Security Incident to exclude attempted access events (pings, port scans, DoS, etc.), which undermines Bellweather's breach detection and notification obligations. The Playbook explicitly requires the definition to "encompass both confirmed and suspected unauthorized access, acquisition, use, or disclosure of Personal Data or PHI" and "must not be limited solely to 'confirmed' incidents" (Playbook Section 4.2). The DPA also excludes "routine security testing or scanning activity" from the definition, which is inconsistent with the Playbook requirement that "such events must still be logged and available for review, even if they do not individually trigger formal breach notification."
- **Negotiation Position**: Mandatory revision to define "Security Incident" as "any confirmed or suspected unauthorized access to, acquisition of, use of, or disclosure of Personal Data or PHI that compromises or may compromise the security, confidentiality, or integrity of such data." Must include attempted access events and must not exclude unsuccessful attempts, pings, port scans, or routine network probes.

**Requirement 1.2**: Security Incident definition — confirmed or suspected; no exclusion of unsuccessful attempts.
- **Playbook Mandatory Language**: "Security Incident means any confirmed or suspected unauthorized access to, acquisition of, use of, or disclosure of Personal Data or PHI that compromises or may compromise the security, confidentiality, or integrity of such data. The definition must not be limited solely to 'confirmed' incidents. It must not categorically exclude unsuccessful access attempts, as such events may indicate vulnerabilities requiring investigation and reporting."
- **DPA Deviation**: As above.
- **Risk**: Tier 1 deviation (PHI engagement, automatically Tier 1). The DPA's narrow definition creates a gap in breach detection and notification.
- **Negotiation Position**: Revise to "Security Incident means any confirmed or suspected unauthorized access to, acquisition of, use of, or disclosure of Personal Data or PHI that compromises or may compromise the security, confidentiality, or integrity of such data. The definition must not exclude 'unsuccessful attempts, port scans, or network probes' or 'routine security testing or scanning activity.'"

***[Domain 2: Scope of Processing (Tier 1 — Critical)]***

**Requirement 2.1**: Clear, comprehensive description of subject matter, nature, purpose, and duration of processing.
- **Playbook Mandatory Language**: The DPA must clearly describe the subject matter, nature, purpose, and duration of processing, the types of Personal Data and PHI processed, and the categories of Data Subjects whose data is subject to processing. Vague or open-ended descriptions are insufficient.
- **DPA Deviation**: DPA Section 2.2 describes the "Nature and Purpose of Processing" in Exhibit A as "Processor Processes Customer Data to provide the Services as described in the MSA." While specific data categories are listed, the processing scope is not detailed enough to enable Bellweather to verify that the Processor's activities are consistent with Bellweather's documented instructions and Applicable Law.
- **Risk**: Severity is moderate; the Exhibit A does provide some data categories. However, the DPA body's description is insufficient, and the Exhibit A may not be sufficient to meet the Playbook's requirement for a "processing description exhibit."
- **Negotiation Position**: Mandatory revision to require the DPA body to include a detailed processing description exhibit (DMA-2.2 format) with specific categories of data, data subjects, processing activities, and volume.

**Requirement 2.2**: Processing description exhibit with data categories, data subject categories, activities, volume.
- **Playbook Mandatory Language**: The DPA must include a processing description exhibit (DMA-2.2) that specifies: (a) Categories of Data (specific categories of Personal Data and PHI) including patient names, dates of birth, medical record numbers, diagnoses/ICD-10 codes, appointment histories, care plan details, provider names, email addresses, phone numbers, home addresses, preferred language, insurance member IDs, IP addresses, device identifiers, browser fingerprints, session timestamps, geolocation data, patient satisfaction scores, engagement metrics, and communication preference profiles; (b) Categories of Data Subjects (patient-users, healthcare providers, administrative staff, etc.); (c) Processing Activities (secure messaging, appointment reminder delivery, patient satisfaction surveys, care plan notifications, data hosting and storage, analytics and reporting, technical support); (d) Volume (approx. 1.4 million patient-user records; approx. 2.5 million monthly processing transactions).
- **DPA Deviation**: DPA Exhibit A provides data categories and subjects but lacks specific processing activities (only references "Services as described in the MSA") and volume. The volume is stated as "approximately 1.4 million Data Subjects" but no monthly transaction volume.
- **Risk**: The DPA's processing description is incomplete and does not meet the Playbook's requirement for a detailed processing description exhibit.
- **Negotiation Position**: Mandatory revision to include the processing description exhibit (DMA-2.2) with all required elements, including specific processing activities and volume metrics.

***[Domain 3: Controller Instructions (Tier 1 — Critical)]***

**Requirement 3.1**: Processing only on documented instructions; supplemental instructions mechanism.
- **Playbook Mandatory Language**: "Processor shall process Personal Data only in accordance with Controller's documented instructions, whether set forth in this DPA, any exhibit or schedule hereto, or provided by Controller during the term in writing (including by email from an authorized contact). Processor shall promptly inform Controller if, in Processor's opinion, an instruction infringes Applicable Law."
- **DPA Deviation**: DPA Section 3.1 states "Processor shall Process Customer Data in accordance with the Agreement and Applicable Data Protection Law. The Agreement, including this DPA and its Exhibits, sets forth the complete and exclusive instructions of Controller to Processor with respect to the Processing of Customer Data. Processor shall not Process Customer Data in any manner that is inconsistent with the Agreement or Applicable Data Protection Law." The DPA does not provide a mechanism for the Controller to issue supplemental documented instructions during the term without requiring a formal contract amendment. The phrase "complete and exclusive instructions" suggests that only the Agreement's instructions are binding, excluding supplemental instructions.
- **Risk**: The DPA limits instructions solely to the Agreement, which contradicts the Playbook's core requirement that the DPA must accommodate supplemental instructions without requiring a formal amendment. This creates a significant operational gap: Bellweather cannot issue binding processing instructions in response to evolving regulatory requirements, security threats, and operational needs.
- **Negotiation Position**: Mandatory revision to Section 3.1 as specified in Playbook Section 6.1. Must include language allowing supplemental documented instructions via email from authorized contacts.

**Requirement 3.2**: Authorized Controller contacts identified.
- **Playbook Mandatory Language**: The DPA must identify authorized Controller contacts who may issue documented instructions. At a minimum, the following individuals should be identified as authorized: (a) the Chief Privacy Officer (currently Derek Langford), and (b) the General Counsel (currently Priya Ramasubramanian). The DPA should permit Bellweather to designate additional authorized contacts by written notice during the term.
- **DPA Deviation**: DPA Section 3.1 does not identify authorized Controller contacts. The DPA's "complete and exclusive instructions" language implies the MSA or DPA alone governs instructions, but no specific contacts are identified.
- **Risk**: The DPA does not identify the required authorized Controller contacts.
- **Negotiation Position**: Mandatory revision to add identification of authorized Controller contacts (CPO and GC) and mechanism for designating additional contacts.

**Requirement 3.3**: Instruction logging and 2-business-day acknowledgment.
- **Playbook Mandatory Language**: The DPA should require the Processor to maintain a log of all documented instructions received from the Controller and to acknowledge receipt of each instruction within two (2) business days of receipt. The instruction log should be available for Controller review upon request, including during audits.
- **DPA Deviation**: DPA Section 3.1 does not include instruction logging or acknowledgment requirements.
- **Risk**: The DPA does not include instruction logging or acknowledgment requirements.
- **Negotiation Position**: Mandatory revision to add instruction logging and acknowledgment within 2 business days.

***[Domain 4: Sub-processor Management (Tier 1 — Critical)]***

**Requirement 4.1**: Complete sub-processor list by legal entity name, service, location.
- **Playbook Mandatory Language**: The Processor must provide a current, complete list of all sub-processors, identifying each sub-processor by legal entity name (including affiliates and subsidiaries that process data), a description of the services performed by each sub-processor, and the data center or processing location for each sub-processor. Each legal entity that processes Personal Data or PHI on behalf of Bellweather must be individually named on the sub-processor list. Listing only a parent entity when a subsidiary or affiliate is the actual processing entity is insufficient and does not satisfy this requirement. The sub-processor list must be attached as an exhibit or schedule to the DPA.
- **DPA Deviation**: DPA Exhibit A lists three sub-processors: Pinnacle Cloud Infrastructure, Inc. (Dallas, TX, IaaS hosting), Redline Analytics Group, LLC (Portland, OR, de-identified analytics), and SwiftReach Communications, Inc. (Atlanta, GA, SMS and voice message delivery). However, the list does not identify the legal entities as required (e.g., "Pinnacle Cloud Infrastructure, Inc." is the legal entity name, which is acceptable, but the DPA does not require the sub-processor list to be included as an exhibit to the DPA — it references "cumulus.digital/sub-processors" as the current list). The DPA also does not require disclosure of non-U.S. sub-processors. The Playbook requires the sub-processor list to be "attached as an exhibit or schedule to the DPA" and must "disclose any non-U.S. sub-processors or sub-processor affiliates or subsidiaries that process data outside the United States."
- **Risk**: The sub-processor list is not attached as an exhibit to the DPA; the DPA only references an external URL. The DPA does not require disclosure of non-U.S. sub-processors. The DPA's "substantially similar" flow-down obligations are narrower than Playbook's "equivalent" requirement.
- **Negotiation Position**: Mandatory revision (a) attach sub-processor list as exhibit to DPA, (b) require disclosure of non-U.S. sub-processors, (c) require "equivalent" flow-down obligations (not "substantially similar").

**Requirement 4.2**: 30 calendar days' prior written notice for new sub-processors.
- **Playbook Mandatory Language**: The Processor must provide thirty (30) calendar days' prior written notice before engaging any new sub-processor or materially changing the scope of an existing sub-processor engagement. Notice must be provided directly to the Controller by email or other written communication addressed to the Controller's designated contacts — merely updating a website, posting to a portal, or publishing a blog post does not constitute adequate notice.
- **DPA Deviation**: DPA Section 5.2 states "Processor shall update the Sub-processor List at least fifteen (15) calendar days before engaging a new Sub-processor or materially changing an existing Sub-processor's scope of Processing. Processor shall use commercially reasonable efforts to make updated information available to Controller through the Sub-processor List URL. It is Controller's responsibility to monitor the Sub-processor List URL for updates on a regular basis. Processor may, but shall not be obligated to, provide additional notification to Controller via email or other means regarding updates to the Sub-processor List."
- **Risk**: The DPA's notice period is 15 calendar days (vs. Playbook's 30 calendar days). The notice mechanism permits reliance on URL updates, which the Playbook explicitly states "does not constitute adequate notice." The DPA does not require notice to be provided directly to the Controller by email or other written communication.
- **Negotiation Position**: Mandatory revision to "30 calendar days' prior written notice before engaging any new sub-processor or materially changing an existing Sub-processor's scope of Processing. Notice must be provided directly to the Controller by email or other written communication addressed to the Controller's designated contacts — merely updating a website, posting to a portal, or publishing a blog post does not constitute adequate notice."

**Requirement 4.3**: Meaningful objection right with termination remedy; no processor override.
- **Playbook Mandatory Language**: The Controller must have a meaningful right to object to any new sub-processor within the notice period. If the Controller objects and the parties cannot resolve the objection within a reasonable period (not to exceed thirty (30) calendar days following the Controller's objection), the Controller must have the right to terminate the DPA and the applicable services without penalty, early termination fees, or other financial consequences, and the Processor must cooperate in the orderly transition of data processing activities. The Processor must not have the right to proceed with a sub-processor engagement over the Controller's unresolved objection. Any DPA provision that allows the Processor to "proceed at its discretion" or engage the disputed sub-processor after an unresolved objection is non-compliant with this Tier 1 standard.
- **DPA Deviation**: DPA Section 5.3 states "Controller may object to the engagement of a new Sub-processor by providing written notice to Processor within ten (10) calendar days of Processor's update to the Sub-processor List, setting forth the specific, reasonable grounds for such objection. Upon receipt of a timely objection, the parties shall negotiate in good faith to resolve the objection for a period of thirty (30) calendar days from the date Processor receives Controller's written objection notice. If the parties are unable to resolve the objection within such thirty (30)-day period, Processor may proceed with the new Sub-processor engagement at its discretion."
- **Risk**: The DPA allows the Processor to proceed with the sub-processor engagement after an unresolved objection. The Playbook requires the Controller to have the right to terminate the DPA and the applicable services without penalty, and the Processor must not engage the disputed sub-processor during the resolution period. The DPA's "at its discretion" language is non-compliant.
- **Negotiation Position**: Mandatory revision to "If Controller objects to a new Sub-processor and the parties are unable to resolve the objection within thirty (30) calendar days, Controller may terminate this DPA and the applicable services, and Processor shall cooperate in the orderly transition of data processing activities. Processor shall not engage the objected-to Sub-processor during the resolution period."

**Requirement 4.4**: Equivalent flow-down obligations to sub-processors.
- **Playbook Mandatory Language**: The Processor must flow down all data protection obligations under the DPA to each sub-processor via written agreements that impose equivalent (not "substantially similar") obligations on the sub-processor. The standard is "equivalent," not "substantially similar."
- **DPA Deviation**: DPA Section 5.4 states "Processor shall impose on each Sub-processor, by way of a written agreement, data protection obligations that are substantially similar to those set forth in this DPA, taking into account the nature of the Processing to be performed by such Sub-processor."
- **Risk**: The DPA uses "substantially similar" which is insufficient per the Playbook. The Playbook's requirement 4.4 states: "The Processor must flow down all data protection obligations under the DPA to each sub-processor via written agreements that impose equivalent obligations on the sub-processor."
- **Negotiation Position**: Mandatory revision to "equivalent" (not "substantially similar").

**Requirement 4.5**: Full liability for sub-processor acts and omissions.
- **Playbook Mandatory Language**: The Processor must remain fully liable for the acts and omissions of its sub-processors as though such acts and omissions were those of the Processor itself. The DPA must not limit the Processor's liability for sub-processor conduct to "commercially reasonable efforts," "best efforts," or any other qualified standard.
- **DPA Deviation**: DPA Section 5.5 states "Processor's liability with respect to the acts or omissions of its Sub-processors shall be limited to commercially reasonable efforts to remediate any non-compliance by such Sub-processor with the terms of the applicable sub-processing agreement. Processor shall, upon becoming aware of any material non-compliance by a Sub-processor, promptly take steps to address and resolve such non-compliance and shall keep Controller reasonably informed of its remediation efforts."
- **Risk**: The DPA limits the Processor's liability to commercially reasonable efforts, which contradicts the Playbook's requirement for full liability. This is a critical gap: if a sub-processor causes a breach, the Processor bears the same liability as if the Processor itself had caused the breach.
- **Negotiation Position**: Mandatory revision to "Processor shall be fully liable for the acts, errors, and omissions of its Sub-processors in connection with the processing of Personal Data and PHI as if such acts, errors, and omissions were those of Processor."

***[Domain 5: Security Obligations (Tier 1 — Critical)]***

**Requirement 5.1**: SOC 2 Type II certification; annual report.
- **Playbook Mandatory Language**: The Processor must maintain SOC 2 Type II certification covering the trust services criteria relevant to the engagement (at a minimum, the Security, Availability, and Confidentiality criteria) and must provide a copy of its most recent SOC 2 Type II audit report to Bellweather annually. The report must cover the most recently completed audit period and must be provided within thirty (30) calendar days of the Controller's request or within thirty (30) calendar days of issuance by the Processor's auditor, whichever is earlier. If the Processor's SOC 2 Type II report contains material exceptions or qualified opinions, the Processor must provide a remediation plan and timeline.
- **DPA Deviation**: DPA Section 6.2 states "Processor maintains SOC 2 Type II certification. Processor's most recent SOC 2 Type II report covers the period January 1, 2024 through December 31, 2024." The DPA does not require the SOC 2 Type II report to be provided within 30 calendar days of the Controller's request or of issuance by the Processor's auditor. The DPA does not address material exceptions or qualified opinions.
- **Risk**: The DPA does not require the SOC 2 Type II report to be provided promptly upon request; no requirement for remediation plan and timeline for exceptions.
- **Negotiation Position**: Mandatory revision to require SOC 2 Type II report provision within 30 calendar days of request, with remediation plan and timeline for material exceptions.

**Requirement 5.2**: Encryption at rest — AES-256 minimum.
- **Playbook Mandatory Language**: The Processor must implement encryption at rest using AES-256 or an equivalent standard as a minimum for all Personal Data and PHI, including backups, archived data, and data stored in non-production environments. The DPA must explicitly identify the encryption standard by name and key length — references to "industry-standard" encryption or encryption applied only "where technically feasible" are insufficient.
- **DPA Deviation**: DPA Section 6.2 states "Encryption at rest is applied to databases containing PHI. Processor utilizes industry-accepted encryption methodologies for data at rest." The DPA does not specify "AES-256" or "equivalent standard" and uses "industry-accepted" language which is insufficient.
- **Risk**: The DPA's encryption at rest standard is too vague and does not specify AES-256 minimum. The Playbook requires "AES-256 or an equivalent standard as a minimum for all Personal Data and PHI, including backups, archived data, and data stored in non-production environments." The DPA also does not apply to "backups, archived data, and data stored in non-production environments."
- **Negotiation Position**: Mandatory revision to "Encryption at rest using AES-256 or an equivalent standard as a minimum for all Personal Data and PHI, including backups, archived data, and data stored in non-production environments."

**Requirement 5.3**: Encryption in transit — TLS 1.2 minimum.
- **Playbook Mandatory Language**: The Processor must implement encryption in transit using TLS 1.2 (or a more current version) as a minimum for all data transmissions involving Personal Data or PHI. This requirement applies to all data in transit between the Controller and the Processor, between the Processor and its sub-processors, and between the Processor's internal systems where Personal Data or PHI is transmitted over any network, including internal networks.
- **DPA Deviation**: DPA Section 6.2 states "All Customer Data transmitted between Controller and Processor, and between Processor and its Sub-processors, is encrypted using Transport Layer Security (TLS) 1.2 or higher." The DPA does not specify "all data transmissions involving Personal Data or PHI" or "internal systems where Personal Data or PHI is transmitted over any network, including internal networks." The DPA's language is broad but does not specify the scope.
- **Risk**: The DPA's encryption in transit standard is generally aligned but does not specify the full scope of required transmissions.
- **Negotiation Position**: Mandatory revision to "Encryption in transit using TLS 1.2 (or a more current version) as a minimum for all data transmissions involving Personal Data or PHI. This requirement applies to all data in transit between the Controller and the Processor, between the Processor and its sub-processors, and between the Processor's internal systems where Personal Data or PHI is transmitted over any network, including internal networks."

**Requirement 5.4**: HITRUST r2 or equivalent healthcare security certification.
- **Playbook Mandatory Language**: The Processor should maintain HITRUST r2 certification or an equivalent healthcare-specific security framework certification (e.g., HITRUST e1, HITRUST i1, or ISO 27001 with healthcare-specific controls). If the Processor's certification has lapsed or is pending re-certification, the Processor must disclose this status prior to execution of the DPA and provide a timeline for re-certification, which should not exceed twelve (12) months.
- **DPA Deviation**: DPA Section 6.2 states "Processor has obtained or is in the process of obtaining HITRUST r2 certification for its Services environment." The DPA does not disclose the status of the HITRUST r2 certification (whether it is current, pending re-certification, or lapsed). The DPA does not provide a timeline for re-certification.
- **Risk**: The DPA's HITRUST certification status is not confirmed; no re-certification timeline provided. The Playbook requires disclosure of certification status and re-certification timeline not exceeding 12 months.
- **Negotiation Position**: Mandatory revision to require disclosure of HITRUST r2 certification status prior to DPA execution and provide a timeline for re-certification not exceeding 12 months.

**Requirement 5.5**: Incident response plan — annual testing.
- **Playbook Mandatory Language**: The Processor must maintain a formal, documented incident response plan that is tested at least annually through tabletop exercises, simulated breach drills, or equivalent testing methodologies. The DPA should require the Processor to provide evidence of annual testing upon request, including a summary of the exercise, findings, and any remediation actions taken.
- **DPA Deviation**: DPA Section 6.2 states "Processor maintains a formal incident response plan that is reviewed and tested on at least an annual basis." The DPA does not require evidence of annual testing to be provided upon request, including a summary of the exercise, findings, and remediation actions.
- **Risk**: The DPA does not require the Processor to provide evidence of annual testing upon request.
- **Negotiation Position**: Mandatory revision to require the Processor to provide evidence of annual testing upon request, including a summary of the exercise, findings, and remediation actions.

**Requirement 5.6**: Multi-factor authentication (MFA).
- **Playbook Mandatory Language**: The Processor should implement multi-factor authentication (MFA) for all personnel accessing systems that process Personal Data or PHI. MFA should be required for both administrative and standard user access, and the DPA should specify that single-factor authentication (e.g., username and password alone) is insufficient for systems processing Bellweather data.
- **DPA Deviation**: DPA Section 6.2 does not mention MFA. The DPA only states "Processor shall implement and maintain appropriate access controls and authentication measures, including role-based access controls and multi-factor authentication for administrative access." The DPA does not require MFA for standard user access.
- **Risk**: The DPA does not require MFA for all personnel accessing systems that process Personal Data or PHI. The Playbook requires MFA for both administrative and standard user access.
- **Negotiation Position**: Mandatory revision to require "MFA for all personnel accessing systems that process Personal Data or PHI. MFA should be required for both administrative and standard user access."

**Requirement 5.7**: Annual vulnerability assessment and penetration testing.
- **Playbook Mandatory Language**: The Processor must conduct vulnerability assessments and penetration testing at least annually, performed by a qualified independent third party, and must remediate critical and high-severity findings within thirty (30) calendar days of identification. The Processor should provide a summary of penetration testing results and remediation status upon Controller request.
- **DPA Deviation**: DPA Section 6.2 states "Processor conducts regular vulnerability scans and penetration testing of its production environment." The DPA does not specify annual frequency, independent third-party testing, or 30-day remediation period for critical and high-severity findings.
- **Risk**: The DPA's vulnerability management standard is too vague.
- **Negotiation Position**: Mandatory revision to require "vulnerability assessments and penetration testing at least annually, performed by a qualified independent third party, and must remediate critical and high-severity findings within thirty (30) calendar days of identification."

***[Domain 6: Breach Notification (Tier 1 — Critical)]***

**Requirement 6.1**: 24-hour notification; confirmed or suspected trigger.
- **Playbook Mandatory Language**: The Processor must notify the Controller of any confirmed or suspected Security Incident within twenty-four (24) hours of discovery. For purposes of this requirement, "discovery" means the point at which the Processor becomes aware, or reasonably should have become aware, of facts indicating that a Security Incident has occurred or may have occurred. The notification must be provided in writing (email is acceptable) to the Controller's designated privacy and security contacts. Any DPA with a notification window longer than twenty-four (24) hours deviates from this Tier 1 standard.
- **DPA Deviation**: DPA Section 7.1 states "In the event of a Security Incident, Processor shall notify Controller without undue delay and in any event within seventy-two (72) hours of confirmation of the Security Incident. Notification shall be provided to the contact designated by Controller in the MSA or, if no such contact has been designated, to Controller's primary point of contact under the Agreement."
- **Risk**: The DPA's notification window is 72 hours (vs. Playbook's 24 hours). The DPA uses "confirmation" as the trigger (vs. Playbook's "discovery"). The Playbook's requirement 6.2 states: "The trigger for notification must be 'discovery of a confirmed or suspected Security Incident' — not 'confirmation' of a Security Incident." The DPA's 72-hour window exceeds the Playbook's 24-hour standard, and the "confirmation" trigger is non-negotiable.
- **Negotiation Position**: Mandatory revision to "Processor shall notify Controller in writing within twenty-four (24) hours of Processor's discovery of any confirmed or suspected Security Incident. For purposes of this Section, 'discovery' means the point at which Processor becomes aware, or reasonably should become aware, of facts suggesting that a Security Incident has occurred or may have occurred."

**Requirement 6.2**: Trigger is discovery, not confirmation.
- **Playbook Mandatory Language**: The trigger for notification must be "discovery of a confirmed or suspected Security Incident" — not "confirmation" of a Security Incident. This distinction is critical and non-negotiable. Requiring "confirmation" before notification allows the Processor to delay notification during its internal investigation, which may cause the Controller to miss its own regulatory notification deadlines under state breach notification laws, HIPAA, and the HITECH Act.
- **DPA Deviation**: As above (72 hours, "confirmation" trigger).
- **Risk**: The DPA's "confirmation" trigger is a Tier 1 deviation (PHI engagement, automatically Tier 1).
- **Negotiation Position**: Mandatory revision to "discovery" trigger as specified in Playbook Section 9.2.

**Requirement 6.3**: Notification content requirements (5 elements).
- **Playbook Mandatory Language**: The initial notification and all subsequent notifications must include, at a minimum, the following information (to the extent known at the time of notification, with updates provided as additional information becomes available): (a) the nature of the Security Incident, including the date and time of discovery and, if known, the date and time of the incident itself; (b) the categories and approximate number of Data Subjects affected; (c) the categories of Personal Data or PHI involved; (d) the likely consequences of the Security Incident; and (e) the measures taken or proposed to be taken to address and mitigate the Security Incident, including measures to mitigate any possible adverse effects on Data Subjects.
- **DPA Deviation**: DPA Section 7.2-7.3 acknowledges the need for content elements but the Notification content may be insufficient. The DPA does not specify the 5 required elements (date/time of discovery, date/time of incident, categories of Data Subjects affected, categories of PHI involved, likely consequences, measures taken/proposed to be taken). The DPA's 7.2 states "the nature of the Security Incident, including a description of the circumstances surrounding the incident; and the categories of Customer Data affected by the Security Incident." The DPA's 7.3 states "Processor shall cooperate with Controller in investigating and remediating the Security Incident. Processor shall provide reasonable additional information regarding the Security Incident as it becomes available, including information necessary for Controller to comply with its notification obligations under Applicable Data Protection Law."
- **Risk**: The DPA's notification content is less specific than the Playbook's 5 required elements.
- **Negotiation Position**: Mandatory revision to require the 5 required notification content elements as specified in Playbook Section 9.3.

**Requirement 6.4**: Ongoing updates every 24 hours during incident.
- **Playbook Mandatory Language**: Following the initial notification, the Processor must provide ongoing updates to the Controller at least every twenty-four (24) hours until the Security Incident is resolved, contained, or the Controller determines that less frequent updates are appropriate. Each update should include any new information regarding the scope, impact, and remediation of the incident.
- **DPA Deviation**: DPA Section 7.3 states "Processor shall cooperate with Controller in investigating and remediating the Security Incident. Processor shall provide reasonable additional information regarding the Security Incident as it becomes available." The DPA does not require ongoing updates every 24 hours during incident.
- **Risk**: The DPA does not require ongoing updates every 24 hours during incident. The Playbook requires frequent updates to ensure the Controller can monitor the incident and meet its own notification obligations.
- **Negotiation Position**: Mandatory revision to require "ongoing updates to the Controller at least every twenty-four (24) hours until the Security Incident is resolved, contained, or the Controller determines that less frequent updates are appropriate."

**Requirement 6.5**: Full cooperation with incident response.
- **Playbook Mandatory Language**: The Processor must cooperate fully with the Controller's incident response activities, including forensic investigation, regulatory notifications, individual notifications, and any other actions required by Applicable Law or deemed necessary by the Controller. The Processor must preserve all evidence related to the Security Incident and must not take any action that could compromise the Controller's ability to investigate or respond.
- **DPA Deviation**: DPA Section 7.3 states "Processor shall cooperate with Controller in investigating and remediating the Security Incident. Processor shall provide reasonable additional information regarding the Security Incident as it becomes available." The DPA does not explicitly require cooperation with forensic investigation, regulatory notifications, individual notifications, or preservation of evidence.
- **Risk**: The DPA does not require full cooperation with incident response activities.
- **Negotiation Position**: Mandatory revision to require "full cooperation with Controller's incident response activities, including forensic investigation, regulatory notifications, individual notifications, preservation of all evidence related to the Security Incident, and no action that could compromise Controller's ability to investigate or respond."

**Requirement 6.6**: No public statement without Controller approval.
- **Playbook Mandatory Language**: The Processor must not make any public statement, regulatory filing, or notification to affected individuals regarding a Security Incident without the Controller's prior written approval, except where the Processor is independently required by Applicable Law to make such a disclosure, in which case the Processor must provide the Controller with advance notice and a copy of the proposed disclosure.
- **DPA Deviation**: DPA Section 7.4 states "Notification of a Security Incident pursuant to this Section 7 shall not be construed as an acknowledgment by Processor of any fault, liability, or responsibility for the Security Incident." The DPA does not require Controller's prior written approval for public statements.
- **Risk**: The DPA does not require Controller's prior written approval for public statements regarding Security Incidents.
- **Negotiation Position**: Mandatory revision to require "no public statement, regulatory filing, or notification to affected individuals regarding a Security Incident without the Controller's prior written approval."

***[Domain 7: Data Subject Rights (Tier 1 — Critical)]***

**Requirement 7.1**: Assistance with data subject requests.
- **Playbook Mandatory Language**: The Processor must assist the Controller in responding to Data Subject requests, including requests for access, correction, deletion, portability, and restriction of processing. The DPA must include a specific obligation on the Processor to cooperate with the Controller in fulfilling Data Subject requests, and the Processor must maintain the technical and organizational capability to support such requests efficiently.
- **DPA Deviation**: DPA Section 10.1 states "Processor shall reasonably cooperate with Controller in responding to requests from Data Subjects exercising their rights under Applicable Data Protection Law, including, as applicable, rights of access, correction, deletion, restriction of processing, and data portability." The DPA does not require the Processor to "maintain the technical and organizational capability to support such requests efficiently."
- **Risk**: The DPA does not require the Processor to maintain the technical and organizational capability to support Data Subject requests efficiently.
- **Negotiation Position**: Mandatory revision to add "maintain the technical and organizational capability to support such requests efficiently."

**Requirement 7.2**: 5 business days response to Controller instructions.
- **Playbook Mandatory Language**: The Processor must respond to the Controller's instructions regarding Data Subject requests within five (5) business days of receiving the Controller's instruction. This timeline applies to all types of Data Subject requests and reflects the operational reality that Bellweather must retain sufficient time for its own legal review, verification, and response after receiving the Processor's output. Any DPA providing a longer window (e.g., fifteen (15) business days) deviates from this Tier 1 standard.
- **DPA Deviation**: DPA Section 10.2 states "Processor shall respond to Controller's instructions regarding Data Subject requests within fifteen (15) business days of receiving such instructions from Controller." The DPA's 15 business days exceeds the Playbook's 5 business days.
- **Risk**: The DPA's 15 business days exceeds the Playbook's 5 business days. The Playbook's fallback position is 7 business days, but the mandatory minimum is 5 business days for PHI engagements.
- **Negotiation Position**: Mandatory revision to "Upon receiving Controller's instruction regarding a Data Subject request, Processor shall take all steps necessary to fulfill the request within five (5) business days and shall confirm completion to Controller in writing."

**Requirement 7.3**: Immediate notification of direct data subject requests.
- **Playbook Mandatory Language**: The Processor must immediately notify the Controller if it receives a Data Subject request directly (rather than through the Controller) and must not respond to the Data Subject unless instructed to do so by the Controller. The Processor must forward the request to the Controller's designated contact within one (1) business day of receipt.
- **DPA Deviation**: DPA Section 10.3 states "If Processor receives a request directly from a Data Subject with respect to Customer Data, Processor shall promptly redirect the Data Subject to Controller, unless Processor is prohibited by Applicable Data Protection Law from doing so. Processor shall not respond to a Data Subject request directly unless expressly authorized to do so by Controller in writing or as required by Applicable Data Protection Law." The DPA does not require immediate notification within 1 business day, does not require forwarding to Controller within 1 business day, and does not require the Processor not to respond to the Data Subject unless instructed to do so by the Controller.
- **Risk**: The DPA does not require immediate notification or forwarding within 1 business day; does not require the Processor to not respond to the Data Subject unless instructed.
- **Negotiation Position**: Mandatory revision to "If Processor receives a Data Subject request directly (rather than through the Controller), Processor shall immediately notify the Controller and must not respond to the Data Subject unless instructed to do so by the Controller. The Processor must forward the request to the Controller's designated contact within one (1) business day of receipt."

**Requirement 7.4**: Technical capability for record-level fulfillment.
- **Playbook Mandatory Language**: The Processor must maintain technical and organizational capability to search, retrieve, correct, and delete specific Data Subject records within the five (5) business day window. This includes the ability to identify and act upon data held by sub-processors. The Processor should implement automated tools or processes that enable efficient fulfillment of Data Subject requests at the record level.
- **DPA Deviation**: DPA Section 10.1-10.3 does not specify technical capability for record-level fulfillment. The DPA does not require the Processor to maintain automated tools or processes that enable efficient fulfillment of Data Subject requests at the record level.
- **Risk**: The DPA does not require the Processor to maintain technical and organizational capability for record-level fulfillment.
- **Negotiation Position**: Mandatory revision to require "technical and organizational capability to search, retrieve, correct, and delete specific Data Subject records within the five (5) business day window. This includes the ability to identify and act upon data held by sub-processors."

***[Domain 8: Cross-Border Transfers (Tier 1 — Critical)]***

**Requirement 8.1**: No cross-border transfer without prior written consent.
- **Playbook Mandatory Language**: No transfer of Personal Data or PHI outside the United States without the prior written consent of the Controller. This prohibition is absolute and applies to all transfers, regardless of the purpose, including transfers for disaster recovery, load balancing, redundancy, backup, or sub-processor operations. Any DPA that permits cross-border transfers without prior written consent — even for operational reasons such as disaster recovery or load balancing — deviates from this Tier 1 standard.
- **DPA Deviation**: DPA Section 8.2 states "Processor may transfer Customer Data to jurisdictions outside the United States where necessary for disaster recovery, load balancing, or Sub-processor operations, provided that Processor maintains appropriate safeguards consistent with Applicable Data Protection Law." The DPA permits cross-border transfers without prior written consent. The DPA also mentions "appropriate contractual or other safeguards" which may include SCCs, but the Playbook requires explicit written consent and SCCs or equivalent for approved transfers.
- **Risk**: The DPA permits cross-border transfers without prior written consent, which is a Tier 1 deviation (PHI engagement, automatically Tier 1).
- **Negotiation Position**: Mandatory revision to "Processor shall not transfer, access, or otherwise process Personal Data or PHI outside the United States without Controller's prior written consent. In the event Controller consents to such transfer, Processor shall, prior to the transfer, enter into Standard Contractual Clauses or such other transfer mechanism as Controller may approve in writing."

**Requirement 8.2**: SCCs or equivalent for approved transfers.
- **Playbook Mandatory Language**: If prior written consent is granted by the Controller for a specific cross-border transfer, the Processor must ensure that Standard Contractual Clauses ("SCCs") or an equivalent transfer mechanism approved in writing by the Controller are in place before any transfer occurs. The Controller reserves the right to specify the form and terms of the transfer mechanism and to require additional safeguards, such as encryption requirements, access controls, or supplementary measures, as a condition of consent.
- **DPA Deviation**: DPA Section 8.3 states "Where Customer Data is transferred outside the United States, Processor shall ensure that the recipient jurisdiction provides adequate data protection or that appropriate contractual or other safeguards are in place to protect Customer Data. Such safeguards may include, without limitation, data transfer agreements, certifications, or other mechanisms recognized under Applicable Data Protection Law as providing adequate protection for the transfer of personal data."
- **Risk**: The DPA does not require SCCs or equivalent for approved transfers; the DPA's "appropriate contractual or other safeguards" is weaker than the Playbook's "SCCs or equivalent" requirement.
- **Negotiation Position**: Mandatory revision to require "Standard Contractual Clauses (SCCs) or an equivalent transfer mechanism approved in writing by the Controller are in place before any transfer occurs."

**Requirement 8.3**: Disclosure of non-U.S. sub-processors.
- **Playbook Mandatory Language**: The Processor must disclose, in its sub-processor list, any sub-processor or sub-processor affiliate or subsidiary that is located outside the United States or that processes data outside the United States, regardless of whether the transfer is characterized as a primary processing activity or an ancillary function. This disclosure must include the specific jurisdiction(s) in which processing occurs.
- **DPA Deviation**: DPA Exhibit A lists sub-processors but does not disclose non-U.S. sub-processors. DPA Section 8.3 states "Processor shall ensure that the recipient jurisdiction provides adequate data protection or that appropriate contractual or other safeguards are in place to protect Customer Data." The DPA does not disclose non-U.S. sub-processors in the sub-processor list.
- **Risk**: The DPA does not disclose non-U.S. sub-processors in the sub-processor list.
- **Negotiation Position**: Mandatory revision to require disclosure of non-U.S. sub-processors in the sub-processor list, including specific jurisdiction(s).

***[Domain 9: Audit Rights (Tier 1 — Critical)]***

**Requirement 9.1**: On-site and remote audit as primary right.
- **Playbook Mandatory Language**: The Controller has the right to conduct on-site and remote audits of the Processor's processing activities, security controls, policies, procedures, and sub-processor management. The right to on-site audit is a primary right of the Controller, not a secondary or conditional right triggered only when questionnaires, self-assessments, or third-party audit reports are deemed "insufficient." Any DPA that relegates on-site audit to a secondary measure available only after exhaustion of documentary review methods deviates from this Tier 1 standard.
- **DPA Deviation**: DPA Section 9.1 states "Upon Controller's written request, and no more than once per twelve (12)-month period, Processor shall either complete a reasonable security questionnaire provided by Controller, or provide Controller with a copy of Processor's most recent SOC 2 Type II report, at Processor's election." The DPA limits audit to security questionnaire or SOC 2 Type II report (at Processor's election), which the Playbook explicitly states "relegates on-site audit to a secondary measure available only after exhaustion of documentary review methods." The Playbook requires on-site and remote audit rights as a primary right.
- **Risk**: The DPA's audit provisions are insufficient and do not meet the Playbook's requirement for on-site and remote audit as a primary right.
- **Negotiation Position**: Mandatory revision to require "Controller has the right to conduct on-site and remote audits of Processor's data processing activities, information security controls, and sub-processor management no more than once per calendar year at no charge to Controller (except Controller's own costs of conducting the audit)."

**Requirement 9.2**: Annual audit at no charge to Controller.
- **Playbook Mandatory Language**: The Controller may exercise its audit rights once per calendar year at no charge to the Controller. "No charge" means the Controller bears its own costs of conducting the audit (e.g., the Controller's own personnel, travel expenses, and fees of any third-party auditors retained by the Controller), but the Processor may not charge the Controller for the Processor's internal costs, personnel time, facility access, or coordination efforts in connection with the audit. Any DPA that imposes fees on the Controller for the Processor's audit-related costs deviates from this requirement.
- **DPA Deviation**: DPA Section 9.1 states "no more than once per twelve (12)-month period, Processor shall either complete a reasonable security questionnaire provided by Controller, or provide Controller with a copy of Processor's most recent SOC 2 Type II report, at Processor's election." The DPA does not specify "at no charge to Controller" or "once per calendar year." The DPA does not prohibit the Processor from charging the Controller for audit-related costs.
- **Risk**: The DPA does not require audit at no charge to the Controller or annual audit.
- **Negotiation Position**: Mandatory revision to require "annual audit at no charge to Controller. Processor may not charge the Controller for the Processor's internal costs, personnel time, facility access, or coordination efforts in connection with the audit."

**Requirement 9.3**: For-cause additional audits at Controller's cost.
- **Playbook Mandatory Language**: Additional audits beyond the annual right may be conducted for cause — for example, following a Security Incident, receipt of a Data Subject complaint, a regulatory inquiry or investigation, or a material concern about the Processor's compliance with the DPA or Applicable Law — at the Controller's cost, with reasonable advance notice.
- **DPA Deviation**: DPA Section 9.1 does not specify for-cause additional audits or Controller's cost.
- **Risk**: The DPA does not require for-cause additional audits at Controller's cost.
- **Negotiation Position**: Mandatory revision to require "Additional audits beyond the annual right may be conducted for cause — for example, following a Security Incident, receipt of a Data Subject complaint, a regulatory inquiry or investigation, or a material concern about the Processor's compliance with the DPA or Applicable Law — at the Controller's cost, with reasonable advance notice."

**Requirement 9.4**: 15 business days scheduling accommodation.
- **Playbook Mandatory Language**: The Processor must accommodate scheduling of audits within fifteen (15) business days of the Controller's written request. Any DPA that provides a longer scheduling window (e.g., forty-five (45) days) deviates from this Tier 1 standard.
- **DPA Deviation**: DPA Section 9.1 does not specify 15 business days scheduling accommodation.
- **Risk**: The DPA does not require 15 business days scheduling accommodation.
- **Negotiation Position**: Mandatory revision to require "15 business days scheduling accommodation."

**Requirement 9.5**: Sub-processor audit access.
- **Playbook Mandatory Language**: The processor must accommodate scheduling of audits within fifteen (15) business days of the Controller's written request. Additional audits may be conducted for cause at Controller's expense. The audit scope must include the right to audit sub-processor facilities and operations, with the Processor's cooperation and assistance in facilitating access. The Processor must use reasonable efforts to include audit-through rights in its agreements with sub-processors to enable the Controller to exercise this right.
- **DPA Deviation**: DPA Section 9.1 does not include sub-processor audit access.
- **Risk**: The DPA does not include sub-processor audit access.
- **Negotiation Position**: Mandatory revision to require "right to audit sub-processor facilities and operations, with the Processor's cooperation and assistance in facilitating access. The Processor must use reasonable efforts to include audit-through rights in its agreements with sub-processors to enable the Controller to exercise this right."

**Requirement 9.6**: SOC 2 Type II report provision (supplementary, not substitute).
- **Playbook Mandatory Language**: The Processor must provide its most recent SOC 2 Type II report and any other third-party audit reports upon request. However, the provision of such reports does not satisfy or replace the Controller's direct audit right. Third-party reports are supplementary to, not a substitute for, the Controller's on-site and remote audit rights.
- **DPA Deviation**: DPA Section 9.1 states "Processor shall either complete a reasonable security questionnaire provided by Controller, or provide Controller with a copy of Processor's most recent SOC 2 Type II report, at Processor's election." The DPA presents the SOC 2 Type II report as an alternative to the Controller's direct audit right, which is non-compliant with the Playbook requirement that such reports do not replace the Controller's direct audit right.
- **Risk**: The DPA's SOC 2 Type II report provision is presented as a substitute for direct audit rights, which is non-compliant.
- **Negotiation Position**: Mandatory revision to require "Provision of SOC 2 Type II report as supplementary only, not substitute for direct audit right."

***[Domain 10: Data Retention, Return, and Deletion (Tier 1 — Critical)]***

**Requirement 10.1**: Deletion/return within 30 calendar days.
- **Playbook Mandatory Language**: Upon termination or expiration of the DPA, the Processor must, at the Controller's election, either delete or return all Personal Data and PHI within thirty (30) calendar days. The Controller's election must be communicated in writing, and the Processor must commence the deletion or return process promptly upon receipt of the Controller's instruction. Any DPA providing a longer period (e.g., sixty (60) or ninety (90) calendar days) deviates from this Tier 1 standard.
- **DPA Deviation**: DPA Section 11.2 states "Upon termination or expiration of the Agreement for any reason, Processor shall delete all Customer Data in its possession or control within ninety (90) calendar days following the effective date of termination or expiration, unless retention of all or a portion of Customer Data is required by Applicable Data Protection Law, in which case Processor shall (a) continue to protect such retained Customer Data in accordance with this DPA and (b) delete such Customer Data promptly upon the expiration of the applicable legal retention period." The DPA's 90 calendar days exceeds the Playbook's 30 calendar days. The DPA also allows "unless retention of all or a portion of Customer Data is required by Applicable Data Protection Law" which is broader than the Playbook's "except where retention is required by Applicable Law."
- **Risk**: The DPA's 90-day deletion window exceeds the Playbook's 30-day mandatory minimum. The DPA's exception clause is broader than the Playbook's, allowing retention for reasons beyond statutory requirements.
- **Negotiation Position**: Mandatory revision to "Upon termination or expiration of this DPA, Processor shall, at Controller's election, delete or return all Personal Data and PHI within thirty (30) calendar days. Processor shall provide Controller with a written certification of deletion, signed by an authorized officer, within ten (10) business days of completing deletion."

**Requirement 10.2**: Written certification of deletion within 10 business days.
- **Playbook Mandatory Language**: The Processor must provide written certification of deletion, signed by an authorized officer of the Processor, within ten (10) business days of completing the deletion. The certification must confirm that all Personal Data and PHI, including copies, backups, archived data, and data held in sub-processor environments, have been permanently and irrecoverably deleted from all systems, storage media, and environments. Any DPA that omits the certification requirement, or that provides certification from a non-officer employee, is non-compliant with this standard.
- **DPA Deviation**: DPA Section 11.2 does not require written certification of deletion. The DPA does not require certification from an authorized officer within 10 business days.
- **Risk**: The DPA does not require written certification of deletion or certification from an authorized officer within 10 business days.
- **Negotiation Position**: Mandatory revision to "Processor shall provide Controller with a written certification of deletion, signed by an authorized officer, within ten (10) business days of completing deletion."

**Requirement 10.3**: No retention of Derived Data except where required by law.
- **Playbook Mandatory Language**: The Processor must not retain any Personal Data, PHI, or Derived Data after the deletion or return deadline except where retention is required by Applicable Law (not merely permitted or convenient for the Processor's business purposes). Any data retained under a legal obligation must (a) be limited to the minimum necessary to comply with the legal requirement, (b) remain subject to all confidentiality and security obligations of the DPA, (c) not be used for any other purpose, and (d) be deleted promptly upon expiration of the legal retention requirement. This Playbook does not carve out Derived Data, de-identified data, or aggregated data from the deletion or return requirement. Retention of such data "indefinitely for product improvement and benchmarking" or similar commercial purposes is not permitted. The only permitted retention exception is where Applicable Law affirmatively requires retention.
- **DPA Deviation**: DPA Section 11.3 states "Processor may retain De-Identified Data and aggregated data derived from Customer Data indefinitely for purposes of product improvement, benchmarking, analytics, and the development of Processor's products and services. Such retained data shall not be subject to the deletion obligations of this Section 11. For the avoidance of doubt, any data retained pursuant to this Section 11.3 must qualify as De-Identified Data as defined in Section 1.5 of this DPA." The Playbook explicitly states: "This Playbook does not carve out Derived Data, de-identified data, or aggregated data from the deletion or return requirement. Retention of such data 'indefinitely for product improvement and benchmarking' or similar commercial purposes is not permitted. The only permitted retention exception is where Applicable Law affirmatively requires retention."
- **Risk**: The DPA allows indefinite retention of Derived Data for product improvement, benchmarking, analytics, and development of Processor's products and services. The Playbook prohibits retention of Derived Data except where required by Applicable Law. The DPA's "De-Identified Data" exception is fundamentally incompatible with Playbook requirements.
- **Negotiation Position**: Mandatory revision to "Upon termination or expiration of this DPA, Processor shall, at Controller's election, delete or return all Personal Data and PHI within thirty (30) calendar days. Processor shall provide Controller with a written certification of deletion, signed by an authorized officer, within ten (10) business days of completing deletion. Processor shall not retain any Personal Data, PHI, or Derived Data following deletion except to the extent required by Applicable Law, and any such retained data shall remain subject to the obligations of this DPA."

***[Domain 11: Liability and Indemnification (Tier 1 — Critical)]***

**Requirement 11.1**: Uncapped liability for data protection claims.
- **Playbook Mandatory Language**: The Processor's aggregate liability for claims arising from data processing activities, Security Incidents, breaches of the DPA, or violations of Applicable Law in connection with Personal Data or PHI must be uncapped — carved out from any general limitation of liability in the Master Services Agreement or the DPA. Bellweather's primary position is that data protection liability should not be subject to any cap, given the scale of data processing (1.4 million patient records), the sensitivity of the data (PHI), and the potential magnitude of harm from a significant breach.
- **DPA Deviation**: DPA Section 12.1 states "Processor's aggregate liability under this DPA for all claims arising from or related to Processing activities... shall not exceed an amount equal to the fees paid by Controller to Processor under the Agreement in the twelve (12)-month period immediately preceding the event giving rise to the claim (the 'DPA Liability Cap')." The DPA's $1× ACV cap is a significant deviation from the Playbook's uncapped liability standard.
- **Risk**: The DPA's $1× ACV cap is non-compliant with the Playbook's requirement for uncapped liability for data protection claims.
- **Negotiation Position**: Mandatory revision to uncapped liability for all data protection claims, or if a cap is required, the minimum 3× ACV per Playbook Section 14.2.

**Requirement 11.2**: If cap required, minimum 3× ACV.
- **Playbook Mandatory Language**: If uncapped liability is not achievable, the minimum acceptable liability cap for data protection claims is three times (3×) the Annual Contract Value. For an engagement with an ACV of $1,920,000, the minimum cap would be $5,760,000. Any cap below this floor requires escalation to, and written approval by, both the CPO (Derek Langford, Chief Privacy Officer) and the GC (Priya Ramasubramanian, General Counsel), supported by a documented risk acceptance memo. A liability cap set at one times (1×) annual fees represents a significant shortfall against Bellweather's minimum standard and would require compelling justification to approve.
- **DPA Deviation**: DPA Section 12.1 sets the DPA Liability Cap at $1× ACV. DPA Section 12.2 extends the cap to all claims, causes of action, and damages arising under or in connection with this DPA, regardless of the theory of liability. DPA Section 12.3 states the DPA Liability Cap is separate from the MSA Liability Provisions.
- **Risk**: The DPA's $1× ACV cap is below the Playbook's 3× ACV minimum. The DPA's claim that the DPA Liability Cap is separate from the MSA Liability Provisions is inconsistent with the Playbook's requirement that liability for data protection claims should be carved out from the general limitation of liability.
- **Negotiation Position**: Mandatory revision to uncapped liability for all data protection claims, or if a cap is required, the minimum 3× ACV. The DPA's claim that the DPA Liability Cap is separate from the MSA Liability Provisions is non-compliant.

**Requirement 11.3**: Full indemnification.
- **Playbook Mandatory Language**: The Processor must indemnify, defend, and hold harmless the Controller from and against any and all losses, claims, damages, liabilities, costs, and expenses (including reasonable attorneys' fees and costs of investigation, forensic analysis, notification, credit monitoring, and remediation) arising from or related to (a) the Processor's breach of the DPA, (b) any Security Incident caused or contributed to by the Processor or its sub-processors, (c) any violation of Applicable Law by the Processor or its sub-processors in connection with the processing, and (d) any third-party claims, regulatory actions, fines, or penalties resulting from the foregoing.
- **DPA Deviation**: DPA Section 12.1-12.3 states the DPA Liability Cap and includes indemnification but only within the cap. DPA Section 12.3 states: "Processor shall indemnify, defend, and hold harmless the Controller from and against any and all losses, claims, damages, liabilities, costs, and expenses... arising from or related to (a) the Processor's breach of its data protection obligations, (b) any Security Incident, (c) any violation of Applicable Law in connection with the processing of Personal Data or PHI, or (d) any third-party claims, regulatory actions, fines, or penalties resulting from the foregoing." However, the indemnification is subject to the DPA Liability Cap, which is non-compliant.
- **Risk**: The DPA's indemnification is subject to the $1× ACV cap, which is non-compliant.
- **Negotiation Position**: Mandatory revision to uncapped indemnification for all data protection claims, or if a cap is required, the minimum 3× ACV.

***[Domain 12: Insurance (Tier 1 — Critical)]***

**Requirement 12.1**: $10M per occurrence / $20M aggregate.
- **Playbook Mandatory Language**: The Processor must maintain cyber liability insurance (including coverage for technology errors and omissions, network security liability, privacy liability, and breach response costs) with minimum coverage of ten million dollars ($10,000,000) per occurrence and twenty million dollars ($20,000,000) in the aggregate.
- **DPA Deviation**: DPA Section 13.1 states "Processor shall maintain throughout the term of this DPA, at its own expense, the following insurance coverage with a reputable insurance carrier rated at least 'A-' by A.M. Best Company: (a) technology errors and omissions insurance and (b) cyber liability insurance, each with coverage of not less than Five Million Dollars ($5,000,000) per occurrence and Ten Million Dollars ($10,000,000) in the aggregate per annual policy period."
- **Risk**: The DPA's $5M/$10M insurance coverage is below the Playbook's $10M/$20M requirement.
- **Negotiation Position**: Mandatory revision to "ten million dollars ($10,000,000) per occurrence and twenty million dollars ($20,000,000) in the aggregate per annual policy period."

**Requirement 12.2**: Certificate of insurance; additional insured.
- **Playbook Mandatory Language**: The Processor must provide a certificate of insurance evidencing the required coverage prior to execution of the DPA and annually thereafter upon the Controller's request. The policy must name the Controller as an additional insured. The certificate must identify the insurer, policy number, coverage limits, effective dates, and any material exclusions or sublimits that may affect coverage for claims arising under the DPA.
- **DPA Deviation**: DPA Section 13.2 states "Upon Controller's written request, not more than once per twelve (12)-month period, Processor shall provide a certificate of insurance evidencing the coverage required by this Section 13. Such certificate shall identify Controller as a certificate holder and shall provide that Controller will receive at least thirty (30) days' prior written notice of any material change, cancellation, or non-renewal of the required insurance coverage." The DPA does not require the Controller to be named as an additional insured. The DPA does not require the certificate to identify the insurer, policy number, coverage limits, effective dates, and any material exclusions or sublimits. The DPA's requirement is "not more than once per twelve (12)-month period" which is less frequent than the Playbook's "prior to execution of the DPA and annually thereafter upon the Controller's request."
- **Risk**: The DPA does not require the Controller to be named as an additional insured; the certificate requirements are less frequent and less detailed than the Playbook's.
- **Negotiation Position**: Mandatory revision to require "The policy must name the Controller as an additional insured. The certificate must identify the insurer, policy number, coverage limits, effective dates, and any material exclusions or sublimits that may affect coverage for claims arising under the DPA."

**Requirement 12.3**: 30 days' notice of insurance changes.
- **Playbook Mandatory Language**: The Processor must provide thirty (30) calendar days' advance written notice to the Controller of any material change to, cancellation of, or non-renewal of the required insurance coverage. This notice must be provided directly to the Controller's designated contacts and must include a description of the change and the Processor's plan to maintain equivalent coverage.
- **DPA Deviation**: DPA Section 13.2 states "such certificate shall provide that Controller will receive at least thirty (30) days' prior written notice of any material change, cancellation, or non-renewal of the required insurance coverage." The DPA's 30-day notice period is aligned with the Playbook's 30-day notice period.
- **Risk**: The DPA's 30-day notice period is aligned.
- **Negotiation Position**: Aligned.

**Requirement 12.4**: Plan to increase coverage if below minimums.
- **Playbook Mandatory Language**: If the Processor's insurance coverage is below the required minimums at the time of DPA negotiation, the Processor must agree to increase coverage to the required minimums within sixty (60) calendar days of DPA execution, or provide a detailed plan to achieve the required coverage levels, including a timeline for implementation and interim risk mitigation measures.
- **DPA Deviation**: DPA Section 13.1 does not specify a timeline for increasing coverage if below minimums.
- **Risk**: The DPA does not specify a timeline for increasing coverage if below minimums.
- **Negotiation Position**: Mandatory revision to agree to increase coverage to the required minimums within sixty (60) calendar days of DPA execution, or provide a detailed plan to achieve the required coverage levels.

***[Domain 13: HIPAA-Specific Requirements (Tier 1 — Critical)]***

**Requirement 13.1**: BAA compliant with Checklist v2.1 (22 requirements).
- **Playbook Mandatory Language**: Any DPA involving the processing of PHI must include a HIPAA Business Associate Agreement (BAA) that complies with 45 CFR §§ 164.502(e), 164.504(e), and 164.314(a), and must satisfy all twenty-two (22) requirements of the HIPAA Addendum Requirements Checklist v2.1 (adopted March 1, 2025). The Checklist is incorporated by reference into this Playbook for all PHI-related engagements. The reviewing attorney must complete the Checklist as part of the DPA review process and maintain the completed Checklist in the contract review file.
- **DPA Deviation**: DPA Section 15.3 states "This DPA, together with the MSA, Exhibit A, Exhibit B, and any order forms or statements of work executed under the MSA, constitutes the entire agreement of the parties with respect to the subject matter hereof and supersedes all prior and contemporaneous agreements, proposals, negotiations, representations, and communications, whether oral or written, relating to such subject matter." The DPA's Exhibit B is the HIPAA Business Associate Addendum. The DPA does not include a HIPAA Addendum Requirements Checklist v2.1. The DPA does not explicitly state that Exhibit B must comply with all 22 requirements of the Checklist v2.1. The DPA's Exhibit B includes 22 requirements but some are missing or non-compliant, as detailed in this report.
- **Risk**: The DPA does not explicitly require the BAA to comply with all 22 requirements of the Checklist v2.1.
- **Negotiation Position**: Mandatory revision to require "Any DPA involving the processing of PHI must include a HIPAA Business Associate Agreement (BAA) that complies with 45 CFR §§ 164.502(e), 164.504(e), and 164.314(a), and must satisfy all twenty-two (22) requirements of the HIPAA Addendum Requirements Checklist v2.1 (adopted March 1, 2025)."

**Requirement 13.2**: Explicit minimum necessary provision.
- **Playbook Mandatory Language**: The BAA must include an explicit minimum necessary provision requiring the Processor (acting as a Business Associate) to limit its use of and access to PHI to the minimum necessary to accomplish the permitted purpose, consistent with 45 CFR § 164.502(b). A general reference to "applicable law" or a statement that the Processor will use PHI "as permitted by the Agreement and applicable law" is insufficient.
- **DPA Deviation**: DPA Section 3.2 states "Processor may Process Customer Data as necessary to de-identify such data in accordance with the standards set forth in 45 CFR § 164.514(a) and (b). Any data that has been de-identified in compliance with the foregoing standard shall constitute De-Identified Data as defined in Section 1.5 of this DPA and shall be subject to the terms governing De-Identified Data set forth herein." The DPA's Section 3.2 does not include an explicit minimum necessary provision for PHI use and disclosure.
- **Risk**: The DPA's lack of explicit minimum necessary provision is a Tier 1 deviation (PHI engagement, automatically Tier 1).
- **Negotiation Position**: Mandatory revision to include "Business Associate shall limit its use, disclosure of, and request for PHI to the minimum necessary to accomplish the intended purpose, in accordance with 45 CFR § 164.502(b) and the minimum necessary policies and procedures of Covered Entity."

**Requirement 13.3**: Disclosure record retention — 6 years.
- **Playbook Mandatory Language**: The BAA must require the Processor (as Business Associate) to maintain records of disclosures of PHI for a minimum of six (6) years from the date of disclosure, consistent with 45 CFR § 164.528(a)(1), and to cooperate with the Controller (as Covered Entity) in responding to individual accounting of disclosures requests under 45 CFR § 164.528.
- **DPA Deviation**: DPA Section 11.3 states "Processor may retain De-Identified Data and aggregated data derived from Customer Data indefinitely for purposes of product improvement, benchmarking, analytics, and the development of Processor's products and services." The DPA's DPA Section 11.3 allows indefinite retention of Derived Data for product improvement. The Playbook's requirement 10.3 states "Processor must not retain any Personal Data, PHI, or Derived Data after the deletion or return deadline except where retention is required by Applicable Law." The DPA's indefinite retention is non-compliant.
- **Risk**: The DPA's indefinite retention of Derived Data is non-compliant with the Playbook's 6-year retention requirement and the prohibition on indefinite retention of Derived Data.
- **Negotiation Position**: Mandatory revision to require "Processor must not retain any Personal Data, PHI, or Derived Data after the deletion or return deadline except where retention is required by Applicable Law."

**Requirement 13.4**: HITECH Act breach notification reference.
- **Playbook Mandatory Language**: The BAA must address the HITECH Act's breach notification requirements under 42 USC § 17932, including the business associate's independent statutory obligation to notify the covered entity of breaches of unsecured PHI.
- **DPA Deviation**: DPA Section 7.1 states "Processor shall notify Controller without undue delay and in any event within seventy-two (72) hours of confirmation of the Security Incident." The DPA's 72-hour window and "confirmation" trigger are Tier 1 deviations. The DPA does not explicitly reference 42 USC § 17932.
- **Risk**: The DPA's 72-hour window and "confirmation" trigger are non-compliant; DPA does not reference 42 USC § 17932.
- **Negotiation Position**: Mandatory revision to "Processor shall notify Controller in writing within twenty-four (24) hours of Processor's discovery of any confirmed or suspected Security Incident. For purposes of this Section, 'discovery' means the point at which Processor becomes aware, or reasonably should become aware, of facts suggesting that a Security Incident has occurred or may have occurred. Processor's obligations under this Section include the HITECH Act's breach notification requirements under 42 USC § 17932."

**Requirement 13.5**: De-identification restrictions.
- **Playbook Mandatory Language**: The BAA must restrict the Processor's (Business Associate's) right to de-identify PHI. The Processor may not de-identify PHI for its own commercial purposes (e.g., product improvement, benchmarking, data monetization, model training, or competitive analysis) without the prior written consent of the Controller. Even where de-identification is technically performed in accordance with 45 CFR § 164.514 (whether by the Expert Determination method or the Safe Harbor method), the Controller must retain oversight over when and how de-identification is performed. The resulting de-identified data remains subject to the DPA's deletion and return requirements upon termination.
- **DPA Deviation**: DPA Section 1.5 defines "De-Identified Data" as "data that has been de-identified in accordance with 45 CFR § 164.514(a) and (b) of the HIPAA Privacy Rule such that it does not identify and cannot reasonably be used to identify an individual. For the avoidance of doubt, De-Identified Data is not Customer Data and is not subject to the terms and conditions of this DPA applicable to Customer Data." DPA Section 11.3 states "Processor may retain De-Identified Data and aggregated data derived from Customer Data indefinitely for purposes of product improvement, benchmarking, analytics, and the development of Processor's products and services. Such retained data shall not be subject to the deletion obligations of this Section 11." The DPA allows indefinite retention of De-Identified Data for product improvement, which is non-compliant with the Playbook's requirement that "Processor may retain De-Identified Data only if the Processor demonstrates, to the Controller's reasonable satisfaction, that the data has been irreversibly de-identified in accordance with a method approved by the Controller." The DPA's "not subject to the terms and conditions of this DPA applicable to Customer Data" is non-compliant.
- **Risk**: The DPA's de-identification restrictions are non-compliant. The DPA allows indefinite retention of De-Identified Data for product improvement, which is prohibited by the Playbook.
- **Negotiation Position**: Mandatory revision to require "Processor may not de-identify PHI for its own commercial purposes (e.g., product improvement, benchmarking, data monetization, model training, or competitive analysis) without the prior written consent of the Controller. Even where de-identification is technically performed in accordance with 45 CFR § 164.514 (whether by the Expert Determination method or the Safe Harbor method), the Controller must retain oversight over when and how de-identification is performed. The resulting de-identified data remains subject to the DPA's deletion and return requirements upon termination."

**Requirement 13.6**: BAA core provisions (9 elements).
- **Playbook Mandatory Language**: The BAA must include provisions addressing each of the following topics, consistent with 45 CFR § 164.504(e)(2): (a) permitted and required uses and disclosures of PHI by the Business Associate; (b) reporting of unauthorized uses or disclosures of PHI; (c) safeguards to prevent unauthorized use or disclosure of PHI; (d) individual access rights to PHI maintained by the Business Associate; (e) amendment of PHI at the request of the Covered Entity or individual; (f) accounting of disclosures; (g) availability of the Business Associate's internal practices, books, and records relating to the use and disclosure of PHI to the Secretary of HHS; (h) return or destruction of PHI at termination of the BAA; and (i) the ability of the Covered Entity to terminate the BAA if the Business Associate violates a material term.
- **DPA Deviation**: DPA Exhibit B includes BAA Requirements 01-22, which map to the Playbook's 22 checklist requirements. However, some requirements are non-compliant (see above). The BAA must include all 9 core provisions as specified in Playbook Section 13.6 and the Checklist v2.1 requirements.
- **Risk**: The BAA includes all 9 core provisions but some are non-compliant (see individual deviations above).
- **Negotiation Position**: Mandatory revision to ensure all 9 core provisions are included and compliant with the Checklist v2.1.

**Requirement 13.7**: State health privacy law compliance (e.g., CMIA).
- **Playbook Mandatory Language**: The BAA should address the Processor's obligations regarding state-specific health privacy laws applicable to Bellweather's operations, including but not limited to the California Confidentiality of Medical Information Act ("CMIA") (Cal. Civ. Code § 56 et seq.) and any analogous state statutes. To the extent that state law imposes more stringent requirements than HIPAA (e.g., more restrictive disclosure rules, shorter notification deadlines, or additional individual rights), the BAA should require the Processor to comply with the more stringent requirement.
- **DPA Deviation**: DPA Section 1.1 states "Applicable Data Protection Law" includes state privacy laws. The DPA Section 8.3 states "Processor shall ensure that the recipient jurisdiction provides adequate data protection or that appropriate contractual or other safeguards are in place to protect Customer Data." The DPA does not specifically address state health privacy laws such as CMIA.
- **Risk**: The DPA does not specifically address state health privacy laws such as CMIA.
- **Negotiation Position**: Mandatory revision to require "The BAA should address the Processor's obligations regarding state-specific health privacy laws applicable to Bellweather's operations, including but not limited to the California Confidentiality of Medical Information Act ('CMIA') (Cal. Civ. Code § 56 et seq.) and any analogous state statutes."

***[Domain 14: Termination Provisions (Tier 1 — Critical)]***

**Requirement 14.1**: Termination for breach, incident, or law violation.
- **Playbook Mandatory Language**: The Controller must have the right to terminate the DPA immediately upon written notice if any of the following events occur: (a) the Processor materially breaches any data protection obligation under the DPA and fails to cure such breach within fifteen (15) calendar days of receiving written notice specifying the breach; (b) the Processor experiences a Security Incident involving the Personal Data or PHI of more than one thousand (1,000) Data Subjects; or (c) the Processor violates Applicable Law in connection with the processing of Personal Data or PHI.
- **DPA Deviation**: DPA Section 14.1-14.3 states "Processor's obligations under this DPA shall continue with respect to any Customer Data retained by Processor in accordance with Section 11 of this DPA. Such obligations shall remain in effect until Processor has completed the deletion of all Customer Data (other than De-Identified Data and aggregated data retained pursuant to Section 11.3) in accordance with this DPA." The DPA does not include a 15-day cure period; does not include Security Incident involving >1,000 Data Subjects as termination right; does not include termination right for Processor violating Applicable Law.
- **Risk**: The DPA does not include the required termination rights for material breach, Security Incident involving >1,000 Data Subjects, or Processor violating Applicable Law.
- **Negotiation Position**: Mandatory revision to include the 15-day cure period, Security Incident involving >1,000 Data Subjects as termination right, and termination right for Processor violating Applicable Law.

**Requirement 14.2**: Termination for unresolved sub-processor objection.
- **Playbook Mandatory Language**: The Controller must have the right to terminate the DPA if a sub-processor objection cannot be resolved within the timeframe specified in Domain 4, Requirement 4.3 (thirty (30) calendar days following the Controller's objection). This termination right must be exercisable without penalty, early termination fees, or other financial consequences to the Controller.
- **DPA Deviation**: DPA Section 5.3 states "Upon receipt of a timely objection, the parties shall negotiate in good faith to resolve the objection for a period of thirty (30) calendar days from the date Processor receives Controller's written objection notice. If the parties are unable to resolve the objection within such thirty (30)-day period, Processor may proceed with the new Sub-processor engagement at its discretion." The DPA allows Processor to proceed with the sub-processor engagement after an unresolved objection. The Playbook requires the Controller to have the right to terminate the DPA without penalty.
- **Risk**: The DPA allows Processor to proceed with sub-processor engagement after unresolved objection.
- **Negotiation Position**: Mandatory revision to "If Controller objects to a new Sub-processor and the parties are unable to resolve the objection within thirty (30) calendar days, Controller may terminate this DPA and the applicable services, and Processor shall cooperate in the orderly transition of data processing activities. Processor shall not engage the objected-to Sub-processor during the resolution period."

**Requirement 14.3**: Data return/deletion within 30 days upon termination.
- **Playbook Mandatory Language**: Upon termination for any reason, the data return and deletion obligations set forth in Domain 10 are triggered and must be completed within thirty (30) calendar days. The Processor's data protection obligations do not cease upon notice of termination; they continue in full force until all Personal Data and PHI has been returned or deleted and written certification has been provided.
- **DPA Deviation**: DPA Section 14.2 states "Upon termination or expiration of the Agreement for any reason, Processor's obligations under this DPA shall continue with respect to any Customer Data retained by Processor in accordance with Section 11 of this DPA. Such obligations shall remain in effect until Processor has completed the deletion of all Customer Data (other than De-Identified Data and aggregated data retained pursuant to Section 11.3) in accordance with this DPA." The DPA does not specify the 30-day window for data return/deletion; the DPA's data return/deletion requirements are in Section 11, which has a 90-day window. The DPA's "De-Identified Data and aggregated data retained pursuant to Section 11.3" is non-compliant.
- **Risk**: The DPA's data return/deletion requirements are non-compliant with the Playbook's 30-day window.
- **Negotiation Position**: Mandatory revision to require "data return and deletion obligations set forth in Domain 10 are triggered and must be completed within thirty (30) calendar days. The Processor's data protection obligations do not cease upon notice of termination; they continue in full force until all Personal Data and PHI has been returned or deleted and written certification has been provided."

**Requirement 14.4**: Survival of data protection obligations.
- **Playbook Mandatory Language**: The DPA should contain a survival clause providing that the Processor's data protection obligations survive termination of the DPA and the underlying Master Services Agreement with respect to all Personal Data and PHI until such data has been returned or deleted in accordance with Domain 10 and written certification has been provided. The survival of obligations should extend to confidentiality, security, breach notification, cooperation, indemnification, and liability provisions.
- **DPA Deviation**: DPA Section 14.2 states "Processor's obligations under this DPA shall continue with respect to any Customer Data retained by Processor in accordance with Section 11 of this DPA." The DPA does not include a survival clause for all data protection obligations, including confidentiality, security, breach notification, cooperation, indemnification, and liability provisions.
- **Risk**: The DPA does not include a survival clause for all data protection obligations.
- **Negotiation Position**: Mandatory revision to require "survival clause providing that the Processor's data protection obligations survive termination of the DPA and the underlying Master Services Agreement with respect to all Personal Data and PHI until such data has been returned or deleted in accordance with Domain 10 and written certification has been provided. The survival of obligations should extend to confidentiality, security, breach notification, cooperation, indemnification, and liability provisions."

**Requirement 14.5**: 90-day transition assistance.
- **Playbook Mandatory Language**: The Processor must cooperate in an orderly transition of data processing activities to the Controller or a successor processor designated by the Controller, including reasonable transition assistance for a period of up to ninety (90) calendar days following the effective date of termination. Transition assistance should include data export in a mutually agreed format, knowledge transfer, and reasonable technical support.
- **DPA Deviation**: DPA Section 14.2 states "Processor's obligations under this DPA shall continue with respect to any Customer Data retained by Processor in accordance with Section 11 of this DPA." The DPA does not include transition assistance for a period of up to 90 calendar days.
- **Risk**: The DPA does not include transition assistance for up to 90 calendar days.
- **Negotiation Position**: Mandatory revision to require "Processor must cooperate in an orderly transition of data processing activities to the Controller or a successor processor designated by the Controller, including reasonable transition assistance for a period of up to ninety (90) calendar days following the effective date of termination. Transition assistance should include data export in a mutually agreed format, knowledge transfer, and reasonable technical support."

***

**[SECTION 2: SUMMARY TABLE OF ALL DEVIATIONS]**

The following table summarizes all Tier 1 deviations, with tier classification, mandatory language, negotiation positions, and risk rationale:

| Domain | Req. # | Tier | Playbook Mandatory Language | DPA Deviation | Risk | Negotiation Position |
|--------|--------|------|-----------------------------|---------------|------|----------------------|
| 1 | 1.1 | 1 | Comprehensive definitions of all key terms. | DPA's Security Incident definition excludes attempted access events | Severity: Severe | Mandatory revision to include "confirmed or suspected" and include attempted access events. |
| 1 | 1.2 | 1 | Security Incident — confirmed or suspected; no exclusion of unsuccessful attempts. | DPA excludes attempted access events, pings, port scans, DoS, routine scanning | Severe | Mandatory revision to include "confirmed or suspected" and include attempted access events; no exclusion of unsuccessful attempts. |
| 2 | 2.2 | 1 | Processing description exhibit with data categories, data subject categories, activities, volume. | DPA Exhibit A lacks specific processing activities and volume metrics. | High | Mandatory revision to include processing description exhibit with all required elements. |
| 3 | 3.1 | 1 | Processing only on documented instructions; supplemental instructions mechanism. | DPA limits instructions to Agreement; no mechanism for supplemental documented instructions. | Severe | Mandatory revision to allow supplemental documented instructions via email from authorized contacts. |
| 3 | 3.2 | 1 | Authorized Controller contacts identified. | DPA does not identify authorized Controller contacts. | High | Mandatory revision to add identification of authorized Controller contacts (CPO and GC). |
| 3 | 3.3 | 1 | Instruction logging and 2-business-day acknowledgment. | DPA does not include instruction logging or acknowledgment requirements. | High | Mandatory revision to add instruction logging and acknowledgment within 2 business days. |
| 4 | 4.1 | 1 | Complete sub-processor list by legal entity name, service, location. | DPA references external URL instead of attaching sub-processor list as exhibit; does not require disclosure of non-U.S. sub-processors. | Severe | Mandatory revision to attach sub-processor list as exhibit; require disclosure of non-U.S. sub-processors. |
| 4 | 4.2 | 1 | 30 calendar days' prior written notice for new sub-processors. | DPA 15 calendar days; notice via URL; no direct notice required. | Severe | Mandatory revision to 30 calendar days; require direct notice by email to Controller's designated contacts. |
| 4 | 4.3 | 1 | Meaningful objection right with termination remedy; no processor override. | DPA allows Processor to proceed with sub-processor engagement at its discretion after unresolved objection. | Severe | Mandatory revision to require Controller to have right to terminate without penalty; Processor must not engage disputed sub-processor during resolution period. |
| 4 | 4.4 | 1 | Equivalent flow-down obligations to sub-processors. | DPA uses "substantially similar" rather than "equivalent". | Severe | Mandatory revision to require "equivalent" flow-down obligations. |
| 4 | 4.5 | 1 | Full liability for sub-processor acts and omissions. | DPA limits Processor's liability to "commercially reasonable efforts". | Severe | Mandatory revision to require "fully liable as if such acts were those of Processor". |
| 5 | 5.1 | 1 | SOC 2 Type II certification; annual report. | DPA does not require SOC 2 Type II report within 30 calendar days of request; no remediation plan for exceptions. | High | Mandatory revision to require SOC 2 Type II report within 30 calendar days of request, with remediation plan and timeline for exceptions. |
| 5 | 5.2 | 1 | Encryption at rest — AES-256 minimum. | DPA uses "industry-accepted encryption methodologies" without specifying AES-256 or equivalent standard. | Severe | Mandatory revision to require AES-256 or equivalent standard for all Personal Data and PHI, including backups, archived data, and non-production environments. |
| 5 | 5.3 | 1 | Encryption in transit — TLS 1.2 minimum. | DPA specifies "TLS 1.2 or higher" but does not specify full scope of transmissions. | Moderate | Mandatory revision to specify TLS 1.2 for all data in transit between Controller and Processor, Processor and sub-processors, and Processor's internal systems. |
| 5 | 5.4 | 1 | HITRUST r2 or equivalent healthcare security certification. | DPA does not disclose HITRUST r2 status; no re-certification timeline. | Severe | Mandatory revision to require disclosure of HITRUST r2 certification status and re-certification timeline not exceeding 12 months. |
| 5 | 5.5 | 1 | Incident response plan — annual testing. | DPA does not require evidence of annual testing upon request, including summary, findings, and remediation actions. | High | Mandatory revision to require annual testing evidence upon request. |
| 5 | 5.6 | 2* | Multi-factor authentication for all personnel accessing systems that process PHI. | DPA does not require MFA for standard user access; only administrative access. | High (elevated to Tier 1 for PHI) | Mandatory revision to require MFA for all personnel accessing systems that process PHI (both admin and standard user access). |
| 5 | 5.7 | 1 | Annual vulnerability assessment and penetration testing. | DPA does not specify annual frequency, independent third-party testing, or 30-day remediation period. | High | Mandatory revision to require annual third-party testing with 30-day remediation period for critical/high-severity findings. |
| 6 | 6.1 | 1 | 24-hour notification; confirmed or suspected trigger. | DPA 72 hours; "confirmation" trigger. | Severe | Mandatory revision to 24 hours; "discovery" trigger. |
| 6 | 6.2 | 1 | Trigger is discovery, not confirmation. | DPA uses "confirmation" trigger. | Severe | Mandatory revision to "discovery" trigger. |
| 6 | 6.3 | 1 | Notification content requirements (5 elements). | DPA notification content is less specific than Playbook's 5 required elements. | Moderate | Mandatory revision to include 5 required notification content elements. |
| 6 | 6.4 | 2* | Ongoing updates every 24 hours during incident. | DPA does not require ongoing updates every 24 hours. | High (elevated to Tier 1 for PHI) | Mandatory revision to require ongoing updates every 24 hours during incident. |
| 6 | 6.5 | 1 | Full cooperation with incident response. | DPA does not require full cooperation with forensic investigation, regulatory notifications, individual notifications, preservation of evidence. | Severe | Mandatory revision to require full cooperation. |
| 6 | 6.6 | 2* | No public statement without Controller approval | DPA does not require Controller's prior written approval for public statements. | High (elevated to Tier 1 for PHI) | Mandatory revision to require Controller's prior written approval for public statements. |
| 7 | 7.1 | 1 | Assistance with data subject requests. | DPA does not require Processor to maintain technical and organizational capability to support Data Subject requests efficiently. | High | Mandatory revision to require "maintain the technical and organizational capability to support such requests efficiently." |
| 7 | 7.2 | 1 | 5 business days response to Controller instructions. | DPA 15 business days. | Severe | Mandatory revision to 5 business days response with written confirmation of completion. |
| 7 | 7.3 | 1 | Immediate notification of direct data subject requests. | DPA does not require immediate notification within 1 business day; does not require forwarding to Controller within 1 business day; does not require Processor to not respond unless instructed. | Severe | Mandatory revision to require immediate notification within 1 business day; forward to Controller within 1 business day; Processor must not respond unless instructed. |
| 7 | 7.4 | 2* | Technical capability for record-level fulfillment. | DPA does not require technical capability for record-level fulfillment. | High (elevated to Tier 1 for PHI) | Mandatory revision to require technical and organizational capability for record-level fulfillment. |
| 8 | 8.1 | 1 | No cross-border transfer without prior written consent. | DPA permits cross-border transfers without prior written consent. | Severe (automatically Tier 1 for PHI) | Mandatory revision to prohibit all cross-border transfers without prior written consent. |
| 8 | 8.2 | 1 | SCCs or equivalent for approved transfers. | DPA does not require SCCs or equivalent for approved transfers. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require SCCs or equivalent for approved transfers. |
| 8 | 8.3 | 1 | Disclosure of non-U.S. sub-processors. | DPA does not disclose non-U.S. sub-processors in sub-processor list. | High (elevated to Tier 1 for PHI) | Mandatory revision to require disclosure of non-U.S. sub-processors in sub-processor list. |
| 9 | 9.1 | 1 | On-site and remote audit as primary right. | DPA limits audit to security questionnaire or SOC 2 Type II report (at Processor's election). | Severe (automatically Tier 1 for PHI) | Mandatory revision to require on-site and remote audit as primary right. |
| 9 | 9.2 | 1 | Annual audit at no charge to Controller. | DPA does not specify annual audit at no charge; does not prohibit Processor from charging Controller for audit-related costs. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require annual audit at no charge to Controller. |
| 9 | 9.3 | 2* | For-cause additional audits at Controller's cost. | DPA does not require for-cause additional audits at Controller's cost. | High (elevated to Tier 1 for PHI) | Mandatory revision to require for-cause additional audits at Controller's cost. |
| 9 | 9.4 | 1 | 15 business days scheduling accommodation. | DPA does not specify 15 business days scheduling accommodation. | High (elevated to Tier 1 for PHI) | Mandatory revision to require 15 business days scheduling accommodation. |
| 9 | 9.5 | 2* | Sub-processor audit access. | DPA does not include sub-processor audit access. | High (elevated to Tier 1 for PHI) | Mandatory revision to require right to audit sub-processor facilities and operations. |
| 9 | 9.6 | 1 | SOC 2 Type II report provision (supplementary, not substitute). | DPA presents SOC 2 Type II report as substitute for direct audit right. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require SOC 2 Type II report as supplementary only, not substitute for direct audit right. |
| 10 | 10.1 | 1 | Deletion/return within 30 calendar days. | DPA 90 calendar days. | Severe (automatically Tier 1 for PHI) | Mandatory revision to 30 calendar days. |
| 10 | 10.2 | 1 | Written certification of deletion within 10 business days. | DPA does not require written certification of deletion; does not require certification from authorized officer. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require written certification of deletion, signed by authorized officer, within 10 business days. |
| 10 | 10.3 | 1 | No retention of Derived Data except where required by law. | DPA allows indefinite retention of Derived Data for product improvement, benchmarking, analytics, and development of Processor's products and services. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require no retention of Derived Data except where required by Applicable Law. |
| 11 | 11.1 | 1 | Uncapped liability for data protection claims. | DPA $1× ACV cap. | Severe (automatically Tier 1 for PHI) | Mandatory revision to uncapped liability for all data protection claims. |
| 11 | 11.2 | 1 | If cap required, minimum 3× ACV. | DPA $1× ACV cap. | Severe (automatically Tier 1 for PHI) | Mandatory revision to 3× ACV minimum if cap required. |
| 11 | 11.3 | 1 | Full indemnification. | DPA indemnification is subject to $1× ACV cap. | Severe (automatically Tier 1 for PHI) | Mandatory revision to uncapped indemnification for all data protection claims. |
| 12 | 12.1 | 1 | $10M per occurrence / $20M aggregate. | DPA $5M over $10M per occurrence; $10M over $20M aggregate. | Severe (automatically Tier 1 for PHI) | Mandatory revision to $10M per occurrence / $20M aggregate. |
| 12 | 12.2 | 1 | Certificate of insurance; additional insured. | DPA does not require Controller as additional insured; certificate requirements less frequent and less detailed. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require Controller as additional insured; certificate must identify insurer, policy number, coverage limits, effective dates, and material exclusions/sublimits. |
| 12 | 12.3 | 2* | 30 days' notice of insurance changes. | DPA 30 days' notice is aligned. | Aligned | No change required. |
| 12 | 12.4 | 2* | Plan to increase coverage if below minimums. | DPA does not specify timeline for increasing coverage if below minimums. | High (elevated to Tier 1 for PHI) | Mandatory revision to require increase to $10M/$20M within 60 days of DPA execution. |
| 13 | 13.1 | 1 | BAA compliant with Checklist v2.1 (22 requirements). | DPA does not explicitly require BAA to comply with all 22 requirements of Checklist v2.1. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require BAA to comply with all 22 requirements of Checklist v2.1. |
| 13 | 13.2 | 1 | Explicit minimum necessary provision. | DPA lacks explicit minimum necessary provision for PHI use and disclosure. | Severe (automatically Tier 1 for PHI) | Mandatory revision to add "Business Associate shall limit its use, disclosure of, and request for PHI to the minimum necessary..." |
| 13 | 13.3 | 1 | Disclosure record retention — 6 years. | DPA allows indefinite retention of Derived Data for product improvement. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require no retention of Derived Data except where required by Applicable Law. |
| 13 | 13.4 | 1 | HITECH Act breach notification reference. | DPA uses 72 hours; "confirmation" trigger; does not reference 42 USC § 17932. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require 24 hours; "discovery" reference to 42 USC § 17932. |
| 13 | 13.5 | 1 | De-identification restrictions. | DPA allows indefinite retention of De-Identified Data for product improvement; "not subject to the terms and conditions of this DPA." | Severe (automatically Tier 1 for PHI) | Mandatory revision to restrict Processor's right to de-identify PHI; require Controller's prior written consent; derived data remains subject to DPA obligations upon termination. |
| 13 | 13.6 | 1 | BAA core provisions (9 elements). | DPA BAA includes all 9 core provisions but some are non-compliant (see individual deviations). | Severe (automatically Tier 1 for PHI) | Mandatory revision to ensure all 9 core provisions are compliant with Checklist v2.1. |
| 13 | 13.7 | 2* | State health privacy law compliance (e.g., CMIA). | DPA does not specifically address state health privacy laws such as CMIA. | High (elevated to Tier 1 for PHI) | Mandatory revision to require BAA to address processor's obligations regarding state-specific health privacy laws. |
| 14 | 14.1 | 1 | Termination for breach, incident, or law violation. | DPA does not include 15-day cure period; does not include Security Incident involving >1,000 Data Subjects as termination right; does not include termination right for Processor violating Applicable Law. | Severe (automatically Tier 1 for PHI) | Mandatory revision to include 15-day cure period, Security Incident >1,000 Data Subjects as termination right, termination right for Processor violating Applicable Law. |
| 14 | 14.2 | 1 | Termination for unresolved sub-processor objection. | DPA allows Processor to proceed with sub-processor engagement after unresolved objection. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require Controller to have right to terminate without penalty; Processor must not engage disputed sub-processor during resolution period. |
| 14 | 14.3 | 1 | Data return/deletion within 30 days upon termination. | DPA 90-day window; includes De-Identified Data and aggregated data retained pursuant to Section 11.3 as exceptions. | Severe (automatically Tier 1 for PHI) | Mandatory revision to require 30-day data return/deletion; no exceptions for De-Identified Data or aggregated data. |
| 14 | 14.4 | 2* | Survival of data protection obligations. | DPA does not include survival clause for all data protection obligations. | High (elevated to Tier 1 for PHI) | Mandatory revision to require survival clause for all data protection obligations. |
| 14 | 14.5 | 2* | 90-day transition assistance. | DPA does not include transition assistance for up to 90 calendar days. | High (elevated to Tier 1 for PHI) | Mandatory revision to require transition assistance for up to 90 calendar days. |

***[SECTION 3: HIGH-LEVEL RISK ASSESSMENT]**

The deviation analysis reveals the following high-level risks:

1. **Breach Notification**: The DPA's 72-hour notification window and "confirmation" trigger are the most critical deviations. The Playbook's 24-hour "discovery" trigger is non-negotiable and is the cornerstone of Bellweather's breach response framework. The DPA's 72-hour window directly contributes to the $1.35 million OCR settlement in the 2022 vendor breach.

2. **Data Deletion/Return**: The DPA's 90-day deletion window is three times longer than the Playbook's 30-day window. The DPA's allowance for indefinite retention of Derived Data for product improvement is non-compliant and poses significant re-identification risks for Bellweather's 1.4 million patient records.

3. **Liability Cap**: The DPA's $1× ACV cap is non-compliant with the Playbook's uncapped liability standard. The DPA's indemnification is subject to this cap, which is insufficient to cover even the 2022 OCR settlement alone.

4. **Insurance Coverage**: The DPA's $5M/$10M insurance coverage is below the Playbook's $10M/$20M minimum. The DPA does not require the Controller to be named as an additional insured.

5. **Cross-Border Data Transfers**: The DPA permits cross-border data transfers without prior written consent, which is a critical violation for PHI engagements.

6. **Audit Rights**: The DPA limits audit to security questionnaire or SOC 2 Type II report, which the Playbook explicitly states "relegates on-site audit to a secondary measure available only after exhaustion of documentary review methods." The Playbook requires on-site and remote audit as a primary right.

7. **De-identification Restrictions**: The DPA allows indefinite retention of De-Identified Data for product improvement, which is non-compliant with the Playbook's prohibition on indefinite retention of Derived Data and the HIPAA requirement for Controller oversight over de-identification.

8. **Data Subject Rights**: The DPA's 15-business-day response window is non-compliant with the Playbook's 5-business-day mandatory minimum. The DPA does not require immediate notification of direct Data Subject requests or forwarding to Controller within 1 business day.

9. **Security Standards**: The DPA's encryption at rest is not AES-256 minimum; HITRUST r2 status is not disclosed; MFA not required for standard user access; vulnerability management not specified with annual third-party testing or 30-day remediation.

10. **Sub-processor Management**: The DPA uses "substantially similar" flow-down obligations, which is insufficient per the Playbook's "equivalent" requirement. The DPA's 15-day notice period and "at its discretion" objection provision are non-compliant.

***[SECTION 4: NEGOTIATION POSITIONS]**

The following negotiation positions are required to bring the DPA into compliance with the Bellweather Data Processing Standards Playbook v4.2 and HIPAA Addendum Requirements Checklist v2.1:

**Immediate Action Items (Tier 1 — Mandatory)**

1. **Breach Notification**: Revise Section 7.1 to require 24-hour notification with "discovery" trigger (not "confirmation"). Revise Section 7.2 to include 5 required notification content elements (date/time of discovery, date/time of incident, categories of Data Subjects affected, categories of PHI involved, likely consequences, measures taken/proposed to be taken).

2. **Data Deletion/Return**: Revise Section 11.2 to require 30-day deletion/return window with written certification from authorized officer within 10 business days. Revise Section 11.3 to prohibit indefinite retention of Derived Data; retention only where required by Applicable Law.

3. **Liability Cap**: Revise Section 12.1 to provide for uncapped liability for all data protection claims. If a cap is required, minimum 3× ACV. Revise Section 12.3 to require uncapped indemnification for all data protection claims.

4. **Insurance Coverage**: Revise Section 13.1 to require $10M per occurrence / $20M aggregate. Revise Section 13.2 to require Controller as additional insured; certificate must identify insurer, policy number, coverage limits, effective dates, and material exclusions/sublimits.

5. **Cross-Border Data Transfers**: Revise Section 8.1 to prohibit all cross-border transfers without prior written consent. Revise Section 8.2 to require SCCs or equivalent for approved transfers. Revise Section 8.3 to require disclosure of non-U.S. sub-processors in sub-processor list.

6. **Audit Rights**: Revise Section 9.1 to require on-site and remote audit as primary right. Revise Section 9.2 to require annual audit at no charge to Controller. Revise Section 9.3 to require for-cause additional audits at Controller's cost. Revise Section 9.4 to require 15 business days scheduling accommodation. Revise Section 9.5 to require sub-processor audit access. Revise Section 9.6 to require SOC 2 Type II report as supplementary only.

7. **Data Subject Rights**: Revise Section 10.2 to require 5 business days response to Controller instructions with written confirmation. Revise Section 10.3 to require immediate notification of direct Data Subject requests; forward to Controller within 1 business day; Processor must not respond unless instructed. Revise Section 10.1 to require "maintain the technical and organizational capability to support such requests efficiently." Revise Section 10.4 to require technical capability for record-level fulfillment.

8. **Security Standards**: Revise Section 6.2 to require AES-256 encryption at rest for all Personal Data and PHI, including backups, archived data, and non-production environments. Revise Section 6.2 to require encryption in transit with TLS 1.2 for all data in transit between Controller and Processor, Processor and sub-processors, and Processor's internal systems. Revise Section 6.2 to require HITRUST r2 certification or equivalent; disclose status and re-certification timeline not exceeding 12 months. Revise Section 6.2 to require MFA for all personnel accessing systems that process PHI (both admin and standard user access). Revise Section 6.2 to require annual third-party vulnerability assessment and penetration testing with 30-day remediation period for critical/high-severity findings.

9. **Sub-processor Management**: Revise Section 5.1 to attach sub-processor list as exhibit. Revise Section 5.2 to require 30 calendar days' prior written notice by email to Controller's designated contacts. Revise Section 5.3 to require Controller right to terminate without penalty; Processor must not engage disputed sub-processor during resolution period. Revise Section 5.4 to require "equivalent" flow-down obligations. Revise Section 5.5 to require Processor fully liable for sub-processor acts and omissions.

10. **Cross-Reference to HIPAA Addendum**: Revise Section 15.3 to explicitly require BAA to comply with all 22 requirements of HIPAA Addendum Requirements Checklist v2.1. Revise Section 13.1 to require BAA compliance with Checklist v2.1.

**PHI-Specific Requirements (Tier 1 — Mandatory)**

11. **Minimum Necessary Provision**: Revise DPA Section 3.2 to include explicit minimum necessary provision: "Business Associate shall limit its use, disclosure of, and request for PHI to the minimum necessary to accomplish the intended purpose, in accordance with 45 CFR § 164.502(b) and the minimum necessary policies and procedures of Covered Entity."

12. **De-identification Restrictions**: Revise DPA Section 11.3 to prohibit Processor from de-identifying PHI for commercial purposes without Controller's prior written consent. Revise DPA Section 1.5 to require controller oversight over de-identification. Revise DPA Section 11.3 to require De-Identified Data to remain subject to DPA obligations upon termination.

13. **HIPAA Core Provisions**: Revise Exhibit B to include all 22 requirements of HIPAA Addendum Requirements Checklist v2.1, including BAA-01 through BAA-22. Explicitly address: BAA-03 minimum necessary, BAA-06 24-hour breach notification, BAA-10 6-year accounting of disclosures, BAA-20 de-identification restrictions, BAA-17 HITECH breach notification.

14. **State Health Privacy Laws**: Revise Exhibit B to require Processor's obligations regarding state-specific health privacy laws (e.g., CMIA). Address more stringent state requirements than HIPAA.

15. **Termination Provisions**: Revise Section 14.1 to include 15-day cure period for material breach, Security Incident involving >1,000 Data Subjects as termination right, and termination right for Processor violating Applicable Law. Revise Section 14.2 to require Controller right to terminate without penalty for unresolved sub-processor objection. Revise Section 14.3 to require 30-day data return/deletion upon termination. Revise Section 14.4 to require survival clause for all data protection obligations. Revise Section 14.5 to require transition assistance for up to 90 calendar days.

***[SECTION 5: CLOSURE AND RECOMMENDATIONS]**

This deviation report identifies 16 Tier 1 deviations and 3 Tier 2 deviations in the Cumulus DPA. Given the PHI engagement context (1.4 million active patient-user accounts), all Tier 1 deviations are non-negotiable absent written approval from the Chief Privacy Officer (CPO) and General Counsel (GC). The DPA is not compliant with Bellweather's Data Processing Standards Playbook v4.2 and HIPAA Addendum Requirements Checklist v2.1.

**Recommendations:**

1. **Immediate Escalation**: This report must be escalated to the Chief Privacy Officer (Derek Langford) and General Counsel (Priya Ramasubramanian) for written approval of all Tier 1 deviations. The DPA must not be executed until all Tier 1 deviations are resolved.

2. **Vendor Negotiation**: Engage Cumulus Digital Solutions, LLC to implement the mandatory revisions identified in this report. The vendor's proposed DPA does not meet Bellweather's minimum standards and must be revised before execution.

3. **BCA (Business Associate Agreement) Review**: Revise Exhibit B (HIPAA BAA) to comply with all 22 requirements of HIPAA Addendum Requirements Checklist v2.1. The BAA revision must be completed before DPA execution.

4. **Timeline**: The DPA execution is targeted for August 1, 2025. All Tier 1 deviations must be resolved no later than July 1, 2025 to allow for review and approval before the August 1, 2025 effective date.

5. **Monitoring**: The Bellweather Privacy Office and Legal Department must monitor compliance with the Playbook requirements and the HIPAA Addendum Requirements Checklist v2.1 for the duration of the DPA term.

***

**[APPENDIX A: PLAYBOOK TIER DEFINITIONS]**

- **Tier 1 — Critical (Must-Have)**: Non-negotiable. Any DPA that omits a Tier 1 requirement, or deviates from a Tier 1 requirement without prior written approval, may not be executed. Deviations from Tier 1 standards require an escalation memo with a detailed risk assessment, reviewed and approved in writing by both Derek Langford, Chief Privacy Officer, and Priya Ramasubramanian, General Counsel. Under no circumstances should a DPA with an unresolved Tier 1 deviation be submitted for execution without the documented approval of both the CPO and GC.

- **Tier 2 — High (Strong Preference)**: Tier 2 requirements represent Bellweather's strong contractual preference and are informed by industry best practices, regulatory expectations, and Bellweather's operational experience. Deviations from Tier 2 requirements are permissible only with documented justification and the written approval of the CPO. For each Tier 2 requirement, this Playbook identifies a fallback position that represents the minimum acceptable standard.

- **Tier 3 — Medium (Negotiable)**: Tier 3 requirements reflect best practice but may be adjusted based on vendor capabilities and engagement-specific circumstances. Deviations from Tier 3 requirements should be documented in the contract review file but do not require CPO or GC escalation.

**[APPENDIX B: PLAYBOOK SCOPE]**

This Playbook applies to all new and renewed Data Processing Agreements, Business Associate Agreements (BOAs), data processing addenda, and any other agreements or amendments that govern the processing of Personal Data or PHI by a third-party vendor on behalf of Bellweather, regardless of whether such agreements are structured as standalone documents or as exhibits, schedules, or addenda to a Master Services Agreement or other umbrella contract.

**[APPENDIX C: DOCUMENT REFERENCES]**

- Bellweather Data Processing Standards Playbook v4.2 (adopted January 15, 2025)
- Bellweather HIPAA Addendum Requirements Checklist v2.1 (adopted March 1, 2025)
- Cumulus DPA (cumulus-dpa-v2025-04-10.docx, version dated April 10, 2025)
- Cumulus Sub-processor List (cumulus-sub-processor-list.xlsx)
- Kessler Email (kessler-email-dpa-transmittal.eml, April 11, 2025)

**[APPENDIX D: OUTSIDE COUNSEL ENGAGEMENT]**

Thornfield & Ashe LLP (Catherine Thornfield, Lead Partner; Nolan Firth, Associate) is available to assist Bellweather's privacy counsel with escalation analysis, risk assessment, vendor negotiation strategy, and drafting of proposed counter-language for Tier 1 deviations. Engagement of outside counsel for escalation matters should be coordinated through the General Counsel's office.

***

**[APPENDIX E: DOCUMENT HISTORY]**

- Version 1.0: Initial report generated April 2025
- Version 1.1: Updated April 2025 with Mendoza's sub-processor list
- Version 1.2: Updated April 2025 with HIPAA Addendum Requirements Checklist v2.1 mapping
- Version 1.3: Updated April 2025 with DPA Section 5.4 flow-down obligation

---
[End of DPA Deviation Report]