# NDA Deviation Analysis Report

**Prepared by:** Verdant Health Systems, Inc. — Office of the General Counsel
**Date:** November 2024
**Reference Template:** Verdant Mutual Non-Disclosure Agreement (January 2024 Drafted by Calloway Hart LLP)
**Reference Playbook:** NDA Deviation Triage Guide (Version 1.0, January 2024)

---

## Executive Summary

This report presents a tiered deviation analysis of three counterparty-redlined NDAs against the Verdant standard mutual NDA template, evaluated under the terms and authority levels defined in the NDA Deviation Triage Playbook (Version 1.0). Three counterparty NDAs were reviewed:

1. **Northgate Consulting Group, S.A.** (Swiss société anonyme) — Redlined October 7, 2024
2. **CedarBranch Medical Devices, Inc.** (California corporation) — Redlined October 4, 2024
3. **Lumenfield Analytics, LLC** (Virginia limited liability company) — Redlined October 2, 2024

Each was assessed clause-by-clause against the Verdant template using the playbook's three-tier system:

- **Tier 1 — Auto-Accept:** Immaterial, market-standard, or within pre-approved tolerances. May be accepted by any commercial contracts attorney without escalation.
- **Tier 2 — Negotiate:** Outside standard terms but within acceptable risk parameters if conditions are met. Requires Associate GC approval with documentation.
- **Tier 3 — Escalate:** Material legal or business risk, outside Associate GC delegated authority, or novel provisions. Requires General Counsel sign-off.

**Key Findings:**

| Counterparty | Tier 1 Auto-Accept | Tier 2 Negotiate | Tier 3 Escalate |
|---|---|---|---|
| **Northgate** | 2 modifications | 1 modification | 5 modifications |
| **CedarBranch** | 1 modification | 2 modifications | 5 modifications |
| **Lumenfield** | 2 modifications | 1 modification | 4 modifications |

**Compounding Risk:** All three counterparties have multiple deviations that, individually and in combination, materially weaken confidentiality protections, expand permissible disclosures, reduce obligations, or alter regulatory compliance requirements. Where compounding risk was identified, the combined effect exceeds the risk of any single deviation and warrants Tier 3 escalation.

---

## 1. Northgate Consulting Group, S.A. (Switzerland)

**Total Deviations:** 8 | **Tier 1:** 2 | **Tier 2:** 1 | **Tier 3:** 5

### Tier 1 — Auto-Accept

| # | Deviation | Rationale |
|---|---|---|
| T1-1 | **Minor formatting and organization changes:** Reorganization of template sections, renumbering, and addition of a Table of Contents. | No alteration of substantive meaning, rights, or obligations. Minor formatting changes fall within Tier 1 by default. |
| T1-2 | **Addition of "No Publicity" clause (Section 19):** Prohibition on public announcements regarding the Agreement, discussions, or Purpose without prior written consent, except as required by law. | Does not weaken core confidentiality or data-handling obligations. Classified as a minor additive change per Tier 1, Section 4, item 1. |

### Tier 2 — Negotiate (Associate GC Approval with Documentation)

| # | Deviation | Parameters/Conditions | Rationale |
|---|---|---|---|
| T2-1 | **Change of governing law to Switzerland:** Replaces the template's Delaware governing law with Swiss law. | Associate GC must assess whether Swiss public policy could render the non-solicitation provision unenforceable, and if so, note the risk and consider whether additional protective language is needed. | Governing law changes to the counterparty's home state are Tier 2 by default. The playbook's California-condition analysis is adapted for Swiss law principles. |

### Tier 3 — Escalate (General Counsel Sign-Off Required)

| # | Deviation | Risk Assessment | Recommendation |
|---|---|---|---|
| T3-1 | **Indemnification obligation added (Section 11):** "Each Party shall indemnify, defend, and hold harmless the other Party... from and against any and all claims, demands, actions, suits, proceedings, damages, losses, liabilities, costs, and expenses (including reasonable attorneys' fees and court costs) arising out of, resulting from, or relating to any breach of this Agreement by the Indemnifying Party or its Representatives." | **High.** Indemnification is not appropriate in a mutual NDA and creates open-ended liability exposure. This is a fundamental term belonging in the underlying commercial agreement, not the confidentiality agreement. | **Reject.** Indemnification obligations must be removed. If the counterparty insists, this must be moved to the primary transaction agreement with clear carve-outs. |
| T3-2 | **One-way non-solicitation:** Non-solicitation covenant applies only to Verdant restraining solicitation of Northgate employees, not vice versa. The template provides for a mutual 18-month non-solicitation. | **High.** Any unilateral (non-mutual) modifications to core obligations must be escalated. Core obligations include confidentiality, non-solicitation, return/destruction, and remedies. The mutuality of obligations is a fundamental design principle of the Verdant template. | **Reject.** Non-solicitation must remain mutual. If Northgate resists mutuality, this must be a deal-breaker or negotiated as a separate employment agreement provision. |
| T3-3 | **Data residency replaced with GDPR/FADP reference:** "Each Party shall store and process Confidential Information in accordance with applicable data protection laws, including but not limited to the EU General Data Protection Regulation (Regulation (EU) 2016/679) (GDPR) and the Swiss Federal Act on Data Protection (FADP)." Replaces the template's mandatory U.S. data residency requirement. | **High.** Does not constitute an "appropriate safeguard" as defined in the playbook. Simply referencing GDPR/FADP without Standard Contractual Clauses (SCCs), a Data Processing Agreement (DPA), and GC review of the foreign data protection regime fails the playbook's Tier 3 criteria for adequate cross-border protection. | **Renegotiate.** If data processing outside the U.S. is required, the parties must negotiate SCCs, a DPA, and explicit GC approval of the foreign data protection regime. Alternatively, restrict data processing to the United States. |
| T3-4 | **HIPAA BAA limited to PHI processed within U.S. territorial jurisdiction:** BAA obligation triggered only to the extent the Receiving Party processes PHI within the territorial jurisdiction of the United States. | **High.** Weakening the HIPAA/BAA trigger by adding territorial carve-outs is expressly Tier 3 under the playbook. HIPAA compliance is a non-negotiable regulatory obligation for Verdant, and geographic limitations effectively exempt offshore PHI processing from BAA requirements. | **Reject.** The BAA trigger must be unconditional with respect to PHI exchange. If the counterparty processes PHI abroad, a DPA and SCCs are required in addition to the BAA. |
| T3-5 | **Section 20 — Relationship of the Parties as independent contractors:** Explicit affirmation that the Parties are independent contractors, with no partnership, joint venture, agency, employment, or fiduciary relationship. | **Medium.** This is consistent with the template's implicit posture but makes it explicit. No significant alteration of rights or obligations. | **Accept with documentation.** Log in contract management system. No substantive change, but document for completeness. |

### Northgate — Compounding Risk Analysis

**High compounding risk identified** among T3-2, T3-3, and T3-4: The one-way non-solicitation (T3-2) benefits Northgate exclusively; the data residency replacement (T3-3) and BAA territorial limitation (T3-4) together allow Confidential Information — potentially including PHI — to be processed outside the United States with no BAA requirement and no U.S. data residency safeguards. The combination of these deviations creates a materially greater risk than any individual deviation. Per the playbook's decision tree Step 6, this compounding interaction must be explicitly flagged and escalated to Tier 3.

**Recommendation:** Do not execute as redlined. Return with counterproposals restoring mutual non-solicitation, U.S. data residency, unconditional BAA trigger, and Swiss governing law with enforceability assessment.

---

## 2. CedarBranch Medical Devices, Inc. (California)

**Total Deviations:** 8 | **Tier 1:** 1 | **Tier 2:** 2 | **Tier 3:** 5

### Tier 1 — Auto-Accept

| # | Deviation | Rationale |
|---|---|---|
| T1-1 | **Addition of "Feedback" provision (Section 19):** Clarifies treatment of suggestions and feedback outside the scope of Confidential Information. | Minor wording change that does not alter substantive meaning, rights, or obligations. Falls within Tier 1, Section 4, item 1. |

### Tier 2 — Negotiate (Associate GC Approval with Documentation)

| # | Deviation | Parameters/Conditions | Rationale |
|---|---|---|---|
| T2-1 | **Change of governing law to California:** Replaces Delaware governing law with California law. | Associate GC must assess whether California's public policy against non-compete and non-solicitation restrictions could render the non-solicitation provision unenforceable, and if so, note the risk and consider whether additional protective language is needed. | The playbook's Tier 2 category for changing governing law to the counterparty's home state applies. The Associate GC must evaluate California-specific enforceability risks. |
| T2-2 | **Expansion of permitted disclosures to include strategic partners and potential acquirers:** Section 4.2 adds disclosure to "strategic partners and potential acquirers in connection with due diligence for a potential transaction," subject to customary confidentiality agreements. | Expansion limited to strategic partners and potential acquirers. Expansion to investors, lenders, or other third-party categories is not within Tier 2 authority and must be escalated to Tier 3. Rationale: Many counterparties use strategic partners operationally; the key safeguard is the flow-down confidentiality obligation. | The playbook explicitly states that expansion beyond affiliates, contractors, and subcontractors to strategic partners/potential acquirers is Tier 3. This deviation is Tier 2 only because it is limited to the specified categories with flow-down obligations. |

### Tier 3 — Escalate (General Counsel Sign-Off Required)

| # | Deviation | Risk Assessment | Recommendation |
|---|---|---|---|
| T3-1 | **Survival period reduced from 3 years to 18 months:** "The confidentiality obligations set forth in this Agreement shall survive the expiration or termination of this Agreement for a period of eighteen (18) months from the date of disclosure of the applicable Confidential Information." | **High.** This is a hard Tier 3 threshold. The playbook establishes 24 months as the minimum adequate floor (Tier 2: "Shortening the survival period to no less than two years... Any survival period below twenty-four months must be escalated to Tier 3"). At 18 months, the survival period falls below the minimum protection required for healthcare data and trade secrets in typical NDA-governed discussions. | **Reject.** The survival period must be restored to at least 24 months. If the counterparty insists on 18 months, this must be escalated to General Counsel and likely walked away from. |
| T3-2 | **Dispute resolution changed from Delaware Court of Chancery to AAA arbitration in San Francisco:** "Any dispute... shall be finally resolved by binding arbitration administered by the American Arbitration Association (AAA) under its Commercial Arbitration Rules then in effect. The arbitration shall be conducted by a single arbitrator mutually selected by the Parties." | **High.** Arbitration may limit Verdant's ability to obtain emergency injunctive relief and eliminates appellate review, both of which are important safeguards given the nature of the information at stake. The playbook's Tier 3 category expressly addresses this: "Changing dispute resolution to arbitration (from the standard Delaware Court of Chancery or U.S. District Court for the District of Delaware)." | **Reject.** Litigation in the Delaware Court of Chancery (or U.S. District Court) must be restored. If the counterparty insists on arbitration, this must be escalated to General Counsel with a strong presumption against acceptance. |
| T3-3 | **Injunctive relief modified to require showing of irreparable harm and inadequacy of monetary damages:** Section 7.1 adds requirements that the seeking party demonstrate irreparable harm and the inadequacy of monetary damages, departing from the template's "without the necessity of proving actual damages or posting any bond or other security." | **High.** The injunctive relief provision is a critical enforcement mechanism, especially for PHI and PII breaches where damages may be difficult to quantify promptly. Adding requirements to prove irreparable harm or post a bond as a condition to obtaining injunctive relief is "materially weakening" per the playbook's Tier 3 criteria. | **Reject.** The injunctive relief provision must remain as in the template — without the burden of proving irreparable harm or posting a bond. This is a non-negotiable enforcement mechanism. |
| T3-4 | **Limitation of liability added:** "$500,000 aggregate cap and consequential damages exclusion." Notwithstanding anything to the contrary, the Disclosing Party's aggregate liability shall not exceed $500,000, and neither party shall be liable for indirect, incidental, consequential, or punitive damages. | **High.** While not explicitly listed in the playbook's tiers, this provision substantially limits the Disclosing Party's remedies. Given the healthcare data context and the playbook's emphasis on protecting Verdant's interests, adding a monetary cap and excluding consequential damages materially changes the risk profile. By the playbook's default escalation rule, any deviation not explicitly in Tier 1 or Tier 2 defaults to Tier 3. | **Reject.** The limitation of liability provision as in the template (no cap, no consequential damages exclusion) must be restored. If the counterparty insists, escalate to General Counsel. |
| T3-5 | **Non-solicitation reduced from 18 months to 6 months:** "During the Term and for a period of six (6) months following the expiration or termination of this Agreement, neither Party shall... solicit, recruit, hire, or attempt to solicit, recruit, or hire any employee, contractor, or consultant of the other Party who was involved in discussions or activities related to the Purpose." | **High.** The playbook establishes 12 months as the Tier 1 floor for non-solicitation reductions: "Narrowing the non-solicitation period to twelve months (from the standard eighteen months)... NOTE: Reductions below twelve months are not Tier 1 and must be analyzed under Tier 2 or Tier 3." There is no Tier 2 category for duration below 12 months; by the default escalation rule, 6 months is Tier 3. | **Reject.** The non-solicitation period must be restored to at least 12 months. If the counterparty insists on 6 months, escalate to General Counsel. |

### CedarBranch — Compounding Risk Analysis

** Moderate compounding risk identified** among T3-1 (18-month survival), T3-2 (arbitration), T3-3 (weakened injunctive relief), and T3-4 (liability cap). These deviations collectively significantly reduce Verdant's enforcement and recovery rights across the duration of obligations, dispute resolution, and remedy availability. However, each individual deviation, standing alone, is already classified as Tier 3 with a "Reject" recommendation, so the compounding effect does not change the ultimate disposition but does underscore the counterparty's aggressive positioning.

**Tier 1-2 interaction note:** The Feedback provision (T1-1) and the governing law change (T2-1) do not meaningfully interact with the Tier 3 deviations to create additional risk beyond the sum of their individual effects.

**Recommendation:** Do not execute as redlined. Return with counterproposals restoring the 3-year survival period, Delaware Court of Chancery dispute resolution, unmodified injunctive relief, no liability cap, and 18-month non-solicitation. Governing law may remain California if Associate GC confirms enforceability, but all other Tier 3 deviations must be removed.

---

## 3. Lumenfield Analytics, LLC (Virginia)

**Total Deviations:** 7 | **Tier 1:** 2 | **Tier 2:** 1 | **Tier 3:** 4

### Tier 1 — Auto-Accept

| # | Deviation | Rationale |
|---|---|---|
| T1-1 | **Extension of the information exchange term from 2 years to 3 years:** "This Agreement shall commence on the Effective Date and shall continue for a period of three (3) years thereafter (the 'Term')." | The playbook's Tier 1, Section 4, item 2 explicitly covers: "Extension of the information exchange term up to three years (from the standard two years). Rationale: A longer exchange window is commercially reasonable and does not increase risk, because the survival period independently governs the duration of confidentiality obligations after the date of each disclosure." | 
| T1-2 | **Modification of attorneys' fees provision to "reasonable and documented attorneys' fees":** Changes the fee-shifting language from "attorneys' fees" to "reasonable and documented attorneys' fees." | The playbook's Tier 1, Section 4, item 5: "Adding the word 'reasonable' as a qualifier to the attorneys' fees provision (e.g., changing 'attorneys' fees' to 'reasonable attorneys' fees'). Rationale: 'Reasonable' is the prevailing standard in most jurisdictions and does not materially reduce recovery rights." Adding "documented" is consistent with this principle — it requires substantiation of fee claims, which ought to occur regardless of contractual language. |

### Tier 2 — Negotiate (Associate GC Approval with Documentation)

| # | Deviation | Parameters/Conditions | Rationale |
|---|---|---|---|
| T2-1 | **Expansion of permitted disclosures to include independent contractors and subcontractors:** Section 4 adds "independent contractors and subcontractors engaged by the Receiving Party" to the list of permitted recipients, provided they are bound by written confidentiality obligations at least as restrictive as those in the NDA. | Expansion limited to independent contractors and subcontractors with flow-down confidentiality obligations. Expansion to strategic partners, potential acquirers, investors, lenders, or other third-party categories is not within Tier 2 authority and must be escalated to Tier 3. Rationale: Many counterparties use contractors operationally; the key safeguard is the flow-down obligation. | The playbook's Tier 2, item 2 explicitly covers this category. Since the Lumenfield deviation is limited to independent contractors and subcontractors (unlike CedarBranch's strategic partners/acquirers expansion, which is Tier 3), it qualifies as Tier 2. |

### Tier 3 — Escalate (General Counsel Sign-Off Required)

| # | Deviation | Risk Assessment | Recommendation |
|---|---|---|---|
| T3-1 | **Added exclusion for de-identified data per HIPAA Safe Harbor method:** "Notwithstanding the foregoing, Confidential Information shall not include any data, datasets, or information that has been de-identified in accordance with the HIPAA Safe Harbor method (45 CFR § 164.514(b))." | **High.** The playbook's Special Considerations section explicitly states: "Even data that has been de-identified under the HIPAA Safe Harbor method (45 CFR § 164.514(b)) retains significant commercial value and, if combined with other datasets or subjected to advanced analytical techniques, could pose re-identification risks. Any counterparty redline that carves out de-identified data from the Confidential Information definition must be treated as a Tier 3 deviation under Section 6, item 1, particularly where the commercial purpose of the relationship involves the sharing of de-identified patient datasets or analytics derived from such data." This deviation carves out a significant category of information from the Confidential Information definition. | **Reject.** The de-identified data carve-out must be removed from the Confidential Information definition. De-identified data retains commercial value and re-identification risk; carving it out weakens confidentiality protections below what is acceptable for a healthcare technology company. |
| T3-2 | **Non-solicitation provision deleted in its entirety:** The entire non-solicitation covenant is removed from the Agreement. | **High.** The playbook's Tier 3, item 8: "Deleting the non-solicitation provision entirely. Rationale: Non-solicitation protects Verdant's workforce during and after sensitive discussions involving key personnel." This is a core obligation of the mutual NDA, and its deletion materially weakens Verdant's protections. | **Reject.** The non-solicitation provision must be restored. If the counterparty insists on deletion, this must be escalated to General Counsel and is likely a deal-breaker. |
| T3-3 | **New Residual Knowledge clause (Section 11):** "Nothing in this Agreement shall restrict either Party's use of Residual Knowledge. 'Residual Knowledge' means any information retained in the unaided memory of a person who has had access to Confidential Information, without intentional memorization or reference to written records. Each Party acknowledges that the other Party's personnel may work on projects that are similar to or related to the Purpose, and nothing in this Agreement shall restrict such activities, provided that such personnel do not refer to or use Confidential Information in tangible form." | **High.** The playbook's Special Considerations and Tier 2 guidelines state that a residual knowledge clause must include, at minimum: (a) exclusion of trade secrets and information subject to specific statutory protections, including PHI and PII; (b) a time limitation on the residual knowledge right; and/or (c) a restriction ensuring the clause applies only to incidental, unaided memory and not to intentional memorization or systematic extraction. The Lumenfield clause lacks explicit exclusions for PHI/PII and does not include a time limitation. It falls short of the minimum required limitations and must be escalated to Tier 3. | **Reject.** The Residual Knowledge clause must be rewritten to include the minimum required limitations: (a) explicit exclusion of PHI, PII, and trade secrets; (b) a defined time limitation (e.g., 2-3 years); and/or (c) explicit restriction to incidental, unaided memory only. Without these limitations, the clause is unacceptable. |
| T3-4 | **Added archival copy retention right for legal compliance and audit purposes:** "Notwithstanding the foregoing, the Receiving Party may retain one (1) archival copy of Confidential Information solely for legal compliance and audit purposes, subject to the ongoing confidentiality obligations set forth in this Agreement." | **Medium-High.** While the playbook's Tier 2, item 4 allows extending the return/destruction deadline to 30 business days, an archival copy right allows indefinite retention of copies for compliance/audit purposes, which modifies the return/destruction obligation in a way not explicitly addressed by Tier 1 or Tier 2. By the playbook's default escalation rule, this defaults to Tier 3. However, the stated purpose (legal compliance and audit) is a legitimate concern, and the archival copies are subject to ongoing confidentiality obligations. | **Renegotiate with conditions.** If the counterparty requires an archival copy right, it should be accepted subject to strict conditions: (a) archival copies retained solely for legal compliance and audit purposes; (b) such copies remain subject to all confidentiality obligations of the NDA indefinitely; (c) archival copies are kept in secure storage with access limited to personnel who need to know; (d) the Receiving Party provides annual certification of the existence and security of archival copies. Without these conditions, reject and escalate to General Counsel. |

### Lumenfield — Compounding Risk Analysis

** Significant compounding risk identified** among T3-1 (de-identified data exclusion), T3-2 (non-solicitation deletion), and T3-3 (Residual Knowledge clause). These three deviations, individually and in combination, effectively hollow out the confidentiality framework:

- The de-identified data exclusion (T3-1) removes a significant category from Confidential Information's scope.
- The non-solicitation deletion (T3-2) removes workforce protection.
- The Residual Knowledge clause (T3-3) allows use of information retained in unaided memory without time or PHI/PII limitations.

Together, these three deviations could permit the counterparty to: (a) use or share de-identified data freely; (b) solicit away key personnel without restriction; and (c) retain and use information from unaided memory indefinitely. The compounding effect is greater than the sum of individual risks. Per the playbook's decision tree Step 6, this must be explicitly flagged and the combined effect escalated to Tier 3.

Additionally, T3-4 (archival copy right) compounds with T3-1 (de-identified data exclusion) in that Confidential Information — including potentially de-identified data — may be retained in archival copies outside the primary confidentiality framework, further eroding protections.

**Recommendation:** Do not execute as redlined. Return with counterproposals restoring the non-solicitation provision, revising the Residual Knowledge clause to include minimum required limitations (PHI/PII exclusions, time limitation, unaided memory restriction), and removing the de-identified data carve-out from the Confidential Information definition. The archival copy right may be negotiated with the conditions outlined above.

---

## 4. Cross-Counterparty Synthesis and Themes

### 4.1. Most Frequently Escalated Provisions (Tier 3)

| Provision | Northgate | CedarBranch | Lumenfield | Total |
|---|---|---|---|---|
| Indemnification | X | — | — | 1 |
| Survival period below 24 months | — | X | — | 1 |
| Non-solicitation deletion/reduction | X (one-way) | X (6 mo) | X (deleted) | 3 |
| Governing law change | X (Switzerland) | X (California) | — | 2 |
| Dispute resolution change | — | X (arbitration) | — | 1 |
| Injunctive relief weakening | — | X | — | 1 |
| Liability cap/exclusion | — | X | — | 1 |
| De-identified data carve-out | — | — | X | 1 |
| HIPAA/BAA weakening | X | — | — | 1 |
| Residual Knowledge clause without limitations | — | — | X | 1 |

### 4.2. Tier 1 Auto-Accept Patterns

| Pattern | Northgate | CedarBranch | Lumenfield |
|---|---|---|---|
| Term extension to 3 years | — | — | X |
| Minor formatting/wording changes | X | X | — |
| Addition of "reasonable" to attorneys' fees | — | — | X |
| Addition of "Feedback" provision | — | X | — |
| Addition of "No Publicity" clause | X | — | — |

### 4.3. Key Risk Themes

1. **Data governance and cross-border transfers:** All three counterparties propose modifications to data residency or BAA trigger provisions that, individually or in combination, weaken Verdant's ability to ensure HIPAA-compliant handling of PHI and PII. The compounding of data residency changes with BAA territorial limitations is a recurring pattern indicating counterparties may be testing the limits of Verdant's regulatory compliance obligations.

2. **Enforcement mechanism erosion:** Multiple deviations target the NDA's enforcement provisions — injunctive relief, limitation of liability, non-solicitation, and dispute resolution. Taken together, these modifications significantly reduce Verdant's ability to protect its information and personnel in the event of a breach or dispute.

3. **Scope of confidential information expansion:** Expansion of permitted disclosures (to strategic partners, contractors, subcontractors, independent contractors) and carving out categories from the Confidential Information definition (de-identified data) collectively broaden the information ecosystem outside the confidentiality framework.

4. **Mutuality erosion:** Several proposals unilaterally modify obligations that are intended to be mutual (non-solicitation, indemnification), violating the fundamental design principle of the Verdant template as a mutual NDA.

---

## 5. Recommendations and Next Steps

### 5.1. Per-Counterparty Action Items

**Northgate Consulting Group:**
- [ ] **Reject** indemnification obligation (T3-1) — non-negotiable in NDA context.
- [ ] **Reject** one-way non-solicitation (T3-2) — must remain mutual.
- [ ] **Renegotiate** data residency (T3-3) — must restore U.S. residency or negotiate SCCs/DPA.
- [ ] **Reject** BAA territorial limitation (T3-4) — BAA trigger must be unconditional for PHI.
- [ ] **Accept with documentation** No Publicity clause (T1-2) and relationship of parties affirmation (T3-5).
- [ ] **Flag compounding risk** among T3-2, T3-3, T3-4 in final report to General Counsel.

**CedarBranch Medical Devices:**
- [ ] **Reject** survival period reduction to 18 months (T3-1) — must be at least 24 months.
- [ ] **Reject** arbitration clause (T3-2) — restore Delaware Court of Chancery.
- [ ] **Reject** modified injunctive relief (T3-3) — must remain without burden of proving irreparable harm.
- [ ] **Reject** liability cap and consequential damages exclusion (T3-4) — restores template provisions.
- [ ] **Reject** 6-month non-solicitation (T3-5) — restore at least 12 months.
- [ ] **Negotiate** governing law change to California (T2-1) — Associate GC to assess California enforceability.
- [ ] **Negotiate** expansion of permitted disclosures to strategic partners/acquirers (T2-2) — with flow-down confidentiality obligations.

**Lumenfield Analytics:**
- [ ] **Reject** de-identified data carve-out from Confidential Information definition (T3-1) — per playbook Special Considerations, this is a Tier 3 hard floor.
- [ ] **Reject** non-solicitation deletion (T3-2) — core obligation, must be restored.
- [ ] **Revise** Residual Knowledge clause (T3-3) — must include PHI/PII exclusions, time limitation, and unaided memory restriction.
- [ ] **Renegotiate** archival copy right (T3-4) — accept with strict conditions: sole legal compliance/audit purpose, ongoing confidentiality obligations, secure storage, annual certification.
- [ ] **Accept** term extension to 3 years (T1-1) and "reasonable and documented" attorneys' fees (T1-2).
- [ ] **Negotiate** expansion to independent contractors/subcontractors (T2-1) — with flow-down confidentiality obligations.

### 5.2. General Counsel Escalation Items

The following deviations across all three counterparties require General Counsel (Margaret Tsao) review and sign-off before any acceptance or counterproposal communication:

- All Tier 3 deviations where the recommendation is "Reject" (listed above).
- Any deviation that, alone or in combination with others, creates compounding risk exceeding the playbook's Tier 3 thresholds.
- Decisions regarding whether to invest negotiation capital on Tier 2 items given the counterparty's overall aggressiveness (e.g., CedarBranch has 5 Tier 3 deviations alongside 2 Tier 2 items).

### 5.3. Suggested Counterproposal Framework

For each counterparty, the following counterproposal template elements are recommended:

1. **Restore all Tier 3 deviations** to template standard, unless negotiation is explicitly invited.
2. **For Tier 2 items:** Counterpropose with flow-down confidentiality obligations for any expanded disclosure categories, and document Associate GC rationale.
3. **For term/survival modifications:** Counteroffer 3-year exchange term with 3-year survival (Lumenfield/Northgate) or 2-year exchange term with 3-year survival (CedarBranch template standard).
4. **For governing law changes:** Suggest retaining Delaware law with California incorporation as an additional operative provision, or assess California enforceability before agreeing to a governing law change.
5. **For dispute resolution:** Counteroffer restoration of Delaware Court of Chancery jurisdiction, or if arbitration is insisted upon, require: (a) emergency relief carve-out; (b) right to appeal to a court of competent jurisdiction; (c) mutual arbitrator selection; (d) governing law specified as Delaware.

---