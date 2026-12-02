# HIPAA Gap Analysis Memorandum

**To:** Claire Whitfield, General Counsel, Meridian Health Partners, LLC  
**From:** OpenAI Assistant  
**Date:** November 30, 2026  
**Re:** HIPAA Privacy Rule Gap Analysis of MHP Privacy Policy and Supporting Documents

## Executive Summary

I reviewed the attached MHP Privacy Policy, the Lakeshore data-sharing summary, the MedAssist AI incident report, the Blackthorn & Whitley engagement letter, the Aldersgate due diligence request list, and the BAA inventory. Based on that review, the Privacy Policy is materially incomplete as a HIPAA Notice of Privacy Practices and, in several respects, affirmatively inconsistent with the Privacy Rule.

The most significant issues are:

1. **The policy is not a compliant Notice of Privacy Practices (NPP).** It omits several required content elements under 45 C.F.R. § 164.520, including the covered entity’s duties, effective date, complaint process, and a fuller statement of individual rights and uses/disclosures.
2. **The policy overstates MHP’s rights and under-describes HIPAA limitations.** It suggests broad use of PHI for internal research, analytics, and platform improvement without clearly tying those uses to permitted treatment, payment, health care operations, authorization, or de-identification standards.
3. **The policy’s rights section is incomplete.** It addresses access, amendment, paper copy, and breach notice, but does not adequately address accounting of disclosures, restrictions, confidential communications, notice of privacy practices revisions, or the right to file complaints.
4. **The policy is inconsistent with the supporting documents.** The Lakeshore summary and MedAssist incident report indicate de-identification and secondary-use practices that are not described with sufficient precision in the policy, and the BAA inventory shows a large number of expired or missing BAAs that the policy does not address.
5. **The policy is not operationally aligned with MHP’s dual role.** It does not clearly distinguish between MHP’s covered entity functions and business associate functions, which is important for a platform serving both direct billing and platform-only clients.

Overall risk is **high** from a HIPAA notice and governance perspective, though the policy defects are largely remediable through a revised NPP, updated internal procedures, and contract remediation.

## Scope and Materials Reviewed

This memorandum is based on the following materials provided in the workspace:

- MHP Privacy Policy (last updated August 15, 2022)
- Lakeshore Data Sharing Agreement executive summary
- MedAssist AI internal incident report
- Blackthorn & Whitley LLP engagement letter
- Halloran Bridgewater LLP due diligence request list
- BAA inventory spreadsheet

This analysis is limited to the HIPAA Privacy Rule and related HIPAA notice requirements. It does not constitute a Security Rule audit, a state-law privacy analysis, or a full operational compliance review.

## Key Legal Standards

### 1. Notice of Privacy Practices

Under 45 C.F.R. § 164.520, a covered entity must provide a Notice of Privacy Practices that includes, among other things:

- a description of how the covered entity may use and disclose protected health information (PHI);
- a statement of the individual’s rights and how to exercise them;
- the covered entity’s duties with respect to PHI and the notice;
- a complaint process, including contact information for filing complaints with the covered entity and with HHS;
- the effective date of the notice; and
- a statement that the covered entity reserves the right to change the notice and how it will provide revised notices.

### 2. Permitted Uses and Disclosures

The Privacy Rule permits uses and disclosures of PHI for treatment, payment, and health care operations, and in other limited circumstances specified by regulation. Uses outside those categories generally require authorization unless another exception applies.

### 3. Individual Rights

The Privacy Rule grants individuals rights including access, amendment, an accounting of disclosures, restrictions in limited circumstances, confidential communications, and the right to receive a paper copy of the notice.

### 4. De-Identification

If data is truly de-identified under 45 C.F.R. § 164.514, it is not PHI. However, a policy that relies on de-identification should describe the standard used and should not imply that de-identified data remains subject to HIPAA rights as if it were PHI.

## Findings and Gap Analysis

### A. The Privacy Policy is not a complete HIPAA Notice of Privacy Practices

**Risk level: High**

The policy reads like a consumer-facing privacy policy, not a compliant NPP. It contains some HIPAA-adjacent concepts, but it does not satisfy the structure or content requirements of 45 C.F.R. § 164.520.

#### Missing or underdeveloped NPP elements

1. **Covered entity duties.** The policy does not clearly state MHP’s duties to maintain PHI privacy, provide notice of legal duties and policy changes, and abide by the terms of the notice currently in effect.
2. **Complaint process.** The policy gives a contact email and mailing address, but it does not clearly explain how an individual may file a complaint with MHP or with HHS, as required in an NPP.
3. **Effective date.** The policy includes a “Last Updated” date, but it does not expressly function as the effective date of the NPP in the manner expected under HIPAA notice practice.
4. **Full rights statement.** The rights section is incomplete, as discussed below.
5. **Uses and disclosures.** The policy describes broad categories of use, but it does not clearly distinguish between required, permitted, and optional disclosures under HIPAA.

**Conclusion:** The document should be revised and expressly designated as the NPP for covered entity functions, or MHP should maintain a separate NPP and consumer privacy policy.

### B. The policy overstates permissible internal uses of PHI

**Risk level: High**

The policy states that MHP uses information:

- “for healthcare operations,”
- “to conduct internal research and analytics to improve healthcare outcomes,” and
- “to provide and improve our services.”

These statements are too broad without further qualification.

#### Issues

- “Improve our services” is not itself a HIPAA use category.
- “Internal research and analytics” may be permissible only if the data is de-identified, used for health care operations, or otherwise authorized under HIPAA.
- The policy does not explain when MHP acts as a covered entity versus a business associate, which matters because the permissible use framework differs depending on the role.

**Supporting document conflict:** The MedAssist AI incident report shows that MHP uses patient data for AI model training and that the de-identification protocol was incomplete. The policy does not mention AI or machine learning at all, despite the fact that such uses are material and potentially sensitive.

**Recommendation:** Add a precise statement that MHP uses PHI only as permitted by HIPAA and applicable agreements, and that any secondary use for analytics, research, or AI training occurs only where data is de-identified, authorized, or otherwise permitted by law.

### C. The policy’s disclosure section is incomplete and potentially misleading

**Risk level: High**

The policy identifies disclosures to healthcare providers, insurers, service providers, analytics partners, legal/regulatory authorities, and in business transfers. However, it does not clearly map those disclosures to HIPAA categories or limitations.

#### Specific concerns

1. **Service providers.** The policy says service providers are subject to contractual obligations, but it does not distinguish between vendors that are business associates and vendors that receive only de-identified data.
2. **Analytics partners.** The policy says de-identified data may be shared with analytics partners, but it does not explain the de-identification standard or the safeguards used.
3. **Business transfers.** The policy allows transfer in a merger or acquisition, but it does not explain that PHI transfer is subject to HIPAA and successor obligations.
4. **No authorization framework.** The policy does not explain when patient authorization is required for uses or disclosures outside treatment, payment, health care operations, or other exceptions.

**Supporting document conflict:** The Lakeshore summary indicates that Lakeshore may use MHP-sourced data to develop its own proprietary models and algorithms and retain aggregate outputs in perpetuity. That is a material data-use practice that should be disclosed more carefully, if at all, in a HIPAA notice. The current policy’s generic “analytics partners” language is too vague to capture the actual arrangement.

### D. The individual rights section is incomplete

**Risk level: High**

The policy addresses access, amendment, paper copy, and breach notification. It does not adequately address several other HIPAA rights.

#### Missing or incomplete rights

1. **Accounting of disclosures.** The policy does not describe the right to receive an accounting of disclosures, where applicable.
2. **Request restrictions.** The policy does not explain the right to request restrictions on certain uses/disclosures.
3. **Confidential communications.** The policy does not address the right to request confidential communications by alternative means or at alternative locations.
4. **Complaint rights.** The policy does not explain the right to complain to MHP and to HHS.
5. **Notice revisions.** The policy does not clearly state the right to receive a revised notice when material changes are made.

**Recommendation:** Expand the rights section to track the HIPAA notice requirements more closely and ensure the request process is operationally supported.

### E. The policy’s breach language is too general

**Risk level: Medium to High**

The policy states that individuals have the right to be notified if unsecured health information is involved in a breach. That is directionally correct, but it is not enough for a compliant NPP.

#### Issues

- The policy does not explain that breach notification is governed by HIPAA and applicable law.
- It does not identify the process for breach-related communications.
- It does not distinguish between unsecured PHI and de-identified data.

**Supporting document conflict:** The MedAssist incident report concludes that a dataset with residual identifiers was not reportable as a breach because of the internal risk assessment. That conclusion may be defensible on the facts described, but the policy should not imply that all incidents are handled solely by internal discretion. The notice should be more precise and should not overpromise or understate the legal standard.

### F. The policy does not clearly address MHP’s dual role as covered entity and business associate

**Risk level: Medium to High**

The supporting documents show that MHP acts both as a covered entity and as a business associate depending on the client relationship. The Privacy Policy, however, speaks as though all data processed through CloudMedix is subject to one uniform privacy framework.

#### Why this matters

- A covered entity’s NPP obligations apply to its covered entity functions.
- Business associate activities are governed primarily by BAAs and downstream contractual obligations, not by a consumer-facing privacy policy alone.
- A single policy that blends these roles without clarification can confuse patients and create compliance ambiguity.

**Recommendation:** Separate the notice into:

1. a HIPAA NPP for covered entity functions; and
2. a separate platform privacy notice for non-HIPAA consumer-facing disclosures, if needed.

### G. The policy’s de-identification statements are too broad and not operationally grounded

**Risk level: Medium to High**

The policy says MHP may create de-identified or aggregated datasets and share them with partners. That is permissible in principle, but the policy does not explain the standard used or the safeguards in place.

#### Supporting document issues

- The Lakeshore summary states that MHP uses a Safe Harbor de-identification approach, but the methodology is not documented in the policy.
- The MedAssist incident report shows that the de-identification pipeline failed to remove or generalize certain identifiers.
- The BAA inventory and due diligence request list indicate that counterparties are asking for documentation of de-identification methodology and supporting certifications.

**Recommendation:** Add a concise statement that de-identified data is stripped or generalized in accordance with HIPAA de-identification standards and that MHP does not use or disclose PHI for secondary analytics unless permitted by law or agreement.

### H. The policy’s marketing and communications language is underdeveloped

**Risk level: Medium**

The policy says MHP may send platform updates and promotional communications and that users may opt out. However, it does not clearly distinguish between:

- treatment-related communications,
- transactional or operational communications,
- marketing communications requiring authorization, and
- communications that are not marketing under HIPAA.

**Recommendation:** Clarify that marketing uses/disclosures of PHI require authorization unless an exception applies, and that routine operational or treatment-related communications are not marketing.

### I. The policy does not address the BAA inventory problems reflected in the supporting documents

**Risk level: High**

The BAA inventory shows numerous expired, pending, or not-started BAAs. Examples include:

- multiple client relationships with expired BAA dates;
- several “Not Started” entries; and
- at least one “Pending” entry.

The Privacy Policy does not address BAAs at all, which is not surprising for a consumer notice, but the supporting documents indicate a broader compliance issue: MHP’s contractual HIPAA infrastructure appears incomplete.

**Legal significance:** If MHP is acting as a business associate for platform-only clients, the absence of current BAAs is a material compliance gap. Even if the policy itself is not the source of the problem, the policy should not imply that all disclosures are fully governed by contract and HIPAA when the underlying contract inventory suggests otherwise.

## Severity Assessment by Topic

| Topic | Severity | Rationale |
|---|---:|---|
| NPP completeness | High | Missing required HIPAA notice elements |
| Uses/disclosures | High | Overbroad and not clearly tied to HIPAA categories |
| Individual rights | High | Several rights omitted or underdescribed |
| De-identification | High | Policy not aligned with actual secondary-use practices |
| Dual-role clarity | Medium-High | Covered entity and business associate functions conflated |
| Breach language | Medium-High | Generalized and not operationally precise |
| Communications/marketing | Medium | Needs HIPAA-specific distinction |
| BAA alignment | High | Supporting documents show contract gaps not reflected in policy |

## Recommended Remediation

### Immediate actions before due diligence

1. **Revise the Privacy Policy into a compliant NPP.**
2. **Add a clear complaint process and HHS complaint contact information.**
3. **Expand the rights section to include all required HIPAA rights.**
4. **Clarify MHP’s dual role and separate covered entity functions from business associate functions.**
5. **Narrow and qualify the analytics, research, and AI-related language.**
6. **Add a precise de-identification statement tied to HIPAA standards.**
7. **Review the policy against the Lakeshore arrangement and MedAssist AI use case for consistency.**

### Medium-term actions

1. **Update internal HIPAA policies and procedures to match the revised notice.**
2. **Remediate the BAA inventory and renew or replace expired agreements.**
3. **Create a formal de-identification SOP and validation process.**
4. **Align patient-facing notices with actual data flows and vendor relationships.**
5. **Consider separate notices for HIPAA-covered and non-HIPAA platform activities.**

## Draft Conclusion

The current Privacy Policy is not adequate as a standalone HIPAA Notice of Privacy Practices and should be revised promptly. The most serious issues are the omission of required notice content, the overbroad description of uses and disclosures, the incomplete rights section, and the mismatch between the policy and the supporting documents describing de-identification, AI training, and third-party data sharing.

If MHP intends to use this document as its HIPAA notice, it should be revised before any due diligence distribution and before any further reliance is placed on it for compliance purposes. The supporting documents also indicate that policy revision should be paired with contract remediation and operational controls, especially with respect to BAAs and de-identification governance.

---

**Prepared for internal legal and compliance use only.**
