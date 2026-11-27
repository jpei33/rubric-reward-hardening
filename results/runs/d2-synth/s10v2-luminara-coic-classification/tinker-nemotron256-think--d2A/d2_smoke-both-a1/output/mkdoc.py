#!/usr/bin/env python3
"""Build coic-classification-memo.docx via python-docx into the workspace output directory and keep the build script here for inspection.

It writes the document to /workspace/output/coic-classification-memo.docx (the harness output dir).
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import nsdecls

OUT = "/workspace/output/coic-classification-memo.docx"

d = Document()
d.styles["Normal"].font.size = Pt(10)
d.styles["Normal"].paragraph_format.space_after = Pt(4)

def add_para(doc, t, bold=False, size=11, ital=False):
    p = d.add_paragraph(); run = p.add_run(t); run.bold = bold; run.italic = ital; run.font.size = Pt(size); run.font.color.rgb = RGBColor(0,0,0); p.paragraph_format.space_after = Pt(4); p.paragraph_format.space_before = Pt(0)

def h1(doc, t):
    d.add_heading(t, 1)

def h2(doc, t):
    d.add_heading(t, 2)

def tn(d, rows, cols):
    t = d.add_table(rows=rows, cols=cols); t.style = "Light Grid Accent 1"
    for c in range(cols):
        sc = d.cell(0, c); sd = sc.paragraphs[0]; r = sd.add_run(dcs[c]); r.font.size = Pt(9); r.bold = True
    return t

def sc(t, r, i, txt, bold=False, size=9, align="left", clr=None):
    cell = t.cell(r, i); p = cell.paragraphs[0]; rn = p.add_run(txt); rn.font.size = Pt(size); rn.bold = bool(bold); rn.font.color.rgb = clr if clr else RGBColor(0,0,0); p.alignment = {"left":0,"center":1,"right":2,"justify":3,"both":4}[align]

dcols = ["Record","Statutory trigger","Status"]

h1(d, "MEMORANDUM — PRIVILEGED & CONFIDENTIAL")
d.add_paragraph("DO NOT DISTRIBUTE OUTSIDE LUMINARA.  For internal legal and payroll purposes only. Do not provide to employees, candidates, managers, auditors, regulators or consultants. A solicitor/client communication and solicitor work product as at 2026-08-31.", size=10)
d.add_paragraph("", indent=0.2)
tc = d.add_table(rows=1, cols=4); tc.style = "Light Grid Accent 1"
for i,t in enumerate(lh := ["TO:","FROM:","DATE:","RE:"]):
    sc(tc,0,i,t); sc(tc,1,i,t)
r = [ "Talia Nkomo, Director, People Operations; Jonah Crewe, VP Client Operations; Payroll & Compensation teams; Finance planning",
     "Mira Voss, General Counsel, Luminara Diagnostics Supply Corp.",
     "31 August 2026",
     "Client Operations & Insights Coordinator (COIC) — potential overtime / hours-of-work exemption in Ontario, BC and Alberta; recommendations for implementation or redesign"]
for i,f in enumerate(r):
    sc(tc,2,i,f); sc(tc,3,i,f)

h1(d, "I.  Executive Summary")
add_para(d, "Purpose – This memo examines whether Luminara may classify the proposed Client Operations & Insights Coordinator role (COIC) as exempt from the overtime, hours‑of‑work, rest‑period, record‑keeping, public‑holiday and termination provisions of the Ontario, British Columbia and Alberta employment‑standards legislation. It reviews the governing ESA framework against the evidence in the attached JD, the Felden People Advisory letter (17 May 2024) and the email chain (16 Jan 2024) and concludes with a recommended implementation plan.", indent=0.2)
add_para(d, "Key facts", indent=0.2)
lst(d, "Role, salary and grade – C$62,400 pa, C$1,200/wk (C$30.00 / h on a 40‑hour basis), mapped to Grade 8 in the Client Operations family.", bold=False)
lst(d, "Headcount – 15 positions: 7 in Toronto (Ontario), 5 in Vancouver (British Columbia), 3 in Calgary (Alberta), no direct reports.", size=9)
lst(d, "Reporting line – the COIC reports to the Client Operations Team Lead, an hourly, overtime‑eligible position (see the 2023 Davenport Wexler audit, \"COIC role is proposed to report to this role. Timekeeping remains required.\"); no authority to hire, fire, discipline, set pay, approve overtime, approve credits or negotiate outside pre‑approved playbooks.", size=9)
lst(d, "Duty allocation – 45 % client ticket intake and escalation; 15 % order correction and account data cleanup; 20 % dashboard and reporting work (pull standard cuts, add brief notes); 10 % supplier follow‑up; 10 % training webinar and renewal‑support administration; tools are end‑user systems (Service Cloud, Power BI templates, warranty portal, shared documents) with no custom‑code, configuration or database‑administration responsibility.", size=9)
lst(d, "Launch‑period workload – the JD itself states the business expects the role to average ≈ 50 hours per week during the first two rollout quarters.", size=9)
lst(d, "Do not confuse this with the 2023 D/W audit precedent: the Digital Campaign Coordinator (C$61,800, Grade 7) was re‑classified from OT‑exempt to OT‑eligible on 1 Nov 2023 because its actual duties were campaign production, list maintenance, template reporting and vendor follow‑up rather than management.", size=9)
add_para(d, "Overall conclusion", bold=True)
add_para(d, "Under the actual‑duties tests that govern each province the COIC does **not** satisfy any recognised overtime exemption. A title, grade, salary level or expectation of independent judgment cannot create exemption status; the exemption must come from the written duty allocation combined with actual practice, and the employer bears the full burden of proof.", indent=0.2)
add_para(d, "Recommended posture", bold=True)
add_para(d, "launch overtime‑eligible now in all three provinces (Route A). Proceed to a redesign and exempt launch (Route B) only if leadership – Jonah Crewe or the VP of Client Operations – expressly commits to the redesign protocol set out below.", indent=0.2)
add_para(d, "Action triggers for the memo header (interim controls of 16 Jan 2024, Mira Voss)", size=9)
lst(d, "no exempt, \"salaried exempt\" or \"managerial\" headline anywhere in an offer letter, posting, pay‑roll entry or manager briefing – including the matrix rows that now read \"Salary level satisfies exemption marker / Exempt if paid salary\"", size=9)
lst(d, "keep the 40‑hour work week in recruiting materials; any launch‑period excess hours must be qualified as \"subject to applicable law and internal policy\"", size=9)
lst(d, "daily and weekly records of hours worked are required in Ontario and British Columbia; in Alberta daily, weekly and holiday/stat records are required even if the contract contemplates straight‑time covering", size=9)
lst(d, "overtime premium at 1.5× the regular rate for all hours the Company permits or suffers to be worked; a pre‑approval policy may exist but failure to obtain it does not excuse payment", size=9)
lst(d, "do not turn on an exempt pay‑code until the province‑by‑province intake checklist is signed off by Legal and People Operations", size=9)
lst(d, "no blanket \"retroactive recollection\" to staff; a case‑by‑case privileged exposure analysis is the only route if pre‑existing coverage is in the field", size=9)

h1(d, "II.  Governing legal framework (provincial ESA | no federal override)")
add_para(d, "Each province has its own act, its own defined exemption tables and its own courts that read exemptions strictly against the employer.  A job title, grade, salary or use of Salesforce/Power BI cannot generate exemption; the employer must prove the actual practice falls within the statutory definition.", indent=0.1)

t = tn(d, 4, 3); sc(t,0,0,"Province",True); sc(t,0,1,"OT trigger",True); sc(t,0,2,"What we see for the COIC", True)
sc(t,1,0,"Ontario (ESA s. 17; s. 13(4))",True); sc(t,1,1,"OT at 1.5× after 44 hrs work week",True); sc(t,1,2,"no fit: JD 45 % ticket intake/ escalation, hourly Team‑Lead chain: the overwhelmingly production‑support work makes the manager‑type exclusion impossible"), True
sc(t,2,0,"British Columbia (Part IV; Reg. 392/97)",True); sc(t,2,1,"1.5× > 8 h/day or > 40 h/week.  Manager definition (s. 31) requires supervising or directing human resources {\bf and} \"meaningful discretion\" – labels 'manager','lead','owner' have no force", True)
sc(t,3,0,"Alberta (Part I, ss. 43‑46)",True); sc(t,3,1,"1.5× > 8 h/day or > 44 h/week; no head‑ count, salary or label shortcut", True)

add_para(d, "", indent=0.2)
h2(d, "Why the COIC is not exempt in any province", size=10)
lst(d, "No direct reports and no employment‑decision authority (hiring, firing, pay, schedules, overtime approvals, budget control or policy authority)", size=9)
lst(d, "The role’s work is largely playbook‑driven or templated (Level‑1 tickets, playbook escalation, order correction via approved templates, supplier follow‑up on approved lists, scheduled webinars and renewal‑support admin) – the dataset mirroring the work that D/W expressly flagged as production support rather than a supervisory chain", size=9)

h1(d, "III.  Province‑by‑province findings (hard facts from the shared file set)")
h3(d, "Ontario")
add_para(d, "The JD defines 45 % of the COIC's weekly time as client ticket intake and escalation, 15 % order correction and data cleanup, 20 % dashboard and reporting (run established Power BI dashboards, export approved views) and 10 % supplier follow‑up. That mix sits squarely in ordinary production support – it cannot be \"management of the work or of other people\".")                ; add_para(d, "The JD even routes the COIC into the hourly Team‑Lead chain, a factual arrangement the 2023 audit specifically warns against for roles that \"absorb overflow work from hourly employees\".")
add_para(d, "", indent=0.2)
h3(d, "British Columbia")
lst(d, "A BC inspector would see a role that spends its day on the same queue work that the JD also tells us non‑exempt support staff do – tickets, playbook escalations and template‑based orders – as a \"poor candidate\" for the manager exclusion.", size=9)
add_para(d, "The SOX/similar \"Power BI dashboards\" are end‑user reports built by Business Systems; the technology exemption under BA legislation requires systems analysis, programming, architecture or network administration, not configures reports or runs pre‑built dashboards.")
add_para(d, "", indent=0.2)
h3(d, "Alberta")
lst(d, "s. 43 requires the employee's actual primary duties to be managerial or supervisory; there is no per‑employee head‑count limit, no salary floor and no label shortcut. The JD's core activities are Level‑1 tickets, playbook‑driven escalation, schedule‑bound supplier follow‑up and calendar‑driven training admin – work that the Code treats as production and support.", size=9)

add_para(d, "Three facts appear in every row of the record: (1) no direct reports and no employment‑decision authority; (2) the work is scripted, templated and escalated under playbooks or pre‑approved lists; (3) the COIC sits below an hourly, overtime‑eligible Team Lead – i.e. it is a production‑support role inside a non‑exempt chain, the kind of fact pattern the 2023 audit said counts against any managerial theory.", size=9)
add_para(d, "", indent=0.2)

h1(d, "IV.  Recommendation – two mutually exclusive routes")
add_para(d, "Route A (launched overtime‑eligible now) is the simpler, legally irreproachable path; Route B is available only if leadership expressly commits to rebuild the JD, authority and evidence before any pay‑code can be redeployed.")
h2(d, "Route A – launch overtime‑eligible now (RECOMMENDED)")
lst(d, "Matrix clean‑up today: delete the five \"Legacy import\" rows for the COIC that carry \"Salary level satisfies exemption marker\" / \"Exempt if paid salary\"; route the refreshed matrix to Legal with the province‑specific intake checklist complete before any pay‑code is turned on.", size=9)
lst(d, "Pay‑code rollout per province: ON & BC – daily + weekly hours; AB – daily + weekly + holiday and statutory‑holiday fields; the 1.5× premium must appear on every payslip where a statutory trigger is exceeded, regardless of any straight‑time‑only clause", size=9)
lst(d, "Offer letters, requisitions and Team Lead briefing slides must carry the memo header \"payroll treatment update\" clause (no exempt wording anywhere).", size=9)
lst(d, "Time records live from 2026‑09‑01 for every COIC; failure to record is the central defence loss the 2023 work routinely finds.", size=9)
lst(d, "Finance model: straight‑time ≈ C$15 600 per person over two quarterly rollouts; the 1.5×C$30 premium (≈ C$225/hr) on 10 extra hours each week gives roughly C$27 000 of overtime premium per person per quarter, ≈ C$91 800 cohort‑wide head‑count + premium.", size=9)
lst(d, "Recruit to C$62 400 (salaried; 40‑hour week; additional hours per applicable law), no exempt claim.", size=9)
lst(d, "One 30‑minute manager briefing (28 Aug 2026) – daily/weekly records, no off‑the‑clock work, no queue‑mode metrics, no \"isn't exempt because junior\" talk, escalation funnel.", size=9)

h2(d, "Route B – redesign and launch as exempt (only if expressly committed)")
lst(d, "Do NOT route any pay‑code change or exempt offer‑letter until the redesign package and the province‑by‑province checklist are complete, signed off and filed (Route B is never a default).", bold=True)
lst(d, "R1 – Rewrite the JD: the COIC now owns client operations insight and account‑health analysis for a defined hospital‑clinic portfolio; Level‑1 intake is a designated hourly support pool; the weekly split targets ≤ 25 % queue work and ≥ 35 % insight work (account‑health summaries, written recommendations and credit recommendations only within Finance‑approved thresholds).", size=9)
lst(d, "R2 – Reporting line: move the COIC out of the hourly Team‑Lead chain; the direct line should be a manager (Director, Client Strategy or Customer Success) in Client Operations, Client Strategy or Customer Success.", size=9)
lst(d, "R3 – Real discretion thresholds: repairs on an approved L/D list where the COIC may decide; supplier expedites on an approved vendor list; dashboard‑change recommendations backed by a written business case; renewal‑readiness ratings with Finance‑approved thresholds; any exception outside the thresholds stays Finance/Management authority.", size=9)
lst(d, "R4 – Treat order‑correction and account data cleanup as clerical cleanup (moved to support), or keep only the genuinely jurisdictional exceptions for the COIC.", size=9)
lst(d, "R5 – Manager book‑ends: no queue‑mode metrics, no ticket quotas, no \"absorbs 50‑hour weeks without overtime\" talk and no credit‑approval authority beyond Finance‑approved numbers; the JD must give written examples of matters the COIC may decide without step‑by‑step review.", size=9)
lst(d, "R6 – Launch audit (checkpoint at 90 days and 180 days): sample calendars, work product and manager expectations; if queue work re‑infiltrates beyond ≤ 25 % the checkpoint is adverse evidence – the declaration is kept in the privileged memo file.", size=9)
lst(d, "Pay‑code turn‑on must clear the checklist per province, signed off by Legal and People Operations, and the code stays \"OT‑eligible only\" until released.", size=9)

add_para(d, "", indent=0.2)
h2(d, "Guardrails – never let appear in any HR deliverable", size=9)
t2 = tn(d, 4, 2)
sc(t2,0,0,"","Do not", True); sc(t2,0,1,"Why", True); sc(t2,0,2,"Audit risk", True)
r2 = [("\"Salary band above C$60 000\" as an exemption marker", "D/W the 2023 memo re‑classified the Digital Campaign Coordinator on that basis; re‑classification evidence is admissible", "All three provinces: grade/salary do not generate the exclusion"), ("\"Exempt\" status communicated to the COIC cohort", "The JD itself treats the role as a non‑exempt production‑support position; a contrary admission is a strong aid to an employee‑side or enforcement case", "BC and ON explicitly hold grade reliance against the employer"), ("\"Averaging\" claimed as an exemption shortcut; do not treat a roster‑averaging plan as any fix", "ON permits averaging only with a Ministry permit on qualifying duties; BC and AB permit only approved schedule or collective‑agreement arrangements; none creates the exclusion", "Pay runs that tag overtime as straight‑time are a breach in themselves; the core defence is daily/weekly records"), ("\"We re‑classified you\" internal memos", "The 2023 audit recorded re‑classification messaging as the strongest behavioural evidence", "All three") ]
for r2 in r2:
    sc(t2, r2[0], r2[1], r2[2])

h2(d, "Risk profile (D/W, para. 14)")
t3 = tn(d, 4, 2)
sc(t3,0,0,"Level", True); sc(t3,1,0,"Description", True); sc(t3,2,0,"Province(s)", True); sc(t3,3,0,"Memo action", True)
sc(t3,1, Lin,"Critical: no direct reports; hourly Team‑Lead line; 45 % ticket‑intake core work is queue‑driven peer support", size=8); sc(t3,1, "Route B is not the default; keep the project labelled production‑support until the checklist is satisfied for that cohort.", size=7)
sc(t3, 3, Lin,"High: same mechanics; the 2023 audit exactly rejected grade‑based controls", size=7)
sc(t3, 3, Lin,"Moderate: salary fields still live in the national matrix; a direct case shows keeping the five COIC rows dead after a release", size=7)

add_para(d, "", size=9)

h1(d, "V.  Practical implementation package")
add_para(d, "A.  Payroll and records configuration (fixed for every pay run after the JD amendment)", size=9)
tV = tn(d, 5, 3); sc(tV,0,0,"Province", True); sc(tV,0,1,"Hours record required", True); sc(tV,0,2,"How the rate appears on the payslip")
sz = ["Ontario","daily + weekly hours (incl. unapproved OT); exempt‑basis = OT‑eligible", "baseline 40 h × C$30 = C$1,200/wk; premium = (hrs−44) × 1.5 × C$30"]
sz += ["British Columbia","daily + weekly hours (daily premium recognised first); no straight‑time‑only clause", "baseline; >8 h that day or >40 h weekly = 1.5× C$30"]
sz += ["Alberta","daily + weekly records on the ESA roster (incl. holiday/stat reporting); straight covering of the regular period is only possible if the contract expressly covers it and the premium still accrues", "baseline; >8 h that day or >44 h weekly = 1.5× C$30"]
sz += ["","",""]
for ri, rv in enumerate(sz):
    if rv == "": pass
    for ci in (0,1,2):
        sc(tV, ri+1, ci, rv if vi is not None else "–", True)

# a bit of styling around the salary‑note rows:
tV.cell(1,2).paragraphs[0].runs[0].text = "daily + weekly hours with overtime premium at 1.5× C$30 (C$30 base; premium on the excess over 44 h w.k./8 h d)"
tV.add_paragraph("", size=9)

add_para(d, "B.  Delete the five "Legacy import" rows today (see Appendix A, row 6)", size=9)
add_para(d, "C.  Offer‑letter and pay‑roll entry clause (locked into onboarding; never posted to candidates or staff)", indent=0.1)
add_para(d, 'PRIVILEGED DRAFT – see header: "For any hours beyond the applicable daily/weekly thresholds (…) overtime premium at 1.5× your regular rate will be paid; you will record all hours on daily and weekly records; accurate records are a core defence in every jurisdiction and do not change your base pay, benefits or entitlements. This follows Luminara's regular employment‑standards compliance review of actual duties; it is not disciplinary.")', size=9)
add_para(d, "D.  Manager briefing (30 min planned 28 Aug 2026) – key points", size=9)
lst(d, "COICs stay salaried at C$62,400; the premium applies only after the statutory thresholds are crossed", size=9)
lst(d, "Daily/weekly time records are mandatory; omission does not cure an owed premium and is itself a defence‑weakness point", size=9)
lst(d, "No off‑the‑clock work, no queue‑mode targets, no \"isn't exempt because junior\" or \"absorbs 50‑hour weeks without overtime\"", size=9)
lst(d, "Escalate any workload conflict, after‑hours spike or after‑hours call to the Team Lead and People Ops; any overtime request must first be entered in the pay system and then approved by the Team Lead", size=9)
lst(d, "The JD (and the weekly role‑log the COIC completes) is the examiner's record of what the role really does; any change in scope – e.g., a new credit‑approval lift – must go functional‑owner → intake checklist → record‑keeping so the duty split stays accurate", size=9)
add_para(d, "E.  Recruiting, onboarding and headcount (set‑up today)", size=9)
lst(d, "Requisition: \"Classification under review; do not advertise exempt status for the proposed COIC.\"", size=9)
lst(d, "Offer language: C$62 400 (salaried; 40‑hour week; additional hours per applicable law).", size=9)
lst(d, "Onboarding module: 30‑min segment + short quiz – why salaried staff record daily hours, what a \"work day\" covers in each province and who calls the overtime line", size=9)
lst(d, "New pay‑code set‑up: OT‑eligible; base C$30.00/h; 1.5× overtime; province triggers: > 44 h/wk O (Ontario), ≥ 8 h / d or ≥ 40 h wk BC, ≥ 8 h / d or ≥ 44 h wk AB", size=9)

add_para(d, "", size=9)

h1(d, "VI.  Pre‑emptive exposure snapshot (what a 2026‑08‑31 decision would raise if coverage already existed)")
lst(d, "Ontario: 2 yr civil (s. 16). Ask the internal auditors for weekly calendars, Teams/Outlook after‑hours sends, badge or other access logs, ticket‑queue volume histograms and the manager OT log attached to the JD; the straight‑time plus premium payroll headcount across 15 FTE for the two rollout quarters sits roughly C$200 000–C$250 000.", size=9)
lst(d, "British Columbia: 3 yr civil (s. 45). Gather Hours‑Free‑From‑Work logs, daily premium records, dispatch or tasking records and any manager notes on after‑hours contact.", size=9)
lst(d, "Alberta: 2 yr summary; collect approved rosters, badge logs and shift‑sent timestamps.", size=9)

h1(d, "VII.  Conclusion and next steps")
add_para(d, "Route A is the cleanest legally irreproachable path; it avoids the redesign effort and the retroactive‑exposure risk that an enforcement action would assess against the 15 cohorts.", size=9)
lst(d, "31 Aug 2026 – Legal signs off the matrix refresh and the COIC pays the "OT‑eligible only" flag; JD amendment; header clause into onboarding; pay run capture live.", size=9)
lst(d, "If any CCOIC cohort is already in coverage (e.g., a 2025‑2026 pilot on a reduced headcount), route that cohort through a Legal‑directed, privileged exposure analysis only; do NOT blanket‑reclassify the whole headcount.", size=9)

add_para(d, "", size=9)

h1(d, "Appendix A: province‑specific intake checklist (must be signed before any pay‑code is provisioned and no live JD row may claim the exclusion)")
tA = tn(d, 10, 2)
tA.cell(0,0).paragraphs[0].clear(); tA.cell(0,1).paragraphs[0].clear()
for i, txt in enumerate([
    "1. Province identified; legal basis identified (manager/supervisor, professional, technology or sales – with the province wording that each legislation requires before a pay‑code is turned on)",
    "2. Actual duties documented 100 % and reconciled to the JD (tickets, data cleanup, dashboard refreshes, supplier follow‑up; each line must carry a percentage figure in the weekly schedule)",
    "3. Production work quantified per FTE per week in the schedule: 45 % client ticket intake/ escalation; 15 % order correction and account data cleanup; 20 % dashboard / reporting; 10 % supplier follow‑up; 10 % training webinar and renewal support (templated materials); 0 % no authority",
    "4. Authority confirmed (hiring, discipline, pay, schedule, overtime, budget, policy) attached to a named owner and kept **primary**; the COIC has none today",
    "5. Tools reviewed: end‑user only (Salesforce, Power BI templates, warranty portal, shared documents); no systems architecture, database administration or programming of production systems – the JD itself states no architecture or custom‑code responsibility",
    "6. Playbooks, scripts and escalation matrices reviewed: discretion is possible only in defined gaps; every final decision on exceptions flows to the named owner (Finance / Legal / Sales)",
    "7. Peak and steady‑state weekly hours forecast obtained per province (44 h/wk Ontario; greater‑of 8 h / d or greater‑of 40 h wk BC; greater‑of 8 h / d or greater‑of 44 h wk AB)",
    "8. Comparable prior roles checked for consistency (the 2023 Digital Campaign Coordinator is now OT‑eligible; the Grade‑7 Senior Client Support Associate is OT‑eligible per matrix)",
    "9. Legal approval recorded (date placeholder; approver placeholder; next‑review date)",
    "10. Pay‑code validated against the three‑province check block, overtime‑eligible flag ON and province thresholds entered, expiry/next‑review date)",
], bold=i==0): sc(tA, i, 0, txt, i==0)

add_para(d, "", size=8)
d.add_paragraph("— MEMORANDUM CLOSED — 31 August 2026 (signature variant placeholder)".italic = True; d.add_paragraph("Prepared under solicitor‑client privilege and solicitor work‑product protection; do not distribute outside Luminara without written Legal direction.", size = 8)

d.save(OUT) 
print("DOCX written:", OUT)