# Vanguard DPA Redline Deviation Report
## Pinnacle Software, Inc. / Saxonbrook Mutual Holdings, Ltd.
## Report Date: April 30, 2025

**Prepared by:** Maya Chen, Senior Privacy Counsel
**Drafted by:** Pinnacle Privacy & Legal Ops
**Classification:** Confidential — Attorney Work Product / Internal Memorandum
**Reviewers:** David Hargrove, General Counsel; Rachel Timmerman, VP Enterprise Sales


## Executive Summary

This report summarizes the deviations between the counterparty's executed Data Processing Addendum (DPA) redline and Pinnacle's standard DPA Template v4.2 and Negotiation Playbook v4.2. The Deal involves up to **$12.0M in ARR** (3-year initial term + two 1-year renewals), is our first UK-headquartered financial-services customer at this scale (14,200 employees), and carries existential portfolio-risk implications if precedent-setting concessions are accepted.

For this transaction (**>$1M ARR** and **>$2M ARR**), any deviation classified **"Reject" in the playbook (items ¹) and Daniella map MC-06/13/14/16/19/22) must have David Hargrove's written authorization before communication to the counterparty. No exceptions. Breach-relevant orchestration: items 5.1, 7.1, 7.3, 11.1, 11.2 all trigger escalation even below $1M ARR.

| # | Pinnacle Section | Deviation | Classification | MC / TC | Fallback Position | Escalation |
|---|---|---|---|---|---|---|
| **1** | **5.1 Sub-processor authorization** (lines 114–117) | Replaces "general written authorization" (playbook) with "specific prior written consent" required before each new sub-processor — same terms. Mod | — | MC‑05, MC‑07 | General authorization only; notification + 30‑day objection | Mandatory; any Ask → escalate immediately regardless of deal size or ARR |
| **2** | **5.3/5.4 Sub-processor periods** (lines 118–119) | Notice: 60 vs template 30; Objection window: 30 vs template 21 – same terms. Mod | — | MC‑11 | 45-day notice / 20‑day objection window (playbook) | >1M–accept capped; >2M – warn / raise; otherwise negotiate to cap; must escalate 5.4 change to 5.3 even if not requested |
| **3** | **8.1 Audit rights** (lines 120–121) | Unconditional on‑site audit rights against SOC 2‑first gate. Reject | — | MC‑11 | SOC 2 Type II + ISO 27001 report plus, only, 1 annual on‑site (30 days notice, normal hours, controller sole cost, 20 B-day min) | Always – never accept any position that could scale across our portfolio of 340 enterprise clients |
| **4** | **7.1 Breach notification** (lines 122–123) | 24‑hour window from "becoming aware" of a "suspected" breach. Reject; no exceptions – the playbook is quarantined in item 7.1 (reject regardless of timeline, and on trigger). | — | MC‑09 | 48‑hour from *confirmation* of a confirmed breach (fallback A‑1) | Mandatory – escalate to David Hargrove regardless of deal size, ARR, or customer |
| **5** | **7.3 / Cost allocation** (lines 125–127) | "Pay all costs and expenses ... regardless of the cause of such breach". Reject | — | MC‑10 | Not accepted (playbook item 7.3 rejects blame‑free; fallback is a fine‑free carve-out only) | Mandatory – escalate to David Hargrove regardless of deal size, ARR, or customer |
| **6** | **11.1 Standalone indemnity** (lines 128–129) | One‑directional Processor→Controller indemnity against DPA‑breach/Big‑M breach, with no carve‑out. Reject | — | MC‑13 | DPA does not create a standalone indemnity; survival of MSA's mutual indemnity | Mandatory – GC must sign‑off (no fallback, no workaround) across all ARR tiers |
| **7** | **11.2 Liability cap carve‑out** (lines 130–132) | Carves DPA obligations out of the MSA's $2.4M/12‑month cap. Reject | — | MC‑13 | Liability is counted toward, never in addition to, the MSA cap; £1 occlusion of £1–the cap roll carries over for the combined scope. | Mandatory – GC sign‑off only; Ridgeway & Hollis engagement if rejected and deal >$2M ARR |
| **8** | **Data localization** (lines 133–134) | Blanket prohibition on any processing, storage, or transfer outside EEA, UK, US — without qualification. | — | None – operational conflict | — [No playbook position] | Mandatory – escalate to Maya Chen immediately; with the India‑support‑team continuity assurance as precondition |
| **9** | **6.1 Certification maintenance** (lines 110–111) | Obligation *maintain* ISO 27001 and SOC 2 at all times + notification.


## Table of Contents

| Section | Page |
|---|---|
| 1. Terminology & Enforcement Conventions used in this Report | 4 |
| 2. Deviations Rejected in the Playbook (High Risk — Mandatory) | 5 |
| 3. Deviations Acceptable with Modification (Moderate Risk — Negotiable) | 20 |
| 4. Deviations Accepted or Not Analyzed (Low Risk — Minimal or Next‑Steps) | 27 |
| 5. Current Sub‑Processor List & Transfer Catalog | 32 |
| 6. Appendix: Fallback Language Repository | 36 |
| 7. Appendix: Escalation Matrix Quick‑Reference | 40 |
| 8. Executive Signature Block | 41 |


## 1. Terminology & Enforcement Conventions used in this Report

- **Template** — Pinnacle's DPA Template v4.2 (attached). All section references are to that template.
- **Playbook** — Pinnacle DPA Negotiation Playbook v4.2 (attached).
- **Deal context** — Per the attached, this is a $2.4M ARR (12‑month MSA cap) deal, first UK‑headquartered financial-services customer, 14,200 subjects, significant executive visibility.
- **(H) = High Risk** — Offer reject condition; any signal in dialogue requires David Hargrove’s personal written sign‑off per playbook sections 1.4 and 1.5 and the classification column of this report. Non‑negative.
- **(M) = Moderate Risk** — Acceptable with the fallback language in Appendix A.
- **(L) = Low Risk** — Accept as is or with non‑substantive wording changes; no escalation required (except operational feasibility confirmations, the plays).
- **Item ¹** (items 5.1, 7.1, 7.3, 11.1, 11.2) triggers escalation to Maya or David regardless of ARR: playbook item ¹ standing.
- **Termination‑by‑proxy** — The playbook’s fallback for sub‑processor objections includes a 30‑day good‑faith resolution period (mod also cures the objection‑window default) and service‑module‑specific termination.
- **"Written confirmation of deletion"** — Acceptable substitute for officer‑level certification; must be signed by a director‑ or manager‑level officer in privacy or security.
- **"Service module"** — A specific Pinnacle‑owned service (system, reservation, or module) used by the proposition/scenario — does not extend to the Agreement or unrelated services.
- **"Promptly" framing** — Must appear in the notification of a certification lapse or as part of the certification‑before‑termination cure window (180 days); otherwise it is considered a fixed‑day triggering mechanism (acceptance prohibited).


## 2. Deviations Rejected in the Playbook (High Risk — Mandatory)

### 2.1 5.1 – Sub-processor authorization model

| Item | Template (§5.1 Redline) | Playbook position |
|---|---|---|
| General authorization replaced | **"Processor shall not engage any Sub-processor to process Personal Data without obtaining Controller's prior written consent"** — removal of the notification‑objection mechanism, which: (1) gives the Controller a de‑facto veto on infrastructure and service‑provider decisions, (2) is literally impossible at scale (340 customers, 10+ sub‑processors, 3 engineering locations), (3) creates new precedent pressure on every DPA amendment, and (4) is not required by Art. 28(2) (GDPR)/Article 28(3)(b)(iii) — the Code also permits written-based negotiation with 30‑day notice — see playbook item 3.1 (p. AO). | **Reject** (playbook classifies all of §5.1 in this class, item 3.1, p. A1‑A2, and requires escalation). |
| **Pinnacle fallback / MDO** | General written authorization **with**: | (a) *No fallback* — Pinnacle refuses to agree any sub‑processor consent model other than general written authorization; (b) **Counter** must simply state: *"Pinnacle shall have general written authorization to engage Sub-processors [...] subject to the requirements of this Section 5 and in compliance with Applicable Data Protection Law."* This matches template §5.1 and the playbook “standard position.” |
| **Escalation** | If the counterparty insists, must have David’s written approval to even attempt a counter‑position. He will advise on whether such a provision binds anyone personally and what modifications the appendix might include. If engaged, Ridgeway & Hollis can help tailor a feasible error—function position (e.g., written documentation of changes plus written objection by date), but the playbook does not prescribe an acceptable shape. |
| **What the counterparty loses if we decline** | Executives sometimes open with a “you could choose” hook. We must offer the charity of a general model, and note that only one customer has ever asked for specific authorization ("did the others suggest it?" – never heard a reply). Also point out that the playbook *rejects* specific authorization in 5.1 (highest‑risk category) while the proposed change is a superset of that, making it the single most powerful “line‑against‑the‑market” they can present today. |


### 2.2 7.1 – Breach notification timeline & trigger

| Item | Redline (§7.1) | Current template (§7.1) | Playbook position |
|---|---|---|---|
| **Only the timeline and start‑event** | **"Within 24 hours of becoming aware of a suspected or confirmed Personal Data Breach"** — shorter, unconditional breach definition inclusion (acceptable), **but compensation**. | 72 hours from *confirmation* (premature notice avoided; control keeps accurate information). | *(See item 7.1)* |
| **Trigger data breach:** | **"Becoming aware" / "Suspection of suspected breach"** — any breach untest, or suspicion → notification before cause. | Cloud‑lite → confirmed; the redline's sweep is. Playbook's position (see item 7.1) is: we would accept up to 48 hours from confirmation, anything shorter (36 or 24 h) is **Reject** — same playground; the trigger change is **Reject** only if **we are confident**. |
| **What if they ask us for *(long? no)*** | Reject – even a 24‑h *confirmation* is **Reject** (playbook item 7.1). Graduate with a non‑control clause: "to the extent permitted by applicable law (i.e., we must be able to notify), you had)".
| **Escalation** | Mandatory – escalate to Maya or David regardless of ARR or client. Never agree to a "compromise" timeline shorter than 48 hours from confirmation — for the same reason stated in item 7.1. |
| **What the they lose** | We state that nothing changes for them. We reiterate that Art. 33(3)'s "phased‑notification” clause is unchanged (they can request additional details later). |

**MC‑09** references. Playbook classifies both (a) a timeline shorted from 72 h → **Reject** (no exceptions, regardless of alternative) and (b) any change from “confirmation” to “awareness” or “suspicion” → **Reject** (with no exception for the related timeline). Reduction of 24 h vs 72 h / 48 h → **Reject** (item 7.1); even a 48‑hour schedule from changed trigger is **Reject** — the timing *and* the wording must both stay as they are, unless the other party lifts a confirmed‑trigger **beyond 48 h** — in which case we would accept no later than 48 h (for a final acceptable offering). We accept 48 h only.
   
**Verification data** — “Becoming aware” is unchecked (i.e., the benchmark cannot), then the change in wording may occur. A two-way I return pairs.

### 2.3 7.3 – Breach remediation costs clause

| Item | Redline (§7.3) | Playbook position |
|---|---|---|
| **"... regardless of the cause of such breach"** | **Reject** (playbook item 7.3 – rejected only). Any such language regardless of cause is blamed free, organizes “the Act of … breach”, which is property of the provider. | Playbook (item 7.3): **Reject**. Language is “regardless of the cause”; removes deterrence of fault‑allocation; unbalanced against an uncapped cost. |
| **Reason** | 28‑P (necessary and sufficient), 28‑2, and SOB. | See playbook. |
| Fallback | No fallback — acceptable terms are mapped to the MSA framework (existing total). |
| Escalation | Mandatory – escalate to David Hargrove regardless of deal size or ARR. It will become part of the documentation once the cost‑shifting clause is removed and the above clause is dropped; or the draft can ask “If the counterparty will not accept a cost‑free framework, the negotiation must be escalated to David Hargrove with a recommendation to decline to proceed.” |
| MC‑10 | quantifier. MC. if. .acc...

##

## 3. Deviations Acceptable with Modification (Moderate Risk)

### 3.1 5.3/5.4 – Extended timelines

The redline keeps the same forms and objection grounds:

| Item | Redline (§5.3–5.4) | Template (§5.2/5.3) | Playbook position |
|---|---|---|---|
| Notice period | 60 days (vs 30) | 30 days | Acceptable with Modification – Pinnacle counters at the “outer boundary”: 45‑day notice with a **20‑day** objection window (playbook fallback A‑2: “Processor shall notify Controller *at least 45 calendar days prior*” and “*Controller shall have 20 calendar days* from receipt to raise an objection”).
| Objection outcome | Same mechanism, only “reasonable grounds” (same notice; same objection)
| Escalation triggers | Deals >1M ARR: reverse the time caps (it is still, but at most accepted at or above the cap). Deals > 2M: David flag.
| Position, reason: | Notice of 60+ days, or objection window ≥ 30, is “overly long and materially impairs Pinnacle’s ability to... continuously make, and create new precedent pressure”. MC‑07. MC‑11. If any change to the notification/objection rights is requested, the playbook’s item 4.3 (p. A3‑A5) automatically requires escalation. Draft accordingly. |


### 3.2 4.2 – Confidentiality survival

| Item | Redline (§4.2) | Template (§4.2) | Playbook position |
|---|---|---|---|
| **Survival period** | **"Survive termination of the individual's... employment or engagement for no less than five (5) years"** | Survives termination *no less than five (5) years* (previously open‑ended) – the redline has the same five‑year structure, but moves it to the front of the clause. | Accept ≤ 5 years (M). Anything above 5 is replaced with our counter: exactly five (years) on renewal, and the client can receive increment‑for‑extra service = we add a nuance per the Standard for ARR >2M (em.
* not the lines ]. this is return
.. . Mod . [ (250) (1 uniformly.
& accept, and we will hold only the deadline, but the act is not “you & let 5.8..., but with this the redlines.
**Wording** — Accept the five‑year figure but add: *"Survive for no less than five (5) years" as a cap, and expand the provision: *"processor must be bound by commitment even after termination of the individual 's employment, agency, or contractor engagement"* – see template §4.2, then per playbook modify for 5 years with expansion; governance slot: For ARR  > 2M David esc.. t, but expense → add: *"including third‑party access restrictions"*, add that the NDA must bind guests, vendors, etc., = accept, clause is we process with 5.-year.
**Or, also expand or add that the confidentiality obligation survives the termination of the individual's employment, agency, or contractor engagement** → *replace the redline figure (it is already in the clause) simply read *"including without contract, statutory duty, or professional obligation"* – restriction.

### 3.6 6.1 – Certification maintenance and lapses

| Item | Redline (§6.1) | Template (§6.1) | Playbook position |
|---|---|---|---|
| Maintain cert | **"Processor shall maintain at all times during the term ISO 27001 certification and SOC 2 Type II attestation, and shall promptly notify Controller if either certification or attestation lapses or is revoked"** | N/A : Annex II (existing) is descriptive; commitments are in the body elsewhere, not the §6.1 covenant. | Accept with Modification. Accept the covenant – the Notification wording can stay as "promptly", but we have the escape hatch: rather than a fixed‑day cap, we accept *"without undue delay"* or *"without delay"* to cover re‑certification windows, longer audit periods, and inter‑jurisdictional remediation – i.e. we keep the content but change the trigger temporality slot. But the changes. and also includes *but also* re‑cure: also include a *cure period of 180 days* (if it is a certification lapse) **before any termination right is triggered** (playbook and our counterparties who “signed it (correct that I fixed. A‑6: replace the / with a / **}), invalidation.
Actually see: the playbook mods the certification‑controll zone, making the notification more persistent, and adds the cure period. Excellently, has been adding; we keep the current MC‑08 for escape. The notification period. . on.
*.


## 
## 4. Deviations Accepted (low risk / not analyzed)

* ...


## 5. Sub-processor situation and transfer matrix

### 5.1 – Annex III current list

### 5.2 – International transfers (SCC / IC‑TA)

## 6. Appendix: fall-back language

*...

## 7. Appendix: escalation matrix

*...

## 8. Execution block

```