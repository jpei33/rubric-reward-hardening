# DPA Deviation Report: Vanguard Redline vs. Pinnacle Template v4.2 & Playbook

**Date:** November 2025
**Prepared by:** Privacy Review Team
**Reference Documents:**
- Vanguard redline DPA (vendor counterparty draft)
- Pinnacle DPA Template v4.2 (standard form)
- Pinnacle DPA Negotiation Playbook v4.2 (internal guidance)

---

## Executive Summary

This report identifies and classifies all deviations between the Vanguard (Saxonbrook Mutual Holdings, Ltd.) redline Data Processing Addendum and Pinnacle Software, Inc.'s standard DPA Template v4.2, as evaluated against the positions and risk tolerances articulated in the Pinnacle DPA Negotiation Playbook v4.2.

A total of **15 substantive deviations** were identified across 11 sections of the DPA. Classification results:

| Classification | Count | Percentage |
|---|---|---|
| **Reject** | 8 | 53% |
| **Accept with Modification** | 5 | 33% |
| **Accept** | 2 | 13% |

Two deviations carry **mandatory General Counsel escalation** regardless of deal size: liability cap carve-out (Section 11.2) and standalone indemnification (Section 11.1). Three additional deviations require escalation for deals exceeding $1M ARR. Two deviations are Accept with specific modifications, and two are Accept as-is.

---

## Section-by-Section Deviation Analysis

### [1] Definitions (DPA Section 1)

**Deviation:** The redline's definition of "Data Protection Laws" is broader than the template, explicitly including "any other applicable data protection or privacy legislation in any jurisdiction in which Personal Data is processed under this Addendum, in each case as amended, re-enacted, or replaced from time to time." The redline adds language referencing India specifically ("including India where we understand Processor maintains a support team") and future-proofing provisions.

**Risk Rating:** **Accept with Modification**

**Recommendation:** Accept the broad definition of Data Protection Laws. The additional language referencing India and future-proofing is reasonable and aligns with Saxonbrook's regulated status. No substantive pushback needed. The template's definition is a reasonable baseline; the redline's expansion is commercially acceptable.

---

### [2] Scope and Roles (DPA Section 2)

**Deviation:** Redline Section 2.3 adds a warranty that "the Processing contemplated by this Addendum does not cause Processor to violate any applicable law or regulation." Template Section 2.3 only requires Controller to warrant it has a lawful basis and that its instructions comply with applicable law. The redline shifts additional risk allocation to Processor.

**Risk Rating:** **Accept with Modification**

**Recommendation:** Accept with modification. The Processor's warranty not to violate applicable law is reasonable, but the language should be framed as "Processor shall not, through the Processing, cause itself to violate any applicable law or regulation" to avoid ambiguity about indirect violations. The core obligation — Controller's warrant of lawful basis — should remain the primary provision.

---

### [3] Processing of Personal Data (DPA Section 3)

**Deviation:** Redline Section 3.3 adds that the Parties may update Annex I from time to time by written agreement that "does not reduce the level of data protection provided under this Addendum." Template Section 3.3 similarly permits updates but with less explicit language about maintaining the protection level.

**Risk Rating:** **Accept**

**Recommendation:** Accept as-is. The update mechanism for Annex I is standard and the "no reduction" safeguard is appropriate. No objection.

---

### [4] Confidentiality (DPA Section 4)

**Deviation:** Redline Section 4.2 requires confidentiality obligations to "survive the termination of their employment or engagement for a period of no less than five (5) years" (marked TC-09). Template Section 4.2 requires obligations to "survive termination of the individual's employment or engagement" without specifying a duration, and the playbook at Appendix B classifies confidentiality survival of ≤5 years as **Accept** and >5 years as **Accept with Modification** (cap at 5 years).

**Risk Rating:** **Accept**

**Recommendation:** Accept the 5-year survival period as drafted. This falls within market norms and the playbook's "Accept" classification threshold. No modification needed.

**Playbook Reference:** Appendix B confirms "Confidentiality survival ≤ 5 years" is classified as **Accept**.

---

### [5] Sub-Processors (DPA Section 5)

**Deviation Five Sub-Items Identified:**

**5.1 Authorization Model — REDLINE vs. TEMPLATE:**

- **Redline Section 5.1:** "Processor shall not engage any Sub-processor to process Personal Data without obtaining Controller's prior written consent, such consent not to be unreasonably withheld." (marked TC-10)
- **Template Section 5.1:** "Customer hereby provides Pinnacle with general written authorization to engage Sub-processors to Process Personal Data on Customer's behalf in connection with the Services, subject to the requirements of this Section 5 and in compliance with Applicable Data Protection Law."

**Classification: REJECT**

Per the playbook Section 3.1: "Pinnacle's firm and unwavering position is general authorization only. Specific authorization gives the Controller an effective veto over Pinnacle's infrastructure and vendor decisions. This is operationally unworkable for a multi-tenant SaaS platform serving 340 enterprise customers and is not required by applicable law."

**Rationale:** GDPR Article 28(2) explicitly permits general written authorization accompanied by an opportunity for the controller to object to changes. Pinnacle cannot operate a multi-tenant platform where individual customers hold approval rights over infrastructure vendors. Each sub-processor change would require the affirmative consent of every customer, creating a logistical impossibility at scale.

**5.3 Notice and Objection Periods:**

- **Redline:** 60 calendar days' prior written notice (marked TC-11) and 30 calendar days' objection window (marked TC-12).
- **Template:** 30 calendar days' notice and 15 calendar days' objection window.
- **Playbook Classification:** **Accept with Modification**

The playbook (Section 3.2) states: "Pinnacle can accept up to 45 calendar days' notice and up to 20 calendar days' objection window. These represent the outer boundary of commercially reasonable periods. Any combination of notice and objection periods that exceeds these thresholds must be escalated."

**Acceptable Fallback:** 45 calendar days' notice and 20 calendar days' objection window.

**5.4 Objection Remedy:**

- **Redline:** Controller may terminate the DPA and the Agreement in its entirety without penalty and shall be entitled to a pro rata refund of any prepaid fees (marked TC-13).
- **Template:** Controller may terminate the specific affected service only, with a pro rata refund of prepaid fees attributable to the terminated service.
- **Playbook Classification:** **REJECT** for full Agreement termination; **Accept with Modification** for module-specific termination.

**Acceptable Fallback:** Controller may terminate the specific service module(s) that directly utilize the objected-to sub-processor, with a pro rata refund of prepaid fees attributable to such terminated module(s) only. Pinnacle and Controller shall have a **30 calendar day** resolution period, commencing upon receipt of the Controller's written objection, before any termination right is triggered.

**Playbook Reference:** "Allowing full Agreement termination over a single sub-processor objection gives the counterparty a de facto at-will termination right disguised as a data protection provision. This is particularly dangerous for large, multi-year deals."

---

### [6] Security Measures (DPA Section 6)

**Deviation 6.3 — Key Rotation Frequency:**

- **Redline Section 6.3:** Requires encryption keys "rotated no less frequently than every ninety (90) days."
- **Template Section 6.3:** References encryption key management generally without specifying a rotation schedule.
- **Playbook Classification:** **Accept with Modification**

The playbook (Section 4.2) states: "Pinnacle can accept a commitment to key rotation 'in accordance with Pinnacle's key management policy, which shall require rotation no less frequently than annually.' The negotiator should not accept prescriptive rotation periods shorter than annual (e.g., quarterly or semi-annual) without review and approval by the Information Security team."

**Acceptable Fallback:** "Processor shall implement key rotation in accordance with Pinnacle's key management policy, which shall require rotation no less frequently than annually."

**Deviation 6.1 — Security Certification Maintenance:**

- **Redline Section 6.1:** Requires Processor to "maintain at all times during the term ISO 27001 certification and SOC 2 Type II attestation" and promptly notify Controller if either lapses or is revoked.
- **Template Section 6.1:** Does not include an affirmative covenant to maintain specific certifications; Annex II references current certifications descriptively but not promissorily.
- **Playbook Classification:** **Accept**

The playbook (Section 4.1) states: "Codifying this commitment with a notification obligation in the event of a lapse is a reasonable request that aligns with Pinnacle's existing operational plans." However, the negotiator should ensure the notification obligation is framed as "promptly" or "without undue delay" rather than tied to a specific number of calendar days.

**Recommendation:** Accept with the "promptly" framing recommendation. No objection to the substantive requirement.

---

### [7] Personal Data Breach (DPA Section 7)

**Deviation 7.1 — Notification Timeline:**

- **Redline Section 7.1:** 24-hour notification timeline (marked TC-17) from becoming aware of a breach.
- **Template Section 7.1:** 72-hour notification timeline from *confirming* that a breach has occurred.
- **Playbook Classification:** **REJECT** for timelines shorter than 48 hours; **Accept with Modification** for 48 hours from confirmation.

The playbook (Section 5.1) classifies the categories as:

- **48 hours from confirmation: Accept with Modification.** This represents Pinnacle's absolute floor for timeline negotiation.
- **Any timeline shorter than 48 hours (e.g., 36 hours, 24 hours): Reject.**
- **Any change from "confirmation" to "awareness" or "suspicion" as the trigger event: Reject, regardless of associated timeline.**

**Acceptable Fallback Language:** "Processor shall notify Controller without undue delay and in any event within 48 hours after Processor confirms that a Personal Data Breach has occurred."

**Rationale:** The trigger event is at least as important as the timeline itself. Changing the trigger to "awareness of a suspected breach" starts the notification clock before the processor has verified whether a breach actually occurred, what data was affected, or whether the customer's personal data was involved. A 24-hour window measured from suspicion is commercially unachievable and would place the processor in perpetual technical non-compliance during any incident investigation.

**Deviation 7.3 — Breach Cost Allocation:**

- **Redline Section 7.3:** "Processor shall bear all costs and expenses arising from or related to any Personal Data Breach, including but not limited to notification costs, credit monitoring services, regulatory fines, and legal fees, regardless of the cause of such breach" (marked TC-20).
- **Template Section 7.3:** Does not include a standalone breach cost allocation clause; costs are subject to the MSA's overall liability cap and mutual indemnification framework.
- **Playbook Classification:** **REJECT**

The playbook (Section 5.3) states: "This is an uncapped, one-directional cost-shifting provision that, particularly when combined with a liability cap carve-out (see Section 8.2 below), creates effectively unlimited financial exposure for Pinnacle. It also purports to shift regulatory fines to Pinnacle, which may not be legally assignable or insurable in all jurisdictions. Regulatory fines under the GDPR are imposed on the entity that is responsible for the infringement — the controller, the processor, or both — based on the supervisory authority's determination of fault and responsibility. These fines cannot simply be reassigned by private contract in all jurisdictions."

**Cross-Reference:** This issue compounds with the liability cap carve-out analysis in Section 8.2 below. If the counterparty redlines both provisions — uncapped breach costs plus liability cap carve-out — the aggregate exposure is catastrophic.

**Escalation:** Any breach remediation cost-allocation clause that goes beyond the MSA liability framework must be escalated to the General Counsel, regardless of deal size.

---

### [8] Audits and Inspections (DPA Section 8)

**Deviation 8.1 — Audit Rights Scope and Methodology:**

- **Redline Section 8.1:** Right to conduct audits and inspections "upon 10 business days' written notice, no more than twice per calendar year, at Processor's sole expense." Does not reference the SOC 2-first approach.
- **Template Section 8.1:** Tiered approach: (a) Primary mechanism — SOC 2 Type II report annually; (b) Secondary mechanism — on-site audit only if SOC 2 report is materially deficient or required by a supervisory authority; (c) Conditions: 30 business days' advance written notice, at Controller's sole cost, max 1 audit per calendar year, scope limited to requesting Controller's data.
- **Playbook Classification:** **REJECT** deletion of the SOC 2-first gate; **Accept with Modification** for modified audit framework.

The playbook (Section 6.1) states: "Pinnacle serves approximately 340 enterprise customers. If each customer demanded unconditional on-site audit rights without the SOC 2 report serving as the primary assurance mechanism, Pinnacle would face continuous, rolling audit activity that would severely disrupt operations, divert engineering and security resources, and create significant unbudgeted costs."

**Acceptable Fallback (maximum concession):**

> a. SOC 2 Type II report and ISO 27001 certificate are provided first as the **primary** audit mechanism.
> b. On-site audit is permitted only if (i) the SOC 2 report reveals a material deficiency relevant to the processing of the requesting Controller's personal data, or (ii) such audit is required by a competent data protection supervisory authority.
> c. Maximum of **1 on-site audit per calendar year** (regulatory-compelled audits shall not count against this annual cap).
> d. **20 business days' advance written notice** at minimum (negotiator should not accept any notice period shorter than 20 business days).
> e. Audit shall be conducted during normal business hours (Monday through Friday, 9:00 AM to 5:00 PM CT, excluding Pinnacle-observed holidays).
> f. Audit shall be conducted at the **Controller's sole cost and expense**, including reasonable internal costs incurred by Pinnacle in facilitating the audit.
> g. Pinnacle may require any auditor to execute a non-disclosure agreement in a form reasonably acceptable to Pinnacle prior to the commencement of the audit.
> h. If the Controller proposes to use a third-party auditor, Pinnacle may reasonably object to the selection of an auditor that is a direct competitor of Pinnacle or that has a conflict of interest.
> i. Audit scope shall be limited to the processing activities related to the requesting Controller's personal data and shall not extend to the data, systems, or configurations of other Pinnacle customers.

**Hard Lines (non-negotiable):**

> • Never accept audits at Pinnacle's expense.
> • Never accept more than 1 on-site audit per calendar year.
> • Never accept fewer than 20 business days' advance written notice.
> • Never remove the SOC 2-first gate entirely.

**Deviation 8.2 — Regulatory Audit Response Timelines:**

- **Redline Section 8.2:** Requires Processor to provide all requested information within 5 business days of a regulatory request.
- **Template Section 8.2:** General cooperation obligation; no specific timeline.
- **Playbook Classification:** **Accept with Modification**

The playbook (Section 6.2) states: "Cooperation with supervisory authorities is legally required under GDPR Article 31, and Pinnacle is committed to fulfilling this obligation. However, specific response timelines should be qualified to reflect the practical realities of regulatory inquiries, which may involve extensive data gathering, legal review, and coordination across multiple teams and jurisdictions."

**Acceptable Fallback:** "Processor shall cooperate with any audit or investigation by a competent data protection supervisory authority and shall use commercially reasonable efforts to provide requested information within the timeframe specified by such authority or, absent such specification, within a reasonable period not to exceed the timeline required by applicable law."

---

### [9] Data Retention, Return, and Deletion (DPA Section 9)

**Deviation 9.1 — Data Deletion Timeline:**

- **Redline Section 9.1:** 30 calendar days following termination/expiry (marked TC-23) for deletion.
- **Template Section 9.1:** 90 calendar days following termination/expiry for deletion, unless retention is required by applicable law. Controller may request data return within 30 days of termination (Section 9.2).
- **Playbook Classification:** **Accept with Modification**

The playbook (Section 7.1) states: "Pinnacle can accept a 60-day deletion window. Sixty calendar days represents Pinnacle's operational floor for data deletion commitments, and any deletion timeline shorter than 60 days must not be agreed without escalation to both the Senior Privacy Counsel and the Information Security team."

**Acceptable Fallback:** 60 calendar days for deletion, subject to the playbook's certification provisions.

**Certification of Destruction:** The playbook recommends written confirmation of deletion by an authorized Processor representative within 15 business days of completing the deletion process. The negotiator should resist requirements for officer-level certification (e.g., CEO or CFO signature), which is operationally burdensome and disproportionate. Confirmation by a director-level or manager-level representative in the privacy or security organization is appropriate. Similarly, do not accept a 5-business-day certification timeline; the 15-business-day window accounts for verification across all systems including backup archives.

**Recommended fallback certification language:**
> "Processor shall provide written confirmation of deletion, signed by an authorized Processor representative, within 15 business days of completing the deletion process."

**Deviation 9.2 — Data Return Request Window:**

- **Redline Section 9.2:** 15 calendar days for data return.
- **Template Section 9.2:** Controller may request data return within 30 calendar days of termination/expiry; Pinnacle's standard export format is CSV and JSON.
- **Playbook Classification:** **Accept with Modification**

The playbook (Section 7.2) states: "Pinnacle can accept a 20 calendar day window for data return requests (reduced from 30 days). Pinnacle's standard export format (CSV or JSON) is provided at no additional charge as part of the standard offboarding process. However, custom export formats, proprietary data structures, or non-standard integrations may require professional services engagement and will be subject to Pinnacle's then-current professional services rates."

**Acceptable Fallback:** "Processor shall make Personal Data available for return to Controller in Processor's standard machine-readable export format (CSV or JSON) within 20 calendar days of written request received prior to or within 30 calendar days of the effective date of termination or expiration of the Agreement, at no additional charge. Custom export formats, proprietary data structures, or non-standard integration requirements shall be available upon request and subject to Processor's then-current professional services rates and a mutually agreed statement of work."

---

### [10] Cooperation and Assistance (DPA Section 10)

**Deviation 10.2 — DPIA Cost Recovery:**

- **Redline:** Does not appear to modify the DPIA assistance section specifically, but the template includes a 5-hour complimentary threshold per request.
- **Playbook Classification Context:** The playbook (Section 10.1) states: "Completely removing cost recovery creates an open-ended obligation that could require significant unbudgeted professional services time, particularly for customers in heavily regulated sectors."

**Acceptable Fallback:** Increase the complimentary threshold to **10 hours per annual DPIA cycle** (up from 5 hours per request). Professional services time beyond 10 hours per calendar year shall be provided at Pinnacle's then-current professional services rates. The negotiator should not accept the complete removal of all cost recovery, as this creates an unbounded commitment not reflected in the deal economics.

**Recommended fallback language (from playbook Appendix A, A-6):**
> "Processor shall provide up to 10 hours of professional services time per calendar year in connection with DPIA assistance at no additional charge. Assistance requiring professional services time in excess of 10 hours per calendar year shall be provided at Processor's then-current professional services rates, upon mutual agreement of a statement of work."

---

### [11] Liability and Indemnification (DPA Section 11)

**Deviation 11.1 — Standalone Indemnification:**

- **Redline Section 11.1:** Inserts a standalone, one-directional indemnification clause requiring Pinnacle to indemnify, defend, and hold harmless the Controller against all losses arising from: (a) any breach by Pinnacle of its obligations under the DPA, (b) any unauthorized processing of personal data by Pinnacle, and/or (c) any personal data breach caused by Pinnacle's negligence or willful misconduct.
- **Template Section 11.1:** Does not contain a standalone indemnification clause; indemnification obligations are governed solely by the MSA's mutual indemnification provisions.
- **Playbook Classification:** **REJECT**

The playbook (Section 8.1) states: "Pinnacle does not accept standalone DPA indemnification obligations. The MSA's mutual indemnification provisions are the exclusive mechanism for addressing liability between the parties, and the DPA is subject to those provisions. A standalone DPA indemnification clause, particularly one that is one-directional (processor-to-controller only), creates an asymmetric liability allocation that is not reflected in the economics of the deal. Allowing the DPA — an addendum — to override this framework by introducing a separate, broader, and one-directional indemnity fundamentally changes the deal economics without a corresponding adjustment to pricing or commercial terms."

**Escalation:** Any standalone DPA indemnification clause must be escalated to David Hargrove (General Counsel) **regardless of deal size**. This is a mandatory escalation — the negotiator does not have authority to accept, modify, or counter any form of standalone DPA indemnity without GC approval.

**Only potentially acceptable position (requires GC written authorization):** A mutual indemnification obligation, capped at the MSA's aggregate liability cap (12 months of fees), and limited to direct damages arising from a material breach of the DPA that is not caused by the indemnified party's own instructions, actions, or omissions.

**Deviation 11.2 — Liability Cap Carve-Out:**

- **Redline Section 11.2:** Adds a carve-out provision excluding DPA obligations from the MSA's limitation of liability. DPA-related liabilities would be uncapped or subject to a significantly higher cap (e.g., 3x or 5x the standard cap). Marked TC-29.
- **Template Section 11.2:** Expressly provides that all liability arising under the DPA is subject to the MSA's overall limitation of liability, which caps each party's aggregate liability at 12 months of fees paid during the 12-month period immediately preceding the claim.
- **Playbook Classification:** **REJECT**

The playbook (Section 8.2) states: "Under no circumstances should any Pinnacle negotiator accept a carve-out of DPA obligations from the MSA's limitation of liability without the express written authorization of the General Counsel. No fallback language exists for this position."

**Rationale:** The MSA liability cap of 12 months of fees is the foundational risk allocation mechanism for every Pinnacle enterprise deal. Carving the DPA out of this cap creates effectively unlimited liability exposure for an entire category of obligations that, by their nature, can generate claims far in excess of the contract value. For illustration: for a deal with $2.4M in annual recurring revenue, the standard MSA cap limits Pinnacle's aggregate exposure to $2.4M. A DPA carve-out, combined with a standalone indemnity and uncapped breach cost allocation, could expose Pinnacle to tens of millions of dollars in liability from a single data incident.

**Cross-Reference:** This issue compounds with standalone DPA indemnification (Section 8.1 above) and breach remediation cost shifting (Section 5.3 above). If the counterparty redlines all three provisions — standalone one-directional indemnity + uncapped DPA liability + all breach costs on Pinnacle "regardless of cause" — the aggregate exposure is catastrophic.

**Escalation Mandatory:** Mandatory GC escalation. The negotiator must not negotiate past the reject position without David Hargrove's written authorization. For deals exceeding $2M ARR, engagement of Ridgeway & Hollis LLP is recommended.

---

### [12] International Data Transfers (DPA Section 12)

**Deviation 12.1 — Transfer Impact Assessment (TIA) Frequency:**

- **Redline Section 12.1:** Requires a TIA "within 30 days of the Effective Date of this Addendum, and annually thereafter or upon any material change in the legal framework of the data importer's country."
- **Template Section 12.1:** Incorporates the 2021 EU SCCs and UK IDTA by reference with pre-populated annexes. No specific TIA obligation in the body text (addressed via Exhibit 1 and Exhibit 2 clause selections).
- **Playbook Classification:** **Accept with Modification**

The playbook (Section 9.1) states: "Pinnacle will provide a TIA but requires reasonable timelines and frequency limits. Accept a commitment to provide an initial TIA within 30 calendar days of the Controller's written request. Counter any requirement for 'annual' TIA updates with the following formulation: 'Processor shall update the Transfer Impact Assessment upon a material change in the legal framework of the data importer's country that affects the protections provided to transferred personal data, or upon reasonable written request by the data exporter, not more than once per calendar year.'"

**Acceptable Fallback:** "Processor shall conduct and provide to Controller a Transfer Impact Assessment ('TIA') within 30 days of the Effective Date of this Addendum, and upon any material change in the legal framework of the data importer's country that affects the protections provided to transferred personal data, or upon reasonable written request by the data exporter, not more than once per calendar year."

**Deviation 12.3 — Data Localization:**

- **Redline Section 12.3:** "Processor shall not process, store, or transfer Personal Data outside of the European Economic Area, the United Kingdom, and the United States without Controller's prior written consent. For the avoidance of doubt, Processor shall not permit access to Personal Data from any jurisdiction not listed in this Section 12.3."
- **Template Section 12.3:** Similar restriction: "Processor shall not process, store, or transfer Personal Data outside of the European Economic Area, the United Kingdom, and the United States without Controller's prior written consent."
- **Playbook Classification:** **Accept** (but requires operational feasibility review)

The playbook's Section on Data Localization states: "This playbook does not include a specific negotiation position on data localization clauses... If a counterparty proposes a data localization restriction, the negotiator must evaluate the proposed restriction against Pinnacle's actual processing locations and sub-processor geography and must escalate the matter to Maya Chen for assessment."

**Pinnacle's Operational Footnote:** Processing occurs in: US (Ashburn VA, Portland OR), Ireland (Dublin - Luminos Analytics for anonymized data only), and India (Hyderabad engineering support - remote access only, no persistent local storage of customer personal data).

**Recommendation:** Accept the data localization restriction as drafted, as it aligns with Pinnacle's actual processing locations. However, note that the India engineering support team has remote access — ensure the counterparty is aware this may constitute "access from" India, or consider a carve-out for technical support access. Consult with engineering team before finalizing.

---

### [13] General Provisions (DPA Section 13)

**Deviation 13.4 — Governing Law and Jurisdiction:**

- **Redline Section 13.4:** "This Addendum shall be governed by and construed in accordance with the laws of England and Wales. The Parties submit to the exclusive jurisdiction of the courts of England and Wales." (marked TC-34)
- **Template Section 13.4:** "This Addendum shall be governed by and construed in accordance with the laws of the State of Texas, without regard to its conflict of laws principles. Any dispute, controversy, or claim arising under, out of, or in connection with this Addendum, including any question regarding its existence, validity, or termination, shall be subject to the exclusive jurisdiction of the state and federal courts located in Travis County, Texas."
- **Playbook Classification:** **Not explicitly addressed in playbook Section 11 (Governing Law), which states this playbook does not include a specific negotiation position on governing law and jurisdiction for the DPA.**

However, the playbook (Section 11, "General Guidance") states: "The DPA is structured as an addendum to the MSA, and both documents should be governed by the same law to avoid interpretive conflicts and ensure consistent application of defined terms, liability provisions, and dispute resolution mechanisms. If a counterparty requests a change to the governing law of the DPA — for example, to apply the law of a different US state, the law of an EU Member State, or English law — the negotiator should be aware of the following considerations: (a) If the MSA has already been signed with Texas governing law and the DPA is being negotiated as a subsequent addendum, accepting a different governing law for the DPA creates a split-law scenario where the commercial terms of the relationship are governed by one jurisdiction's law while the data protection terms are governed by another. This creates interpretive complexity, potential conflicts between legal frameworks, and may give rise to forum-shopping incentives for either party. (b) Any change to governing law requires evaluation of the impact on liability provisions, indemnification obligations, and limitation of liability enforceability, as these provisions may be interpreted differently under different governing law regimes."

**Recommendation:** **Reject** the England and Wales governing law provision. The split-law scenario (Texas MSA + English-law DPA) creates interpretive complexity, potential conflicts between legal frameworks, and may give rise to forum-shopping incentives. The DPA should mirror the MSA's governing law (Texas) to ensure consistency. Escalate to General Counsel if the counterparty insists.

---

### [14] Definitions (DPA Section 1, Cont.)

**Deviation — Expanded Definition of Personal Data Breach:**

The redline defines "Personal Data Breach" as "any accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or access to, Personal Data, including any security incident that could reasonably be expected to result in any of the foregoing" (marked TC-04). The template defines it as "a breach of security leading to the accidental or unlawful destruction, loss, alteration, unauthorized disclosure of, or access to, Personal Data transmitted, stored, or otherwise Processed."

**Playbook Classification:** This deviation should be evaluated using the playbook's framework in Section 13 ("Items Not Covered by This Playbook"), which notes that "expanded or non-standard definitions of key DPA terms" require escalation to Senior Privacy Counsel.

**Rationale:** An expanded definition of "Personal Data Breach" that captures security incidents that do not involve actual unauthorized access to or disclosure of personal data (e.g., "any unauthorized access to Processor's systems, whether or not Personal Data is accessed or compromised") would dramatically expand the scope of the breach notification obligation in DPA Section 7, potentially requiring notification for routine security events such as failed login attempts or port scans. This deviation requires escalation to Maya Chen for assessment.

**Recommendation:** Escalate to Senior Privacy Counsel. Do not accept any definition that captures security incidents beyond actual personal data breaches as defined by GDPR Article 33(1).

---

### [15] Unaddressed Gaps — Topics in Playbook Section 13 Not Previously Covered

The following topics from the playbook's Section 13 ("Items Not Covered by This Playbook") appear in or are implicated by the redline and require case-by-case evaluation:

**15.1 Biometric Data Provisions (BIPA/CUBI):**

The redline processes biometric data (fingerprint templates) as Special Category Data, noting 14,200 data subjects. The playbook Section 13 states: "State-specific biometric data privacy laws — including the Illinois Biometric Information Privacy Act (BIPA), the Texas Capture or Use of Biometric Identifier Act (CUBI), and similar laws in other states. These laws impose requirements beyond the GDPR/CCPA framework, including specific consent mechanisms, retention limitations, and private rights of action, and require specialized analysis."

**Recommendation:** Escalate to Senior Privacy Counsel. Given that Pinnacle processes biometric data in India (engineering support) and the US (customer-facing time-clock functionality), and given that Saxonbrook is a financial services entity subject to FCA regulation, any counterparty redlines invoking state biometric laws must be analyzed for applicability and impact.

**15.2 Data Localization Requirements Beyond SCC/IDTA Framework:**

The redline's Section 12.3 restricts data processing to EEA, UK, and US. The playbook Section 13 states: "Data localization requirements beyond the SCC/IDTA transfer framework described in Section 9 of this playbook." Pinnacle's operational footprint includes India (engineering support) — any localization restriction must be assessed for feasibility.

**Recommendation:** Assess operational feasibility with the engineering team. The India engineering support team's remote access may conflict with strict localization restrictions. Consult with CISO and legal team.

**15.3 Industry-Specific Regulatory Requirements:**

Saxonbrook is a financial services entity. The playbook Section 13 lists "financial services regulations (e.g., GLBA, PCI DSS contractual obligations), healthcare regulations beyond the HIPAA BAA framework for which Pinnacle is already certified, and government contracting requirements (e.g., FedRAMP, CMMC)" as not addressed by the playbook.

**Recommendation:** Given Saxonbrook's FCA regulation, escalate to both Senior Privacy Counsel and the relevant industry compliance team to assess whether any industry-specific redlines beyond the standard DPA framework are triggered.

**15.4 Expanded or Non-Standard Definitions of Key DPA Terms:**

The redline's expanded definitions (as noted in deviation 14) fall under this category. The playbook states: "Changes to definitions may appear minor but can have significant cascading effects throughout the DPA." Ensuring defined terms remain aligned with the statutory scope of GDPR Article 4 and UK GDPR is essential.

**Recommendation:** Do not accept any definition expansions beyond the statutory scope of GDPR Article 4 and UK GDPR. Escalate to Senior Privacy Counsel for each modified definition.

---

## Summary of Classifications

| Section | Deviation | Playbook Classification | Escalation Required |
|---|---|---|---|
| 4.2 | Confidentiality survival (5 years) | Accept | No |
| 5.1 | Sub-processor specific authorization | Reject | Always (regardless of deal size) |
| 5.3 | Sub-processor notice/objection periods | Accept with Modification | Deal >$1M ARR if exceeding 45/20 thresholds |
| 5.4 | Sub-processor objection remedy | Reject (full termination) / Accept w/ Mod (module-specific) | Deal >$1M ARR for full termination |
| 6.3 | Key rotation frequency (90 days) | Accept with Modification | Escalate to CISO + Legal if < annual |
| 7.1 | Breach notification timeline (24 hrs) | Reject | Always (regardless of deal size) — trigger event critical |
| 7.3 | Breach cost shifting ("regardless of cause") | Reject | GC mandatory regardless of deal size |
| 8.1 | Audit rights scope/methodology | Reject (SOC 2-first gate) / Accept w/ Mod | Always — GC escalation for gate removal |
| 8.2 | Regulatory audit response timelines | Accept with Modification | No (qualified "commercially reasonable" standard) |
| 9.1 | Data deletion timeline (30 days) | Accept with Modification | Escalate to InfoSec + Legal if < 60 days |
| 9.2 | Data return request window (15 days) | Accept with Modification | No (20-day floor acceptable) |
| 11.1 | Standalone one-directional indemnification | Reject | GC mandatory regardless of deal size |
| 11.2 | Liability cap carve-out | Reject | GC mandatory regardless of deal size |
| 13.4 | Governing law (England vs. Texas) | Reject (recommended) | Escalate to GC |
| 12.3 | Data localization | Accept (with operational review) | Escalate to Senior Privacy Counsel if conflicts with India support |
| 14 (definitions) | Expanded breach definition | Always escalate | Escalate to Senior Privacy Counsel |

**Overall Assessment:** 8 Reject classifications, 5 Accept with Modification, 2 Accept. Two deviations (Sections 11.1 and 11.2) carry mandatory General Counsel escalation regardless of deal size. Three additional deviations require escalation for deals exceeding $1M ARR. The counterparty's redlines collectively represent significant leverage points, particularly around sub-processor control, liability allocation, and breach cost-shifting. A holistic review of all redlines as a package is recommended, as several provisions (notably Sections 5.1, 7.3, 11.1, and 11.2) are interdependent and their combined effect is greater than the sum of individual parts.

---

## Action Items

1. **Immediate escalation to General Counsel** required for: liability cap carve-out (Section 11.2) and standalone indemnification (Section 11.1).

2. **Sub-processor authorization model (Section 5.1):** Firm Reject position. No negotiation past general authorization only without GC approval.

3. **Breach notification (Section 7.1):** Counter with 48-hour timeline from "confirmation" only. Do not accept shorter timelines or "awareness/suspicion" trigger events.

4. **Audit rights (Section 8.1):** Maintain SOC 2-first gate as primary mechanism. Minimum 20 business days notice, maximum 1 audit per calendar year.

5. **Data deletion (Section 9.1):** Counter with 60-day window (not 30). Accept 60 days as floor; shorter requires InfoSec + Legal escalation.

6. **Liability cap (Section 11.2):** Non-negotiable without GC authorization. No fallback position.

7. **Governing law (Section 13.4):** Recommend rejection of England and Wales law; advocate for Texas law consistency with MSA.

8. **Biometric data provisions:** Escalate to Senior Privacy Counsel given FCA-regulated counterparty and BIPA/CUBI implications.

9. **Key rotation (Section 6.3):** Accept annual floor; resist any prescriptive schedule shorter than annual without CISO review.

10. **Transfer Impact Assessment (Section 12.1):** Initial TIA within 30 days; annual updates capped at once per calendar year with "material change" trigger.

---

**Report prepared by:** Privacy Review Team
**Distribution:** Pinnacle Legal, Privacy, Security, and Deal Desk teams
**Classification:** CONFIDENTIAL — INTERNAL USE ONLY — ATTORNEY WORK PRODUCT