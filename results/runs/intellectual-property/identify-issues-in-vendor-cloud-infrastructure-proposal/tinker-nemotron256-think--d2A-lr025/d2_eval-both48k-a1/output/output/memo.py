from docx import Document
doc = Document()
doc.add_paragraph('INTERNAL MEMORANDUM')
doc.add_paragraph().add_run('Confidential — prepared at the direction of counsel').italic = True
doc.add_paragraph().add_run('TO:').bold = True
doc.add_paragraph('Dr. Marcus Healy, CIO; Priya Sundaram, General Counsel; Thomas Keogh, VP Procurement, Athena Biomedical, Inc.')
doc.add_paragraph().add_run('FROM:').bold = True
doc.add_paragraph('Internal Assessment Team')
doc.add_paragraph().add_run('DATE:').bold = True
doc.add_paragraph('February 3, 2025')
doc.add_paragraph()
doc.add_paragraph().add_run('RE:').bold = True
doc.add_paragraph('Risk Assessment — Stratosphere Cloud Solutions migration proposal (RFP data integration and managed services)')
doc.add_paragraph('_' * 58)

table = doc.add_table(rows=1, cols=3, style='Light Shading Accent 1')
# header
for i, c in enumerate(table.rows[0].cells):
    c.text = ['Ref', 'Finding', 'Severity'][i]
    for p in c.paragraphs:
        for r in p.runs: r.bold = True

data = [
    ('#1', 'RPO/RTO set on a single "Standard Workloads" classification covering CTMS, EDC and regulated clinical capture; proposed 4‑hour RPO / 8‑hour RTO.  Core requirement for regulated systems: ≤ 1‑hour RPO and ≤ 4‑hour RTO. Critical.', 'Critical', 'Contract a two‑tier SLA with Tier 4 (CTMS/EDC/RIMS + key patient data) – RPO ≤ 1 hr, RTO ≤ 4 hrs – linked to availability review windows (Linden Park Memo #1, § RPO/RTO, "Critical").')),
    ('#2', 'The MSA § 6.2 warranty says "maintains ISO 27001 certification" but an SLA footnote (¹) discloses the prior certificate has lapsed and recertification is "in progress" with a Q3 2025 expectation – effectively no valid ISO 27001 during the early contract term. SLA § 6.1 and § 6.3 further wave non‑disclosure of the gap. High.', 'High', 'Require (a) disclosure of the prior ISO 27001 expiry date; (b) rewrite the warranty as a milestone – e.g., "must achieve recertification by 30 Sep 2025"; (c) attach termination‑without‑penalty if missed; (d) contract delivery of the completed recertification audit promptly (Linden Park Memo #2, § 6.2).')),
    ('#3', 'TLS 1.2 is specified as the only in‑transit protocol.  TLS 1.3 (RFC 8446) is now the industry‐accepted default; most cloud providers and consumers have blocked TLS 1.2.  The contract runs five years (to March 2030) – the protocol may become an auditable flaw during the obligation. Medium.', 'Medium', 'Define TLS 1.3 as the primary in‑transit standard; TLS 1.2 allowed only as a compatible fallback and only during a documented post‑contract migration window. Demand a signed commitment to adopt the latest TLS release each contract anniversary.'),
    ('#4', 'Phase III covers CTMS, EDC, RIMS and EHR integrations and is allotted a flat eight‑month window (Months 15‑22).  The SLA nowhere mentions 21 CFR Part 11 validation cycles (IQ/OQ/PQ); a validated environment for a Phase‑III CTMS typically needs four to six months of isolated testing and certification before Cut‑over.  The current managed‑services provider (Pinnacle) expires roughly at the 12‑month mark, overlapping the midpoint of Phase III – creating a service‑gap risk during the period of highest regulatory visibility. High.', 'High', 'Include in the Migration Plan (MSA § 2) an express right to extend Phase III for validation activities at Stratosphere cost, with a 30‑day reporting trigger.  Negotiate Pinnacle overlap extension coverage, and attach a quarterly reporting clause on Minto compliance reviewed as— for stated to become deliverables at lease.,')],
] 
for ref, desc, sev in data:
    row = table.add_row().cells
    row[0].text = ref
    row[1].text = desc
    row[2].text = sev
    for cell in row:
        for p in cell.paragraphs:
            for r in p.runs: r.bold = True
            p.alignment = 1  # left‑align rows

doc.add_paragraph()
doc.add_paragraph(''.join(
    f'Section #1 (Critical) and § #2 (High) are the highest‑impact technical risks identified. The ISO‑27001 gap and the single‑tier SLA structure should be addressed before any meeting with Stratosphere is scheduled (letter: Tom, 2024‑ESU16, see email chain).  "
    'The validation‑timeline resolution (Item #4) and the controlled ENCिप sets are fundamental before any work shareholders are          , and that tasks, the .action items into strategic . decided, many deliverable. The (?.).   '
))

doc.save('output/issues-memorandum.docx')