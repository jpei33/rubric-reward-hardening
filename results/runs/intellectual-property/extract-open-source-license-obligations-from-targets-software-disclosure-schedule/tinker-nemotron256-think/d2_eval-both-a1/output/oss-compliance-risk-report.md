# OSS Compliance Risk Report

## Executive Summary

This report comprehensively reviews the target company Nexagen Systems, Inc.'s open source software (OSS) disclosure schedule, software bill of materials (SBOM), software composition analysis (SCA) scan results, IP representations, architecture memo, and email chain regarding OSS governance practices. The review was conducted in connection with the proposed acquisition of Nexagen by Whitmore Capital Partners Fund V, L.P., as defined in the Equity Purchase Agreement dated April 14, 2025, particularly Section 3.14 (Intellectual Property) and related Schedule 3.14(d).

**Overall Risk Assessment: HIGH**. Nexagen lacks formal OSS governance, automated scanning, and comprehensive disclosure. Eight (8) open source components identified by independent scanning are absent from both the Disclosure Schedule and the internal SBOM. Three of these carry copyleft licenses (GPL-2.0-or-later, GPL-3.0, LGPL-2.1-or-later) and are distributed within NexaEdge, a product shipped to customers as Docker containers. Additionally, two (2) license mischaracterizations were identified that reverse the copyleft risk profile (FFmpeg: LGPL-2.1 stated vs. GPL-2.0-or-later actual; InfluxDB: MIT stated vs. Apache-2.0 actual).

## Key Findings

### 1. Governance Deficiencies (from email chain)

- **No formal OSS policy**: Nexagen has no written OSS policy or governance framework. License review decisions are made informally at the engineering level with no formal checklist or written approval record.
- **No automated tooling**: No SCA or license scanning tools in CI/CD pipeline. The SBOM was generated manually in early March 2025 as a one-time diligence effort.
- **Informal approval process**: Engineers discuss new libraries with team leads or the CTO. No legal counsel involvement in OSS decisions.
- **No training**: No formal OSS license compliance training for engineers. Reliance on "institutional knowledge" and informal best practices.
- **Attribution gaps**: NexaEdge Docker containers lack license notices or attribution documents bundled with distributed products.

### 2. Schedule 3.14(d) — Disclosure Schedule (43 components)

The Disclosure Schedule lists 43 OSS components across three products (NexaRoute, NexaVision, NexaEdge). Key observations:

- **NexaEdge is the only distributed product** — copyleft obligations are triggered on distribution.
- **Two modified components**: ONNX Runtime (custom 2,400-line inference operator) and OpenCV (custom 1,800-line image preprocessing module).
- **License summaries**:
  - Permissive licenses (MIT, BSD-2/3-Clause, Apache-2.0, ISC, zlib, etc.): ~36 components
  - Weak copyleft (LGPL-2.1, MPL-2.0): 2 components (FFmpeg, RabbitMQ client)
  - Strong copyleft (GPL-2.0-only, AGPL-3.0): 3 components (BusyBox, Linux kernel, Grafana)
  - Source-available/non-OSI (SSPL-1.0): 2 components (Elasticsearch, MongoDB — internal use only)
  - Dual-licensed (MIT OR Apache-2.0): 1 component (Serde)

### 3. SBOM vs. SCA Discrepancies (from SBOM and Oakmere SCA report)

The Nexagen internal SBOM (March 1, 2025) lists **46 components**. Oakmere's SCA scan (April 8, 2025) identified **51 components**. Key discrepancies:

- **8 components identified by Oakmere but absent from Schedule 3.14(d)**:
  - GNU Readline 8.2 (GPL-2.0-or-later) — NexaEdge, debugging shell
  - GCC Runtime Library libgcc_s 13.2 (GPL-3.0 with GCC exception) — NexaEdge, statically linked
  - GNU libiconv 1.17 (LGPL-2.1-or-later) — NexaEdge, dynamically linked
  - json-c 0.17 (MIT) — NexaEdge, in SBOM only
  - cAdvisor 0.47.3 (Apache-2.0) — NexaEdge, deployment scripts
  - Lottie-web 5.12.2 (MIT) — NexaVision, frontend bundle
  - highlight.js 11.9.0 (BSD-3-Clause) — NexaVision, in SBOM only
  - snappy 1.1.10 (BSD-3-Clause) — NexaEdge, in SBOM only

- **5 components undetected by any Nexagen internal process** (not in Schedule or SBOM): GNU Readline, libgcc_s, GNU libiconv — all copyleft and distributed in NexaEdge.

### 4. Critical License Mischaracterizations (from Oakmere SCA report)

#### Critical Finding CF-001: FFmpeg / x264 GPL Contamination

- **Schedule 3.14(d) states**: FFmpeg 6.0 licensed under LGPL-2.1, "Dynamically linked, unmodified"
- **Oakmere finding**: FFmpeg build configuration includes `--enable-libx264` flag, linking x264 (GPL-2.0-or-later). The effective license of the FFmpeg binary is **GPL-2.0-or-later**, not LGPL-2.1.
- **Impact**: GPL-2.0 source code disclosure obligations are triggered for all NexaEdge container distributions. The FFmpeg binary is distributed to customers within NexaEdge Docker containers.
- **Risk**: Material license mischaracterization. If x264 linkage is required, GPL compliance procedures (source code offer/distribution) must be implemented.

#### Critical Finding CF-002: InfluxDB License Mischaracterization and TSM Patent Grant

- **Schedule 3.14(d) states**: InfluxDB v2.7.3 licensed under MIT
- **Oakmere finding**: The MIT license applies only to InfluxDB **client libraries**. The InfluxDB **server** (the component embedded in NexaEdge) is licensed under **Apache-2.0**. Additionally, certain TSM storage engine modules are subject to the InfluxDB TSM patent grant with **field-of-use restrictions**.
- **Impact**: The license designation is materially inaccurate. Apache-2.0 includes an express patent license grant with a retaliation clause (termination if patent litigation is instituted). The TSM patent grant's field-of-use limitations could restrict future product development.
- **Risk**: License misstatement in the Disclosure Schedule; potential patent retaliation exposure.

### 5. GPL-Contaminated Components in NexaEdge Distribution

At minimum, four (4) copyleft-licensed components are distributed within NexaEdge containers:

| Component | License | Risk |
|-----------|---------|------|
| BusyBox | GPL-2.0-only | High (in Alpine base image) |
| FFmpeg/x264 | GPL-2.0-or-later | High (build configuration issue) |
| GNU Readline | GPL-2.0-or-later | High (debugging shell in container) |
| GNU libiconv | LGPL-2.1-or-later | Medium-High (dynamically linked) |
| libgcc_s | GPL-3.0 with GCC exception | Medium (pending toolchain verification) |

Additionally, Elasticsearch (SSPL-1.0) and MongoDB (SSPL-1.0) are deployed internally for NexaRoute but raise SSPL "as a service" questions when accessed through proprietary API layers.

### 6. Modified Components

Two OSS components have been modified by Nexagen and distributed in NexaEdge:

1. **ONNX Runtime** (MIT): Custom 2,400-line inference operator added. MIT permits modification without restriction, but attribution notices are required.
2. **OpenCV** (Apache-2.0): Custom 1,800-line image preprocessing module added. Apache-2.0 requires change notices on modified files and preservation of NOTICE files. Compliance with change-notice requirements could not be verified.

## Detailed Discrepancy Analysis

### Components in Schedule but Not in Oakmere SCA: None
All 43 Schedule-listed components were confirmed by the Oakmere SCA scan.

### Components in SBOM ∩ Oakmere SCA but NOT in Schedule: 3

- json-c (MIT) — in SBOM only, permissive license
- snappy (BSD-3-Clause) — in SBOM only, permissive license  
- highlight.js (BSD-3-Clause) — in SBOM only, permissive license

These were known to Nexagen's DevOps team but not carried forward into the legal disclosure.

### Components in Oakmere SCA Only (NOT in Schedule, NOT in SBOM): 5

- GNU Readline (GPL-2.0-or-later) — **HIGH RISK**, copyleft, distributed
- libgcc_s (GPL-3.0 with GCC exception) — **HIGH RISK** (pending exception analysis), copyleft, distributed
- GNU libiconv (LGPL-2.1-or-later) — **MEDIUM-HIGH RISK**, copyleft, distributed
- cAdvisor (Apache-2.0) — LOW-MEDIUM RISK, not copyleft
- Lottie-web (MIT) — LOW RISK, permissive, SaaS-only

### Three-Way Comparison Summary

| Source | Components | Percentage |
|--------|-----------|------------|
| Schedule 3.14(d) | 43 | 84.3% |
| Nexagen Internal SBOM | 46 | 90.2% |
| Oakmere SCA Scan | 51 | 100.0% |

**Key gaps**: 8 components missed by both Schedule and SBOM; 5 of those 8 carry copyleft licenses distributed in NexaEdge.

## Recommendations

### Immediate / Pre-Closing Actions

1. **Supplemental Disclosure Request**: Request Nexagen to supplement Schedule 3.14(d) to address the 8 undisclosed components and correct the FFmpeg and InfluxDB license designations.

2. **Engineering Team Inquiry**: Obtain definitive statements from Nexagen's CTO (Marcus Vail) regarding:
   - Compiler toolchain used for NexaEdge binaries (to assess GCC Runtime Library Exception applicability)
   - Whether bash/GNU Readline debugging dependency can be removed from production container images
   - Whether FFmpeg can be rebuilt without `--enable-libx264` flag

3. **InfluxDB TSM Patent Grant Review**: Obtain and review the specific terms of the InfluxDB TSM patent grant to assess field-of-use restriction scope.

4. **Grafana Network Access Verification**: Verify through network architecture review that Grafana is not accessible to any external users or customers.

5. **Container Image Hardening**: Consider removing unnecessary build-time dependencies (bash, GNU Readline) from NexaEdge production containers.

### Disclosure Schedule Corrections (Required Prior to Closing)

- Add the 8 undisclosed components with accurate license designations, version numbers, product associations, and integration methods.
- Correct FFmpeg license from "LGPL-2.1" to "GPL-2.0-or-later" (or "LGPL-2.1" if build is corrected to remove x264 linkage).
- Correct InfluxDB license from "MIT" to "Apache-2.0" with notation regarding TSM patent grant and field-of-use restrictions.

### Post-Closing Remediation

1. **Automated SCA Integration**: Implement automated SCA scanning in Nexagen's CI/CD pipeline to continuously identify all OSS components, including those from container base images, system libraries, and transitive dependencies.

2. **Open Source Compliance Program**: Implement a formal OSS compliance program including:
   - Attribution notices and license text distribution
   - Source code offers for GPL/LGPL-covered components
   - NOTICE file maintenance for Apache-2.0-covered components
   - Regular container image audits

3. **License Compliance Procedures for NexaEdge**: Implement procedures to ensure:
   - GPL source code offer/distribution for FFmpeg, BusyBox, and GNU Readline recipients
   - LGPL compliance for libiconv (dynamic linking + notices + source availability)
   - GCC Runtime Library Exception verification based on actual toolchain used

### Legal and Transaction Recommendations

1. **Breach/Inaccuracy Assessment**: Determine whether the identified GPL compliance gaps and Schedule inaccuracies constitute a breach or inaccuracy in EPA Section 3.14(d) (OSS disclosure) and/or Section 3.14(f) (compliance with OSS license terms).

2. **Indemnity/Issue Carve-out**: Consider whether the OSS non-compliance exposure warrants a specific indemnity carve-out, escrow arrangement, or purchase price adjustment separate from the general IP indemnity (currently capped at $23.6M with a $500K deductible basket).

3. **SSPL Exposure Analysis**: Assess the SSPL-1.0 exposure arising from Nexagen's deployment of Elasticsearch in connection with the NexaRoute SaaS platform, including whether proprietary API-mediated access constitutes "offering as a service" under the SSPL.

4. **Purchase Price Adjustment**: Given the significant remediation required, evaluate whether a purchase price adjustment or holdback is warranted to cover post-closing compliance costs.

## Conclusion

Nexagen's OSS compliance posture reveals significant governance gaps and disclosure deficiencies that present material compliance risk in the context of an acquisition. The confluence of the following factors elevates the risk level:

- **Eight (8) OSS components absent from both the Disclosure Schedule and internal SBOM**, five of which carry copyleft licenses and are distributed in NexaEdge
- **Two (2) critical license mischaracterizations** that reverse the copyleft risk profile (FFmpeg GPL vs. LGPL stated; InfluxDB Apache-2.0 vs. MIT stated)
- **No formal OSS governance framework**, automated scanning, or compliance process
- **Stale code** (FreeRTOS) present in repositories with no clear removal confirmation
- **Modified OSS components** (ONNX Runtime, OpenCV) whose compliance artifacts could not be fully verified

The fact that the only product distributed to customers (NexaEdge) incorporates at minimum four copyleft-licensed components without adequate disclosure or compliance procedures represents the most significant transaction risk. Buyer should insist on supplemental disclosure, engineering verifications, and pre-closing corrections to Schedule 3.14(d) before proceeding to closing. Post-closing, a comprehensive OSS compliance program must be implemented to mitigate ongoing risk.

The general IP indemnity of $23.6M with a $500K deductible basket may be insufficient to cover the specific OSS non-compliance exposure, and counsel should consider whether a separate indemnity carve-out or escrow arrangement is warranted.

---
*Report prepared for Calloway Breck & Stein LLP in connection with the proposed acquisition of Nexagen Systems, Inc. by Whitmore Capital Partners Fund V, L.P. This report is confidential and privileged.*
