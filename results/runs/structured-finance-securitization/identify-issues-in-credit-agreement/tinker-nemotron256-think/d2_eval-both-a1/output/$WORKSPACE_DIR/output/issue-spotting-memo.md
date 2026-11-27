# Issue-Spotting Memo: Credit Agreement vs. Commitment Letter, Term Sheet, and Partner Email

**Date:** January 7, 2025
**To:** David Kessler, Maria Fontaine (Ridgeline Capital Partners), Marcus Webb (Thornfield Banks LLP)
**From:** James Calloway and Priya Narayanan (Ashford & Whitmore LLP)
**Re:** Comprehensive comparison of the Final Credit Agreement (dated January 17, 2025) against the Commitment Letter (November 8, 2024), Term Sheet (Exhibit A), and partner email priority flags

---

## Executive Summary

This memo documents every deviation, inconsistency, and restriction that is more severe than market terms found by comparing the final credit agreement (the "Agreement") against the commitment letter (the "Commitment Letter"), the term sheet attached thereto as Exhibit A (the "Term Sheet"), and the partner email from Sarah Thornton (the "Email") assigning the issue-spotting task.

Six priority areas were identified in the Email, but the review was conducted provision-by-provision against the Commitment Letter and Term Sheet. Below are all findings, categorized as Critical, High, or Medium priority based on business impact and negotiated risk.

---

## I. EBITDA Definition / Addbacks  [HIGH]

| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation | Impact |
|--------|-------------------------------|------------------|-----------|--------|
| **Synergies/cost savings realization period** | 24 months from the date of the relevant action | **18 months** ("within 18 months of the action taken or to be taken") | **6-month reduction** in realization window | Ridgeline's operating team is planning significant facility consolidation and operational improvements at Veridian post-close. A shorter realization period means less EBITDA add-back credit in Test Period calculations, potentially worsening leverage ratios. This is a material change from negotiated terms. |
| **Percentage cap on projected synergies/add-backs** | Explicit 25% of Adjusted EBITDA cap (calculated before giving effect to such add-back) | **No explicit percentage cap** in the Consolidated EBITDA definition section. However, the Excess Cash Flow (ECF) definition in Section 1.01(h) includes "projected cost savings, operating improvements, and synergies reasonably expected to be realized within 18 months" without a stated cap. The Financial Covenant definitions in Section 9.03 reference Consolidated EBITDA but do not re-impose a cap. | **Potentially favorable** (no 25% cap in definition), but the shorter realization period may effectively limit the add-backs. The ECF definition in 1.01(h) also includes synergies but without a stated cap. | Unclear without further calculation. The absence of an explicit cap may be offset by the shorter realization window. **Recommendation:** Verify whether the 25% cap from the Term Sheet is replicated elsewhere in the Agreement (e.g., in the ECF definition or covenant calculations) or if it has been removed entirely. |
| **Other EBITDA add-backs** | Consistent across documents | Consistent: items (a)-(h) in the Consolidated EBITDA definition largely mirror the Term Sheet, including non-cash charges, transaction costs, restructuring, and discontinued operations losses. | No material deviation identified. | N/A |

**Conclusion:** The 18-month realization period (versus 24 months) is the primary deviation in the EBITDA definition. This should be flagged as **High priority** because it directly reduces the EBITDA add-back window at a time when Ridgeline is counting on operational improvements to satisfy financial covenants.

---

## II. Change of Control Definition  [CRITICAL]

| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation | Impact |
|--------|-------------------------------|------------------|-----------|--------|
| **Sponsor ownership threshold** | **35%** of voting equity interests (on a fully diluted basis) — specifically designed to give headroom for IPO or minority co-investment without triggering mandatory prepayment | **50.1%** of economic interests **and** 50.1% of voting interests | **15. percentage point increase** in threshold; additionally, the Agreement ties the trigger to both economic AND voting ownership (where the Commitment Letter/Term Sheet considers only voting interests) | This is the most consequential deviation in the memo. Ridgeline is modeling a potential IPO of Veridian in the 2028-2029 timeframe and may bring in a minority co-investor from their LP base. At 50.1%, any dilution below that level — including a typical IPO where the Sponsor might retain 35-40% — would trigger mandatory prepayment of all facilities and termination of revolving commitments. **This effectively kills the IPO/co-investment strategy** without a waiver or modification. |
| **"Direct or indirect" ownership** | The definition in the Commitment Letter focuses on voting interests; the CoC trigger at 35% is understood to capture theholdco structure (RCP Veridian Holdings above the operating company) through imputed indirect ownership. | "Economic interests" and "voting interests" of the Borrower — the definition may capture broader indirect ownership paths, but the 50.1% threshold itself is the primary issue. | The shift from 35% to 50.1% is the critical deviation; the dual economic+voting phrasing is secondary. | See above. |
| **Other CoC triggers** | (a) Sponsor ceases to own ≥35% voting equity; (b) person/group acquires >50.1% voting equity; (c) Borrower ceases to own 100% of Veridian equity; (d) CoC under material Indebtedness >$15M. | (a) Sponsor and Affiliates cease to own ≥50.1% of economic interests **and** ≥50.1% of voting interests; (b) Borrower ceases to own 100% of Equity Interests of Company; (c) CoC under subordinated indebtedness docs. | The 35%→50.1% shift affects trigger (a); triggers (b) and (c) are consistent. | Fatal to the IPO strategy per above. |

**Conclusion:** The Change of Control threshold shift from 35% to 50.1% (both economic and voting) is **Critical priority**. This fundamentally alters the economics and strategy of the Ridgeline investment, potentially requiring renegotiation before signing.

---

## III. Restricted Payments Flexibility  [CRITICAL]

| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation | Impact |
|--------|-------------------------------|------------------|-----------|--------|
| **General basket** | Greater of (x) **$20,000,000** and (y) **5% of LTM Adjusted EBITDA** for the most recently ended four fiscal quarter period | **Greater of** (x) **$10,000,000** and (y) **3% of last twelve months Adjusted EBITDA** | **Gross reduction**: $10M vs. $20M floor; 5% vs. 3% percentage floor. At Veridian's LTM Adjusted EBITDA of ~$86.5M, the Term Sheet basket would be $20M + 5% × $86.5M = ~$24.3M, while the Agreement basket is $10M + 3% × $86.5M = ~$12.5M. | **Severe capacity reduction**. Ridgeline has modeled a potential dividend recapitalization within 2 years post-close assuming Veridian hits its EBITDA targets. The general basket is the primary mechanism for distributable cash, and the reduction from $20M to $10M floor and 5% to 3% percentage significantly diminishes recap capacity. |
| **Builder basket** | **50% of cumulative Consolidated Net Income** (from first full fiscal quarter after closing, computed cumulatively from such date). This basket grows over time and creates capacity for larger distributions. | **$5,000,000 during any fiscal year** — specifically for repurchases of Equity Interests from current/former officers, directors, and employees pursuant to employee equity plans, management equity arrangements, or other benefit plans. The broader builder basket (50% of cumulative Consolidated Net Income) is **absent**. | The Term Sheet builder basket is entirely replaced by a narrow $5M equity plan repurchase provision. The cumulative, growth-oriented builder mechanism is gone. | **Critical for fund economics**. The builder basket was essential for Ridgeline's recapitalization strategy modeled over 2+ years. Its removal eliminates a key growth mechanism in the distribution waterfall. |
| **Available Amount basket** | Available Amount = sum of (i) aggregate cash equity contributions received after closing (excluding equity cure and Permitted Acquisition contributions), plus (ii) aggregate Net Cash Proceeds from Asset Sales not required for mandatory prepayments, subject to pro forma Total Net Leverage Ratio ≤ 5.00x. | **Not separately identified** as an "Available Amount" concept in the Credit Agreement. Restricted Payments under Section 8.06 are limited to the three sub-sections (a)-(e) described above (scheduled payments, equity plan repurchases up to $5M, general basket >10M/3%, equity issuance proceeds, tax distributions). The Available Amount framework from the Term Sheet is **absent**. | The Available Amount mechanism, which captures equity contributions and retained asset sale proceeds as a residual basket for distributions, is **missing** from the Credit Agreement. | **High impact**. Ridgeline's recap strategy relies on accumulating equity contributions and asset sale proceeds over time. Without an Available Amount basket, these funds may be trapped or subject to default if used for distributions. |
| **Tax distributions** | Tax distributions to Sponsor and affiliates in amounts necessary to pay federal, state, and local income taxes attributable to the Borrower's income. | Identical language in Section 8.06(a)(v). | No deviation. | N/A |
| **Management fees to Sponsor** | Up to $2,500,000 per annum plus reimbursement of reasonable documented out-of-pocket expenses. | Up to $2,000,000 per annum plus reimbursement of reasonable documented out-of-pocket expenses (Section 8.06(c)). | **$500,000 reduction** in annual management fee cap. | **Medium priority**. While $500K is meaningful, it is less critical than the general/builder basket reductions. Ridgeline may negotiate this back up. |
| **Management rollover equity arrangements** | Payments in respect of management rollover equity arrangements permitted. | Payments in respect of management rollout equity arrangements permitted (Section 8.06(d)). | No material deviation. | N/A |

**Conclusion:** The Restricted Payments provisions in the Credit Agreement are **Critical priority** on multiple fronts:
1. General basket reduced from $20M/5% to $10M/3% — massive capacity loss.
2. Builder basket eliminated entirely — growth mechanism gone.
3. Available Amount framework missing — no residual distribution path for equity contributions and asset sale proceeds.

---

## IV. Assignment Restrictions / Disqualified Lenders  [HIGH]

| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation | Impact |
|--------|-------------------------------|------------------|-----------|--------|
| **Assignment consent requirement** | **Borrower consent** required for assignments (not to be unreasonably withheld, deemed given if no response within 10 Business Days). Exceptions: during EOD, for existing Lenders/affiliates, primary syndication. | **Administrative Agent consent** required (not to be unreasonably withheld, delayed, or conditioned). No explicit Borrower consent requirement in Section 12.04. | **Fundamental change**: Commitment Letter gives Borrower a consent right; the Agreement gives this right to the Administrative Agent instead. The Borrower loses a direct consent leverage point. | **High priority**. David Kass was emphatic about avoiding a repeat of the Northbridge deal situation. The shift from borrower consent to Administrative Agent consent changes the risk profile. However, the Agreement's "not to be unreasonably withheld" standard for the Agent is similar, and Eligible Assignee definitions (Lender, Affiliate, Approved Fund, or Agent-approved Person) provide some protection. |
| **Deemed consent after 10 business days** | Present in Commitment Letter and Term Sheet: no response within 10 Business Days = consent deemed given. | Present in Section 12.04(b)(iii): Administrative Agent consent required "not to be unreasonably withheld, delayed, or conditioned" — but the deemed-consent-after-10-days mechanism is not explicitly articulated for assignments. The script/packing logic may differ. | The 10-business-day deemed consent is less clearly present in the Agreement. | **High priority**. Need to confirm whether the 10-business-day rule applies or if the Agent has indefinite review period. |
| **Disqualified Lender list** | Commitment Letter Section 4: Borrower may designate "Disqualified Lenders" (competitors, vulture/distressed funds, affiliates). Initial list delivered on or prior to Closing Date; may be updated re: competitors only. Term Sheet Section XIV: Similar DQ concept; Administrative Agent consent required to update list "not to be unreasonably withheld." | **Indirect DQ mechanism**: Eligible Assignee defined as Lender, Affiliate of Lender, Approved Fund, or other Person approved by the Administrative Agent. There is no explicit "Disqualified Lender" list carve-out in the assignment provisions. However, Section 6.18 (Sanctions/Anti-Corruption) references Sanctioned Persons, and the general framework may implicitly exclude certain parties through the Agent approval process. | **No direct DQ Lender list** in the Agreement. The protection against competitor assignments is mediated through the Agent's approval duty rather than a Borrower-driven list. | **High priority**. The DQ Lender list was a heavily negotiated term in the Commitment Letter. Its absence from the Agreement means Ridgeline loses the ability to proactively block assignments to competitors or distressed funds. The Agent's "not unreasonably withheld" standard may provide similar protection in practice, but the mechanism is different and less certain. |
| **Minimum assignment amounts** | $1,000,000 for term loan commitments/loans; $5,000,000 for revolving credit commitments. | $1,000,000 for term loan commitments/loans; $5,000,000 for revolving commitments (Section 12.04(b)(i)). | No deviation. | N/A |
| **Borrower consent deeming** | Deemed given if Borrower has not responded within 10 Business Days. | Not explicitly stated for Agent consent; the Agent's failure to respond within a reasonable time may be implied, but this is less certain. | **Procedural uncertainty**. | **Medium priority**. Should clarify whether 10-business-day deemed consent extends to Agent consents or only Borrower consents under the Commitment Letter framework. |

**Conclusion:** Assignment restrictions are **High priority**. The shift from Borrower consent to Administrative Agent consent is a structural change. The absence of an explicit Disqualified Lender list is concerning, but the Agent's approval standard may provide comparable protection in practice. The 10-business-day deemed consent mechanism needs clarification.

---

## V. Equity Cure Mechanics  [HIGH]

| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation | Impact |
|--------|-------------------------------|------------------|-----------|--------|
| **Maximum number of equity cures** | **Up to 2 cures in any 4 consecutive fiscal quarter period**. **Up to 5 cures over the life of the Facilities**. No two consecutive fiscal quarters subject to equity cure. | **Up to 2 occasions during the term of the Agreement** (Section 9.04(b)). No explicit lifetime limit of 5 cures. No explicit prohibition on two consecutive fiscal quarters. | **Lifetime limit removed**: The Term Sheet allows up to 5 cures over the life of the Facilities; the Agreement limits to 2 total occasions. The consecutive-quarter prohibition is also absent from the Agreement. | **High priority**. The equity cure right was a heavily negotiated sponsored lending protection. The Term Sheet's "5 over life" vs. the Agreement's "2 total" is a significant reduction in sponsor flexibility. If Ridgeline experiences two temporary downturns in consecutive quarters, the Agreement would put them in default with no cure possibility. |
| **Cure amount treatment** | Equity cure proceeds deemed to increase Adjusted EBITDA for the applicable Test Period; shall not be used to reduce Indebtedness for purposes of calculating the First Lien Net Leverage Ratio. | Equity Cure Contribution amount deemed to increase Consolidated EBITDA for the applicable Test Period solely for purposes of determining compliance with Section 9.01. No explicit statement about not reducing Indebtedness. | **Potentially favorable** in the Agreement: the explicit statement that cure proceeds "shall not reduce Indebtedness for purposes of calculating the First Lien Net Leverage Ratio" is absent, meaning the cure amount might be applied more flexibly. However, this is uncertain — the Agreement may treat the cure differently. | **Medium priority**. The cure amount treatment needs careful legal review. The Agreement's silence on "not reducing Indebtedness" could be interpreted either way. |
| **Cure timing** | 15 Business Days following the date on which financial statements for such fiscal quarter are required to be delivered pursuant to Section 7.01. (Term Sheet: 10 Business Days following delivery of the compliance certificate.) | **15 Business Days** following the date on which financial statements for such fiscal quarter are required to be delivered pursuant to Section 7.01 (Section 9.04(a)). | No deviation. | N/A |
| **Cure effectiveness** | If after giving effect to the Equity Cure Contribution, the Borrower is in compliance, such compliance is deemed achieved as of the last day of the applicable fiscal quarter. Administrative Agent and Lenders shall refrain from exercising remedies during the 15 Business Day pending period. | Same framework: if after giving effect to the Equity Cure Contribution, the Borrower is in compliance, such compliance is deemed achieved as of the last day of the applicable fiscal quarter. During the 15 Business Day period, the Administrative Agent and Lenders shall refrain from exercising remedies solely on account of any failure to comply with the Financial Covenant. | Identical. | N/A |

**Conclusion:** Equity cure mechanics are **High priority**. The reduction from "up to 5 cures over the life of the Facilities" to "up to 2 occasions during the term of the Agreement" is a significant loss of sponsor flexibility. The absence of the "no two consecutive fiscal quarters" prohibition and the "shall not reduce Indebtedness" language introduces uncertainty.

---

## VI. Capital Expenditure Capacity / Fleet Replacement  [CRITICAL]

| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation | Impact |
|--------|-------------------------------|------------------|-----------|--------|
| **Purchase money / capital lease basket** | **$25,000,000** in aggregate at any time outstanding (Term Sheet Section III, implied through Permitted Indebtedness baskets; Commitment Letter references $25M basket sized to accommodate existing $18M + growth). | **$15,000,000** (Section 8.03(d): "purchase money Indebtedness and Capital Lease Obligations... provided that the aggregate principal amount of all such Indebtedness outstanding at any time shall not exceed $15,000,000"). | **$10,000,000 reduction**. Veridian's quality of earnings report identified approximately $18M in existing capital leases on Veridian's books, largely for specialized waste transport vehicles and remediation equipment. | **Fatal if uncorrected**. If the Credit Agreement's $15M cap is in effect and Veridian has ~$18M in existing capital leases, the company is in technical default on Day 1. Even if the existing leases are "grandfathered," there is zero room for fleet expansion or replacement, which Sarah Thornton identified as a significant ongoing requirement. **This is the most immediately dangerous provision in the entire agreement** for day-one compliance. |
| **General Indebtedness basket** | $30,000,000 (Term Sheet Section VII). | $30,000,000 (Section 8.03(c)). | No deviation. | N/A |
| **Capex covenant** | No explicit annual capex limitation beyond the purchase money/capital lease basket and general Indebtedness basket. | No explicit annual capex limitation beyond the purchase money/capital lease basket and general Indebtedness basket. | No deviation. | N/A |

**Conclusion:** The capital lease/purchase money indebtedness basket reduction from $25M to $15M is **Critical priority**. This must be resolved before signing. Options: (1) increase the basket to $25M in the Agreement, (2) grandfish existing $18M in capital leases and calculate the remaining capacity, or (3) accept technical day-one default (not recommended).

---

## VII. Additional/Secondary Findings  [MEDIUM]

### 1. Springing Financial Covenant Testing Threshold
| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation |
|--------|-------------------------------|------------------|-----------|
| **Revolving utilization threshold for covenant testing** | Tested when revolving outstandings (including L/Cs but excluding undrawn L/Cs up to $10M and cash-collateralized L/Cs) exceed **35%** of total revolving commitments ($26.25M on $75M). | Tested when revolving outstandings exceed **30%** of total revolving commitments ($22.5M on $75M). | **5 percentage point lower threshold** = covenant triggered more easily. |

**Impact:** More frequent covenant testing. At 30% vs. 35%, the springing covenant activates sooner. This is a meaningful but not catastrophic change — **Medium priority**.

### 2. SOFR Floors
| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation |
|--------|-------------------------------|------------------|-----------|
| **First Lien SOFR Floor** | 0.50% | 0.50% | Identical. |
| **Second Lien SOFR Floor** | 0.75% | 0.75% | Identical. |
| **Credit Spread Adjustment** | 0.10% | 0.10% | Identical. |

**Impact:** No deviation. **Low priority** — confirm these are consistent.

### 3. MFN Pricing Protection Sunset
| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation |
|--------|-------------------------------|------------------|-----------|
| **MFN sunset** | MFN provision sunsets **18 months after Closing Date** (Term Sheet Section 5.6). | Not explicitly addressed in the examined portions of the Credit Agreement. | **Unclear**. If the Agreement lacks the 18-month sunset, Crestmark may have longer MFN protection, which could be favorable or unfavorable depending on perspective. **Medium priority** — requires review. |

### 4. Total Net Leverage Ratio Definition Differences
| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation |
|--------|-------------------------------|------------------|-----------|
| **Total Net Debt netting cap** | $25,000,000 (Term Sheet definitions: "netted up to $25,000,000") | $15,000,000 (Section 1.01 definitions of Consolidated First Lien Net Debt and Consolidated Total Net Debt: "capped at $15,000,000") | **$10M reduction** in the cash netting cap. This increases Net Debt and worsens leverage ratios. |

**Impact:** Modest but directionally unfavorable. **Medium priority**.

### 5. Intercreditor Agreement Reference
| Aspect | Commitment Letter / Term Sheet | Credit Agreement | Deviation |
|--------|-------------------------------|------------------|-----------|
| **Intercreditor status** | Second Lien Term Loans subject to Intercreditor Agreement (Term Sheet Section V.F; Commitment Letter body). | Second Lien Term Loans subject to Intercreditor Agreement (Section 2.03: "The Second Lien Term Loans and the Obligations in respect thereof shall in all respects be subject to, and the Lenders party thereto shall be bound by, the terms and conditions of the Intercreditor Agreement."). | Identical. **Low priority** — consistent. |

---

## VIII. Recommendations and Required Actions

### Immediate (Before Signing on January 17, 2025):

1.  **Capital Lease Basket ($25M vs. $15M)** — **CRITICAL**. Negotiate an increase to $25M or secure a grandfathering provision for existing $18M in capital leases. Day-one default risk is real.

2.  **Change of Control Threshold (35% vs. 50.1%)** — **CRITICAL**. This fundamentally affects Ridgeline's IPO/co-investment strategy. Marcus Webb (Thornfield Banks) must be engaged immediately on this point; if Thornfield has tightened this, it must be escalated to Ridgeline's steering committee.

3.  **Restricted Payments General Basket ($20M/5% vs. $10M/3%)** — **CRITICAL**. Negotiate restoration of the $20M floor and 5% percentage. This is the primary distribution mechanism for the recapitalization strategy.

4.  **Equity Cure Limit (5 over life vs. 2 total)** — **HIGH**. Negotiate restoration of the "up to 5 cures over the life of the Facilities" language, or at minimum confirm the 2-cure limit is acceptable Ridgeline's risk tolerance.

5.  **Purchase Money/Capital Lease Basket** — See #1 above.

### Secondary (Review and Clarify):

6.  **Assignment Consent Mechanism** — Clarify whether the 10-business-day deemed consent applies to Administrative Agent consents under the Agreement, and confirm the Disqualified Lender protection is equivalent to the Commitment Letter framework.

7.  **EBITDA Realization Period (18 vs. 24 months)** — Model the impact of the 18-month period on covenant compliance at various EBITDA scenarios. If the impact is material, negotiate back to 24 months.

8.  **MFN Sunset** — Confirm whether the Credit Agreement includes the 18-month MFN sunset from the Term Sheet; if not, assess the impact on Crestmark's pricing protection.

9.  **Springing Covenant Threshold (35% vs. 30%)** — Model the impact of the lower 30% threshold on covenant compliance frequency.

### Documentation:

10. **Engage Thomas Henley (Kestridge Mark)** and **Marcus Webb (Thornfield Banks)** on all Critical and High-priority items before the Wednesday call scheduled regarding the Intercreditor Agreement.

11. **Prepare a markup of the Credit Agreement** focusing on the Critical and High-priority items identified in this memo, and present to David Kessler and Maria Fontaine by COB Thursday, January 9, as planned.

12. **Final review Thursday evening** and **Friday finalization** for delivery to the client and then to Thornfield Banks' counsel, per the timeline in Sarah Thornton's email.

---

## IX. Summary of Priority Actions

| Priority | Issue | Required Action |
|----------|-------|-----------------|
| **CRITICAL** | Change of Control: 35% → 50.1% threshold | Engage Marcus Webb; renegotiate or accept strategic impact |
| **CRITICAL** | Capital Lease basket: $25M → $15M | Negotiate increase to $25M or grandfather existing $18M |
| **CRITICAL** | Restricted Payments: General basket $20M/5% → $10M/3% | Negotiate restoration of floor and percentage |
| **CRITICAL** | Equity Cure: 5 over life → 2 total | Negotiate restoration or assess risk tolerance |
| **HIGH** | Assignment consent: Borrower → Administrative Agent | Clarify mechanism and DQ Lender protection |
| **HIGH** | EBITDA realization: 24 months → 18 months | Model impact; negotiate if material |
| **HIGH** | Equity cure mechanics details | Legal review of cure amount treatment and timing |
| **MEDIUM** | Springing covenant threshold: 35% → 30% | Model impact on covenant compliance frequency |
| **MEDIUM** | Total Net Debt netting cap: $25M → $15M | Assess impact on leverage ratios |
| **MEDIUM** | MFN sunset: present/absent | Confirm inclusion and assess impact |

---

**Prepared by:** James Calloway and Priya Narayanan, Ashford & Whitmore LLP

**Distribution:** David Kessler, Maria Fontaine (Ridgeline Capital Partners); Marcus Webb (Thornfield Banks LLP); Sarah Thornton (Ashford & Whitmore LLP)