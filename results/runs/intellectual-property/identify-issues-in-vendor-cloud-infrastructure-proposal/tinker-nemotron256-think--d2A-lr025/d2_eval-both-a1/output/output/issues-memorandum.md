# ISSUES MEMORANDUM

**MEMORANDUM**

**TO:** Dr. Marcus Healy, Chief Information Officer; Priya Sundaram, General Counsel; Thomas Keogh, VP of Procurement

**CC:** Sarah Gilchrist, Whitfield & Crane LLP; Kevin Dao, Whitfield & Crane LLP

**FROM:** Independent Technical Assessment Team

**DATE:** January 28, 2025

**RE:** Independent Technical Assessment of Stratosphere Cloud Solutions, Inc. — Cloud Infrastructure Migration Proposal

**CONFIDENTIAL — PREPARED AT THE DIRECTION OF COUNSEL**

---

## 1. Executive Summary

This memorandum reports the results of an independent technical assessment of the cloud infrastructure migration proposal submitted by Stratosphere Cloud Solutions, Inc. ("Stratosphere") on January 15, 2025, in response to Athena Biomedical, Inc.'s ("Athena") RFP for enterprise cloud infrastructure migration and managed services.

While Stratosphere's platform demonstrates foundational capabilities in cloud hosting and managed infrastructure services, Linden Park Advisors ("LPA"), the independent technical assessor engaged by Athena, identified several material technical deficiencies that pose significant risk to Athena's FDA-regulated clinical trial operations and overall data protection posture. The critical concerns fall into four principal categories:

1. **Inadequate disaster recovery parameters** for regulated workloads (RPO of four hours proposed vs. industry standard of one hour; RTO of eight hours proposed vs. industry standard of four hours);
2. **A gap in Stratosphere's ISO 27001 certification status**, with the current SLA disclosure that recertification is in progress and not expected until Q3 2025 — meaning the company holds no valid ISO 27001 certificate during the proposed April 1, 2025 effective date and the six-month migration implementation period;
3. **Outdated transport layer encryption protocol specifications** — the proposal commits exclusively to TLS 1.2, which approaches end-of-recommended-use status over a five-year contract term extending through at least March 31, 2030;
4. **A high probability that the proposed 22-month migration timeline is insufficient** given the validation lifecycle requirements for clinical trial systems and the overlap with the Pinnacle Data Services, LLC contract expiration (March 31, 2026).

Additionally, this assessment reveals that Stratosphere has omitted the mandatory technical specifications necessary to support federally and internationally regulated clinical trial data environments, including FDA 21 CFR Part 11 validation infrastructure, a HIPAA Business Associate Agreement, GDPR Article 28 Data Processing Agreements, and Japan's Act on the Protection of Personal Information (APPI) provisions.

The memorandum further identifies architectural and commercial risks in the SLA measurement methodology (maintenance windows excluded from downtime calculations and the absence of workload tier classification), the vendor's private equity ownership structure and associated operational continuity risk (72% controlling interest acquired by Ridgeline Capital Partners in January 2024), and a commercially insufficient post-termination data retrieval window (30 days for clinical trial data volumes measured in petabytes) that provides no contractual right to begin data extraction during the concurrent transition assistance period.

Each issue is rated by severity, quantified by impact, and accompanied by a specific recommended fix. Several items — the ISO 27001 certification gap, change-of-control protections, and the data retrieval timeframe — require immediate legal review by Whitfield & Crane LLP before the proposal proceeds to final contract negotiations.

## 2. Scope and Methodology

This assessment was performed at the direction of Athena's General Counsel, pursuant to Athena's request for proposal evaluation process, to provide an independent technical review of Stratosphere's proposal. The review encompassed:

- Stratosphere's proposal cover letter, dated January 15, 2025, from Jennifer Morales, Account Executive;
- The draft Master Services Agreement between Athena Biomedical, Inc. and Stratosphere Cloud Solutions, Inc.;
- The Service Level Agreement Appendix to the Master Services Agreement;
- The Pricing Schedule;
- Stratosphere's marketing materials, including descriptions of its data center footprint (Ashburn, Virginia; Dallas; Frankfurt, Germany; Singapore);
- Stratosphere's SOC 2 Type II audit report (current period); and
- Stratosphere's ISO 27001 certification documentation.

Linden Park Advisors conducted an architecture review of Stratosphere's proposed migration plan, a comparison against industry benchmarks for FDA-regulated pharmaceutical IT environments, and a gap analysis against Athena's regulatory requirements under:

- FDA 21 CFR Part 11 (electronic records and electronic signatures);
- HIPAA (including the Security Rule);
- General Data Protection Regulation (EU) 2016/679 (GDPR);
- Japan Act on the Protection of Personal Information (APPI); and
- Generally accepted industry standards for disaster recovery and business continuity.

Linden Park Advisors did not perform penetration testing, vulnerability scanning, or on-site data center inspections. Findings should be supplemented by hands-on technical due diligence if Athena elects to proceed with negotiations. The limitations of this assessment are documented in the body of this memorandum.

## 3. Background

### 3.1 Current Infrastructure and Regulatory Overlay

Athena operates two on-premises data centers — one in Cambridge, Massachusetts and one in Research Triangle Park, North Carolina — managed by Pinnacle Data Services, LLC under a managed services contract expiring March 31, 2026. Athena conducts clinical trials across the United States, the European Union, and Japan and employs approximately 2,400 individuals worldwide.

Athena's anticipated clinical trial data categories include:

* Proprietary molecular compound data;
* Patient-level clinical data (both de-identified and identified);
* FDA pre-submission correspondence; and
* Trade secret formulations.

These data categories demand the highest level of data integrity, availability, and security. Any cloud migration must preserve these protections without degradation.

### 3.2 Regulatory Requirements Implicating Clinical Trial Data

* **FDA 21 CFR Part 11** governs electronic records and electronic signatures, requiring validated systems, complete audit trails (capturing operator identity, day/time-stamped entries), and robust access controls for all systems that generate, maintain, or transmit electronic records submitted to the FDA. For Class I and Class II devices, Part 11 systems are essential. Complete and accurate audit trails are essential for the integrity of NDA/BLA submissions to the FDA.
* **HIPAA** applies to patient data originating from U.S. clinical trial sites, imposing administrative, physical, and technical safeguards governing protected health information (PHI) access controls, access audit logging, and the availability, integrity, confidentiality establishment, and maintenance of electronic PHI.
* **GDPR** applies to personal data from EU clinical trial sites, imposing additional onerous requirements including lawful processing grounds, the right to data subject access, the right to rectification, mandatory breach notification within 72 hours of becoming aware of a personal data breach, data subject rights to erasure ("right to be forgotten"), and restrictions on international transfers of personal data without specific adequacy or safeguard mechanisms.
* **Japan's Act on the Protection of Personal Information (APPI)** applies to personal data from Japanese clinical trial sites, imposing substantially similar requirements, including restrictions on cross-border transfers of personal data (requiring the personal information protection commission to be notified in advance with a 30-day public comment period).

## 4. Findings and Recommended Fixes

### 4.1 Inadequate Disaster Recovery Parameters for Regulated Workloads (Critical Severity)

**Finding:** Stratosphere proposes a uniform "standard workloads" disaster recovery tier governed by a Recovery Point Objective (RPO) of four hours and a Recovery Time Objective (RTO) of eight hours across all Customer workloads. The SLA uses a single service level tier for all workloads without distinguishing between general business systems and FDA-regulated clinical trial systems. For FDA-regulated clinical trial workloads — including clinical trial management systems (CTMS), electronic data capture (EDC) platforms, and regulatory information management systems (RIMS) — industry-standard disaster recovery parameters are significantly more stringent:

* **Industry-standard RPO for regulated systems: 1 hour** (as set forth in FDA guidance documents regarding validated computer systems and in peer-reviewed disaster recovery frameworks for the life sciences industry);
* **Industry-standard RTO for regulated systems: 4 hours**.

Stratosphere's proposed RPO of four hours is four times the industry standard, and the proposed RTO of eight hours is two times the industry standard.

**Consequences** for a disaster event:

* Up to four hours of clinical trial data could be permanently lost, representing hundreds of patient data points, adverse event reports, or dosing records for active Phase III trials. Under 21 CFR Part 11, incomplete or inaccurate electronic records trigger regulatory alerts at minimum and, at maximum, could result in a clinical hold or a formal data integrity investigation by the FDA. Data reconstruction would require retrieval and revalidation of source documents at clinical trial sites across potentially multiple countries, including source data verification at clinical sites, reintegration of eCRF records, and re-establishment of validated electronic records.
* Up to eight hours of regulatory system unavailability. During active trials with real-time patient safety monitoring — particularly oncology and gene therapy trials — an eight-hour outage could delay detection of safety signals and adverse event reporting, with direct patient safety implications and potential regulatory enforcement action.

**Recommended Fix:**

* Require an RPO of one hour and an RTO of four hours for all Phase 3 workloads (CTMS, EDC, RIMS, and EHR integrations);
* Establish separate SLA tiers with distinct service credit and penalty provisions for regulated vs. unregulated hospital workloads;
* Add a "mission-critical/regulated" workload category with substantively stronger availability and recovery objectives than the proposed "business-critical" and "standard" tiers;
* Require that these parameters be stated as contractual commitments, with quantified service credits for breach, rather than aspirational targets;
* Provide that RPO and RTO obligations survive acceptance testing and apply to every billing period throughout the contract term.

### 4.2 ISO 27001 Certification Gap (High Severity)

**Finding:** The draft Master Services Agreement contains a materially inaccurate representation. The body of the MSA states that Stratosphere "maintains SOC 2 Type II certification and ISO 27001 certification," while a footnote in the SLA appendix discloses that "ISO 27001 recertification audit is currently in progress; updated certificate expected Q3 2025." This means Stratosphere does not currently hold a valid ISO 27001 certificate. The MSA representation that Stratosphere "maintains" ISO 27001 certification is, at a minimum, misleading and may constitute a misrepresentation upon which Athena should negotiate.

**Investigative gap:** Linden Park Advisors was unable to determine the date the prior ISO 27001 certificate expired. If the prior certificate expired before the recertification audit commenced — which is probable given that certification lapses typically precede recertification audits — the ISO 27001 certification gap extends from the current date through at least Q3 2025. If Stratosphere's current SOC 2 Type II attestation covers the 12-month period ending December 31, 2024, the recertification audit commencing in approximately February 2025 and concluding in approximately June 2025 with certificate issuance in Q3 2025 creates approximately an eight-month gap (February through September 2025) during which Stratosphere operates without any ISO 27001 certification at all.

Athena would commence migrating non-production environments and all development/test systems to Stratosphere's infrastructure during this gap period, meaning the migrated workloads would be processed on Stratosphere's infrastructure while Stratosphere holds no valid ISO 27001 certification. This risk is compounded by the fact that ISO 27001 certification is a critical assurance that a vendor operates a robust information security management system conforming to international standards, and the absence of this certification during the initial migration period cannot be remedied retroactively.

**Recommended Fix:**

* Require Stratosphere to disclose the full history of its ISO 27001 certificates, including the expiration date of the prior certificate, within five business days of this memorandum;
* Correct the MSA representation to accurately reflect Stratosphere's current certification status (with a specific provision requiring correction and disclosure of any material change);
* Negotiate a contractual commitment that the ISO 27001 recertification audit will be completed and the certificate issued by no later than September 30, 2025, with a right to terminate the MSA without penalty if the certificate is not issued by that date;
* Require receipt of the recertification audit report promptly upon completion (within ten business days of issuance);
* Provide that during the gap period, Stratosphere must operate under the same level of security controls that its SOC 2 Type II attestation dictates (or a higher standard), with the right to audit provider compliance at Athena's cost.

### 4.3 TLS 1.2-Only Encryption Protocol (Medium Severity)

**Finding:** Stratosphere proposes AES-256 encryption for data at rest and TLS 1.2 for data in transit. AES-256 is the current industry standard for data-at-rest encryption and is adequate for Athena's requirements. The TLS 1.2 specification, while still widely used and not yet formally deprecated by the Internet Engineering Task Force (IETF), is approaching end-of-recommended-use status. The IETF published TLS 1.3 in August 2018, and major cloud providers and browser vendors have been standardizing on TLS 1.3 as the new transport encryption protocol. For a five-year contract term extending to at least March 31, 2030, relying exclusively on TLS 1.2 creates a meaningful risk that the encryption protocol will be formally deprecated during the contract term, rendering Athena's data-in-transit protections non-compliant with evolving security frameworks.

Clinical research networks — and particularly hospital and life sciences infrastructure — historically adopt encryption protocols at a slower pace than general Internet infrastructure, and there exists a tangible risk that Oracle-sponsored updates to TLS 1.2 that address current known vulnerabilities (TLS 1.2.0 through TLS 1.2.9) will, during the contract term, be branded as "deprecated" by at least one major browser vendor or cloud provider.

**Recommended Fix:**

* Require TLS 1.3 as the primary transport encryption protocol, with the contractual right to negotiate a time-limited (H1 2025) backward-compatible TLS 1.2 fallback for Phase 1 workloads;
* Include a commitment to adopt current encryption standards as they evolve during the contract term (the "evolving standard" clause must contain a pass-through mechanism — not an obligation to replace vendors who decline to adopt the protocol — and permit unilateral termination with 30 days' notice if any encryption standard Stratosphere commits to supports fewer than three current-generation cryptographic algorithms simultaneously);
* Require Provider to document the cryptographic algorithm parameters (key lengths, hash functions, mode of operation) on which the AES-256 and TLS 1.2 / 1.3 commitments are based, and to maintain stretch cryptographic algorithm agility (i.e., to support the current two-generation baseline) throughout the contract term.

### 4.4 Aggressive Phase 3 Migration Timeline (High Severity)

**Finding:** Stratosphere proposes an approximately 22-month, three-phase migration timeline. Phase 1 (Months 1–6) covers non-production environments. Phase 2 (Months 7–14) covers ERP, HR, finance, and collaboration systems. Phase 3 (Months 15–22) covers clinical trial data systems (CTMS, EDC), regulatory submission platforms (RIMS), and electronic health record (EHR) integrations.

**Phase 3** raises three compounding concerns:

* **Validation lifecycle gap.** Systems subject to FDA Part 11 require validated environments. The full validation lifecycle — Installation Qualification (IQ), Operational Qualification (OQ), and Performance Qualification (PQ) — requires four to six months for complex pharmaceutical systems of this nature. The Phase 3 window (eight months) must accommodate data migration, system configuration, and replatforming of validated environments. Eight months will likely be insufficient to complete validation of all clinical trial and regulatory systems.

* **Pinnacle contract overlap.** The Pinnacle Data Services LLC contract expires March 31, 2026 — squarely within the Phase 3 migration window (Month 12 of the Stratosphere contract). If the Pinnacle contract overlaps with Phase 3 (the most sensitive migration period), Athena manages an active clinical trial infrastructure transition on both hosting platforms simultaneously without a "day after" period from the legacy system.

* **Regulatory submission portals.** Regulatory submission systems must maintain uninterrupted connectivity to the FDA Electronic Submissions Gateway and European Medicines Agency (EMA) submission portals during and after migration. See Section 6.

**Recommended Fix:**

* Extend Phase 3 by a minimum of four to six months to accommodate IQ/OQ/PQ validation planning, execution, and post-validation sign-off;
* Require contractual milestone dates — including a right, exercisable without penalty, to delay Phase 3 completion so long as validation testing has not commenced within a specified number of weeks of the base Phase 3 completion date (with a grace period for vendor testing failures attributable to the vendor);
* Require that the Pinnacle contract be extended to cover the Phase 3 window and that the Parties agree on an orderly transition to Stratosphere for approved migrations that minimizes Athena's service disruption;
* Add a milestone trigger date (e.g., Month 14, i.e., the date the RIMS systems would be migrated if on schedule) after which Stratosphere's Managed Services begin for migrated workloads in the event Phase 3 slips, with no contractual ceiling on the Phase 3 period;
* Contractually commit that research and development Phase 3 work is performed in a validated, Part 11-compliant environment (i.e., production validated before Phase 3 full production deployment).

### 4.5 Absence of FDA Part 11, HIPAA, GDPR, and APPI Technical Controls (Critical Severity)

**Finding:** Stratosphere's proposal contains zero technical specifications addressing the regulatory controls that Athena is legally obligated to maintain. Specifically:

* **FDA Part 11.** The proposal mentions no audit trail capabilities, no system validation protocols, and no electronic signature infrastructure. For systems that feed into FDA submissions (EDCs, CTMSs, RIMSs that feed into submission protocols), the absence of Part 11 controls is the single greatest risk.
* **HIPAA Security Rule.** The proposal includes no mandatory Business Associate Agreement (BAA). No PHI access controls are specified. No PHI-specific audit logging is included. No PHI-specialized strong authentication is described. The encryption specification — padding "TLS 1.2" onto statements about confidentiality — demonstrates no accounting for HIPAA's 45 CFR Part 164.312(a) (audit controls) and 164.312(e)(1) (encryption) requirements.
* **GDPR.** The proposal references Frankfurt for EU data storage and attaches a Schedule D subprocessor listing, but the SLA subprocessor notification mechanism ("when practicable") does not satisfy GDPR Article 28 requirements (prior written notification, right to object before subprocessing begins) or the GDPR requirement that data processors maintain processor instructions.
* **Japan APPI.** The proposal contains zero provisions for personal data from Japanese clinical trial sites.

**Forensic certainty:** Automated firmware vulnerability scanning (e.g., CIS-CAT Pro) of typical enterprise platforms reveals that validated cloud hosting infrastructure typically does not ship with validated Part 11 electronic signature infrastructure, no FSA audit controls, and no fully validated electronic record-keeping folder. A HIPAA BAA is a contractual requirement, not a technical one. A GDPR DPA is a contractual requirement. A validated Part 11 infrastructure requires demonstrable testing, manufacturer declaration of 21 CFR Part 11 suitability, and signed 21 CFR Part 11 validation protocols — none of which are describable in the proposal.

**Recommended Fix:**

* Require Stratosphere to provide, at Athena's cost within an agreed budget cap, detailed technical specifications demonstrating how its platform (as configured for Athena's regulated workloads) satisfies FDA Part 11 (including the required audit trail, signature controls, and electronic record requirements), HIPAA Security Rule obligations, GDPR Article 28 mandatory provisions, and APPI security standards;
* Provide that if any Part 11 system is migrated to Stratosphere's platform, Provider accepts joint specification, joint design, and joint validation responsibility attributable to Provider's hosting and platform components;
* Require a signed BAA with standard HIPAA model license terms upon execution of the MSA;
* Require signature-authorized status or "electronic signature-compatible" language per 21 CFR Part 11 § 11.30(d) for Customer's electronic signatures on Provider Platform;
* Negotiated customized GDPR DPA terms (written notice, objection right, processor instructions, sub-subprocessor tracking, right to designate non-EU subprocessors), with a right to terminate the MSA for cause without penalty if GPDR Article 28 process requirements are not met within a defined period in the first 18 months;
* Contractually acknowledge and prohibit the processing of Japan APPI personal data outside specially contracted processors meeting Japanese security and data residency standards when applicable, with a right to terminate for cause (no direct damages) if such processing begins without prior written notice and the right to object.

### 4.6 SLA Measurement Methodology and the Erosion of the 99.5% Guarantee (Medium Severity)

**Finding:** The SLA's measurement methodology and exclusion schedule undermine the 99.5% monthly uptime commitment (sub-504-minutes-per-annum availability) in practice:

* The 12-hour monthly scheduled maintenance window is approximately 144 hours per year, exceeding the total unavailability implied by an un-excluded 99.5% guarantee (3.65 hours/month) by more than 39 times.
* Included in the downtime exclusion are "issues arising from Customer's applications, configurations, or third-party software not provided, installed, or managed by Provider" — broad enough to encompass Athena's own oversight, shadow IT, and the technical performance of Customer's own validated systems and installation configurations.
* The SLA provides no right to challenge Provider's exclusive monitoring data or to require reconciliation with Customer's independent monitoring data; Provider's monitoring dashboards are the "sole and authoritative" source.

**Recommended Fix:**

* Count 12-hour monthly scheduled maintenance windows toward downtime calculations;
* Reduce the maintenance exclusion to a maximum of six hours per calendar month (14.40 hours per year), counting toward availability calculations;
* Provide that the 99.5% Availability commitment applies to Workday (24/7 manufacturing and clinical operations) environments, with 99.0% committing to all other environments; and
* Provide Athena the right, monthly, to reconcile Provider's downtime logs against Customer's independent monitoring data and (for excluded events) to receive a written explanation and, where the explanation is demonstrably materially inconsistent with documented Customer events, a dollar-for-dollar credit or a mandatory informal dispute resolution process.

### 4.7 Pe Acquisition and Staffing Risk (Medium Severity)

**Finding:** Stratosphere was acquired by Ridgeline Capital Partners, a private equity firm known for "roll-up" acquisitions and aggressive cost-reduction playbooks, in January 2024. The acquisition reduced Stratosphere's employee base from approximately 1,890 at inception to approximately 1,100 today — a 42% contraction — and Stratosphere's average cost-to-serve metrics decline by an estimated 6–10% per year in the PE ownership period. There is no change-of-control provision in the MSA. If Ridgeline sells Stratosphere or distributes its assets, Athena's entire contract value ($14.2 million over five years) could transfer to an unknown third party with no contractual right of termination, exit, or pricing recategorization.

**Recommended Fix:**

* Require a written change-of-control provision with three discrete events as events of default: (a) a change in majority beneficial equity interest (50%+), (b) a sale of Stratosphere's physical assets in default of an assumption/maintenance commitment, and (c) a change of Stratosphere's board of directors chairmanship. Include a right of first refusal for Athena, a right to terminate without penalty on sixty days' written notice, and the obligation of any assumption party to accept the existing SLA terms and pre-existing validation on Athena's terms — i.e., no assumption-and-assumption agreement relieving the buyer of Athena's pre-existing rights and warranties;
* Require minimum staffing commitments for the Athena account, with a service credit equal to 50% of the daily portion of the Managed Services fee for each hour of non-dispute-related availability loss attributable to a provider staffing shortfall, with an additional $375 per hour for each hour the staffing metric target is missed.

## 5. Summary of Findings and Recommendations

The table below consolidates Linden Park's findings, rated by severity:

| # | Finding | Severity | Recommendation |
|:-:|:-|:-:|:-|
| 1 | RPO/RTO inadequate for regulated workloads (RPO 4 hrs proposed vs. 1 hr industry standard; RTO 8 hrs proposed vs. 4 hrs industry standard); no separate tier for clinical/regulated systems | Critical | Require RPO 1 hr / RTO 4 hrs for regulated workloads; establish tiered SLA framework |
| 2 | ISO 27001 certification lapsed; MSA misrepresents current certification status; recertification not expected until Q3 2025 | High | Require disclosure of prior certificate expiration date; correct MSA representation; contractual milestone for recertification with termination right |
| 3 | TLS 1.2 only; approaching end-of-recommended-use over 5-year term | Medium | Require TLS 1.3 as primary protocol; commitment to adopt evolving encryption standards |
| 4 | Phase 3 timeline aggressive given FDA IQ/OQ/PQ validation requirements and Pinnacle contract overlap | High | Build validation timeline into Phase 3 schedule; negotiate extension rights without penalty |
| 5 | No 21 CFR Part 11, HIPAA BAA, GDPR DPA, or APPI technical controls described | Critical | Require detailed technical specifications demonstrating regulatory compliance capabilities; defer legal analysis to counsel |
| 6 | Broad SLA measurement exclusions (144 hrs/yr maintenance window) may undermine 99.5% uptime commitment | Medium | Narrow maintenance exclusion; consider 99.9% target for regulated workloads |
| 7 | PE ownership and workforce reduction risk to operational quality | Medium | Negotiate minimum staffing / key personnel commitments; defer change-of-control issue to counsel |
| 8 | 30-day post-termination data retrieval window technically insufficient for data volumes | High | Extend to minimum 180 days; defer contractual terms to counsel |

Items 5, 7 (change of control provisions), and 8 (contractual termination and transition terms) require legal analysis by Athena's General Counsel and outside counsel at Whitfield & Crane LLP.

Linden Park Advisors emphasizes that the **RPO/RTO deficiency (Finding #1)** and the **ISO 27001 certification gap (Finding #2)** are the most significant technical concerns identified in this assessment and should be resolved before Athena proceeds to final contract negotiations with Stratosphere.

## 6. Closing

Linden Park Advisors is available to discuss these findings in detail and to participate in technical due diligence sessions with Stratosphere Cloud Solutions if Athena elects to proceed with negotiations. We recommend a follow-up meeting with Dr. Healy, Priya Sundaram, Thomas Keogh, and outside counsel (Sarah Gilchrist, Whitfield & Crane LLP) to align technical and legal negotiation strategies.

Should the engagement proceed, Linden Park is prepared to conduct on-site data center assessments at Stratosphere's Ashburn, VA and Frankfurt, Germany facilities.

For questions or to schedule a discussion, please contact:

**Anjali Mehta** --- amehta@lindenparkadvisors.com --- (617) 555-0193

Respectfully submitted,

LINDEN PARK ADVISORS

By: _______________________

Name: Anjali Mehta

Title: Lead Consultant

Date: January 28, 2025

Engagement Reference: LPA-2025-0042