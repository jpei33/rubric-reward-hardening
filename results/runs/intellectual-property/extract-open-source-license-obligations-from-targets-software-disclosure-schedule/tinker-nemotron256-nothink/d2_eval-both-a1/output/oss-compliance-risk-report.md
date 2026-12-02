# OSS Compliance Risk Report

## Executive Summary

This report provides a comprehensive compliance risk analysis of open source software (OSS) components across Nexagen Systems, Inc.'s product portfolio (NexaRoute, NexaVision, and NexaEdge), based on review of the Schedule 3.14(d) OSS Disclosure Schedule, the Oakmere Technology Consulting SCA scan report (OTC-2025-0418, dated April 10, 2025), the internal SBOM generated March 1, 2025, the IP representations in the Equity Purchase Agreement, and the internal architecture memo.

The analysis identifies significant compliance gaps between the disclosed OSS inventory and the actual components present in distributed products, with critical license mischaracterizations and undocumented copyleft components that pose material transaction risk.

---

## 1. Source Document Comparison

### 1.1 Three-Way Overlap Analysis

| Source | Components Identified | Percentage of Total (51) |
|---|---|---|
| Schedule 3.14(d) | 43 | 84.3% |
| Nexagen Internal SBOM (March 1, 2025) | 46 | 90.2% |
| Oakmere SCA Scan | 51 | 100.0% |

### 1.2 Discrepancy Categories

**Components in Schedule ∩ SBOM ∩ Oakmere SCA: 43 components**
- Complete overlap among all three sources for the 43 disclosed entries
- Indicates the core disclosed set is internally consistent, but incomplete

**SBOM ∩ Oakmere SCA, but NOT in Schedule: 3 components**
- json-c (MIT), snappy (BSD-3-Clause), highlight.js (BSD-3-Clause)
- Known to Nexagen's DevOps team via SBOM but not carried forward into the Disclosure Schedule
- All carry permissive licenses — compliance risk limited to attribution, but disclosure gap is significant

**Oakmere SCA Only (NOT in Schedule, NOT in SBOM): 5 components**
- GNU Readline (GPL-2.0-or-later), libgcc_s (GPL-3.0 with GCC-exception-3.1), GNU libiconv (LGPL-2.1-or-later), cAdvisor (Apache-2.0), Lottie-web (MIT)
- Not identified by any of Nexagen's internal processes
- **Three carry copyleft licenses directly relevant to NexaEdge distribution**

**Schedule ∩ SBOM, but NOT in Oakmere SCA: 0 components**
- All components listed in Schedule and SBOM were confirmed by Oakmere scan

---

## 2. Critical Findings

### 2.1 Critical Finding CF-001: FFmpeg / x264 GPL Contamination

| Aspect | Detail |
|---|---|
| Component | FFmpeg v6.0 (Entry #10, Schedule 3.14(d)) |
| Product | NexaEdge (distributed to customers as Docker containers) |
| Schedule 3.14(d) States | License: LGPL-2.1; Usage: "Dynamically linked, unmodified" |
| Oakmere Finding | FFmpeg build configuration enables `--enable-libx264` flag; x264 is licensed under GPL-2.0-or-later; enabling GPL-licensed components converts the entire FFmpeg binary to GPL-2.0-or-later |
| Effective License | **GPL-2.0-or-later** (not LGPL-2.1 as stated) |
| Impact | GPL-2.0 source code disclosure obligations triggered for all NexaEdge distributions |
| Schedule Character | Material license mischaracterization |
| Recommendation | Rebuild FFmpeg without x264 linkage, or implement GPL-2.0 compliance procedures (source code offer/provision for all recipients) |

### 2.2 Critical Finding CF-002: InfluxDB License Mischaracterization and TSM Patent Grant

| Aspect | Detail |
|---|---|
| Component | InfluxDB v2.7.3 (Entry #28, Schedule 3.14(d)) |
| Product | NexaEdge (embedded in binary; distributed to customers) |
| Schedule 3.14(d) States | License: MIT |
| Oakmere Finding | MIT license applies only to InfluxDB client libraries; the embedded server component is licensed under Apache-2.0; certain TSM storage engine modules subject to InfluxDB TSM patent grant with field-of-use restrictions |
| Effective License | **Apache-2.0** (server) + TSM patent grant restrictions |
| Impact | Materially different license from stated MIT; patent retaliation clause in Apache-2.0; field-of-use limitations on TSM patent grant |
| Schedule Character | License designation incorrect and incomplete |
| Recommendation | Correct Schedule to "Apache-2.0" with notation regarding TSM patent grant; review patent grant scope; assess field-of-use applicability |

### 2.3 High-Risk Undisclosed Components

| Component | Version | License | Product | Risk Level | In SBOM? | Copyleft? |
|---|---|---|---|---|---|---|
| GNU Readline | 8.2 | GPL-2.0-or-later | NexaEdge | **HIGH** | No | Yes |
| GCC Runtime Library (libgcc_s) | 13.2 | GPL-3.0 with GCC-exception-3.1 | NexaEdge | **HIGH** (pending) | No | Yes (with exception) |
| GNU libiconv | 1.17 | LGPL-2.1-or-later | NexaEdge | **MEDIUM-HIGH** | No | Yes |

**GNU Readline (v8.2):** Present in NexaEdge Docker container image within Alpine Linux filesystem layer, as dependency of bash binary used as debugging/support shell. Triggers GPL-2.0 source code disclosure obligations for distributed container. Not disclosed in Schedule or SBOM.

**GCC Runtime Library (libgcc_s) (v13.2):** Statically linked in compiled Go/Rust binaries within NexaEdge containers. GPL-3.0 with GCC Runtime Library Exception. Applicability of exception depends on whether NexaEdge binaries were compiled with GCC or a compatible compiler. If exception does not apply, full GPL-3.0 copyleft obligations triggered including "Installation Information" obligations under GPL-3.0 Section 6.

**GNU libiconv (v1.17):** Dynamically linked in NexaEdge container image. LGPL-2.1-or-later obligations triggered; dynamic linking may satisfy relinking requirement but full compliance requires: (a) inclusion of LGPL license text, (b) prominent notice of LGPL usage, (c) source code of LGPL-covered library made available.

### 2.4 Modified Component License Implications

| Component | Stated License | Modifications | License Compliance Requirements |
|---|---|---|---|
| ONNX Runtime | MIT | Custom operator (~2,400 lines proprietary code) compiled into library | MIT permits modification/reproduction with inclusion of copyright notice and license text in all copies or substantial portions |
| OpenCV | Apache-2.0 | Custom image preprocessing module (~1,800 lines proprietary code) integrated into build | Apache-2.0 requires: (a) prominent change notices on modified files, (b) original NOTICE file retained/distributed, (c) Apache-2.0 license text included |

---

## 3. Product-Specific Risk Assessment

### 3.1 NexaEdge — Distributed Product (Highest Risk)

**Risk Concentration:** NexaEdge is the only Nexagen product distributed to customers as Docker containers, triggering all license obligations associated with distribution.

**Copyleft-licensed Components in NexaEdge Distribution (at minimum):**
- BusyBox (GPL-2.0-only) — included in Alpine Linux base image
- FFmpeg/x264 (GPL-2.0-or-later) — build configuration conversion
- GNU Readline (GPL-2.0-or-later) — debugging shell dependency
- GNU libiconv (LGPL-2.1-or-later) — dynamically linked system library
- libgcc_s (GPL-3.0 with GCC-exception-3.1) — statically linked runtime (exception applicability unknown)

**Revenue Impact:** NexaEdge generated $8.9M ARR in FY2024 (~18.86% of total $47.2M ARR)

**Modified Components:**
- ONNX Runtime (MIT) — 2,400 lines proprietary code compiled in
- OpenCV (Apache-2.0) — 1,800 lines proprietary code integrated

**Key Compliance Concerns:**
1. FFmpeg binary effectively GPL-2.0-or-later due to x264 linkage — source code must be made available to all NexaEdge recipients
2. GNU Readline in production container images — GPL-2.0 obligations triggered; determine if bash shell is removable
3. libgcc_s applicability unknown — requires engineering statement on compilation toolchain
4. GNU libiconv dynamic linking — must verify LGPL relinking requirements satisfied (notices, source availability)

### 3.2 NexaRoute — SaaS Product (Lower Risk)

**Key Observations:**
- Elasticsearch (SSPL-1.0) deployed internally; Oakmere observed NexaRoute's proprietary API layer exposes search functionality routing queries to Elasticsearch. Whether this constitutes offering SSPL-licensed software "as a service" is a legal question requiring counsel analysis.
- MongoDB (SSPL-1.0) deployed internally as database; no external exposure detected
- Grafana (AGPL-3.0) deployed internally for monitoring; AGPL-3.0 network-use copyleft under Section 13 requires source code offer to network users; verification needed that no customer-accessible network path to Grafana exists

**All other NexaRoute components** carry permissive licenses (MIT, BSD-3-Clause, Apache-2.0, ISC, PostgreSQL License, curl License) and are used exclusively in SaaS deployment. Minimal compliance risk, limited to standard internal attribution obligations.

### 3.3 NexaVision — SaaS Product (Lowest Risk)

**Key Observations:**
- Frontend bundle includes Redisclosed components: React, D3.js, Chart.js, Lodash, Axios, plus Lottie-web and highlight.js (undisclosed, permissive licenses)
- Shares backend infrastructure with NexaRoute; same SSPL and AGPL observations apply
- No NexaVision-specific compliance risks beyond disclosure gaps for Lottie-web and highlight.js
- Overall compliance risk minimal — all NexaVision-specific components carry permissive licenses

---

## 4. Disclosure Schedule Corrections Required

The following corrections to Schedule 3.14(d) should be required prior to closing:

1. **Add 8 undisclosed components** (entries 44-51) with accurate license designations, version numbers, product associations, and integration methods
2. **Correct FFmpeg license** from "LGPL-2.1" to "GPL-2.0-or-later" (or "LGPL-2.1" if FFmpeg build corrected to remove x264 linkage prior to Schedule update)
3. **Correct InfluxDB license** from "MIT" to "Apache-2.0" with appropriate notation regarding TSM patent grant and field-of-use restrictions
4. **Include GPL compliance procedures** for all GPL/LGPL-covered components in distributed NexaEdge artifacts
5. **Document modification compliance** for ONNX Runtime and OpenCV modified components (NOTICE files, change notices)

---

## 5. Recommendations

### 5.1 Immediate / Pre-Closing Actions

1. **Supplemental Disclosure Request** — Request Nexagen provide supplemental disclosure addressing the 8 undisclosed components and 2 license mischaracterizations (FFmpeg, InfluxDB)

2. **Engineering Team Inquiry** — Obtain definitive statements from Nexagen engineering (Marcus Vail, CTO) regarding:
   - Compiler toolchain used for NexaEdge binaries statically linking libgcc_s
   - Whether bash shell and GNU Readline debugging dependency can be removed from production container images
   - Whether FFmpeg can be rebuilt without `--enable-libx264` flag

3. **InfluxDB TSM Patent Grant Review** — Obtain and review specific terms of InfluxDB TSM patent grant to assess field-of-use restriction scope and implications

4. **Grafana Network Access Verification** — Verify through network architecture review that Grafana instance is not accessible to any external users or customers via any network path

### 5.2 Disclosure Schedule Corrections

- Add all 8 undisclosed components with accurate designations
- Correct FFmpeg and InfluxDB license designations
- Update modification summaries for ONNX Runtime and OpenCV

### 5.3 Post-Closing Remediation

1. **Implement Automated SCA Integration** — Integrate automated SCA scanning into Nexagen's CI/CD pipeline to identify all OSS components including those from container base images, system libraries, and transitive dependencies

2. **Establish Open Source Compliance Program** — Formal program including:
   - Attribution notices and license text distribution
   - Source code offers (for GPL/LGPL-covered components)
   - NOTICE file maintenance (for Apache-2.0-covered components)
   - Container image hardening to remove unnecessary build-time dependencies

3. **Container Image Hardening** — Remove unnecessary dependencies (bash, GNU Readline) from production NexaEdge container images to minimize license compliance footprint and attack surface

### 5.4 Legal and Transaction Recommendations

1. **Assess EPA Representation Breach** — Determine whether identified GPL compliance gaps and Schedule inaccuracies constitute breach/inaccuracy in EPA Section 3.14(d) (open source disclosure) and/or Section 3.14(f) (compliance with open source license terms)

2. **Consider Indemnity Carve-Out** — Evaluate whether open source non-compliance exposure warrants specific indemnity carve-out, escrow arrangement, or purchase price adjustment separate from general IP indemnity (currently capped at $23.6M with $500K deductible basket per draft EPA terms)

3. **SSPL-1.0 Exposure Assessment** — Independent legal analysis of whether NexaRoute's architecture (proprietary API layer mediating access to Elasticsearch) constitutes offering SSPL-licensed software "as a service"

---

## 6. Conclusion

The OSS compliance review reveals significant gaps between the disclosed inventory in Schedule 3.14(d) and the actual components present in Nexagen's distributed products. Five components undetected by Nexagen's internal processes carry copyleft licenses relevant to the NexaEdge distributed product, and two critical license mischaracterizations (FFmpeg LGPL-2.1 → GPL-2.0-or-later, InfluxDB MIT → Apache-2.0) materially alter the compliance landscape.

The concentration of copyleft-licensed components in NexaEdge — a product representing ~18.86% of revenue and the only Nexagen product distributed to customers — presents material transaction risk that must be addressed before closing. Key risk areas requiring immediate attention are: (1) FFmpeg/x264 GPL contamination and source code disclosure obligations, (2) GNU Readline presence in production containers, (3) libgcc_s compilation toolchain determination, and (4) GNU libiconv LGPL compliance validation.

A formal open source compliance program and automated SCA integration are strongly recommended as post-closing remediation to prevent recurrence and ensure ongoing license compliance for all Nexagen products.

---

*Report prepared based on analysis of: Schedule 3.14(d) to EPA (April 22, 2025), Oakmere SCA Report OTC-2025-0418 (April 10, 2025), Nexagen Internal SBOM (March 1, 2025), Equity Purchase Agreement Section 3.14 (April 14, 2025), and NexaEdge Architecture Memo (April 15, 2025).*

*This report is provided for informational purposes only and does not constitute legal advice. Legal analysis of license obligations and transactional risk allocation should be performed by qualified counsel.*