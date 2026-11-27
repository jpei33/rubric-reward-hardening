# OSS Compliance Risk Report

## Executive Summary

This report presents a comprehensive compliance risk assessment of Nexagen Systems, Inc.'s open source software disclosure across Schedule 3.14(d), the Oakmere SCA report, the internal SBOM, and the associated email chain and architecture memo.

## OSS Discovery Gaps

The three information sources -- Schedule 3.14(d), the internal SBOM, and the Oakmere SCA scan -- provide overlapping but incomplete views of Nexagen's OSS usage.

## License Misrepresentations

Two components in Schedule 3.14(d) have materially inaccurate license designations.

## Critical Copyleft Findings in NexaEdge

NexaEdge is the only Nexagen product distributed to customers as Docker containers, making it the focal point of copyleft compliance risk.

## Undisclosed Components

Eight components identified by the Oakmere SCA scan are absent from Schedule 3.14(d).

## Modified Components Analysis

Two components in Schedule 3.14(d) have been modified by Nexagen engineers.

## Product-Specific Risk Assessment

### NexaEdge -- Distributed Product (Highest Risk)

Revenue Contribution: $8.9M (18.86% of FY2024 ARR of $47.2M)

## Legal and Transactional Implications

### Representations and Warranties under EPA Section 3.14

The Equity Purchase Agreement contains extensive representations and warranties about OSS compliance.

## Recommendations

### Immediate / Pre-Closing Actions

1. Supplemental Disclosure Request (Critical)
2. Engineering Team Inquiries (Critical)
3. InfluxDB TSM Patent Grant Review (Critical)
4. Grafana Network Access Verification (High)
5. FFmpeg Rebuild Assessment (High)
6. Disclosure Schedule Corrections (High, prior to closing)

### Disclosure Schedule Corrections (Pre-Closing)

All 8 undisclosed components must be added to the Schedule. License designations must be corrected for FFmpeg and InfluxDB.

### Post-Closing Remediation

1. Automated SCA Integration
2. Open Source Compliance Program
3. Container Image Hardening

### Legal and Transactional Recommendations (For Counsel's Consideration)

1. Assess Breach of EPA Representations
2. Indemnity Carve-Out or Purchase Price Adjustment
3. SSPL-1.0 Exposure Assessment
4. Fundamental Representations Analysis
