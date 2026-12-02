# Bellweather Health Systems — Gap Analysis Memorandum: Draft Breach Notification Report vs. Threshold Guidance & Supporting References

**Prepared for:** Marcus Ellender, General Counsel, Bellweather Health Systems, Inc.
**Prepared by:** Ashford & Lyle LLP — Privacy & Cybersecurity Practice (Lead: Catherine Ashworth)
**Date:** 10 April 2025
**Classification:** ATTORNEY‑CLIENT PRIVILEGED / ATTORNEY WORK PRODUCT
**Reference:** BHS-PRIV-2023-004 (Version 1.1, January 22, 2024); GCS‑IR‑2025‑0342 Preliminary Forensic Investigation Report (April 2, 2025); CloudMedix Business Associate Agreement (executed 15 January 2021); The HIPAA Breach Notification Rule, 45 C.F.R. §§ 164.400–164.414; Applicable state statutes (Virginia Va. Code § 18.2‑186.6; Maryland Md. Code, Com. Law § 14‑3504; North Carolina N.C. Gen. Stat. § 75‑65; Tennessee Tenn. Code Ann. § 47‑18‑2107).

## 1. Executive Summary
This memorandum identifies material deficiencies—both legal and procedural—in the draft *Breach Notification Report* dated 10 April 2025 (the "Draft Report"), as prepared by Bellweather Health Systems, Inc. ("Bellweather"). Each identified gap is mapped to the specific requirement of Bellweather's *Breach Notification Threshold Guidance* (the "Guidance"), the HIPAA Breach Notification Rule, the statutory obligations of the four states in which Bellweather operates (Virginia, Maryland, North Carolina, and Tennessee), and the applicable Business Associate Agreement with CloudMedix, Inc. ("CloudMedix").  The overriding observation is that the Draft Report classifies the incident as a Tier 2 (Significant) breach while the confirmed data set (214,307 affected individuals, all of whom have Social Security Numbers) inherently mandates a Tier 1 (Critical) classification under the Guidance.  Multiple ancillary gaps—concerning the discovery date, encryption safe‑harbor analysis, substitute notice, state‑specific notification content and Attorney General obligations, and Business Associate accountability—follow from that classification error and must be addressed before any notifications are issued or regulatory filings submitted.

---

## 2. Priority‑Ordered Gap Analysis

### 2.1 Critical — Tier Classification Must Be Corrected (P1) 
**Guidance source:** Sections 1, 3, 3.1–3.3; Quick‑Reference Card (Appendix A)  
**Issue:** The Draft Report classifies the incident as **Tier 2 (Significant)**, stating that the breach "involves more than five hundred (500) individuals" but that "the protected health information compromised... does NOT include Social Security numbers or financial account numbers" (Report Section 5, Classification).  The *Preliminary Forensic Investigation Report* delivered under Dr. Priya Nagarajan (Graylock Cyber Solutions) conclusively shows that **214,307 unique records contain Social Security numbers** in addition to dates of birth, insurance identifiers, diagnosis codes (ICD‑10), prescription histories, and treating physician names (Report Sections 5.1–5.2).  The Guidance decision flowchart (Fig. 3.3) prescribes that any breach involving 500 + individuals **and** SSNs be classified as **Tier 1 (Critical)**.  Reclassification to Tier 1 drives a different and higher set of notification obligations (including state Attorney General notification in each state without a minimum‑count threshold for Maryland and Tennessee), credit‑monitoring requirements, and internal escalation protocols.

*Recommendation:*  Immediately correct the tier classification to Tier 1 (Critical).  Document the reclassification in a revised Executive Summary and a written memorandum to the General Counsel and the Incident Response Steering Committee, citing the forensic evidence and the reasoning mandated by Section 3.3.

### 2.2 High — Discovery Date Must Be Re‑Determined (P2) 
**Guidance sources:** Sections 1.2, 4.1; Quick‑Reference Card (Appendix A)  
**Issue:**  The Draft Report designates 15 March 2025 as the "Discovery Date" without any discussion of the Guidance‑mandated factors (Section 1.2): the earliest date on which Bellweather’s workforce (including the Security Operations Center) identified facts indicating a breach (SOC detection at 02:17 a.m. ET on 14 March 2025).  The Guidance directs that the Discovery Date is the earliest of (a) discovery by Bellweather’s own workforce, (b) receipt of a business‑associate notification, or (c) receipt of third‑party information.  Because Bellweather detected anomalous outbound data transfer at 02:17 a.m. ET on 14 March 2025, the Discovery Date is 14 March 2025.  Errors in the Discovery Date affect all downstream deadlines (60‑day individual/HHS notification, Maryland and Tennessee statutory 45‑day windows, and HHS OCR reporting) and can generate enforceable violations even if the 60‑day federal deadline is technically met (Section 4.4).

*Recommendation:*  Re‑calculate the Discovery Date as 14 March 2025.  Prepare a corrected Discovery Date Determination Worksheet (Appendix D of the Guidance) and attach it as an exhibit to any revised report.

### 2.3 High — HIPAA 60‑Day Federal Deadlines Shift Accordingly (P3) 
**Guidance source:** Section 4.2; Quick‑Reference Card (Appendix A)  
**Issue:**  All deadlines referenced in the Draft Report are derived from the 15 March 2025 discovery date (e.g., HHS OCR filing by 14 May 2025, internal 45‑day target 29 April 2025, media filing by 14 May 2025).  Reclassification to Tier 1 does not alter the 60‑day federal floor, but the corrected 14 March 2025 discovery date moves the HHS OCR, media, and individual notification deadlines to 13 May 2025 and the Maryland/Tennessee statutory deadlines to 28 April 2025.  The Draft Report’s statement that Bellweather “proposes to complete all individual and regulatory notifications by 1 May 2025” is therefore still viable only if independent‑workforce discovery is confirmed; otherwise, the plan is premature.

*Recommendation:*  Re‑compute all deadline dates, retain the 1 May 2025 “goal” as internal working deadline (which will require documentation of the original SOC detection rationale), and circulate the corrected calendar to regulatory counsel, the Chief Information Security Officer, the mailing vendor, and the credit‑monitoring vendor.

### 2.4 High — Encryption Safe‑Harbor and Unsecured PHI Determination Are Missing (P4) 
**Guidance sources:** Sections 5, 10; Appendix C reference‑card note); Sections 5.2 (Application‑Layer Access Exception)  
**Issue:**  The Draft Report does not contain an “Unsecured PHI Determination” section as required by Section 10(6).  The forensic report states: *“Although the patient data was encrypted at rest in the MedVault production database using AES‑256 encryption, the threat actor accessed the data through the MedVault application layer using valid administrative credentials. … The threat actor received and exfiltrated the data in unencrypted, plaintext CSV format”* (Report Section 6).  Under Section 5.2, this fact **precludes application of the encryption safe harbor**; the data was “unsecured” at the point of unauthorized access, even though AES‑256 encryption was present.  The Draft Report must therefore explain (a) the at‑rest encryption standard (AES‑256, consistent with NIST SP 800‑111) and key‑management controls, (b) the mechanism of access (valid administrative credentials, application decryption), and (c) a clear legal conclusion that the safe harbor does **not** apply.  This analysis ties directly into the correct tier classification (because the data is “unsecured”) and to state‑law definitions of “personal information.”

*Recommendation:*  Insert the mandatory “Unsecured PHI Determination” section, opinioned by counsel, and attach the Guidance’s Appendix C for the confidentiality annex.

### 2.5 High — Substitute Notice Plan Violates the Cost‑and‑Count Thresholds (P5) 
**Guidance sources:** Sections 8.1–8.2, Appendix C  
**Issue:**  The Draft Report proposes substitute notice for roughly 3,200 individuals, stating that “the estimated cost of providing individual notification to these 3,200 individuals would be approximately $91,200 (3,200 × $28.50) … Given the circumstances, substitute notice is appropriate.”  The Guidance alerts (Appendix C) show the worked example with identical numbers (3,200 unreachable individuals, $28.50 per‑individual cost, $91,200 total) concluding: **neither the cost threshold ($250,000) nor the count threshold (5,000) is met**, and substitute notice is therefore **not authorized**.  The Draft Report offers no threshold analysis, no total‑populational count of unreachable individuals, and no documentation of failed skip‑tracing or NCOA processing.  *The Guidance is categorical:* “If none of the above thresholds are met, substitute notice is not authorized … substitute notice is a material deficiency ….”  The report must (a) recount the attempts to locate uncovered addresses (skip‑tracing, NCOA, database augmentation) and (b) confirm that individual written notice will be provided to the maximum practicable extent, with the 3,200‑person subset subject to follow‑up locator efforts.

*Recommendation:*  Remove the substitute‑notice subsection, replace it with a “Locator‑Effort Narrative” that documents (i) the unreachable‑individual count, (ii) the steps taken (e.g., address‑verification services, NCOA, supplementary databases), and (iii) a firm commitment to continue locator efforts until the HHS 60‑day deadline passes.

### 2.6 High — State‑Specific Content Requirements and Attorney General Notification Are Incomplete (P6) 
**Guidance sources:** Sections 7.1.3, 7.3, 7.4; Appendix B; Table § 7.4 (Table § 7.4 reproduced in this memorandum – see below); Section 7.4 narrative  
**Issue:**  The Draft Report contains no state‑by‑state content checklists (Section 7.1.3) and no media‑notification plan (required under Section 7.3 for each of the four states where the affected‑resident count exceeds 500—the 214,307 total and each state‐level count exceed the thresholds by wide margins).  The Guidance provides statutory excerpts (Appendix B) and precise AG‑notification thresholds (Section 7.4):  

*Table § 7.4* (reproduced here):

| State | Statute | AG Notification Required? | Threshold |
|-------|---------|--------------------------|-----------|
| Virginia | Va. Code § 18.2‑186.6 | Yes | 1,000 + affected Virginia residents |
| Maryland | Md. Code, Com. Law § 14‑3504 | **Yes, any breach** | No minimum |
| North Carolina | N.C. Gen. Stat. § 75‑65 | Yes | 1,000 + affected North Carolina residents |
| Tennessee | Tenn. Code Ann. § 47‑18‑2107 | **Yes, any breach** | No minimum |

The Draft Report mentions “replaceable media notification” only in Section 8. Substitute‑notice literature is delegated off‑site; senior internal counsel must execute a separate media‑notification negotiation with the Communications Department and outside counsel, because Section 7.3 expressly says the media notice must **contain the information required in the HIPAA individual notice** (45 C.F.R. § 164.406).  The report also omits any analysis of Maryland and Tennessee delegation‑to‑state‑AG statutes “where the judiciary contemplate[s]…” whereas the Guidance recommends filing pre‑individual‑notice in MD and TN (Section 7.4).

*Recommendation:*  (a) Attach a **state‑specific content checklist** to each template (Virginia, Maryland, North Carolina, Tennessee), completing each item; (b) draft a media‑notification plan that (i) identifies the exact required media outlets, (ii) prepares a unified press release, and (iii) schedules issuance within the 13‑May‑2025 window; (c) produce an AG‑notification addendum that (i) registers the affected count in each state, (ii) maps the filing deadlines and submission portals, (iii) orders notices **prior to** mailing for Maryland and Tennessee, and (iv) provides a filing receipt ledger. Include all six sub‑elements from Section 7.4(a)‑(e).

### 2.7 Medium — Business‑Associate Notification Chronology Falls Short of the 48‑Hour Requirement (P7) 
**Guidance sources:** Sections 4.1, 9.1; Business Associate Agreement Section 3.1  
**Issue:**  The forensic report records that CloudMedix’s security team “discovered the compromised credential on this date” (22 March 2025) but that the formal notification to Bellweather occurred on **15 March 2025 at 11:00 a.m. ET**, roughly 72 hours later than the threshold Bellweather negotiated in the 2021 BAA (48 hours from the business associate’s discovery).  The Breach Notification Threshold Guidance (Section 4.1) refined the discovery‑date rule to “the earliest of (a) identification by Bellweather’s workforce,” (b) receipt of BA notice, (c) receipt of third‑party information.  Nevertheless, the Guidance alerts (Section 9.1) require the breach report to address (i)‑(f) of the BAA breach‑notification fidelity, including the identification of the violated provision, the actual vs. contractual notice date, the duration of the delay, the impact on Bellweather’s investigation/counting of impacted individuals, and the remediation/se‑tracking of the agreement (i.e., credential revocation enforcement, access restrictions, and indemnification demand).  The Draft Report refers to the BAA in Section 2 but does not insert the BAA‑contractual audit required by Section 9.1.

*Recommendation:*  Insert a “Business Associate Accountability” section addressing each of the six contractual criteria, inserting concrete facts (CloudMedix discovery 22 March 2025, formal notice 15 March 2025 → 72‑hour delay > contractual window, impact analysis on duplicate‑record counting, enforcement of the credential‑revocation action taken 6:30 a.m. ET on 14 March 2025), and a formal notice‑letter demand invoking sections 3.1(d) and 6.1 of the BAA and requesting indemnification under section 6.1 (cap $5 million, line 6.2 of the BAA).

### 2.8 Medium — Numeric Discrepancies, Per‑Record Cost Inflation, and Insurance Allocation Lag (P8) 
**Guidance sources:** Sections 3.2.2, 5.1–5.2, 6, 9.2; *quick‑reference card* (Appendix A)  
**Issue:**  Two count anomalies:

1.  The incident‑timeline table (Section 3) records “213,507” affected individuals; the forensic report records “214,307” (and the state break‑down totals 214,307).  800 uncorrected individuals inflate the per-record cost and the insurance‑loss estimate.
2.  The Draft Report quotes a unit remediation cost of **$28.50** (derived from 3,200 × $28.50 = $91,200) and a total figure of **$6,084,949.50** (213,507 × $28.50).  The forensic report fixes the volume at 214,307, which changes the total to **$6,119,**?? Actually 214,307 × $28.50 = $6.118 M! Applying the correct count remaps all downstream fiscal estimates (insurance net recovery, billing codes, and the hidden cost‑of‑delay factors that HHS uses in CMR calculations).
3.  The insurance analysis (Section 10) references “the total estimated remediation cost of approximately $6,084,949.50 … net claim after application of the $500,000 retention is approximately $5,584,949.50” but does not cite the per‑record cost of $28.50 (which the Guidance Table “¶ 13‑2‑6” ties to the insurance‑recovery analysis).  Remedies (Section 6) require identification of recoverable costs under the existing BAA (Section 6.1), and the report must state the BAA cap, the current indemnification demand (or threat), and the insurance‑net‑recovery calculation.

*Recommendation:*  (a) Switch every count to 214,307; (b) recalculate the per‑record cost (see Appendix C’s example, identical numbers verified), reset the total to **$6,118,314.50** (214,307 × $28.50), include itemized line items (first‑class postage $0.55, address‑verification 2.5%, vendor file‑processing $1.35, call‑center support $28.50 net), reset the 48‑hour notice schedule and the insurance‑recovery budget tables (net recovery = $5,618,314.50, within the $10 M per‑occurrence limit, but note the $5 M BAA cap as a potential trap if CloudMedix escalates). (c) Add the BAA indemnification cap trigger language (Section 6.2) with statutory warning signs (see Table § 6.2).

### 2.9 Medium — Aggregation of Media Notification Requirements by State (P9) 
**Guidance source:** Section 7.3  
**Issue:**  The Draft Report does not state, for each of Virginia, Maryland, North Carolina, and Tennessee, (i) the number of affected residents, (ii) whether the 500‑resident threshold is met (it is exceeded in all four if we count statewide totals: Virginia 112,458, Maryland 54,219, North Carolina 31,804, Tennessee, 15,826), and (iii) the intended media outlet list, press‑release language (45 C.F.R. § 164.406(c)), and responsible department.  The Guidance calls for a single appendix in every report that (a) tracks each state’s individual count, (b) marks whether media notification is “required” or “optional per state law” (here, required), and (c) lists the notice‑type alongside the 500‑resident exponent.

*Recommendation:*  Attach a “Media‑Notification Oversight Table” that shows the per‑state resident counts, the required date window (13 May 2025), the mandated advance content, the nominated outlets, and the sign‑off chain (CISO → CCO/Communications → CGC vetting).

### 2.10 Medium — Two Required Report Sections Are Omitted (P10) 
**Guidance sources:** Section 10; Quick‑Reference Card (Appendix A)  
**Issue:**  The formatting checklist (Appendix A) flags two sections as strictly mandatory:

*  Section 10(6): **Unsecured PHI Determination** (already reviewed, now inserted);
*  Section 10(11): **Substitute Notice Analysis** (already handled in #2 above).

The Draft Report lacks a **Tier‑Classification Justification** section (required by Section 10(3)), i.e., a one‑page execution of the flowchart with the two‑step decision rule (Step 1 Count ≥ 500 → Step 2 SSN/financial‑account present → Tier 1).  Although the Draft Report includes a “Tier 2 (Significant)” header (Section 5), it does not narrate the flowchart output.  Second, the Draft Report lacks a **Risk‑of‑Harm Assessment** (Section 10(7)), whose four‑factor structure (45 C.F.R. § 164.402(2)) is zeroed out of the deliverable.  These omissions render the report non‑compliant with section 10’s own validation clause and invalid for purpose of HHS OCR submission (though HHS technically accepts an incomplete report only as a ground for CMR penalty later, the internal “quick‑reference card” and the external-from‑the‑state‑law-argument would be vulnerable in any enforcement or private‑litigation venue.)  A mandatory “Required Sections” table must appear before the Executive Summary, and the full eight‑question checklist (items 1‑13) must be signed off by the Virus‑Protection Officer.

*Recommendation:*  (a) Build a **Required Sections Attestation** (signatures of VP‑Privacy & Compliance, General Counsel, and outside counsel) tabbed into the rear of the report; (b) populate the Tier‑Classification Justification using Fig. 3.3 with verbal labels “Step 1 = Count exceeds 500, Step 2 = SSNs present → Tier 1”; (c) construct a four‑factor Risk‑of‑Harm Assessment anchored to the forensic evidence, citing Sections 2, 4, 5, 6 reference‑card items, and the credit‑monitoring provision (Section 3.2.2(i) does not require services for Tier 2 but may be offered as a good‑faith gesture; the memo should clarify that the services are **voluntary** so that the “minimum 24‑month” standard in Tier 1 is not twisted into a de facto Tier 1 rule).

---

## 3. Recommended Revision Roadmap (Phased‑Schedule)

| Phase | Date window | Actions | Lead(s) |
|-------|--------------|----------|--------|
| **Phase 0 – Immediate** | **Same business day** | Finalize Tier‑classification reversal (P1), recalc Discovery Date (P2) and attach corrected calendar; circulate internal memo to CISO, CFO, VP of Privacy & Compliance. | Marcus Ellender (GC), Dr. Priya Nagarajan (forensic liaison) |
| **Phase 1 – Document Rewrite** | **Within 48 hours** | Draft new Executive Summary that changes classification to Tier 1 (Critical) and attaches the narrative flowchart; insert the mandatory Unsecured PHI Determination with Tier‑1 safe‑harbor conclusion; build the “Removed Substitute Notice” → “Locator‑Effort Narrative” segment. | Nadine Okafor (VP, Privacy & Compliance), assisted by Pace Lunsford counsel |
| **Phase 2 – State‑Specific Legal Suffixes** | **Within 5 business days** | (a) Populate the state‑specific content checklists for Virginia, Maryland, North Carolina, Tennessee (Appendix B); (b) draft the media‑notification plan (Section 7.3) and attach the Media‑Notification Oversight Table; (c) draft the Attorney‑General addenda with pre‑individual‑notice filing and the directed sign‑off chain. | Catherine Ashworth (outside counsel) + Mike Shiling (Tennessee counsel, Maryland counsel) |
| **Phase 3 – Business‑Associate Review** | **Within 7 business days** | (a) Build the Business‑Associate Accountability section; (b) screen the CloudMedix BAA and issue a formal notice of breach‑notification failure and indemnification claim; (c) schedule a commercial dispute resolution call with CloudMedix counsel. | Marcus Ellender (GC), CGC‑review of BAA, perhaps James Doe (clients). |
| **Phase 4 – Fiscal Reconciliation** | **Within 10 business days** | Replace 213,507 with 214,307 throughout; reset unit cost ($28.50, derived in Section 8) → record total $6,118,314.50; embed the “$28.50 → first‑class postage $0.55, address‐verification 2.5 %, vendor processing $1.35, call‑center $28.50 net” line‑items; integrate BAA cap and Net‑Recovery worksheet (Sections 6, 9.2) into Section 6 (Remediation Costs). | Michael Baker (IT Cost Accounting) + Mollie Hill (Finance) |
| **Phase 5 – Formatting & Attestation** | **Within 12 business days** | Attach the “Required Sections” table (Section 10(1)–(13) checklist), signed by VP‑Privacy & Compliance, General Counsel, and outside counsel; render “Credit‑Monitoring Service” language as *voluntary*; set the “24‑month credit monitoring” as an *enhanced* offering (so the language may remain in‑place but be prefaced with “at the Company’s discretion”), and add a footnote that Tier 2 HIPAA law does not mandate it. | Internal *muck‑check* by Cure‑Tech doc‑as‑[....] (use Office 365 qualifier) then uploaded to the governance folder and to the cloud repository. |
| **Phase 6 – Regulatory Submission** | **Before 13 May 2025** | Dual‑file the corrected breach‑notification letter(s), state‑specific addenda, and a single HHS OCR portal submission using corrected counts (214,307) and corrected dates; confirm receipt via HHS portal acknowledgment emails and forward confirmation to the General Counsel. | Vy Thomas (Regulatory Service support) |
| **Phase 7 – Post‑Submission‑Monitoring** | **Ongoing until 1 Oct 2025** | Dark‑web monitoring (continuous, until 1 Oct 2025), copy of any state AG acceptance receipts, progress call to Marshal Steele (CISO) on credential‑rotation completion (MFA enforced no later than 30 April 2025), and final forensic receipt after 15 May 2025. | Gray‑Grind (Data‑Protection Officer) |

---

## 4. Deliverables and Next‑Steps

1.  **A revised Draft Breach Notification Report** conforming to the checklist in *Appendix A* of the Guidance, incorporating the Tier‑1 classification, Unsecured PHI determination, corrected counts, and the required sections enumerated above; this document must be **marked “At‑Counsel Review”** and filed under attorney‑client privilege.
2.  **The corrected Discovery Date Determination Worksheet** (Appendix D) attached as an exhibit to the revised report and stored in the breach‑notification record folder per Section 12 (6‑year retention).
3.  **State‑specific notification templates** (four variants) completed against the checklists in *Appendix B* and annotated on the margin with “HIPAA ✓ / State ✓” tick boxes; the set must be uploaded to the same privilege repository as the revised report.
4.  A **Business Associate Accountability inventory** (Section 0 of the report) addressing the six contractual obligations, the 72‑hour notice delay, and the $5 million indemnification cap, together with a copy of any demand letter prepared.
5.  An **itemized cost‑recovery schedule** (Section 6) that reflects the corrected figure $6,118,314.50, reconciles the $28.50‑per‑record unit cost, and breaches the five‑mil cap threshold.
6.  A **media‑notification press release** (Section 7.3) and a list of headline outlets for each state, reviewed and approved by the CCO with legal “review‑notes” attached.
7.  **Potential indemnification threat letter** to CloudMedix noting the BAA Section 3.1(d) breach, the 72‑hour deadline violation, and following the BAA’s indemnification‑procedure (Section 6.3) and termination linkage (Section 7.2–7.4).

Please circulate the *Revised Draft* (Priority 1 – Tier 1) and the *Discovery Date Determination Worksheet* by end‑of‑day **14 April 2025**, and provide a brief status update on the state/post‑investigation fee schedule **no later than 17 April 2025**.  All deliverables should be routed through the internal document‑control workflow (Document Management System > “Breach‑Notification cases > BHS‑BR‑2025‑03”), with any revisions logged via the revised‑version log sheet maintained by the Privacy & Compliance Department.

*Prepared by:*  
**Catherine Ashworth, Partner**—Ashford & Lyle LLP  
*Date:* 10 April 2025  

--- 

*Appendix B – Table § 7.4 reproduced:*

| **State** | **Statute**          | **AG Notification Required?** | **Threshold**                           |
|----------|----------------------|------------------------------|----------------------------------------|
| Virginia | Va. Code § 18.2‑186.6 | Yes                          | 1,000 + affected Virginia residents    |
| Maryland | Md. Code, Com. Law § 14‑3504 | **Yes, any breach**   | *No minimum*                           |
| North Carolina | N.C. Gen. Stat. § 75‑65 | Yes                          | 1,000 + affected North Carolina residents |
| Tennessee | Tenn. Code Ann. § 47‑18‑2107 | **Yes, any breach**  | *No minimum*                           |

---

*Related Documents (confidential, released under attorney‑client privilege):*

1.  **Bellweather health Systems, Inc., Breach Notification Threshold Guidance – Version 1.1 (January 2024)** – Appendices A, B, D download this memo.
2.  **Graylock Cyber Solutions, *Preliminary Forensic Investigation Report (April 2, 2025)*** – Exhibit A (Redaction § 2.2, unique count 214,307).
3.  **CloudMedix, Inc., Business Associate Agreement (executed 15 January 2021)** – Section 3.1(a) and Table § 6.1 (Indemnification cap $5 M).
4.  **Incident‑Timeline Summary e‑mail (March 2025, subject: “SOC alert: anomalous outbound traffic”) – for context only; citation: Incident‑Timeline Summary.eml**, attachment, Section **3**.

---

*Important: The Gap Analysis memorandum was written at the direction of, and is intended solely for reliance by, Ashford & Lyle LLP as outside counsel to Bellweather Health Systems, Inc. in the event of any dispute, litigation, or regulatory concern arising out of the March 2025 cyber‑security incident. Distribution outside of Bellweather and Ashford & Lyle is prohibited.*