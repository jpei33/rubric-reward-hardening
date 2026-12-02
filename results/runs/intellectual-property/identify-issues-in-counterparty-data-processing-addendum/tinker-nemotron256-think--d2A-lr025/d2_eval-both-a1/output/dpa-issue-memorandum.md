# DPA Issue Memorandum — Verdana Health Systems, Inc. vs. CloudNest Infrastructure Services Ltd.

**CONFIDENTIAL — ATTORNEY‑CLIENT PRIVILEGED / WORK PRODUCT**

**Date:** 08 April 2025
**Prepared by:** Martin Chu, Associate General Counsel, Privacy – Verdana Health Systems, Inc.
**For:** Rebecca Stahl (General Counsel) and Sarah Lindgren (Kellworth & Dane LLP)

---

## 1. Matter Overview
- **Controller:** Verdana Health Systems, Inc. (Delaware; VerdanaCare SaaS; ~8.2 M U.S. patient records, ~3.2 M EU patient records, data categories names, dates of birth, e‑mail, telephone, partial SSNs, MRNs, ICD‑10 codes, appointment histories, insurance identifiers, IP addresses). HIPAA business‑associate; GDPR‑covered EU~28. 2023–2027 cycle.
- **Provider:** CloudNest Infrastructure Services Ltd. (“CloudNest”), Companies House 09283741, registered office Manchester, UK.
- **Contract:** Master Services Agreement (MSA) executed 03 April 2025, effective 01 May 2025, initial 3‑year term with auto‑renewal (90‑notice), termination fees, Texas governing law / Travis County jurisdiction, $1.4 M annual fee / $4.2 M total. MSA §3 defines services (hosting, managed monitoring, DR). MSA §5.3 bars Personal Data processing until the DPA is executed. MSA §14.3 makes the DPA controlling on all data‑protection matters.
- **Processing locations (CloudNest DPA Schedule 1, Part C):** London (UK), Frankfurt (DE), Dublin (IE), **Mumbai (IN)**.
- **Condition precedent:** no data may be transferred until the DPA is signed and countersigned. Targets: DPA review completed and signed before 01 May 2025; the issue memorandum (for ceil, 25 April 2025) to allow internal review and a negotiation runway of ≥ 10 calendar days.

---

## 2. Must‑Have Deviation Summary (critical → high → medium)
Each issue below pairs the offending CloudNest DPA clause (section reference) with the exact playbook requirement, the reason it is a breach of the playbook, our risk‑rating, and the red‑line language we will request.

| # | Section (CloudNest DPA §) | Problematic text (verbatim) | Playbook / Legal standard | Playbook Risk tier | Red‑line request (for negotiation) |
|---|----------------------------|-----------------------------|---------------------------|-------------------|--------------------------------------|
| 1 | 2.1 – Purposes of Processing | “Processor shall process Personal Data for the purposes of providing the Services **and for CloudNest’s legitimate business purposes, including service improvement, analytics, benchmarking, and product development**.” | Must‑Have (MH) – § 3 Requirement 1; GDPR Art. 28(3)(a) | **Critical** | Delete “and for CloudNest’s legitimate business purposes…any Processor purpose language.” Redirect § 2.1 to state the Processor shall process **only** according to the Controller’s documented instructions and **shall not** process for its own purposes. |
| 2 | 5.1–5.2 – Sub‑processors (incl. Schedule 3) | “Controller grants Processor a **general authorisation** to engage and replace sub‑processors…Processor may determine the specific sub‑processors in its discretion, subject to Clause 5.2.” – Also “Processor’s continued use of the Services after publication of an updated sub‑processor list constitutes consent.” and “Processor shall keep an up‑to‑date list of sub‑processors on its website; updates are acceptable.” | Must‑Have (MH) – § 3 Requirement 2; GDPR Art. 28(2)–(4). Requirements: (a) prior **specific written** consent before engagement/replacement; (b) 30‑calendar‑day advance notice in writing including identity, location(s), processing activities, relevant certifications; (c) a contractual right to **object** (30 day “cool‑off” window, no‑penalty termination if unresolved); (d) a retained‑standing sub‑processor Schedule 3 with identity, jurisdiction, location(s), activity description. | **Critical** | Rewrite § 5: 30‑day written notice with required data elements; 30‑day objection window and termination‑without‑penalty fallback; a Schedule 3 list covering authorised sub‑processors that is updated on any change; remove the “continued‑use‑consent” trap. |
| 3 | 8.1 – Breach Notification | “**within seventy‑two (72) hours** of becoming aware of the breach; … system failure … investigation or not.”. | Must‑Have (MH) – § 3 Requirement 3; HIPAA BAA note‑risk, because Warranted timelines upstream (5–10 business days) also apply. | **Critical** | Rewrite § 8: notify within **24 hours** of “reasonable certainty that a breach realised”, out of band (email + phone), include categories/subject count, count, probable consequences, any mitigating measures already taken, and a 30‑day interval update protocol. |
| 4 | 13.1 – Transfer Locations | “Personal Data may be processed **in the locations listed in Schedule 1, Part C** **and in any additional locations where Processor’s sub‑processors operate** (Schedule 3).” – No prior written approval mechanism; also lists Mumbai (India) as a permitted location. | Must‑Have (MH) – § 3 Requirements 4–5. Requirements (a) processing locations restricted to the United States or the European Economic Area (EEA) **with express prior written approval** for any outside‑EEA site; (b) **EU Standard Contractual Clauses (SCCs) – 2021 version**, Module 2 (Controller‑to‑Processor), with fully completed Annex I and Annex II; (c) **documented Transfer‑Impact‑Assessment (TIA)** for every transfer to a non‑EEA country, considering government‑access/surveillance laws, supervisory‑authority availability, legal‑effects, supplementary measures; (d) SCCs 2010 deleted after 27 December 2022. | **High** | (i) Scope Sections 13–14 to U.S./EEA only (extinguish Mumbai); (ii) demand a written, line‑by‑line request before any new location, with identity, category, purpose, legal‑ground, and safeguard description; (iii) embed the 2021 SCC M2 with Annex I‑II as part of the DPA; (iv) provide the TIA in writing before any new transfer; (v) any new location must meet Schedule 2’s security profile; (vi) deletion of Mumbai‑from‑Schedule 3 and of the “post‑use‑consent” trap. |
| 5 | 15.2 – Liability (aggregate cap) | “Processor’s aggregate liability … shall **not exceed the total fees paid by Controller in the twelve (12) months** preceding the claim….” | Must‑Have (MH) – § 3 Requirement 6; the cap must be **greater of** (1) 2 × twelve‑month fees > or (2) US $5 M, **separate from** the MSA cap (back‑stop clause added). | **High** | Replace the 12‑month‑fees cap with: “the greater of (1) 2 × the total fees paid (or payable) in the **12‑month** period immediately preceding the claim, or (2) US $5 000 000… Secured from the MSA cap (a back‑stop clause – whichever is lower of the caps capped by the DPA).” |
| 6 | 10.1–10.4 – Audit rights (Schedule 2) | “Processor shall **make available to Controller** its most recent SOC 2 Type II audit report **and ISO 27001 certificate**; **on‑site audits are not permitted**, **no further audit or inspection** of any kind … Processor may redact parts unrelated to the Controller’s Personal Data.” | Must‑Have (MH) – § 3 Requirement 7; GDPR Art. 28(3)(h). Requirements (a) at least **one audit per calendar year**, **including on‑site physical inspection** of data‑centres and supporting assets; **the first annual audit is Processor‑paid**; additional audits are Processor‑paid **unless** triggered by a confirmed breach or a documented belief of material non‑compliance; **SOC 2/ISO 27001 are a supplement, not a substitute** … Processor must provide reasonable cooperation (hard‑copy evidence, policy‑access). | **High** | Rewrite § 10: (a) a genuine on‑site / technical inspection right once per calendar year, Processor‑paid; (b) 48‑hour written notice, reasonable access and delivery requirements; (c) the first annual audit is at Processor’s expense; (d) a written cooperation / nondisclosure requirement; (e) any deletion of data claimed to be “central to a DPA claim” must be presupposed. |
| 7 | 6.2 – DSAR & third‑party‑assistance | “Processor shall **reasonably assist the Controller**, within **thirty (30) calendar days** of the Controller’s written request, **making its self‑service tools the primary means** and may charge if volume is unreasonable, at its then‑current rates.” | Must‑Have (MH) – § 3 Requirement 8; GDPR Art. 12(3) & CCPA/CPRA 45‑day window; HIPAA BAA note about downstream DSARs. | **High** | Rewrite § 6: Assistance must be provided **within five (5) business days**; no fee or may be charged only after a written prior agreement; results must be provided in a **structured, commonly‑used, machine‑readable format**; written confirmation upon completion; no “self‑service‑first” restriction. |
| 8 | 12.1–12.2 – Data Return & Certified Destruction (expiry) | “**Upon termination or expiry of the Agreement**, **Processor shall delete all Personal Data** **within one hundred and eighty (180) calendar days** of the effective termination date; Controller may request a copy **within the first thirty (30) days** following termination; any such request shall be … specified format; after the thirty‑day period Processor shall have **no further obligation** …**.” – No requirement for a **certified destruction** certificate, no police‑or‑reported‑payment flag. | Must‑Have (MH) – § 3 Requirement 9; GDPR Art. 5(1)(a), Art. 6(1). Client is entitled to **delivery** within **30 calendar days**, **certified destruction** (complete, irreversible) of **all copies** (backups, archives, test environments, etc.) **within sixty (60) calendar days**, a signed certificate (VP‑level), and **limitation/so‑called‑suffix‑‑ confidentiality survival** if retention is mandated by law (strict processing‑limit). The deletion‑without‑return right is a **Critical Risk** (retains > 60 day exposure, no evidentiary record). | **Critical** | Rewrite § 12: (a) delivery of a copy (machine‑readable) **within 30 calendar days** of termination (or with another request, whichever is earlier), and cooperation to ensure completeness; (b) **certified destruction (all copies) within 60 calendar days** – signed by **VP‑ or senior‑officer**, stating “no wastes” of any medium, including back‑ups; (c) legal‑hold retention is limited to the minimum lawful period, with the right to **re‑certify** when the hold is withdrawn; (d) a clause on **secure destruction methods** (overwrite, crypto‑erase, physical). |

### Acceptable / non‑issue clauses (Section 7)
The memo’s internal “Pa‑check” also confirms three clauses that are **compliant** in their current form and therefore not a negotiation target: (a) GDPR definition of “pseudonymised data” as Personal Data (§ 1.5); (b) the Schedule 2 security‑measures list (AES‑256 encryption at‑rest, TLS 1.2+, FIPS‑140‑2 HSMs, password‑annual rotation, firewall, physical security, monitoring, DR, B‑checks); (c) the definition of “Processing” and the “Confidentiality” survival period (5 years, § 4.4). The Party acknowledgement that the Processor is not processing its own employee data (§ 2.4) is retained as‑is.

---

## 3. Risk‑Classification & Escalation Path (Playbook §§ 6.1–6.2)
- **Critical** – must be **resolved before execution** (e.g., 72‑hour breach window, processing‑for‑purposes, no authenticated‑to‑Controller‑person purpose, no SCC/TIA). No compromise acceptable.
- **High** – must be **resolved to enable execution**; if negotiating past the second round, the matter is escalated to the General Counsel (Rebecca Stahl) with a written recommendation (modify with risk‑mitigations, executive‑level engagement, or terminate negotiations).  Items 2–6 fall here.
- **Medium** – may be traded‑off **only if** the High items are cleared (e.g., correcting a 30‑day DSAR assistance clause may be paired with a compensatory 48‑hour incident‑response liaison).  Tracking of Medium items shows that many of the detections already tied to Higher needs.

The memo maps each issue to the playbook’s color‑coding and lists two **must‑do** deliverables turned into the “Paperwork package” (the issue table and the quick‑check checklist).

---

## 4. Next Steps (timeline)
| Activity | Deadline |
|---|---|
| Internal review of memorandum + checklist (Martin Chu) | **15 April 2025** |
| Submission of memorandum & checklist to Kellworth & Dane LLP for inclusion in pre‑negotiation briefing | **25 April 2025** (outside counsel) |
| CloudNest negotiation sessions begin | **30 April 2025** (earliest) |
| Closing of DPA (countersignature) | **15 May 2025** – the MSA effective date **must not be the start‑date**; no processing until the DPA is fully executed. |
| Scope of data may not begin until the DPA is signed. |

If CloudNest resists any Must‑Have change (issues 1, 3, 4–7, 9), voice the escalation script described in Section 6.2 and flag immediate escalation to the General Counsel.

### Confidentiality note
All analysis stays confined to the internal Verdana legal team.  The only review‑able version of the memo is this document; no excerpts will be forwarded to CloudNest outside the grid of the negotiation team.

**Prepared by:** Martin Chu  
**Endorsements:** —  

---

*Appendix (not scanned in the deliverable):* Quick‑Reference Checklist (Req. #s 1‑13) reflecting the three tables from Section 2 (Compliant / Deviation / Missing status) and the same risk‑rank colour coding.

---