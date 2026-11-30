# ISSUES MEMORANDUM

**TO:** Dr. Marcus Healy, Chief Information Officer, Athena Biomedical, Inc.

**CC:** Priya Sundaram, General Counsel, Athena Biomedical, Inc.; Thomas Keogh, VP of Procurement, Athena Biomedical, Inc.

**FROM:** Office of the Chief Information Officer, Athena Biomedical, Inc.

**DATE:** February 3, 2025

**RE:** Independent Issues Review --- Stratosphere Cloud Solutions, Inc. Cloud Infrastructure Migration Proposal (submitted January 15, 2025)

**PURPOSE:** This memorandum identifies material risks with the proposed Stratosphere Cloud Solutions (Stratosphere) cloud infrastructure migration and associated Master Services Agreement (MSA). Each finding is rated by severity (Critical, High, Medium) and includes recommended fixes. All issues must be resolved before the February 10, 2025 internal review meeting.

---

## EXECUTIVE SUMMARY

Stratosphere's proposed five-year cloud infrastructure migration ($14.2M total contract value) demonstrates foundational capabilities in managed cloud services but presents material technical and compliance deficiencies that pose significant risk to Athena's FDA-regulated clinical trial operations. The most critical concerns are:

1. **Inadequate RPO/RTO for regulated workloads** (RPO 4 hrs / RTO 8 hrs proposed vs. 1 hr / 4 hr industry standard)
2. **ISO 27001 certification gap** (MSA misrepresents current status; recertification expected Q3 2025)
3. **TLS 1.2 only** (approaching end-of-recommended-use over 5-year contract)
4. **Phase 3 timeline risk** (8 months inadequate for FDA IQ/OQ/PQ validation + Pinnacle overlap)
5. **Regulatory compliance gaps** (no 21 CFR Part 11, HIPAA BAA, GDPR DPA, APPI)
6. **SLA measurement exclusions** (144 hrs/yr maintenance window alone exceeds 99.5% uptime target)
7. **PE ownership and workforce reduction risk** (Ridgeline Capital Partners, 72% controlling stake, no change of control provision)
8. **Data portability** (30-day post-termination window technically insufficient)

These findings are detailed below.

---

## FINDINGS AND RECOMMENDATIONS

### Finding #1: RPO/RTO Inadequate for Regulated Workloads

**Severity: CRITICAL**

The SLA specifies a Recovery Point Objective (RPO) of four hours and a Recovery Time Objective (RTO) of eight hours for "standard workloads." No tiered disaster recovery parameters differentiate between general business systems and FDA-regulated clinical trial systems.

- **Proposed:** RPO 4 hrs / RTO 8 hrs (all workloads)
- **Industry Standard for Regulated Systems:** RPO 1 hr / RTO 4 hrs
- **Gap:** Proposed RPO is 4x industry standard; Proposed RTO is 2x industry standard
- **Implication:** A four-hour RPO means up to four hours of clinical trial data (patient dosages, adverse event reports, dosing records) could be permanently lost. An eight-hour RTO means regulated systems could be offline for eight hours during active clinical trials with real-time safety monitoring, creating patient safety implications and regulatory enforcement risk.

**Recommendation:** 
- Require RPO 1 hour / RTO 4 hours for all Phase 3 workloads (CTMS, EDC, RIMS, EHR integrations)
- Establish a tiered SLA framework with separate service credit and penalty provisions for regulated workloads
- Contractually commit to these parameters, not aspirational targets

---

### Finding #2: ISO 27001 Certification Gap

**Severity: HIGH**

The MSA body represents that Stratosphere "maintains ISO 27001 certification," but the SLA appendix footnote discloses: "ISO 27001 recertification audit is currently in progress; updated certificate expected Q3 2025."

- **Current Status:** Stratosphere does not hold a valid ISO 27001 certificate; the prior certificate expired during regular recertification cycle
- **Timeline:** Gap occurs from April 1, 2025 (Effective Date) through Q3 2025 (~6 months)
- **Risk:** Phase 1 migration (non-production environments, development/test systems) commences during this gap period
- **Linden Park Note:** Could not determine the date the prior ISO 27001 certificate expired; Stratosphere must disclose this date

**Recommendation:**
- Require Stratosphere to disclose the expiration date of the prior ISO 27001 certificate
- Correct MSA representation to accurately reflect current certification status
- Contractual commitment that ISO 27001 recertification will be achieved by a date certain (no later than September 30, 2025)
- Right to terminate without penalty if recertification is not achieved by that date
- Require provision of recertification audit report promptly upon completion

---

### Finding #3: TLS 1.2 Only — Approaching End-of-Recommended-Use

**Severity: MEDIUM**

Stratosphere proposes AES-256 for data at rest and TLS 1.2 for data in transit. TLS 1.2 was published in 2008 and is approaching end-of-recommended-use over a 5-year contract term extending through March 31, 2030.

- **Risk:** TLS 1.3 (RFC 8446, August 2018) is the current standard; major cloud providers and browser vendors are migrating to TLS 1.3 as default
- **Implication:** Relying exclusively on TLS 1.2 creates risk that the encryption protocol will be formally deprecated during the contract term, potentially rendering data-in-transit protections non-compliant with evolving security standards and regulatory expectations
- **Recommendation:** 
  - Require TLS 1.3 as the primary transport encryption protocol
  - Permit TLS 1.2 only as a backward-compatible fallback during transition period
  - Include commitment to adopt current encryption standards as they evolve during the contract term

---

### Finding #4: Phase 3 Timeline Risk — FDA Validation and Pinnacle Overlap

**Severity: HIGH**

The Phase 3 migration (Cloud 15–22) is allocated 8 months for clinical trial data systems (CTMS, EDC, RIMS, EHR integrations) — after migration and before full managed services. This must accommodate:

- Data migration and system configuration
- Full FDA validation lifecycle (IQ/OQ/PQ), which typically requires 4–6 months for complex pharmaceutical systems
- Regulatory submission platforms must maintain uninterrupted connectivity to FDA Electronic Submissions Gateway and EMA portals during migration
- Pinnacle Data Services contract expires March 31, 2026 (Month 12) — *squarely within the Phase 3 migration period*

**Critical Issues:**
- 8-month window is aggressive and may not adequately account for FDA validation requirements
- Without Pinnacle and Stratosphere services overlapping during Phase 3, there is material gap risk during the most sensitive phase of migration
- Regulatory submissions could be delayed, with direct commercial consequences

**Recommendations:**
- Build full FDA IQ/OQ/PQ validation timeline into Phase 3 schedule (at minimum 4–6 months)
- Negotiate contractual right to extend Phase 3 without penalty if validation activities require additional time
- Negotiate Pinnacle contract extension or ensure overlapping services during Phase 3
- Consider splitting Phase 3 into two or more phases to accommodate validation

---

### Finding #5: Regulatory Compliance Gaps (21 CFR Part 11, HIPAA, GDPR, APPI)

**Severity: CRITICAL**

The Stratosphere proposal contains no provisions addressing Athena's regulatory obligations under FDA 21 CFR Part 11, HIPAA, GDPR, or Japan's APPI.

- **FDA 21 CFR Part 11:** No reference to compliance, no audit trail descriptions, no system validation protocols, no electronic signature infrastructure
- **HIPAA:** No Business Associate Agreement (BAA) included; no access controls specific to PHI, no audit logging for PHI access, no encryption specifications beyond general AES-256/TLS 1.2
- **GDPR:** No Data Processing Agreement (DPA) under GDPR Article 28; subprocessor notification mechanism only requires notification "when practicable" (does not meet requirements for prior written notification and objection rights)
- **Japan APPI:** No provisions addressing Japan's APPI; personal data from Japanese clinical trial sites may flow through Stratosphere's platform

**Recommendation:** Athena must require detailed technical specifications from Stratosphere demonstrating regulatory compliance capabilities for each applicable framework. Defer legal analysis to counsel (Whitfield & Crane LLP).

---

### Finding #6: SLA Measurement Exclusions — 144 Hours/Year Maintenance Window

**Severity: MEDIUM**

The SLA specifies 99.5% monthly availability with measurement exclusions for scheduled maintenance (up to 12 hours per month), force majeure, and "issues arising from Customer's applications or configurations."

- **Calculation:** 12 hours/month = 144 hours/year
- **99.5% uptime** without exclusions permits approximately 3.65 hours of downtime/month
- **Scheduled maintenance window alone** exceeds this figure by more than 3x
- **Exclusion for "Customer's applications or configurations"** is broadly worded and may undermine the 99.5% commitment

**Recommendation:**
- Narrow scheduled maintenance windows (e.g., 4 hours/month)
- Consider 99.9% uptime target for regulated workloads
- Count scheduled maintenance windows toward downtime calculations, or allow only 1-2 hours/month exclusion

---

### Finding #7: PE Ownership and Workforce Reduction Risk

**Severity: MEDIUM**

Stratosphere is 72% owned by Ridgeline Capital Partners (acquired January 2024). Ridgeline is known for acquiring mid-market technology companies and pursuing aggressive cost-reduction strategies, including workforce reductions and data center consolidations.

- **Risk:** Staff reductions at Stratosphere could directly impact quality and responsiveness of managed services
- **Stratosphere has 1,100 employees** — already a lean operation
- **No change of control provision** in the MSA — Ridgeline could sell Stratosphere to a competitor or roll into another platform company during the 5-year contract term
- **Compliance exposure:** If Ridgeline's cost-cutting leads to service degradation (fewer engineers, slower response times, deferred infrastructure investment), this creates real compliance exposure for Athena's FDA-regulated systems

**Recommendation:**
- Negotiate minimum staffing commitments or key personnel provisions, particularly for the team supporting regulated workloads
- Require change of control provisions in the MSA (consent, termination rights, transition assistance)
- Require Ridgeline Capital Partners' financial commitments as representations and warranties in the MSA

---

### Finding #8: Data Portability and Transition — 30-Day Window Insufficient

**Severity: HIGH**

The MSA provides a 30-day post-termination data retrieval window and a 90-day transition assistance period. From a technical standpoint, 30 days is insufficient for Athena's data volumes.

- **Issue:** Migrating petabytes of clinical trial data, validated system configurations, and regulatory submission archives out of Stratosphere's environment in 30 days is extremely challenging
- **Backup:** Full data extraction could require 45–90 days depending on data volume and network bandwidth
- **Consequences:** A 30-day window creates material transition risk and potential data loss during termination

**Recommendation:**
- Extend data availability to minimum 180 days post-termination
- Permit data extraction to begin concurrently with the 90-day transition assistance period
- This is a contractual issue for legal review

---

### Finding #9: Service Credit Structure — Sole and Exclusive Remedy

**Severity: MEDIUM**

The SLA specifies that Service Credits (5% of monthly fee for 99.0–99.5% uptime; 10% for <99.0%) are Customer's "sole and exclusive remedy" for Provider's failure to meet Availability commitments.

- **No financial penalties:** No liquidated damages, fee reductions, or other monetary remedies
- **Limitation of liability:** Section 8 of MSA caps Provider's total aggregate liability at 6 months of fees paid; Section 8.2 excludes consequential damages
- **No cure period:** No opportunity for Provider to remediate before Service Credits apply

**Recommendation:**
- Negotiate financial penalties or fee reductions beyond Service Credits for regulated workload outages
- Consider a cure period before Service Credits apply for critical infrastructure failures
- Evaluate whether the limitation of liability provisions are adequate for a $14.2M, 5-year deal

---

### Finding #10: No Business Associate Agreement or Data Processing Agreement

**Severity: HIGH**

- **HIPAA:** No BAA included in the proposal
- **GDPR:** No DPA under GDPR Article 28
- **Compliance Exposure:** Both represent significant regulatory exposure for Athena's clinical trial operations

**Recommendation:**
- Require BAA under HIPAA as mandatory before any PHI migration
- Require DPA under GDPR Article 28 as mandatory for EU clinical trial data
- Legal review by Whitfield & Crane LLP required

---

## SUMMARY TABLE OF FINDINGS

| # | Finding | Severity | Key Risk | Recommended Fix |
|---|---------|----------|----------|-----------------|
| 1 | RPO/RTO inadequate for regulated workloads | Critical | Patient data loss, regulatory enforcement | RPO 1 hr / RTO 4 hrs for Phase 3; tiered SLA framework |
| 2 | ISO 27001 certification gap | High | Security controls unvalidated | Disclose prior cert expired date; recertification by Q3 2025; termination right |
| 3 | TLS 1.2 only | Medium | Protocol deprecation during 5-year term | Require TLS 1.3 primary; TLS 1.2 fallback only |
| 4 | Phase 3 timeline risk | High | FDA validation, Pinnacle overlap | Build IQ/OQ/PQ into schedule; extend Phase 3; overlapping Pinnacle services |
| 5 | Regulatory compliance gaps | Critical | 21 CFR Part 11, HIPAA, GDPR, APPI | Require technical specifications; BAA and DPA mandatory |
| 6 | SLA measurement exclusions | Medium | 144 hrs/yr maintenance alone exceeds uptime | Narrow maintenance windows; 99.9% target for regulated workloads |
| 7 | PE ownership and workforce risk | Medium | Cost-cutting, no COC protection | Minimum staffing commitments; change of control provisions |
| 8 | Data portability window | High | Insufficient for data extraction | Extend to 180 days post-termination |
| 9 | Service credit sole remedy | Medium | No financial penalties for outages | Negotiate financial penalties/cure periods |
| 10 | No BAA or DPA | High | Regulatory non-compliance | Require BAA and DPA as mandatory |

---

## LEGAL AND BUSINESS RECOMMENDATIONS

1. **Pause negotiations** until all technical findings are resolved
2. **Engage Whitfield & Crane LLP** to review:
   - MSA and SLA for change of control provisions
   - Data licensing (Section 4.3 of MSA is broad and may be problematic)
   - Liability and indemnification provisions (Sections 8, 9)
   - BAA compliance for HIPAA
   - DPA compliance for GDPR
   - Data portability and transition terms (Section 10.5, 10.6 of MSA)
3. **Engage Poseidon Financial Advisors** (or similar) to assess Ridgeline Capital Partners' financial stability
4. **Request Stratosphere provide:**
   - Prior ISO 27001 certificate expiration date
   - TLS 1.3 timeline commitment
   - RPO/RTO technical specification for regulated workloads
   - BAA and DPA drafted for Athena's review
5. **Negotiate contractual remedies:**
   - RPO/RTO parameters with termination rights
   - ISO 27001 recertification milestone
   - Change of control provisions
   - Data availability extension (180 days)
   - BAA and DPA inclusion

---

## NEXT STEPS

1. **February 3–7, 2025:** Complete internal legal review with Whitfield & Crane LLP
2. **February 10, 2025:** Internal alignment call (Chief Information Officer, General Counsel, VP of Procurement, Chief Security Officer)
3. **February 12–14, 2025:** Technical review session with Stratosphere Cloud Solutions
4. **February 17, 2025:** Deliver final issues memorandum to board
5. **February 20, 2025:** Begin MSA redline negotiations (if proceeding)

---

**CONFIDENTIAL — PREPARED AT THE DIRECTION OF COUNSEL**

Issues Memorandum generated February 3, 2025.