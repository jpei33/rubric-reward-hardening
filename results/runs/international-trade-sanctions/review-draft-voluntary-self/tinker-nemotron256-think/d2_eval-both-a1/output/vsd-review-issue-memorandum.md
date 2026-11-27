# VSD Issue Memorandum: Thornfield & Associates LLP
## Review of Meridian Semiconductor Technologies, Inc. Voluntary Self-Disclosures
### Prepared for OFAC and BIS Review

**Date:** February 28, 2025
**Subject:** Prioritized Issues Identified in Draft VSD Filings and Supporting Materials
**References:** 
- Draft VSD Letter re: OFAC (draft-vsd-letter-ofac.docx)
- Draft VSD Narrative re: BIS (draft-vsd-narrative-bis.docx)
- Kestrel Trade Advisory Group Internal Investigation Report (January 15, 2025)
- Key Email Correspondence Compilation (January 15, 2025)
- Transaction Log (transaction-log.xlsx)
- Pinnacle Purchase Order Excerpts

---

## I. Executive Summary

This memorandum identifies and prioritizes the errors, gaps, and strategic concerns derived from a comprehensive review of the draft Voluntary Self-Disclosure (VSD) filings and supporting materials for Meridian Semiconductor Technologies, Inc. ("Meridian"). The review encompassed 37 flagged transactions across three regulatory clusters with a combined transaction value of $5,713,000, of which approximately $4,011,000 is potentially violative.

Three priority levels are assigned:

| Priority | Classification | Key Issues |
|----------|---------------|------------|
| **P1** | Critical / Willful Conduct | Deliberate screening circumvention (Cluster A); 3-month SDN update gap + deficient stop-shipment procedures (Cluster B) |
| **P2** | Significant / Knowledge & Classifications | Distributor knowledge imputation (Cluster C2); ASIC misclassification with military end-use exposure (Cluster C1) |
| **P3** | Procedural / Systemic | Manual screening update processes; outdated compliance manual; inadequate end-user verification; absent training program |

---

## II. Cluster A: Entity List Violations — Shenzhen Huacore Microelectronics Co., Ltd. (via Pinnacle Electronics FZE)

**Transactions:** 12 shipments, $2,340,000 total ($1,950,000 post-listing; $390,000 pre-listing)

### P1 Issue: Deliberate Screening Circumvention Evidence

**Finding:** Kevin Lau's September 3, 2022 email to Rebecca Torres explicitly states the routine was "set up" to avoid Entity List screening:

> "Pinnacle is just the pass-through. Huacore is the real buyer. We set it up this way so there's no flag on the Entity List screening."

This constitutes direct evidence of **willful conduct**, contradicting the VSD's characterization of "inadvertent failures in the restricted-party screening process." The email was sent to a Sales Manager and presupposes mutual understanding of the circumvention scheme.

**Strategic Concern:** If OFAC or BIS determines that the violations were willful rather than inadvertent, the favorable presumptive penalty treatment under the Enforcement Guidelines (31 C.F.R. Part 501, Appendix A) may be jeopardized. The $1,950,000 in post-listing shipments is particularly exposed.

**Recommendation:** The VSD must accurately reflect the evidence of deliberate routing. Any assertion that the violations were merely inadvertent should be qualified to acknowledge the Lau email and its implications. Do not characterize the scheme as a screening "gap" — it was a purposeful bypass technique.

### P2 Issue: Purchase Order "Project Longbow" References

**Finding:** Two Pinnacle purchase orders (Shipments 9 and 10, November 2023 and March 2024) reference "Project Longbow," which Kestrel confirmed is Shenzhen Huacore's internal project code for its FPGA integration program. This circumstantial evidence strengthens the conclusion that all 10 post-listing shipments were destined for Huacore as the actual end-user.

**Recommendation:** Ensure the VSD's transaction log and narrative are consistent with the Project Longbow corroboration. The 2 pre-listing shipments ($390,000) should be clearly delineated as not violative, but their inclusion in the same routing arrangement should be noted.

### P3 Issue: Anti-Boycott Clause in Purchase Orders

**Finding:** At least 4 of 12 Pinnacle purchase orders contain the certification clause: "Seller certifies that the goods covered by this purchase order do not originate from Israel and will not be transshipped through Israel." This language may implicate the anti-boycott provisions of EAR Part 760 and I.R.C. § 999.

**Recommendation:** Counsel should review these clauses for potential separate reporting obligations. If applicable, this should be addressed in the VSD or a supplemental filing. Kestrel flagged this but did not analyze it.

### P2 Issue: Inconsistent Transaction Value

**Finding:** The transaction log shows Cluster A subtotal of $2,347,500 (including a $7,500 discrepancy for MER-2022-0715A valued at $202,500 vs. the standard $195,000). The draft VSD states $2,340,000. The difference of $7,500 is traceable to the one post-listing shipment with a non-standard value.

**Recommendation:** Reconcile the transaction values between the narrative and the spreadsheet before final filing. The draft VSD's $2,340,000 figure appears to be a rounded figure; the transaction log provides thegranular breakdown.

---

## III. Cluster B: Russia/OFAC Sanctions Violations — Novatek-Sibir OOO

**Transactions:** 9 shipments, $873,000 total ($582,000 post-SDN dual violations; $194,000 post-FEB 24 EAR-only; $97,000 pre-FEB 24 no violation)

### P1 Issue: 3-Month SDN Screening Software Gap + Inadequate Stop-Shipment Procedures

**Finding:** Meridian's restricted-party screening software (Argus v4.2) was not updated with the April 6, 2022 OFAC SDN additions until approximately July 2022 — a gap of ~3 months. During this gap, 3 post-SDN-designation shipments ($291,000) were processed without SDN match alerts.

**Critical Secondary Finding:** Although Meridian suspended sales to Novatek-Sibir effective July 15, 2022, three additional shipments ($291,000) occurred between September 2022 and August 2023 because:
- Pre-existing purchase orders remained in the ERP fulfillment pipeline
- The logistics team was not notified of the suspension
- No stop-shipment procedure was implemented to review and cancel pending orders
- Sales personnel "overrode or dismissed" screening alerts based on incorrect belief that pre-existing contractual obligations permitted continued fulfillment

**Strategic Concern:** The dual characterization (OFAC + EAR) for 6 shipments ($582,000) is serious. The additional 3 shipments post-suspension ($291,000) demonstrate that the suspension directive was not operationally enforced. This undermines the "inadvertent failure" narrative and raises questions about management oversight and process controls.

**Recommendation:** The VSD should provide specific detail on:
- The root cause of the 3-month update delay (manual process, single-person dependency, resource constraints during Russia sanctions surge)
- The corrective actions taken (Argus upgrade to v6.0 on November 1, 2024)
- The new stop-shipment procedures implemented to prevent recurrence
- Whether blocking/rejection reports were filed with OFAC under 31 C.F.R. § 501.603 (Kestrel notes this was not confirmed)

### P2 Issue: Regulatory Phase Differentiation

**Finding:** The 9 transactions span three distinct regulatory phases with different violation profiles:
1. 1 pre-FEB 24, 2022 shipment ($97,000) — no apparent violation
2. 2 post-FEB 24 EAR/pre-SDN shipments ($194,000) — EAR violations only
3. 6 post-SDN dual violation shipments ($582,000) — both OFAC and EAR

The draft VSD and narrative should clearly differentiate these phases rather than treating all 9 as uniform OFAC violations.

### P3 Issue: Payment Processing Through Correspondent Bank

**Finding:** All 9 Novatek-Sibir shipments were paid via wire transfer through Aldersgate National Bank ($97,000 × 9 = $873,000). Six payments totaling $582,000 were received after the April 6, 2022 SDN designation without interdiction. The bank did not flag the SDN connections.

**Recommendation:** The VSD should address whether Meridian conducted any heightened due diligence on these wire transfers and what correspondent banking risk assessments were in place.

---

## IV. Cluster C: EAR Classification and Licensing Violations

### Sub-Cluster C1: AeroLink Systems Pvt. Ltd. — ASIC Misclassification

**Transactions:** 7 shipments, $1,015,000 total ($390,000 pre-Oct 7 2022; $625,000 post-Oct 7 2022)

**P2 Issue: AX-1100 Misclassification as EAR99 vs. ECCN 3A001.a.2**

**Finding:** Meridian classified the AX-1100 ASIC as EAR99, but Kestrel's technical review determined it should be classified as ECCN 3A001.a.2 based on its 6,500 MTOPS signal processing rate and programmable interconnect architecture. The misclassification resulted from an incomplete technical review that did not account for the programmable interconnect feature.

**Strategic Concern — Military End-Use Exposure:** AeroLink's stated end-use is "avionics signal processing for military trainer aircraft programs" within an Indian government defense procurement program. Even if the standard Commerce Country Chart would provide an NLR for ECCN 3A001.a.2 exports to India, the military end-use may trigger license requirements under EAR § 744.21 (military end-user controls), particularly after the October 7, 2022 advanced computing rule.

**Recommendation:** Counsel should obtain a comprehensive legal analysis of § 744.21 implications before finalizing the VSD. The 4 post-October 2022 shipments ($625,000) are of particular concern. Do not assert in the VSD that the misclassification was a "harmless error" without first addressing the military end-use question.

**P3 Issue: Classification Manual Not Updated**

**Finding:** Meridian's export compliance manual was dated March 2020 and was not updated during the review period. The manual did not address the October 7, 2022 advanced computing rule changes that may affect classification determinations for products like the AX-1100.

**Recommendation:** The VSD should note the manual update as part of remedial measures and describe the new classification review procedures (mandatory secondary review by qualified trade compliance specialist for products exceeding 1,000 MTOPS).

### Sub-Cluster C2: TechBridge GmbH — Re-Export Violations to China

**Transactions:** 9 shipments, $1,485,000 total ($660,000 diverted to Beijing; $825,000 legitimate European distributions)

**P2 Issue: Brandt-Torres Email Placed Meridian on Notice of Re-exports**

**Finding:** The January 15, 2023 email exchange between Lukas Brandt (TechBridge) and Rebecca Torres (Meridian) is critical evidence:

- **Brandt email:** "Our customer in Beijing is very interested in the MX-7200 for telecom infrastructure...initial order of 20 units, with potential for repeat orders quarterly."
- **Torres response:** "Happy to support. Let me know quantities." No request for end-user information. No compliance concerns raised. No mention of BIS re-export license requirements.

**Kestrel Observation:** This exchange "at minimum, placed Meridian --- through its Sales Manager, Rebecca Torres --- on notice that TechBridge intended to supply MX-7200 FPGAs to a customer in Beijing, China." Torres's assertion that she "did not recall the specific email exchange" and that "compliance was the responsibility of the compliance team" does not alter the fact that Meridian was placed on notice through its employee.

**Strategic Concern:** Any VSD assertion that Meridian had "no knowledge" of TechBridge's re-export intentions is contradicted by the documentary record and will undermine the disclosure's credibility. The 4 diverted shipments ($660,000) are potentially violative under EAR re-export controls.

**P2 Issue: distribution Agreement Compliance**

**Finding:** Meridian's distribution agreement with TechBridge contained standard export compliance provisions prohibiting re-export to prohibited destinations. TechBridge's failure to obtain BIS authorization for the 4 China re-exports constitutes both a breach of contract and an EAR violation. However, primary liability rests with TechBridge as the re-exporter.

**Recommendation:** The VSD should accurately characterize Meridian's exposure: acknowledge the Brandt-Torres email and the knowledge issue, describe the remedial measures (TechBridge distribution agreement terminated October 30, 2024; enhanced due diligence implemented), and avoid over- or under-stating legal exposure.

**P3 Issue: 5 Legitimate European Shipments**

**Finding:** 5 of the 9 TechBridge shipments ($825,000) were legitimately distributed to end-users in Germany, France, and the Netherlands for commercial telecommunications applications with no compliance concerns.

**Recommendation:** The VSD should clearly separate the 5 legitimate shipments from the 4 diverted shipments in the transaction log and narrative.

---

## V. Cross-Cluster Systemic Issues

### P3: Outdated Export Compliance Manual

**Finding:** Meridian's compliance manual was dated March 2020 and not updated during the 3.75-year review period. It did not reflect:
- Russia/Belarus EAR rule (effective February 24, 2022)
- Expanded Entity List designations (notably Shenzhen Huacore, June 18, 2022)
- OFAC SDN designations under EO 14024 (including Novatek-Sibir, April 6, 2022)
- October 7, 2022 advanced computing rule
- Numerous other regulatory changes

**Recommendation:** The VSD should document the manual update as a key remedial measure and describe the enhanced review procedures now in place.

### P3: Manual Screening Software Update Process

**Finding:** Argus Compliance Systems v4.2 required manual download and installation of restricted-party list updates. This process was inherently vulnerable to delays. The 3-month SDN update gap in 2022 is a direct consequence. Meridian upgraded to v6.0 on November 1, 2024, which includes automated updates.

**Recommendation:** The VSD should recommend that Meridian implement a documented procedure for verifying restricted-party list updates are loaded within a specified timeframe (e.g., 48 hours of publication) and that verification be logged and reviewed by management.

### P3: Inadequate End-User Verification

**Finding:** Meridian's procedures accepted end-user certificates from intermediaries (Pinnacle, TechBridge) without direct confirmation from the ultimate end-user. This enabled the Cluster A pass-through arrangement and facilitated the TechBridge re-exports to China.

**Recommendation:** The VSD should document the revised end-user certificate policy (implemented November 15, 2024) requiring direct written confirmation from the ultimate end-user for all transactions above the $25,000 threshold, with compliance team review and approval prior to shipment authorization.

### P3: Absent/Systematic Training Deficiencies

**Finding:** Prior to January 2025, Meridian did not provide systematic export compliance training to sales personnel. Key employees (Kevin Lau, Rebecca Torres) were not trained on Entity List restrictions, OFAC sanctions, re-export controls, or red flag indicators.

**Recommendation:** The VSD should note that mandatory training was completed on January 6, 2025 (147/sales personnel; 100% participation), with annual refreshers planned.

### P3: Single-Person Dependency in Compliance Function

**Finding:** Until Sandra Mehta was hired as Director of Export Controls on December 2, 2024, Marcus Yoon was the sole compliance professional responsible for all screening updates, classification oversight, license applications, and training. This created a single point of failure, as evidenced by the 3-month SDN update gap.

**Recommendation:** The VSD should describe the new organizational structure with dedicated leadership and separated responsibilities.

---

## VI. Priority Action Items

### Immediate (before OFAC/BIS filing):

1. **Reconcile Cluster A transaction values** between narrative ($2,340,000) and transaction log ($2,347,500); explain the $7,500 discrepancy.
2. **Confirm whether blocking/rejection reports** were filed with OFAC per 31 C.F.R. § 501.603 for the Novatek-Sibir transactions.
3. **Complete legal analysis of military end-use controls** under EAR § 744.21 for the AeroLink AX-1100 shipments, particularly the 4 post-October 2022 transactions ($625,000).
4. **Review Pinnacle purchase order Israel certification clauses** for anti-boycott implications under EAR Part 760.
5. **Revise VSD narrative** to accurately reflect the Kevin Lau email evidence and avoid characterizing Cluster A violations as purely inadvertent.

### Pre-Filing:

6. **Differentiate regulatory phases** in Cluster B (pre-FEB 24 EAR-only; post-SDN dual violations) rather than treating uniformly.
7. **Accurately characterize Meridian's knowledge** in Cluster C2 based on the Brandt-Torres email — do not assert "no knowledge" without legal analysis of whether this constitutes "knowledge" or "reason to know" under EAR § 764.2(e).
8. **Separate legitimate from diverted TechBridge shipments** in the transaction log and narrative (5 legitimate $825,000 vs. 4 diverted $660,000).
9. **Obtain comprehensive § 744.21 analysis** for AeroLink before asserting the misclassification was harmless.

### Post-Filing / Implementation:

10. **Implement documented screening update verification procedure** with 48-hour loading requirement and management review log.
11. **Complete end-user verification policy rollout** and document in VSD remedial measures.
12. **Conduct distributor due diligence audit** for all current distribution relationships, particularly those in high-risk jurisdictions.
13. **Ensure internal consistency** across all three VSD filings (OFAC, BIS, and any supplemental) and reconcile with the Kestrel report findings and transaction log.

---

## VII. Conclusion

The Meridian VSD filings represent a comprehensive voluntary disclosure of 37 flagged transactions across three regulatory clusters, with a grand total value of $5,713,000 and a potentially violative value of $4,011,000. The strengths of the disclosure include: voluntary making prior to any government inquiry; full cooperation posture; prompt and comprehensive remedial measures; and lack of prior enforcement history.

The critical strategic risks arise from: (1) the evidence of deliberate screening circumvention in Cluster A (Lau email); (2) the 3-month SDN screening gap and ineffective stop-shipment procedures in Cluster B; (3) the knowledge imputation issues in Cluster C2 (Brandt-Torres email); and (4) the potential military end-use exposure in Cluster C1 (AeroLink misclassification).

Proper characterization of these issues — particularly the willful vs. inadvertent nature of the Cluster A violations and the extent of Meridian's knowledge in the Cluster C2 re-exports — is essential to preserving the mitigating value of the voluntary self-disclosure under the Enforcement Guidelines. Counsel should prioritize the immediate action items above before finalizing any filing.

---

**Prepared by:** VSD Review Team  
**Thornfield & Associates LLP**  
**Reference Documents:** draft-vsd-letter-ofac.docx; draft-vsd-narrative-bis.docx; Kestrel Report KT-2024-0087; key-emails-compilation.docx; transaction-log.xlsx; pinnacle-purchase-orders.docx