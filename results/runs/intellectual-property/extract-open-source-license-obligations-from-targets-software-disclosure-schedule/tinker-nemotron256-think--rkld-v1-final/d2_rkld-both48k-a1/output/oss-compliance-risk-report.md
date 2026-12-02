# OSS Compliance Risk Report

**Nexagen Systems, Inc. — Open Source Software Compliance Diligence**

**Prepared for:** Whitmore Capital Partners Fund V, L.P.
**Prepared by:** Calloway Breck & Stein LLP
**Report Date:** April 2025

---

## 1. Executive Summary

This report presents a comprehensive compliance risk assessment of the open source software (OSS) landscape at Nexagen Systems, Inc. ("Nexagen" or the "Company") in connection with the proposed acquisition by Whitmore Capital Partners Fund V, L.P. The assessment is based on six source documents:

- **Target Company OSS Disclosure Schedule** (Schedule 3.14(d) to the Equity Purchase Agreement, dated April 22, 2025)
- **SCA Scan Report** by Oakmere Technology Consulting LLC (dated April 10, 2025)
- **Software Bill of Materials (SBOM)** (dated March 1, 2025)
- **Intellectual Property Representations (IP Reps)** (Section 3.14 of the Equity Purchase Agreement, dated April 14, 2025)
- **Architecture Memo** (NexaEdge Architecture Memo, undated)
- **Email Chain** (Marcus Vail to David Aronov, April 18, 2025)

**Key Findings:**

1. **2 Critical License Mischaracterizations** — The Schedule 3.14(d) inaccurately characterizes FFmpeg as LGPL-2.1 (it is GPL-2.0-or-later due to x264 linkage) and InfluxDB as MIT (it is Apache-2.0 with TSM patent grant restrictions).

2. **8 Undisclosed Components** — Components present in NEXAEdge container images but absent from the Schedule and/or SBOM:
   - GNU Readline (GPL-2.0-or-later) — HIGH risk, copyleft triggered
   - libgcc_s (GPL-3.0 with GCC exception) — HIGH risk, exception applicability unknown
   - GNU libiconv (LGPL-2.1-or-later) — MEDIUM-HIGH risk, dynamic linking may satisfy requirements
   - cAdvisor (Apache-2.0) — LOW-MEDIUM risk
   - Lottie-web (MIT) — LOW risk, SaaS-only
   - json-c (MIT) — LOW risk, in SBOM but not Schedule
   - highlight.js (BSD-3-Clause) — LOW risk, in SBOM and Schedule
   - snappy (BSD-3-Clause) — LOW risk, in SBOM but not Schedule

3. **3 Copyleft-licensed components distributed in NexaEdge** — BusyBox (GPL-2.0-only), FFmpeg/x264 (GPL-2.0-or-later), GNU Readline (GPL-2.0-or-later), GNU libiconv (LGPL-2.1-or-later), and potentially libgcc_s (GPL-3.0 with GCC exception).

4. **2 Material License Discrepancies** — FFmpeg and InfluxDB license designations are incorrect in the Schedule.

5. **No formal OSS governance** — No formal policy, no automated SCA tools, no compliance training.

6. **AGPL and SSPL exposure** — Grafana (AGPL-3.0), Elasticsearch (SSPL-1.0), and MongoDB (SSPL-1.0) are deployed internally for SaaS products.

7. **Modified components** — ONNX Runtime (2,400 lines of proprietary code) and OpenCV (1,800 lines of proprietary code) are modified and distributed with NexaEdge.

8. **Stale code** — FreeRTOS is present in a stale repository but not deployed.

9. **Significant compliance exposure** — The concentration of copyleft-licensed components in the distributed NexaEdge product creates material compliance risk, particularly GPL obligations that require source code disclosure.

10. **Transaction exposure** — The EPA representations in Section 3.14(d) state the Schedule is "complete and accurate" and the Company is "in compliance in all material respects with all terms and conditions of all open source licenses." The discrepancies and omissions above represent material inaccuracies that could constitute breach of the EPA.

---

## 2. Overview of Source Documents

### 2.1 Schedule 3.14(d) — Open Source Software Schedule

The Schedule lists 43 open source components across three Company Products (NexaRoute, NexaVision, NexaEdge). The Schedule is based on the Company's internal SBOM generated on March 1, 2025. The Schedule claims the Company has "identified a total of forty-three (43) open source software components incorporated into or distributed with Company Products."

### 2.2 Oakmere SCA Scan Report (April 10, 2025)

The SCA scan identified 51 unique components across all repositories and distributed artifacts. The Oakmere scan post-dated the Schedule by two weeks, allowing a post-hoc comparison. The Oakmere scan identified 8 components not in the Schedule and 2 license mischaracterizations.

### 2.3 SBOM (March 1, 2025)

The internal SBOM lists 46 components. It overlaps with the Schedule for 43 components (per the report's comparison), but misses 3 components (json-c, snappy, highlight.js) that the SCA scan also found.

### 2.4 IP Reps (Section 3.14 of EPA)

Section 3.14(d) requires a "complete and accurate list of all Open Source Software incorporated into, integrated with, linked to, bundled with, or distributed with any Company Product." Section 3.14(e) requires an "SBOM generated on or about March 1, 2025, using commercially available software composition analysis tools." Section 3.14(f) requires compliance "in all material respects with all terms and conditions of all open source licenses applicable to the Open Source Software used in, incorporated into, integrated with, linked to, or distributed with the Company Products."

### 2.5 Architecture Memo

The architecture memo describes the three products and their deployment models. NexaEdge is the only product distributed as Docker containers to customer premises.

### 2.6 Email Chain (April 18, 2025)

The email from Marcus Vail (CTO) to David Aronov (Calloway Breck) provides admissions and explanations about OSS governance:
- No formal OSS policy
- No automated SCA tools in CI/CD
- SBOM was first comprehensive inventory (manual, March 2025)
- No formal approval/review process
- Attribution/notices not included in Docker containers
- FreeRTOS was "evaluated, not deployed"
- ONNX Runtime and OpenCV have custom modifications (2,400 and 1,800 lines of proprietary code)
- No formal OSS training
- Grafana used internally, not customer-facing

---

## 3. Critical Findings

### 3.1 Critical Finding CF-001: FFmpeg Build Configuration Triggers GPL-2.0 Contamination via x264

**Component:** FFmpeg v6.0 (Entry #10 in Schedule 3.14(d))

**Product:** NexaEdge (distributed to customers as Docker containers)

**Schedule 3.14(d) States:** License: LGPL-2.1; Usage: "Dynamically linked, unmodified"

**Oakmere Finding:** The FFmpeg build script includes `--enable-libx264` flag. x264 is licensed under GPL-2.0-or-later. Enabling this flag, combined with `--enable-gpl`, causes the resulting FFmpeg binary to be governed by GPL-2.0-or-later, not LGPL-2.1.

**Impact:** The effective license for the FFmpeg binary as built and distributed in NexaEdge is GPL-2.0-or-later. This constitutes a material license mischaracterization in the Disclosure Schedule. Because NexaEdge is distributed to customers, the GPL-2.0 obligations are triggered under Section 3 of the GPL-2.0, which requires that the complete corresponding source code for the GPL-covered work be made available to recipients of the binary distribution.

**Recommendation:** Counsel should assess whether the FFmpeg binary can be rebuilt without the `--enable-libx264` flag, thereby reverting the FFmpeg license to LGPL-2.1, and whether an alternative non-GPL video codec (such as the permissively licensed libaom for AV1 or libvpx for VP9) can be substituted for x264. If the x264 linkage is required, GPL-2.0 compliance procedures must be implemented for all NexaEdge distributions.

### 3.2 Critical Finding CF-002: InfluxDB Server License Mischaracterization and TSM Patent Grant

**Component:** InfluxDB v2.7.3 (Entry #28 in Schedule 3.14(d))

**Product:** NexaEdge (embedded in NexaEdge binary; distributed to customers)

**Schedule 3.14(d) States:** License: MIT; Usage: "Embedded time-series DB; compiled into NexaEdge binary"

**Oakmere Finding:** The "MIT" license characterization is incorrect and incomplete. The MIT license applies only to the InfluxDB client libraries. The InfluxDB server v2.7.3 is licensed under Apache-2.0. Additionally, certain modules within InfluxDB v2.7.x are subject to the InfluxDB TSM patent grant, which contains field-of-use limitations.

**Impact:** The schedule's "MIT" designation is materially inaccurate. The Apache-2.0 license is substantively different from MIT in several respects, most notably the patent license grant with retaliation clause (Section 3). The TSM patent grant's field-of-use limitations could restrict Nexagen's (and Whitmore's post-acquisition) ability to use the InfluxDB TSM engine in applications or contexts outside the permitted field of use.

**Recommendation:** Counsel should require correction of the license designation from "MIT" to "Apache-2.0" with a notation regarding the TSM patent grant and its field-of-use restrictions. Obtain and review the specific terms of the InfluxDB TSM patent grant.

---

## 4. Undisclosed Components (Omission Risk)

### 4.1 High-Risk Undisclosed Components (Not in Schedule or SBOM)

| Component | Version | License | Product | Risk Level | Notes |
|-----------|---------|---------|---------|------------|-------|
| GNU Readline | 8.2 | GPL-2.0-or-later | NexaEdge | **HIGH** | Present in Alpine Linux base image; used by debugging shell (bash). GPL-2.0 obligations triggered upon distribution. |
| libgcc_s | 13.2 | GPL-3.0 with GCC exception | NexaEdge | **HIGH** | Statically linked in compiled Go/Rust binaries. Exception applicability depends on compilation toolchain. |
| GNU libiconv | 1.17 | LGPL-2.1-or-later | NexaEdge | **MEDIUM-HIGH** | Dynamically linked in container. LGPL-2.1 requires dynamic relinking capability. |

### 4.2 Medium-Risk Undisclosed Components (Not in Schedule or SBOM)

| Component | Version | License | Product | Risk Level | Notes |
|-----------|---------|---------|---------|------------|-------|
| cAdvisor | 0.47.3 | Apache-2.0 | NexaEdge | LOW-MEDIUM | Present in deployment scripts; container monitoring agent. |

### 4.3 Low-Risk Undisclosed Components (For disclosure completeness only)

| Component | Version | License | Product | Risk Level | Notes |
|-----------|---------|---------|---------|------------|-------|
| Lottie-web | 5.12.2 | MIT | NexaVision | LOW | Present in frontend bundle. NexaVision is SaaS-only. |
| json-c | 0.17 | MIT | NexaEdge | LOW | In SBOM but not Schedule. Permissive license. |
| snappy | 1.1.10 | BSD-3-Clause | NexaEdge | LOW | In SBOM but not Schedule. Permissive license. |

---

## 5. License Identification Discrepancies

Two material license discrepancies were identified between the Oakmere SCA findings and the Schedule 3.14(d) designations:

| Component | Schedule 3.14(d) License | Oakmere-Determined License | Nature of Discrepancy |
|-----------|--------------------------|---------------------------|----------------------|
| FFmpeg v6.0 | LGPL-2.1 | GPL-2.0-or-later (due to x264 linkage) | Build configuration converts license from weak copyleft (LGPL) to strong copyleft (GPL). |
| InfluxDB v2.7.3 | MIT | Apache-2.0 (server) + InfluxDB TSM patent grant (field-of-use restrictions) | Client library is MIT; embedded server component is Apache-2.0 with patent grant restrictions. |

---

## 6. Product-Specific Risk Analysis

### 6.1 NexaEdge — Distributed Product (Highest Risk)

NexaEdge is the only Nexagen product distributed to customers as Docker containers. The compliance risk is significantly higher than the SaaS products because copyleft distribution triggers are directly applicable.

**Key Risk Components in NexaEdge:**

| Component | License | Risk Level | Notes |
|-----------|---------|------------|-------|
| BusyBox | GPL-2.0-only | HIGH | Included in Alpine Linux base image. Distributed to customers. GPL-2.0 source code obligations triggered. |
| FFmpeg/x264 | GPL-2.0-or-later | HIGH | Build configuration enables x264, converting FFmpeg to GPL-2.0-or-later. |
| GNU Readline | GPL-2.0-or-later | HIGH | Present in container image debugging shell. |
| GNU libiconv | LGPL-2.1-or-later | MEDIUM-HIGH | Dynamically linked. LGPL-2.1 requires source code availability and relinking. |
| libgcc_s | GPL-3.0 with GCC exception | HIGH (pending exception analysis) | Statically linked in binaries. Exception applicability unknown. |

**Total Copyleft-Licensed Components in NexaEdge Distribution:** At minimum 4 (BusyBox, FFmpeg/x264, GNU Readline, GNU libiconv) plus possibly libgcc_s.

**Revenue Contribution:** NexaEdge generated $8.9 million in revenue in fiscal year 2024 (18.86% of ARR).

### 6.2 NexaRoute — SaaS Product (Lower Risk)

NexaRoute is delivered exclusively as SaaS. Copyleft distribution triggers are generally not applicable to internal deployment, but SSPL/AGPL considerations apply:

| Component | License | Risk Level | Notes |
|-----------|---------|------------|-------|
| Elasticsearch | SSPL-1.0 | MEDIUM | Internal deployment; API layer exposes search functionality. SSPL "as a service" trigger. |
| MongoDB | SSPL-1.0 | MEDIUM | Internal deployment. No external exposure detected. |
| Grafana | AGPL-3.0 | LOW (but requires verification) | Internal monitoring; no customer-facing network endpoints. AGPL-3.0 network use provisions apply. |

### 6.3 NexaVision — SaaS Product (Lowest Risk)

NexaVision is delivered exclusively as SaaS. The frontend JavaScript bundle includes Rect, D3.js, Chart.js, Lodash, and Axios, plus the undisclosed Lottie-web and highlight.js (all permissive licenses).

| Component | License | Risk Level | Notes |
|-----------|---------|------------|-------|
| Lottie-web | MIT | LOW | Present in frontend bundle. NexaVision is SaaS-only. |
| highlight.js | BSD-3-Clause | LOW | Present in SBOM and Schedule. NexaVision is SaaS-only. |

---

## 7. Modified Components

### 7.1 ONNX Runtime (Entry #36)

- **License:** MIT
- **Modifications:** Custom inference operator added (~2,400 lines of proprietary Company code compiled into the ONNX Runtime library)
- **Compliance Impact:** MIT permits modification and redistribution without restriction, subject to MIT copyright notice and license text. However, the integration of 2,400 lines of proprietary code into an open source library creates a "blended work" that may complicate IP ownership representations under the EPA.

### 7.2 OpenCV (Entry #40)

- **License:** Apache-2.0
- **Modifications:** Custom image preprocessing module added (~1,800 lines of proprietary Company code)
- **Compliance Impact:** Apache-2.0 permits modification and redistribution, but imposes requirements: (a) modified files must bear prominent notices, (b) original NOTICE file must be retained, (c) Apache-2.0 license text must be included. Oakmere could not verify whether Nexagen maintains proper change notices.

---

## 8. Compliance Representations — Deficiencies

### 8.1 Schedule Based on Internal Review, No Third-Party Audit

The Schedule explicitly states: "The Company's review of open source components was conducted by the Company's internal engineering team using internal code review processes." No third-party SCA audit was conducted. The Oakmere report confirms this gap: "The Oakmere scan identified 8 components not in Schedule 3.14(d) and 5 of those 8 also do not appear in the Nexagen internal SBOM."

### 8.2 SBOM Generation Date and Scope

The SBOM was generated on March 1, 2025. The Schedule was delivered on April 22, 2025. The email from Marcus Vail confirms: "The SBOM we provided as part of diligence was actually the first comprehensive inventory we'd done — our DevOps team put it together manually back in early March." The email also states: "The Schedule lists FreeRTOS as 'evaluated, not deployed'... To my knowledge, FreeRTOS is not compiled into or deployed in any production build. I believe the evaluation branch is still sitting in our repo — we never cleaned it up."

### 8.3 No Formal OSS Governance

- No formal OSS policy
- No automated SCA or license scanning tools in CI/CD pipeline
- No formal approval/review process
- No compliance training for engineers
- No formal attribution/compliance notices in Docker containers

### 8.4 AGPL and SSPL Exposure

The Schedule acknowledges the Section 3.14(f) ("Compliance with License Terms") which states: "Nothing in this Section 3.14(d) limits the Company's obligations under Section 3.14(f) with respect to compliance with all applicable open source license terms, including the terms of the GNU Affero General Public License (which may be triggered by network interaction without distribution) and the Server Side Public License (which may be triggered by making the functionality of the licensed software available to third parties as a service)."

The Schedule's treatment of Grafana (AGPL-3.0) states: "AGPL-3.0. Deployed exclusively for internal Company use by the site reliability engineering (SRE) team. Not distributed or made available to customers or any third parties. No customer-facing dashboards are served by or through Grafana. AGPL-3.0 Section 13 network interaction provisions are not triggered because no external users interact with the Grafana instance."

Similarly, the Schedule states for Elasticsearch (SSPL-1.0) and MongoDB (SSPL-1.0): "internal use only; SSPL obligations are not triggered."

However, the Oakmere report flags: "Elasticsearch (SSPL-1.0)... NexaRoute's API layer exposes search functionality that routes queries to this Elasticsearch instance. SSPL implications should be assessed by counsel."

---

## 9. Recommendations

### 9.1 Immediate / Pre-Closing Actions

1. **Supplemental Disclosure Request** — Request supplemental disclosure from Nexagen to address the 8 undisclosed components and 2 license mischaracterizations.

2. **Engineering Team Inquiry** — Obtain definitive statements from Marcus Vail (CTO) or the responsible build engineer regarding: (a) the compiler toolchain used to produce NexaEdge binaries that statically link libgcc_s, (b) whether the bash shell and GNU Readline debugging dependency can be removed from production container images, and (c) whether FFmpeg can be rebuilt without the `--enable-libx264` flag.

3. **InfluxDB TSM Patent Grant Review** — Obtain and review the specific terms of the InfluxDB TSM patent grant to assess the scope of field-of-use restrictions.

4. **Grafana Network Access Verification** — Verify through network architecture review or technical diligence that the Grafana instance is not accessible to any external users or customers via any network path.

### 9.2 Disclosure Schedule Corrections

The following corrections to Schedule 3.14(d) should be required prior to closing:

- Add the 8 undisclosed components (entries 44–51) to the Schedule with accurate license designations, version numbers, product associations, and integration methods.
- Correct the FFmpeg license designation from "LGPL-2.1" to "GPL-2.0-or-later" (or "LGPL-2.1" if the FFmpeg build is corrected to remove x264 linkage).
- Correct the InfluxDB license designation from "MIT" to "Apache-2.0" with a notation regarding the TSM patent grant and its field-of-use restrictions.

### 9.3 Post-Closing Remediation

1. **Automated SCA Integration** — Implement automated SCA scanning in Nexagen's CI/CD pipeline to ensure all open source components (including those from container base images, system libraries, and transitive dependencies) are continuously identified and tracked.

2. **Open Source Compliance Program** — Implement a formal open source license compliance program, including attribution notices, license text distribution, source code offers (for GPL/LGPL-covered components), and NOTICE file maintenance (for Apache-2.0-covered components) for all distributed NexaEdge artifacts.

3. **Container Image Hardening** — Consider hardening the NexaEdge production container images to remove unnecessary build-time dependencies (bash, GNU Readline) and minimize the attack surface and license compliance footprint.

### 9.4 Legal and Transaction Recommendations

1. **Assess EPA Breach** — Determine whether the identified GPL compliance gaps and Disclosure Schedule inaccuracies constitute a breach or inaccuracy in the EPA Section 3.14(d) (open source disclosure) and/or Section 3.14(f) (compliance with open source license terms).

2. **Indemnity Carve-Out** — Consider whether the open source non-compliance exposure identified in this report warrants a specific indemnity carve-out, escrow arrangement, or purchase price adjustment separate from the general IP indemnity (currently capped at $23.6 million with a $500,000 deductible basket).

3. **SSPL-1.0 Exposure Assessment** — Assess the SSPL-1.0 exposure arising from Nexagen's deployment of Elasticsearch in connection with the NexaRoute SaaS platform. The scope of the SSPL's "as a service" trigger is a contested legal question.

---

## 10. Conclusion

The OSS compliance risk assessment reveals significant deficiencies in Nexagen's open source governance processes, particularly for the distributed NexaEdge product. Key findings include:

- **2 critical license mischaracterizations** (FFmpeg and InfluxDB) that convert the effective license from permissive to copyleft
- **8 undisclosed components** with 3 carrying copyleft licenses directly applicable to customer-distributed NexaEdge containers
- **4+ copyleft-licensed components** distributed in NexaEdge (BusyBox, FFmpeg/x264, GNU Readline, GNU libiconv, potentially libgcc_s)
- **No formal OSS governance** — no policy, no automated tools, no training
- **AGPL and SSPL exposure** in SaaS products (Grafana, Elasticsearch, MongoDB)
- **Modified components** (ONNX Runtime and OpenCV) integrated with proprietary code
- **Stale code** (FreeRTOS still in repository)
- **Schedule inaccuracies** — 8 components missing, 2 license designations incorrect
- **EPA representation risk** — The representations in Section 3.14(d) and 3.14(f) are materially inaccurate

The concentration of copyleft-licensed components in the distributed NexaEdge product creates material compliance risk. The disclosed GPL-2.0-or-later (FFmpeg/x264) and GPL-2.0-only (BusyBox) obligations trigger source code disclosure requirements for all customer-distributed containers. The EPA's representations that the Company is "in compliance in all material respects with all terms and conditions of all open source licenses" is not accurate given the identified gaps.

**Recommendation:** Proceed with acquisition contingent upon (a) supplemental disclosure addressing all identified gaps, (b) correction of the Disclosure Schedule, (c) engineering team confirmation of compliance measures for the critical findings, and (d) negotiation of appropriate indemnity or escrow arrangements to address the identified compliance exposure.

---

## Appendix A: Glossary of License Types

| License | SPDX Identifier | Category | Key Obligations |
|---------|----------------|----------|-----------------|
| MIT License | MIT | Permissive | Attribution (include copyright notice and license text). |
| BSD 2-Clause | BSD-2-Clause | Permissive | Attribution in source and binary distributions. |
| BSD 3-Clause | BSD-3-Clause | Permissive | Attribution; no use of contributor names for endorsement. |
| ISC | ISC | Permissive | Attribution (functionally equivalent to MIT). |
| Apache 2.0 | Apache-2.0 | Permissive | Attribution; NOTICE file preservation; change notices for modified files; patent grant with retaliation clause. |
| Boost 1.0 | BSL-1.0 | Permissive | Attribution required only for source distributions. |
| zlib | Zlib | Permissive | Attribution; modified versions must not be misrepresented. |
| libpng | libpng | Permissive | Similar to zlib License. |
| curl | curl | Permissive | MIT-style; attribution required. |
| Public Domain | — | No restrictions | No license obligations. |
| LGPL 2.1 | LGPL-2.1-only / LGPL-2.1-or-later | Weak Copyleft | Source code of the LGPL library must be available; programs linking to the library must allow relinking (typically satisfied by dynamic linking). |
| GPL 2.0 | GPL-2.0-only / GPL-2.0-or-later | Strong Copyleft | Complete corresponding source code must be provided to recipients of binary distributions. |
| GPL 3.0 with GCC Exception | GPL-3.0-only WITH GCC-exception-3.1 | Strong Copyleft (with exception) | GPL-3.0 obligations apply unless GCC Runtime Library Exception is triggered. |
| AGPL 3.0 | AGPL-3.0-only | Network Copyleft | All GPL-3.0 obligations plus: users interacting with the software over a network must be offered access to corresponding source code. |
| SSPL 1.0 | SSPL-1.0 | Source-Available (disputed) | If offering the software "as a service," must release source code for the entire service stack. |

---

## Appendix B: Comparison Table — Schedule vs. SBOM vs. Oakmere SCA

| # | Component | In Schedule 3.14(d)? | In Nexagen SBOM? | Oakmere SCA Found? |
|---|-----------|----------------------|-----------------|-------------------|
| 1-43 | All disclosed components | Y | Y | Y |
| 44 | GNU Readline 8.2 | N | N | Y |
| 45 | GCC Runtime Library (libgcc_s) 13.2 | N | N | Y |
| 46 | GNU libiconv 1.17 | N | N | Y |
| 47 | json-c 0.17 | N | Y | Y |
| 48 | cAdvisor 0.47.3 | N | N | Y |
| 49 | Lottie-web 5.12.2 | N | N | Y |
| 50 | highlight.js 11.9.0 | N | Y | Y |
| 51 | snappy 1.1.10 | N | Y | Y |

**Totals:** Schedule 43 (84.3%), SBOM 46 (90.2%), Oakmere SCA 51 (100.0%)

**Key Gaps:** 8 entries missing from Schedule; 5 missing from both Schedule and SBOM; 3 of those 5 carry copyleft licenses.

---

## Appendix C: OSS Components With Copyleft Obligations in NexaEdge

| Component | Version | License | Product | Integration Method | Distribution Status | Risk Level |
|-----------|---------|---------|---------|-------------------|-------------------|------------|
| BusyBox | 1.36.1 | GPL-2.0-only | NexaEdge | Included in Docker container base image (Alpine Linux) | Distributed to customers | HIGH |
| FFmpeg/x264 | 6.0 | GPL-2.0-or-later | NexaEdge | Compiled into NexaEdge binary | Distributed to customers | HIGH |
| GNU Readline | 8.2 | GPL-2.0-or-later | NexaEdge | Present in container image; debugging shell (bash) | Distributed to customers | HIGH |
| GNU libiconv | 1.17 | LGPL-2.1-or-later | NexaEdge | Dynamically linked in container | Distributed to customers | MEDIUM-HIGH |
| libgcc_s | 13.2 | GPL-3.0 with GCC exception | NexaEdge | Statically linked in compiled Go/Rust binaries | Distributed to customers | HIGH (pending exception analysis) |

---

**Report Certification:** This report was prepared by Calloway Breck & Stein LLP at the direction of Whitmore Capital Partners Fund V, L.P. for use in connection with the proposed acquisition of Nexagen Systems, Inc. The findings, observations, and recommendations contained herein are based on the source documents listed above.

**Confidentiality:** This report is confidential and privileged. Distribution is limited to the intended recipients and their counsel.