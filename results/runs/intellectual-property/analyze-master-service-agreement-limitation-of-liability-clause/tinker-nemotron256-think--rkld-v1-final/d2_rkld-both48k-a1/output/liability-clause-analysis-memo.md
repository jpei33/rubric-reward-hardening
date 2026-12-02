# Liability Clause Analysis Memo

**Date:** April 3, 2025
**To:** Sandra K. Ostrowski, General Counsel, Veridian Health Systems, Inc.
**From:** Marcus D. Avery, Partner, Thornfield & Lyle LLP
**Re:** Negotiation-Ready Analysis of Cascadia Redlined MSA Liability Provisions
**CC:** Priya N. Chatterjee (Healthcare Regulatory), Jonathan Hsu (VP Sales), Karen L. Prescott (Risk Management)
**Confidential - Attorney-Client Privileged / Work Product**

## 1. Executive Summary

This memo provides a comprehensive analysis of the liability provisions in the redlined Master Service Agreement (MSA) between Veridian Health Systems, Inc. (Veridian) and Cascadia Regional Medical Center (Cascadia), dated March 3, 2025. The analysis benchmarks Cascadia's redlined terms against market norms for enterprise healthcare SaaS agreements (based on 40 deals reviewed by Thornfield & Lyle LLP between January and March 2025) and Veridian's standard form MSA, identifying where Cascadia's terms deviate materially from market expectations and proposing specific counter-proposals.

Cascadia's 34 changes to Section 11 (Limitation of Liability) and surrounding provisions create a liability framework that, in aggregate, represents a **significant shift of risk to Veridian** across multiple dimensions. Five of six provisions evaluated received a **High deviation** rating, and the sixth a **Moderate** rating.

## 2. Key Deviation Summary

| Provision | Market Median/Majority | Cascadia Redline | Veridian Standard Form | Deviation Rating |
|-----------|------------------------|-------------------|------------------------|------------------|
| **Vendor Direct Damages Cap** | 1× annual fees, mutual and symmetric (94% of deals) | 2× annual fees or $15M floor (vendor); 1× annual fees (customer); 2.4:1 ratio | 1× annual fees, mutual | HIGH |
| **Consequential Damages Carve-Outs** | Bilateral (92% of deals with carve-outs, 88% bilateral) | Unilateral (customer-only) for data security, HIPAA, willful misconduct/gross negligence | No carve-outs (mutual clean waiver) | HIGH |
| **Super Cap Multiple** | 2× TCV median ($85.2M equivalent) | 3× TCV ($127.8M) | No super cap | HIGH (quantum) |
| **Indemnification vs. Cap** | Subject to some form of cap (80%) | Fully uncapped — excluded from all caps | Subject to general cap | HIGH |
| **Max Annual SLA Credits** | 10% of annual fees; counted against cap (59%) | 15% of annual fees; excluded from cap | 10% of annual fees; counted against cap | MODERATE |
| **Definition of Gross Negligence/Willful Misconduct** | Both defined (61% of deals with carve-outs) | Neither term defined | N/A (no carve-out in standard form) | HIGH |

## 3. Detailed Analysis

### 3.1 Vendor Direct Damages Cap

**Cascadia's Proposed Terms (Section 11.1):**
- Vendor cap: greater of 2× annual fees ($12.4M) or $15M → effective cap of $15M
- Customer cap: 1× annual fees → $6.2M
- Result: 2.4:1 vendor-to-customer cap ratio

**Market Benchmark:**
- 88% of deals used annual fees as the cap metric (35/40)
- Vendor cap multiples: 1× (63%), 1.5× (17%), 2× (14%), >2× (6%)
- Median: 1× annual fees; Mean: ~1.3×
- 94% of deals had mutual and symmetric caps
- Only 2 deals (6%) had asymmetric caps, max 1.5:1

**Risk Assessment:** HIGH DEVIATION. The 2.4:1 vendor-to-customer ratio is not observed in any deal in the dataset. The market overwhelmingly favors symmetry, as both parties bear meaningful contractual risk.

**Veridian Standard Form:** Uses mutual 1× annual fees cap.

**Recommendation:** Reduce the asymmetry to at minimum 1.5:1. Ideally, equalize at 1× annual fees mutual cap.

### 3.2 Consequential Damages Carve-Outs

**Cascadia's Proposed Terms (Section 11.3):**
- Carve-outs for: (i) data security breaches, (ii) HIPAA compliance violations, (iii) willful misconduct or gross negligence
- These carve-outs apply only in Cascadia's favor; no reciprocal carve-outs for Veridian
- This purely unilateral approach was observed in only 3/24 deals (13%) overall

**Market Benchmark:**
- 98% of deals (39/40) include a mutual exclusion of consequential damages
- 24/39 deals (62%) included carve-outs, but 21/24 (88%) applied them bilaterally
- 3/24 deals (13%) featured purely unilateral carve-outs, all involving government entities
- Most common carve-outs: confidentiality/data security (92%), IP infringement (75%), willful misconduct/gross negligence (67%), HIPAA/regulatory breach (58%)

**Risk Assessment:** HIGH DEVIATION from market standard. Unilateral carve-outs create fundamentally one-sided risk allocation.

**Veridian Standard Form:** Mutual clean waiver with no carve-outs.

**Recommendation:** Make carve-outs bilateral. At minimum, include carve-outs for Veridian's breach of confidentiality, unauthorized use of vendor IP, and failure to comply with acceptable use policies.

### 3.3 Super Cap Multiple

**Cascadia's Proposed Terms (Section 11.4):**
- Super cap: 3× total contract value (TCV)
- $127.8M (3× $42.6M TCV)

**Market Benchmark:**
- 45% of deals (18/40) included a super cap
- Super cap multiples: 1× TCV (11%), 1.5× TCV (28%), 2× TCV (39%), 2.5× TCV (11%), ≥3× TCV (11%)
- Median: 2× TCV; Mean: ~1.9× TCV
- Two deals in dataset had 3× TCV or higher

**Risk Assessment:** HIGH DEVIATION on quantum. The 3× TCV multiple significantly exceeds typical insurance coverage profiles and represents approximately 68% of Veridian's annual revenue.

**Veridian Standard Form:** No super cap. Only 1× annual fees cap.

**Recommendation:** Reduce super cap to 2× TCV (market median), aligning with $85.2M. If Cascadia insists on 3× TCV, cap at a fixed dollar amount or align with insurance coverage.

### 3.4 Indemnification vs. Liability Cap

**Cascadia's Proposed Terms (Section 11.5):**
- Indemnification obligations under Section 12 (including IP indemnification and third-party claims) explicitly excluded from all liability caps
- Creates effectively uncapped indemnification exposure

**Market Benchmark:**
- 43% of deals (17/40): indemnification subject to general cap
- 30% of deals (12/40): indemnification subject to super cap (but not general cap)
- 20% of deals (8/40): indemnification fully uncapped from all caps
- 8% of deals (3/40): indemnification subject to separate standalone cap (1×–2× TCV)
- 80% of deals (32/40): indemnification subject to some form of cap

**Risk Assessment:** HIGH DEVIATION. Uncapped indemnification is a minority position (20% of deals). In healthcare IT specifically, patent litigation exposure is elevated (over 150 patent infringement suits filed against EHR vendors in 2023–2024).

**Veridian Standard Form:** Indemnification subject to general cap.

**Recommendation:** Add indemnification back within the super cap (or at minimum, within the general cap).

### 3.5 Maximum Annual SLA Credits

**Cascadia's Proposed Terms (Section 11.6 / Exhibit C):**
- Maximum 15% of annual license fees ($930,000 per year)
- SLA credits excluded from the liability cap

**Market Benchmark:**
- 93% of deals (37/40) include structured SLA credit regime
- Maximum annual SLA credits: 5% or less (11%), 6%–10% (54% — median), 11%–15% (27%), >15% (8%)
- 92% of deals (34/37) designated SLA credits as exclusive remedy
- 59% of deals counted SLA credits against cap; 41% excluded from cap

**Risk Assessment:** MODERATE DEVIATION. Both elements individually within market range, but the combination (15% + exclusion from cap) creates above-market aggregate exposure.

**Veridian Standard Form:** 10% of annual fees; counted against cap.

**Recommendation:** Reduce to 10% and count against cap.

### 3.6 Definitions: Gross Negligence and Willful Misconduct

**Cascadia's Proposed Terms (Section 11.3(iii):**
- Carves out consequential damages for "willful misconduct or gross negligence"
- Neither term defined in the MSA
- MSA governed by Washington law

**Market Benchmark:**
- 70% of deals (28/40) included carve-outs for willful misconduct/gross negligence
- Of those 28 deals, 19 (68%) defined "gross negligence"; 22 (79%) defined "willful misconduct"
- 17/28 (61%) defined both terms
- 6/28 (21%) defined neither term
- In deals governed by states with well-developed case law (NY, DE, CA), the absence of definitions was less risky; in states with less settled precedent (e.g., WA), definitions are critical

**Risk Assessment:** HIGH DEVIATION. Washington law has less settled precedent on these terms, and in healthcare IT, operational failures could be characterized along a spectrum. Absent definitions, characterization becomes a question of fact for a jury or court.

**Veridian Standard Form:** The standard form has no carve-outs for these terms (mutual clean waiver).

**Recommendation:** Define both terms contractually: "Gross negligence" = conscious and voluntary disregard of need to use reasonable care; "Willful misconduct" = intentional act or omission undertaken with knowledge that such act is likely to cause harm.

## 4. Insurance Coverage Analysis

**Current Coverage:**
- E&O (Northbridge): $25M per occurrence / $50M aggregate
- Cyber Liability (Ironclad): $15M per occurrence / $30M aggregate
- Combined aggregate: $80M
- Contractual liability sublimit per policy: $10M each

**Coverage Gap Analysis:**
- Super cap of $127.8M exceeds combined aggregate by $47.8M (59.8% gap)
- Combined contractual liability sublimit: $20M (theoretical, subject to coordination of coverage)
- Effective coverage for contractually assumed liability: $10M per policy (actual insured recovery likely lower due to anti-stacking provisions)
- Combined E&O + Cyber coverage against super cap: $20M / $127.8M (15.7% of exposure)
- Super cap represents 68% of Veridian's annual revenue ($187M)

**Key Gaps Identified:**
1. Super cap vs. Combined Aggregate: $47.8M gap
2. Super cap vs. Contractual Liability Sublimit: $107.8M gap
3. Direct Damages Cap vs. Contractual Liability Sublimit: $5M gap
4. Indemnification (uncapped) vs. Contractual Liability Sublimit: Unlimited exposure

## 5. Risk Assessment and Governance Law Impact

### 5.1 Washington Governing Law Impact
- Cascadia's redline changed governing law from Delaware to Washington
- Washington law has well-developed consumer protection statutes (RCW 19.86) that may apply to B2B contracts
- Washington courts show greater willingness to scrutinize limitation of liability clauses in healthcare contracts
- Gov. law change may subject MSA to treble damages and attorneys' fees under RCW 19.86

### 5.2 Breach Notification Impact
- 72-hour breach notification requirement creates contractual breach-of-contract trigger even where Veridian is fully compliant with statutory notification
- Could trigger consequential damages carve-out under Section 11.3(i) and expose Veridian to $127.8M super cap
- Tiered notification approach suggested as compromise

### 5.3 Duty to Mitigate Impact
- Intentional deletion of Section 11.7 (duty to mitigate) could be used by Cascadia's counsel in litigation to argue parties intended to eliminate common-law mitigation duty
- Washington common law implies reasonable duty to mitigate in any event
- Deletion could be viewed as evidence of heightened recovery standard

### 5.4 Statute of Limitations Impact
- New Section 11.8 introduces discovery-rule language that may extend claims window beyond standard 6 years under RCW 4.16.040
- May effectively extend claims window well beyond 6 years

## 6. Recommended Negotiation Positions

### 6.1 Priority Issues (Focus Negotiation Capital)

1. **Reduce super cap from 3× TCV to 2× TCV** (market median, $85.2M vs. $127.8M)
2. **Make consequential damages carve-outs mutual or significantly narrow their scope**
3. **Include indemnification obligations within the super cap rather than carving them out entirely**
4. **Restore contractual duty-to-mitigate clause**
5. **Define "gross negligence" and "willful misconduct" contractually** (especially under Washington law)

### 6.2 Secondary Issues

6. **Reduce vendor cap asymmetry** from 2.4:1 to 1.5:1 or 1:1 mutual
7. **Align SLA credit percentage** from 15% to 10% of annual fees, counted against cap
8. **Consider 72-hour breach notification with tiered structure** (72-hour preliminary notice + 30-day detailed notice)

### 6.3 Strategic Considerations

- Do not concede governing law without receiving material concessions in return
- Frame counter-proposals as addressing Cascadia's patient safety concerns while mitigating Veridian's exposure
- Prepare enforceability analysis under Washington law before April 7 session
- Engage risk management team to evaluate insurance coverage gaps

## 7. Next Steps

1. **Immediate:** Complete this analysis and transmit to Veridian team by April 3, 2025
2. **Pre-April 7:** Marcus Avery to provide Veridian's position on governing law (Section 14) by March 28, 2025
3. **Pre-April 7:** Priya Chatterjee to review and comment on Exhibit D (Business Associate Agreement) and circulate comments
4. **Pre-April 7:** Sandra Ostrowski to convene internal call with Avery, Chatterjee, and Prescott to evaluate insurance coverage implications
5. **April 7 Session:** Focus negotiation capital on Priority Issues listed in Section 6.1

## 8. Conclusion

The Cascadia redlined liability framework represents a materially vendor-unfavorable set of terms that deviates from market norms across multiple dimensions. The cumulative effect creates a super cap exposure ($127.8M) that significantly exceeds Veridian's available insurance coverage ($80M aggregate), an uncapped indemnification exposure, and unilateral risk allocation in the carve-outs and consequential damages provisions.

However, Cascadia's insistence on these terms as "non-negotiable" may represent a negotiation tactic rather than a true walk-away position. Veridian should approach the April 7 session with well-reasoned proposals that address Cascadia's patient safety concerns while mitigating its own exposure. With the right counter-proposals focused on the Priority Issues, there is reason to believe the parties can reach a framework that works for both sides.

---

**[This memorandum is protected by attorney-client privilege and the work product doctrine. It is intended solely for the use of Veridian Health Systems, Inc. and its authorized representatives. Any disclosure, distribution, or copying of this document without the express written consent of Thornfield & Lyle LLP is strictly prohibited.]**

*Prepared by: Marcus D. Avery, Partner, Thornfield & Lyle LLP*