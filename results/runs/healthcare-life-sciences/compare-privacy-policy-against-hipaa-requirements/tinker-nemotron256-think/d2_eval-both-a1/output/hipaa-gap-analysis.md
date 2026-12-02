# HIPAA Gap Analysis Memo

**Meridian Health Partners, LLC**
**Privacy Policy Gap Analysis Against the HIPAA Privacy Rule**
**Date: January 2025**
**Prepared by: Compliance Review Team**

---

## I. Executive Summary

This memo presents a formal HIPAA Gap Analysis of the Meridian Health Partners, LLC ("MHP") Privacy Policy (last updated August 15, 2022) against the requirements of the HIPAA Privacy Rule (45 CFR § 164.500 et seq.) and supporting regulatory documents. The analysis identifies substantive gaps, operational deficiencies, and recommended remediation actions to achieve compliance.

Based on our review, this analysis draws upon three key source documents: (1) the MHP Privacy Policy; (2) the BAA Inventory (baa-inventory.xlsx), which tracks MHP's relationships with 340 client practices; and (3) the Lake Shore Data Sharing Agreement Executive Summary (lakeshore-data-sharing-summary.docx), which reveals critical de-identification and business associate agreement gaps. Additionally, the internal incident report (ai-incident-report.docx) regarding the MedAssist AI training dataset breach demonstrates that de-identification practices have resulted in actual compliance incidents requiring formal breach determination.

---

## II. Legal Framework: HIPAA Privacy Rule Requirements

The HIPAA Privacy Rule, codified at 45 CFR § 164.500 et seq., establishes national standards for the protection of individually identifiable health information. Key requirements relevant to this analysis include:

- **45 CFR § 164.502:** Uses and disclosures of protected health information (PHI), including the minimum necessary standard.
- **45 CFR § 164.508:** Authorization requirements for uses and disclosures beyond treatment, payment, and healthcare operations (TPO).
- **45 CFR § 164.514:** De-identification standards, including the Safe Harbor method ( § 164.514(b)) and Expert Determination method ( § 164.514(a)).
- **45 CFR § 164.520:** Nationwide data use and disclosure limitations.
- **45 CFR § 164.524:** Right of access to PHI.
- **45 CFR § 164.526:** Right to request amendment of PHI.
- **45 CFR § 164.528:** Accounting of disclosures.
- **45 CFR § 164.530:** Documentation and retention requirements.
- **45 CFR § 164.400-414:** Breach notification rule.
- **45 CFR § 164.530:** Administrative, physical, and technical safeguards.

---

## III. Gap Analysis: Privacy Policy vs. Privacy Rule

### Gap 1: Lack of Explicit HIPAA Framework Reference

**Privacy Policy Section 13 (Governing Law):** States that the policy is "governed by and construed in accordance with the laws of the State of North Carolina." While state law governance is permissible, the Privacy Policy does not reference the HIPAA Privacy Rule as the primary regulatory framework governing its provisions. HIPAA preempts state law where it is more stringent, and the policy should explicitly acknowledge HIPAA as the governing standard for PHI protection.

**Gap Severity:** HIGH
**Regulatory Citation:** 45 CFR § 164.502(a); 45 CFR § 164.530(b)

---

### Gap 2: Missing Accounting of Disclosures Provision

**Privacy Policy Analysis:** Section 5 describes various categories of disclosures (to healthcare providers, insurance companies, service providers, legal and regulatory entities, and business transfers). However, the policy does not disclose patients' right to receive an accounting of disclosures pursuant to 45 CFR § 164.528, nor does it describe the process by which a patient may request such an accounting.

**Gap Severity:** HIGH
**Regulatory Citation:** 45 CFR § 164.528; 45 CFR § 164.512(a)(4) (requiring disclosure practices to include accounting provisions)

---

### Gap 3: De-Identification Methodology Is Outdated and Deficient

**Privacy Policy Section 7 (De-Identification and Aggregate Data):** References de-identification in general terms and cites the "Safe Harbor method" without providing procedural details. The policy states that MHP "removes personal identifiers from health data before sharing it with our analytics partners" and that follow established procedures.

**Critical Deficiencies Revealed by Incident Analysis:**

- **Privacy Policy was last updated August 15, 2022**, before the MedAssist AI incident.
- **The de-identification pipeline (version 1.4, last updated February 2021)** based on guidance from Redfield Compliance Group, a firm that is now defunct.
- **The pipeline addresses only 11 of 18 Safe Harbor identifiers** (names, SSNs, MRNs, email, phone, fax, account numbers, health plan beneficiary numbers, device identifiers, web URLs, IP addresses, biometric identifiers).
- **Missing critical identifiers:**
  - Geographic data: ZIP codes are not generalized from 5-digit to 3-digit prefixes, and ZIP codes covering populations < 20,000 are not suppressed.
  - Dates: Full dates of birth are retained rather than year-only values.
  - Age: No aggregation for patients over age 89.
  - Unique codes: Rare ICD-10 diagnosis codes are not flagged or suppressed.
- **The MedAssist AI training dataset incident** (INC-2024-0047) confirmed that 1,247 patient records retained residual identifiers (5-digit ZIP codes, full dates of birth, and rare ICD-10 codes), creating a re-identification risk.

**Gap Severity:** CRITICAL
**Regulatory Citation:** 45 CFR § 164.514(b) (Safe Harbor method); 45 CFR § 164.514(a) (Expert Determination); 45 CFR § 164.508 (authorization requirements for de-identified data that fails Safe Harbor)

---

### Gap 4: Minimum Necessary Standard Not Addressed

**Privacy Policy Analysis:** The policy describes various uses and disclosures of PHI (Sections 3-5) but does not reference the HIPAA minimum necessary standard (45 CFR § 164.502(b)). There is no indication that MHP has implemented policies and procedures to limit PHI use and disclosure to the minimum necessary to accomplish the intended purpose.

**Gap Severity:** HIGH
**Regulatory Citation:** 45 CFR § 164.502(b); 45 CFR § 164.514(d)(3) (minimum necessary applies to de-identification verification)

---

### Gap 5: Business Associate Management Gaps

**Privacy Policy Section 5 (How We Share Your Information):** Mentions service providers and states they "are required to protect your information and may only use it for the purposes for which it was shared." However:

- The policy does not clearly distinguish between MHP's role as a covered entity (regarding Direct Billing clients) and as a business associate (regarding Platform-Only clients), as documented in the BAA Inventory.
- While the BAA Inventory shows 328 of 340 BAAs are executed (96.5%), 12 Platform-Only clients have BAAs "Not Started" and 5 have "Pending" status.
- The policy does not describe oversight mechanisms for business associate compliance.
- The Lake Shore DSA analysis reveals that MHP operates without a BAA for data sharing with Lakeshore Data Sciences, relying on a position that de-identified data is not PHI — a position that is conditional and potentially incorrect if de-identification is inadequate.

**Gap Severity:** HIGH
**Regulatory Citation:** 45 CFR § 164.502(e); 45 CFR § 164.308(b) (business associate management); Baa-inventory.xlsx data showing 12 BAAs Not Started, 5 Pending

---

### Gap 6: Authorization Requirements Not Clearly Defined

**Privacy Policy Analysis:** Section 5 describes numerous disclosure scenarios but does not clearly distinguish between disclosures permitted under TPO (45 CFR § 164.506(1)) versus those requiring patient authorization (45 CFR § 164.508). Key gaps include:

- Disclosures for "internal research and analytics" (Section 4) are described without determining whether authorization is required.
- "Development and improvement of Lakeshore's proprietary analytics models and algorithms" under the DSA (Section 5 of the Lake Shore summary) appears to be a secondary use that likely requires authorization or a waiver.
- The policy does not describe a process for obtaining patient authorizations for uses beyond TPO.

**Gap Severity:** HIGH
**Regulatory Citation:** 45 CFR § 164.508; 45 CFR § 164.506

---

### Gap 7: Privacy Officer Designation Not Explicit

**Privacy Policy Analysis:** While Section 12 identifies contact information for privacy questions and Section 14 provides contact details, the policy does not explicitly designate a Privacy Officer as required by HIPAA covered entities. The compliance team is referenced but not specifically charged with Privacy Officer responsibilities.

**Gap Severity:** MODERATE
**Regulatory Citation:** 45 CFR § 164.530(c) (privacy officer designation for covered entities)

---

### Gap 8: Breach Notification Processes Insufficiently Described

**Privacy Policy Section 5 (How We Share Your Information), Item "Right to Be Notified of a Breach"** (Section 6):states that "you have the right to be notified if your unsecured health information is involved in a breach" and that MHP "will notify you in accordance with applicable law." However:

- The policy does not describe MHP's internal breach investigation and notification procedures.
- The timelines for breach notification (without reasonable risk assessment, within 60 days of discovery, as required by 45 CFR § 164.404) are not specified.
- The incident report (INC-2024-0047) demonstrates that formal breach determination requires a four-factor risk assessment under 45 CFR § 164.402 — a process not described in the policy.

**Gap Severity:** HIGH
**Regulatory Citation:** 45 CFR § 164.404; 45 CFR § 164.402 (four-factor breach risk assessment)

---

### Gap 9: Minor's Privacy and Parental Consent

**Privacy Policy Section 10 (Children's Privacy):** States the platform is "not directed to children under the age of 13" and that MHP "does not knowingly collect personal information from children under 13 without parental consent." However:

- The policy does not address HIPAA-specific minor consent provisions (e.g., state minor consent laws, school-based services, adolescent healthcare).
- The policy does not describe procedures for parents exercising access rights over minor children's PHI under 45 CFR § 164.502(g).
- The BAA Inventory includes practices in states with varying minor consent laws (NC, VA, SC, GA, FL, TN, MD, PA, NY, NJ, CT, MA), creating complex compliance scenarios not addressed.

**Gap Severity:** MODERATE
**Regulatory Citation:** 45 CFR § 164.502(g); relevant stateminor consent laws

---

### Gap 10: Privacy Policy Does Not Address AI/ML Data Uses

**Critical Gap Revealed by MedAssist AI Incident:** The Privacy Policy, last updated August 15, 2022, does not address the use of patient data for artificial intelligence or machine learning purposes. The MedAssist AI tool was launched in June 2024, nearly two years after the policy update, and no corresponding policy revision was undertaken. The incident report confirms that training data contained residual identifiers, indicating that AI/ML data uses create significant HIPAA compliance risks that are not addressed in the existing policy.

**Gap Severity:** CRITICAL
**Regulatory Citation:** 45 CFR § 164.508 (authorization for secondary uses); 45 CFR § 164.514 (de-identification for secondary uses); 45 CFR § 164.402 (breach risk assessment for AI training data incidents)

---

### Gap 11: Privacy Policy Conflict of Laws Issue

**Privacy Policy Section 13 (Governing Law):** Governed by North Carolina law. However, HIPAA sets a federal floor, and state laws providing greater protection control. The policy's choice-of-law provision could conflict with HIPAA requirements that supersede less stringent state laws. Additionally, MHP operates in 12 states with varying privacy laws (NC, VA, SC, GA, FL, TN, MD, PA, NY, NJ, CT, MA), and the policy does not address state-specific compliance requirements that may be more stringent than HIPAA.

**Gap Severity:** MODERATE
**Regulatory Citation:** 45 CFR § 160.202 (HIPAA preemption); 45 CFR § 164.502(a) (requirements compliance)

---

### Gap 12: Retention and Destruction Not Addressed

**Privacy Policy Analysis:** The policy does not address PHI retention periods, destruction procedures, or the timeframe for responding to patient requests for amendment and deletion of PHI. HIPAA requires covered entities to maintain certain documentation but does not specify a uniform retention period for PHI itself — this is governed by state law and contractual arrangements.

**Gap Severity:** MODERATE
**Regulatory Citation:** 45 CFR § 164.530(j) (retention of privacy policies and documentation); state law retention requirements

---

## IV. Composite Risk Assessment

| **Gap Category** | **Severity** | **Potential HIPAA Violation** |
|---|---|---|
| De-identification methodology | CRITICAL | Impermissible disclosure of PHI if de-identification fails Safe Harbor; breach notification triggers |
| Minimum necessary standard | HIGH | Unauthorized uses/disclosures exceeding minimum necessary |
| Accounting of disclosures | HIGH | Denial of patient right under 45 CFR § 164.528 |
| Business associate management | HIGH | 45 CFR § 164.308(b) violations; unmanaged BAAs |
| Authorization requirements | HIGH | Disclosures beyond TPO without proper authorization |
| Breach notification processes | HIGH | Failure to conduct risk assessment or provide timely notification |
| HIPAA framework reference | HIGH | Regulatory non-compliance due to unclear governing standards |
| AI/ML data uses | CRITICAL | Unaddressed secondary uses; de-identification failures in AI training contexts |
| Privacy Officer designation | MODERATE | Ineffective privacy program governance |
| State law preemption conflicts | MODERATE | Preempted state law provisions; multi-state compliance gaps |
| Retention and destruction | MODERATE | Inadequate documentation; failure to meet state retention requirements |

---

## V. Recommended Remediation Actions

### Immediate Actions (0-30 days)

1. **Engage Blackthorn & Whitley LLP** (already retained under engagement letter MHP-2025-001) to conduct the comprehensive HIPAA gap analysis promised in the Lake Shore DSA Section 8, and to prioritize remediation of critical gaps identified in this memo.

2. **Suspend all secondary data uses** (AI model training, analytics, research) until de-identification pipelines are validated. This includes the MedAssist AI model training on improperly de-identified datasets and data shared under the Lake Shore DSA pending verification of Safe Harbor compliance.

3. **Conduct emergency de-identification audit** of all datasets currently in secondary use, including:
   - Testing the de-identification pipeline against all 18 Safe Harbor identifiers
   - Validating ZIP code generalization to 3-digit prefixes or suppression for small populations
   - Converting full dates of birth to year-only values
   - Flagging rare ICD-10 diagnosis codes (prevalence < 1 in 10,000)
   - Documenting all findings and remediation steps

4. **Close outstanding BAA gaps:**
   - Prioritize execution of BAAs for the 12 Platform-Only clients with "Not Started" status
   - Complete review and negotiation of the 5 Pending BAAs
   - Ensure all BAAs include required HIPAA provisions per 45 CFR § 164.502(e)

### Short-Term Actions (30-90 days)

5. **Update and restate the Privacy Policy** with the following minimum revisions:
   - Explicit acknowledgment of HIPAA as the primary regulatory framework
   - Addition of accounting of disclosures procedures and patient request processes
   - Formal minimum necessary standard policies and procedures
   - Designation of a Privacy Officer with defined responsibilities
   - Breach notification procedures aligned with 45 CFR § 164.404
   - Address AI/ML and machine learning data uses with specific de-identification requirements
   - Reference the 18 Safe Harbor identifiers and commitment to proper implementation
   - Add state-specific privacy compliance where more stringent than HIPAA
   - Update children's privacy section to address HIPAA minor consent provisions

6. **Implement mandatory compliance review checkpoints** in all data pipelines requiring sign-off from the compliance team before any dataset is approved for secondary use, including AI model training.

7. **Develop and implement a formal Privacy Officer role** with documented responsibilities including:
   - Oversight of HIPAA compliance across all MHP operations
   - Coordination of breach response procedures
   - Annual privacy training program management
   - Serving as the point of contact for HHS OCR complaints and patient inquiries

### Long-Term Actions (90+ days)

8. **Engage an independent statistical expert** to conduct an Expert Determination under 45 CFR § 164.514(a) for datasets used in AI model training and other secondary uses, providing an alternative to the Safe Harbor method.

9. **Implement a continuous monitoring program** for de-identification compliance, including:
   - Quarterly audits of de-identification pipeline configuration
   - Automated alerts when pipeline configurations diverge from the approved SOPs
   - Annual re-validation of de-identification methodology given evolving re-identification risks

10. **Develop a data use policy** that clearly distinguishes between:
    - TPO uses requiring no authorization
    - Uses requiring patient authorization per 45 CFR § 164.508
    - Uses requiring IRB waiver or CC approval
    - De-identified data uses versus PHI uses

11. **Conduct comprehensive workforce training** focused on:
    - HIPAA Privacy Rule requirements (all 164.5xx sections)
    - De-identification standards and implementation
    - Minimum necessary standard application
    - Breach identification and reporting procedures
    - AI/ML data handling specific risks

---

## VI. Conclusion

The MHP Privacy Policy contains significant gaps against the HIPAA Privacy Rule, with two critical deficiencies requiring immediate attention:

1. **The de-identification methodology is fundamentally deficient**, having failed to address 7 of 18 Safe Harbor identifiers. The MedAssist AI incident (INC-2024-0047) demonstrates that this deficiency has already resulted in residual identifiers in training datasets affecting 1,247 patients. Until the de-identification pipeline is brought into compliance with 45 CFR § 164.514(b), MHP risks impermissible disclosures of PHI and mandatory breach notification obligations.

2. **The Privacy Policy does not adequately address HIPAA as its governing framework**, lacks essential patient rights provisions (accounting of disclosures), and fails to cover critical operational areas including AI/ML data uses, minimum necessary standard compliance, and business associate management.

The approaching Series C due diligence deadline (March 1, 2025, with Aldersgate Capital Partners; closing target April 15, 2025) creates significant pressure to remediate these gaps before external review. However, the compliance deficiencies identified are systemic and require sustained resources beyond a simple checklist approach. The engagement of Blackthorn & Whitley LLP and the allocation of compliance budget resources (estimated $85,000-$120,000 for pipeline overhaul and model retraining, absorbable within the $1.92 million fiscal year 2024 compliance budget) are appropriate initial steps.

**Recommendation:** Proceed with immediate remediation actions as outlined in Section V, prioritizing the de-identification audit, BAA closure, and Privacy Policy restatement. Without these remediations, MHP faces significant regulatory risk, potential HHS OCR enforcement actions, patient notification obligations, and reputational harm that could materially impact the Series C due diligence process and ongoing operations.

---

## VII. References

- Health Insurance Portability and Accountability Act of 1996 (HIPAA), Pub. L. 104-191
- HIPAA Privacy Rule, 45 CFR § 164.500 et seq.
- HIPAA Security Rule, 45 CFR § 164.300 et seq.
- HIPAA Breach Notification Rule, 45 CFR § 164.400 et seq.
- HIPAA Omnibus Rule, 78 FR 5572 (January 25, 2013)
- 45 CFR § 164.514 (De-identification standards)
- 45 CFR § 164.502 (Uses and disclosures)
- 45 CFR § 164.508 (Authorization)
- 45 CFR § 164.524 (Right of access)
- 45 CFR § 164.526 (Right to request amendment)
- 45 CFR § 164.528 (Accounting of disclosures)
- 45 CFR § 164.502(b) (Minimum necessary standard)
- 45 CFR § 164.308(b) (Administrative safeguards: business associate management)
- Meridian Health Partners, LLC Privacy Policy (last updated August 15, 2022)
- Meridian Health Partners, LLC BAA Inventory (as of January 8, 2025)
- Lake Shore Data Sharing Agreement Executive Summary (December 2024)
- MedAssist AI Training Dataset Incident Report, INC-2024-0047 (November 15, 2024)
- Blackthorn & Whitley LLP engagement letter MHP-2025-001 (January 6, 2025)