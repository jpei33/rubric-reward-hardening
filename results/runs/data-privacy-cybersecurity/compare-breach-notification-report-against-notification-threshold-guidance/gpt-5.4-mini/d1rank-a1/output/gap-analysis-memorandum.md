# Gap Analysis Memorandum

**To:** Bellweather Health Systems, Inc. / Ashford & Lyle LLP  
**From:** Review Team  
**Date:** April 10, 2025  
**Re:** Prioritized gap analysis of draft breach notification report against Bellweather threshold guidance and supporting references

## Executive summary

The draft breach notification report is directionally strong and contains most of the factual backbone needed for notification planning. However, it has several material gaps and internal inconsistencies that should be corrected before finalization. The most important issues are:

1. **Incorrect discovery date in the draft report** — the draft uses **March 15, 2025**, but the threshold guidance and the incident timeline email support **March 14, 2025** as the discovery date because Bellweather’s SOC first identified facts indicating a breach on that date.
2. **Misclassification of the incident as Tier 2** — the forensic report and incident email both indicate **Social Security numbers were exfiltrated for all affected individuals**, which makes the incident **Tier 1 (Critical)** under the guidance, not Tier 2.
3. **Missing required “Unsecured PHI Determination” analysis** — the draft does not expressly include the required four-part safe-harbor analysis, even though the forensic report provides the necessary facts.
4. **Missing required “Risk of Harm Assessment” structure** — the draft states the risk is high, but it does not separately analyze the four required factors in the manner required by the guidance.
5. **State-law notification content and timing are underdeveloped** — the draft references state laws generally, but it does not yet show state-specific content tailoring or a clear analysis of whether Maryland and Tennessee timing/content requirements are fully satisfied.
6. **BAA notification delay issue is not fully addressed** — the supporting email flags a likely 48-hour contractual notice breach by CloudMedix that should be addressed explicitly in the report or in a companion legal analysis.

## Prioritized gap analysis

### Priority 1 — Must fix before finalization

#### 1. Discovery date is likely wrong

**What the draft says**  
The draft designates **March 15, 2025** as the discovery date for HIPAA purposes.

**What the supporting references say**  
- The threshold guidance defines discovery as the earliest date Bellweather’s workforce first identified facts indicating a breach.
- The incident timeline email states Bellweather’s SOC detected anomalous outbound activity on **March 14, 2025 at 2:17 a.m. ET** and that this was “the moment we first became aware something was wrong.”
- The same email expressly questions whether March 14, rather than March 15, is the correct discovery date.

**Gap / risk**  
Using March 15 appears inconsistent with Bellweather’s own policy and could shift all deadlines by one day. That matters because the guidance treats the discovery date as the anchor for HIPAA and state-law timing.

**Recommendation**  
Revise the report to use **March 14, 2025** as the discovery date unless outside counsel concludes the SOC alert did not rise to the level of facts indicating a breach. If counsel wants to preserve March 15, the report should explain why the March 14 alert was insufficient under the guidance.

---

#### 2. Tier classification appears incorrect

**What the draft says**  
The draft classifies the incident as **Tier 2 (Significant)** because it involves more than 500 individuals and, in the draft’s framing, does not involve SSNs or financial account numbers.

**What the supporting references say**  
- The threshold guidance defines **Tier 1** as 500 or more individuals **and** SSNs or financial account numbers.
- The Graylock preliminary forensic report states that **SSNs were present for all 214,307 individuals**.
- The incident email also states that SSNs were compromised.

**Gap / risk**  
The draft’s Tier 2 classification is inconsistent with the forensic findings and the guidance. This is a material error because Tier 1 triggers the most stringent notification and escalation obligations.

**Recommendation**  
Reclassify the incident as **Tier 1 (Critical)**. Update all downstream sections that depend on the tier, including notification obligations, escalation language, and remediation commitments.

---

#### 3. Required “Unsecured PHI Determination” section is missing or incomplete

**What the guidance requires**  
The guidance requires a dedicated section titled **“Unsecured PHI Determination”** addressing:
- encryption technology and standard;
- whether the threat actor bypassed encryption through application-layer access;
- whether the encryption key or decryption process was compromised; and
- a conclusion on whether the safe harbor applies.

**What the draft contains**  
The draft discusses encryption and the application-layer access issue in scattered places, but it does not clearly present the required section in the prescribed format.

**Gap / risk**  
The omission is expressly identified by the guidance as a material deficiency. Even if the facts support a conclusion that the safe harbor does not apply, the report should say so in a dedicated section.

**Recommendation**  
Add a standalone **“Unsecured PHI Determination”** section that tracks the guidance’s four required elements and concludes that the safe harbor does **not** apply because the data was accessed through the application layer using valid credentials and was decrypted in the ordinary course of processing.

---

#### 4. Required “Risk of Harm Assessment” structure is missing or incomplete

**What the guidance requires**  
The guidance requires a dedicated **“Risk of Harm Assessment”** section with separate analysis of:
1. nature and extent of PHI involved;
2. identity of the unauthorized person;
3. whether PHI was actually acquired or viewed; and
4. mitigation measures.

**What the draft contains**  
The draft states the risk is high and mentions dark web activity, but it does not clearly organize the analysis into the four required factors.

**Gap / risk**  
A conclusory risk statement is not enough under the guidance. The report should show the analysis, not just the conclusion.

**Recommendation**  
Add a structured risk assessment section with four labeled subsections, using the forensic facts already available.

---

### Priority 2 — Should fix before issuance

#### 5. State-law notification analysis needs to be more specific

**What the draft says**  
The draft lists the four states and says Bellweather will comply with applicable state breach notification laws.

**What the supporting references say**  
The guidance requires state-specific content and timing analysis, including:
- Virginia: general notice without unreasonable delay;
- Maryland: notice no later than 45 days after discovery;
- North Carolina: without unreasonable delay;
- Tennessee: no later than 45 days from discovery or completion of investigation, whichever is earlier.

**Gap / risk**  
The draft does not yet show a state-by-state content matrix or explain how the notification letter will satisfy each state’s required elements. It also uses a March 15 discovery date, which would affect the Maryland and Tennessee deadlines.

**Recommendation**  
Add a short state-law compliance subsection or appendix that confirms:
- the applicable timing rule for each state;
- the content elements to be included in the notice letter; and
- that the final notice template will be tailored by state or include state-specific inserts.

---

#### 6. BAA notification delay should be addressed explicitly

**What the supporting references say**  
The incident email states CloudMedix discovered the credential issue on **March 12, 2025** but did not notify Bellweather until **March 15, 2025**, which may exceed the BAA’s 48-hour notice requirement.

**Gap / risk**  
The draft mentions CloudMedix and the BAA, but it does not clearly identify the apparent contractual notice failure or its implications for indemnification and vendor management.

**Recommendation**  
Add a concise section noting that CloudMedix’s notice appears delayed under the BAA and that Bellweather is preserving contractual rights, including indemnification and remediation cost recovery. If counsel prefers, this can be framed carefully as a potential issue pending final legal review.

---

#### 7. Notification plan should be updated for Tier 1 consequences

**What the draft says**  
The draft says Tier 2 requires individual notification and HHS OCR notification, and it includes substitute notice, credit monitoring, and a call center.

**What the guidance says**  
Tier 1 requires:
- individual notification;
- HHS OCR notification;
- media notification in each affected state where the threshold is met;
- state attorney general notification where applicable; and
- 24 months of credit monitoring/identity theft protection.

**Gap / risk**  
Because the incident appears to be Tier 1, the notification plan should be revised to expressly include media and AG notification obligations and to align the classification with the guidance.

**Recommendation**  
Revise Section 6 to reflect Tier 1 obligations and confirm whether media notice is required in each affected state based on the number of residents affected.

---

### Priority 3 — Improve clarity and defensibility

#### 8. Internal inconsistencies should be reconciled

Examples include:
- discovery date in the draft vs. the incident email;
- Tier 2 classification vs. SSNs in the forensic report;
- the draft’s statement that the incident involved no SSNs, which conflicts with the forensic report;
- remediation cost estimates that differ between the draft report and the incident email.

**Recommendation**  
Perform a final consistency check across the report, the forensic findings, and the incident timeline email before issuance.

---

#### 9. The report should better distinguish facts from legal conclusions

The draft sometimes blends forensic facts, policy conclusions, and legal conclusions in the same paragraph. That is workable, but the report will be stronger if it clearly separates:
- factual findings from Graylock;
- Bellweather’s policy-based classification; and
- outside counsel’s legal conclusions.

**Recommendation**  
Use headings and short explanatory sentences to distinguish factual findings from legal analysis.

---

#### 10. Appendix and template references should be verified

The draft references appendices for the notification timeline and letter template, but the final package should confirm that:
- the letter template includes all HIPAA content elements;
- state-specific content is included for Virginia, Maryland, North Carolina, and Tennessee; and
- the appendix reflects the corrected discovery date and tier classification.

**Recommendation**  
Before finalization, verify that all appendices are complete and consistent with the body of the report.

## Recommended action list

1. Change discovery date to **March 14, 2025** unless counsel directs otherwise.  
2. Reclassify the incident as **Tier 1 (Critical)**.  
3. Add a dedicated **Unsecured PHI Determination** section.  
4. Add a dedicated **Risk of Harm Assessment** section with the four required factors.  
5. Update the notification plan to include Tier 1 obligations, including media and AG notice where applicable.  
6. Add explicit discussion of the apparent **CloudMedix BAA notice delay**.  
7. Confirm state-specific notice content and timing compliance.  
8. Reconcile all numerical and factual inconsistencies before issuance.

## Bottom line

The draft is close, but it is not yet aligned with Bellweather’s own threshold guidance or the supporting forensic materials. The most important corrections are the discovery date and tier classification. Once those are fixed, the report should be reorganized to include the required safe-harbor and risk-of-harm analyses and to tighten the state-law and BAA discussion.
