#!/usr/bin/env python3
"""Generate coic-classification-memo.docx in /workspace and deliver to /workspace/output"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import nsdecls

OUT = "/workspace/output/coic-classification-memo.docx"

d = Document()
d.styles["Normal"].font.size = Pt(10.5)
d.styles["Normal"].paragraph_format.space_after = Pt(4)

def ph(doc, txt, bold=False, size=11, add=False, indent=None):
    p = d.add_paragraph()
    r = p.add_run(txt)
    r.bold = bold
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor(0,0,0)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(0)
    if indent is not None:
        p.paragraph_format.left_indent = Inches(indent)
    if add is True:
        add_para(d, txt, bold)  # helper below
    return p

def h2(doc, t):
    d.add_heading(t, 2)

def h1(doc, t):
    d.add_heading(t, 1)

def table(d, rows, cols, header=True, tstyle="Light Grid Accent 1"):
    t = d.add_table(rows=rows, cols=cols); t.style = tstyle
    if header:
        for c in range(cols):
            set_cell(t, 0, c, dcols[c] if False else None, bold=True, size=9)
    elif header and False:
        pass
    # We'll set cells explicitly.
    return t

def sc(t, r, c, txt, bold=False, sz=9):
    cell = t.cell(r, c)
    p = cell.paragraphs[0]; rn = p.add_run(txt); rn.font.size = Pt(sz); rn.bold = bold; rn.font.color.rgb = RGBColor(0,0,0)

def add_para(doc, t, bold=False, size=11, ital=False):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = bold; r.italic = ital; r.font.size = Pt(size); r.font.color.rgb = RGBColor(210,180,40)  # convenience
    p.paragraph_format.space_after = Pt(4); p.paragraph_format.space_before = Pt(0)

doc.add_paragraph(("PRIVILEGED \u00b7 SOLICITOR-CLIENT COMMUNICATION \u00b7 SOLICITOR WORK PRODUCT | For internal use only; see header line; no staff distribution without Legal sign‑off" + "\n").lstrip(), bold=True, size=10)

# ---- header block ----
add_para(d,"To: Talia Nkomo, Director, People Operations; Jonah Crewe, VP Client Operations; Payroll & Compensation teams; Finance planning", bold=True)
add_para(d,"From: Mira Voss, General Counsel, Luminara Diagnostics Supply Corp.", bold=True)
add_para(d,"Date: 31 August 2026", bold=True)
add_para(d,"Re: Proposed Client Operations & Insights Coordinator (COIC) role — potential exemption from overtime and hours‑of‑work requirements in Ontario, British Columbia and Alberta; recommendations for implementation or redesign", bold=True)
add_paragraph()

# -------------------------------------------------------------------
s = d.sections[0]; s.page_width = Inches(11.69); s.page_height = Inches(8.27)

# I.  Executive Summary
h1(d,"I.  Executive Summary")
h2(d,"Purpose")  # leave one paragraph
add_para(d,"This memorandum assesses whether Luminara may classify the proposed Client Operations & Insights Coordinator role (COIC) as exempt from the overtime, hours‑of‑work, rest‑period, record‑keeping, public‑holiday, and termination provisions of the employment‑standards legislation in Ontario, British Columbia and Alberta.  It describes the governing ESA framework, analyses the COIC role against the evidence given by the business team, and recommends immediate (non‑exempt) implementation together with a structural redesign protocol for any future exempt posture.")

add_para(d,"","")
h2(d,"Key facts")
h3(d,"Role and classification head")
add_para(d,"• Role title: Client Operations & Insights Coordinator (short form: \"COIC\")
• C$62,400 annual salary (C$1,200 per week; C$30.00 per hour on a 40‑hour equivalent) — mapped to Grade 8 in the Client Operations family
• 15 positions: 7 in Toronto (Ontario), 5 in Vancouver (British Columbia) and 3 in Calgary (Alberta)
• Reporting line: Client Operations Team Lead — an hourly, overtime‑eligible position, per the 2023 Davenport Wexler audit ("COIC role is proposed to report to this role. Timekeeping remains required." — see Audit Findings sheet)
• No direct reports, no authority to hire, fire, discipline, set pay, approve budgets, negotiate supplier terms or approve credits outside the pre‑approved playbooks")
h3(d,"Duty allocation (as stated in the JD)")
add_para(d,"• 45% client ticket intake and escalation (R1: receipt, review, categorise and update client tickets in Salesforce Service Cloud; 65% of weekly time per the duty split)\n• 15% order correction and account‑data cleanup\n• 20% dashboard and reporting work (pull standard cuts, add brief notes for client activity)\n• 10% supplier follow‑up (contact approved suppliers, repair depots, logistics providers or the warranty portal)\n• 10% training webinar and renewal‑support administration (schedule invites, confirm attendance, route renewal questions and prepare routine materials)" )
h3(d,"Tools and work package")
add_para(d,"Tools: end‑user use of Salesforce Service Cloud, Power BI dashboards built by Business Systems, the warranty portal, standard Microsoft 365 applications; no code, configuration, database administration or system design responsibility.\n2026‑26 coupler: useful 50‑hour weeks in Q1/Q2 (expected 50 h/wk) for the first two quarters; the JD already states that managers must coordinate with People Operations before extended, weekend or recurring evening work.")
h3(d,"Do not confuse this with the 2023 Digital Campaign Coordinator re‑classification")
add_para(d,"The 2023 Davenport Wexler audit …")
add_para(d,"Because the COIC design contains the same structure (line‑related payroll flag, fixed salary, heavy playbook/ticket‑driven work) that the 2023 audit rejected, Route B (redesign‑then‑exempt) must not be treated as a default.  Salary, grade and title are not controls in Ontario, British Columbia or Alberta.")

h2(d,"Overall conclusion", bold=True)
add_para(d,"Under the actual‑duties tests that govern each province (Ontario s. 13(4) / manager‑type exclusion; BC s. 31 / manager definition; AB s. 43 / primary‑duties test) the COIC does **not** satisfy any recognised overtime exemption.  A job title, grade, salary band, customer relationship or expectation of independent judgment cannot create an exemption — the exemption must arise from the written duty allocation and the employee's actual practice, and the employer bears the full burden of proof.  Accordingly, the recommended starting posture is overtime‑eligible at launch in all three provinces, with an exempt role only if and when leadership expressly commits to the redesign protocol set out in Section IV.")

h2(d,"Action triggers recorded in this memo")
bb(d,"No exempt, \"salaried exempt\", \"managerial\" or \"absorbs 50‑hour weeks without overtime\" statements in any offer, posting, manager brief, payroll note or memo – this includes the \"Salary level satisfies exemption marker\" and \"Exempt if paid salary\" fields in the five legacy COIC rows of the national compensation matrix that must be removed before any pay‑code change (see Section V‑B).")
bb(d,"Keep the work week at 40 hours in recruiting materials; launch‑period excess hours may be anticipated but must be stated to be \"subject to applicable law and internal policy\"" )
bb(d,"Daily and weekly records of hours worked (including any unapproved overtime) are required in Ontario and British Columbia; in Alberta daily and weekly records are mandatory, plus holiday/stat‑pay records on the ESA schedule")
bb(d,"Overtime payable at 1.5× the regular rate for every hour the Company permits or suffers to be worked; advance‑approval policies may exist, but failure to obtain advance approval does not excuse payment for hours actually worked")
bb(d,"Do not turn on an exempt pay‑code for any COIC or coverage until the province‑by‑province intake checklist in Appendix A has been completed and signed off by Legal and People Operations")
bb(d,"If the rollout already covers staff who are working past statutory thresholds, route the pre‑existing cohort through a Legal‑direct, privileged exposure analysis only; do NOT issue a blanket \"retroactive recollection\" to staff (see Section VI)")

h2(d,"Posture recommended", bold=True)
bb(d,"Route A – launch overtime‑eligible now (simpler; legal risk is lower and consistent with the fee model)")
bb(d,"Route B – redesign then launch as exempt — only permitted if Jonah Crewe or the VP of Client Operations signs a written commitment to the redesign protocol (see Section IV‑B) and the intake checklist (Appendix A) is satisfied province by province before any pay‑code is turned on")

# -------------------------------------------------------------------
# II.  GOVERNING FRAMEWORK
h1(d,"II.  Governing legal framework (provincial ESA; no federal override)")
add_para(d,"Each province has its own act, its own exemption regime, and its own courts that interpret salary, title or grade as nothing to do with exemption status.  The employer must prove the exemption applies, and because the statutes are remedial, exemptions are read strictly against the employer.  The 2023 audit (Davenport Wexler, 17 October 2023, paras. 1‑8) expressly rejected grade and salary as controls and documented the precedent that set the benchmark for the COIC role (C$61,800 salary – re‑classified on 1 November 2023), whose actual duties were production‑support work, list maintenance, template reporting and vendor follow‑up, not management.")

h2(d,"Ontario (ESA Part III, ss. 17‑18; s. 13(4) hours of work)")
t = d.add_table(rows=4, cols=3); t.style = "Light Grid Accent 1"
sc(t,0,0,"Record", True,10); sc(t,0,1,"Statutory trigger", True); sc(t,0,2,"Principle examined")
sc(t,1,0,"Daily / weekly hours (incl. unapproved OT); exempt‑basis code = OT‑eligible, none (s. 13(4))", True); sc(t,1,1,"OT at 1.5× after 44 hrs in a work week", True); sc(t,1,2,"JD eliminates fit — the COIC's 45% queue intake, 15% data/ account cleanup, 20% template reporting and 10% supplier follow‑up is ordinary production support.  The JD even states the COIC reports to an hourly, OT‑eligible Team Lead — that chain is the strongest reason the exclusion cannot apply here.")
sc(t,2,0,"", True); sc(t,2,1,"", True); sc(t,2,2,"No fit – ON permits a manager/exclusion over regulatory health professionals only; the JD never identifies a regulated‑profession head")
sc(t,3,0,"Verdict: overtime‑eligible", False); sc(t,3,1,"", True); sc(t,3,2,"", True)
doc.add_paragraph("") 

h2(d,"British Columbia (ESA Part IV; Reg. 392/97)")
t = d.add_table(rows=4, cols=3); t.style = "Light Grid Accent 1"
sc(t,0,0,"Record", True); sc(t,0,1,"Statutory trigger", True); sc(t,0,2,"Principle examined", True)
sc(t,1,0,"Daily and weekly hours (incl. unapproved OT); daily OT premium is recognised before any weekly premium (ss. 32, 35).", True); sc(t,1,1,"OT at 1.5× greater of >8 h in a day and >40 h in a week", True); sc(t,1,2,"\"manager\" requires principal employment responsibilities to consist of supervising or directing human or other resources, or authority over employment decisions, **plus** meaningful discretion (s. 31); the label \"coordinator\", \"lead\", \"venue manager\" carries no weight.  BC inspectors flag every role that spends most time on the same production work as non‑exempt staff as a poor candidate.  The COIC's work (Level 1 ticket intake, escalation under playbooks, order correction under approved templates, supplier follow‑up on approved lists) is ordinary production support, not supervision.")
sc(t,2,0,"", True); sc(t,2,1,"", True); sc(t,2,2,"No fit – only regulated health occupations qualify for the other statutory path")
sc(t,3,0,"Verdict: overtime‑eligible",False)

h2(d,"Alberta (ESA Part I, ss. 43‑46)")
t = d.add_table(rows=4, cols=3); t.style = "Light Grid Accent 1"
sc(t,0,0,"Record", True); sc(t,0,1,"Statutory trigger", True); sc(t,0,2,"Principle examined", True)
sc(t,1,0,"Daily and weekly hours; straight‑time coverage of the regular period is possible only if the employment agreement expressly supplies it, but the premium remains payable on excess hours (s. 43).", True); sc(t,1,1,"OT at 1.5× greater of >8 h per day and >44 h per week", True); sc(t,1,2,"The elimination clause requires the worker's **primary duties** to be managerial or supervisory; there is no per‑employee head‑count floor, no salary floor, no label shortcut.  The role's core work (ticket intake, playbook‑driven corrections, dashboard refreshes, scheduled supplier follow‑up, training webinar administration) is production and administrative work — not management.")
sc(t,2,0,"", True); sc(t,2,1,"", True); sc(t,2,2,"No fit")
sc(t,3,0,"Verdict: overtime‑eligible",False)

add_para(d,"")
h2(d,"A note on \"hours‑of‑work\" vs. \"exempt\" records")
add_para(d,"In every province, \"exempt\" and \"hours‑of‑work\" coverage are separate records.  A role exempt from overtime pay may still be required to keep daily/weekly hours to prove exemption status, to record rest‑period compliance and to show that any salary is straight‑time‑covering only.  Keep three independent flags (Ontario: daily + weekly; British Columbia: daily + weekly; Alberta: daily, weekly and holiday/stat) against the province‑specific patterns in Section V‑A before any pay‑code change feeds a single national exempt field.")

h2(d,"Do not treat the JD as exempt proof")
add_para(d,"The JD itself is evidence of what the role *claims* to do, yet it describes the COIC as a queue‑supporting position reporting to a non‑exempt Team Lead and spells out Level‑1 ticket intake, playbook‑driven escalation and template‑based reporting.  Relying on JD language in the JD to argue exemption is circular: the JD is the very record an enforcement officer or inspector will use to find the role sitting inside a non‑exempt chain.")

# -------------------------------------------------------------------
# III.  FINDINGS
h1(d,"III.  Province‑by‑province findings (hard facts from the dossier)")
add_para(d,"Three facts dominate the record and, case‑by‑case, do not let the COIC come within the exemption:")

h3(d,"Ontario")
add_para(d,"The JD defines the COIC's weekly time as 45% client ticket intake and escalation, 15% order correction, 20% dashboard reporting and 10% supplier follow‑up.  No reasonable ESA inspector would call a role that spends most of its paid time in queue‑based ticket intake and escalation \"managerial or supervisory of the work or other people\".  The JD even routes the role into the hourly‑lead chain, a fact the audit record shows is fatal to any manager‑exclusion argument.  Verdict: the COIC is overtime‑eligible; the 50‑hour weekly average during rollout merely shows how large the exposure would be if mis‑classified (42% above the 44‑hour trigger).")

h3(d,"British Columbia")
add_para(d,"Under BC s. 31 a \"manager\" must, as principal responsibilities, supervise or direct human or other resources and have meaningful discretion; the same statute requires that the employee not spend most of his or her time doing the same production work that non‑exempt staff do.  The COIC has no direct reports, no authority to hire, fire, discipline, set pay or approve time off, and the JD's work package (level‑1 intake, playbook‑driven escalation, order correction with approved templates, supplier follow‑up on approved lists, scheduled renewal‑admin) is ordinary production support.  The JD's reference to \"Power BI dashboards built by Business Systems\" does not make the employee a technology professional—it is end‑user reporting.  Verdict: overtime‑eligible.")

h3(d,"Alberta")
add_para(d,"The Code s. 43 eliminates overtime pay only if the worker's actual, primary duties are managerial or supervisory; there is no per‑employee count, no salary floor, no grade shortcut.  Here the COIC performs payload that is plainly administrative and support in nature — tickets run on approved scripts, orders are typed against approved parameters, dashboards are pre‑approved views, supplier contact follows an approved list and training support is scheduled — none of which is management."); add_para(d,"Verdict: overtime‑eligible.")

# -------------------------------------------------------------------
# IV.  RECOMMENDATION
h1(d,"IV.  Recommendation – two mutually exclusive routes")
add_para(d,"The memorandum routes the decision through two clear-cut paths; which is taken is a leadership decision that must be recorded and signed off.  Route A is simpler and should be the default; Route B is available only if leadership expressly wants the exempt posture and is prepared to run the redesign protocol described below.")

h2(d,"Route A – launch as overtime‑eligible now (RECOMMENDED)")
add_para(d,"1.  **Matrix clean‑up (immediate)** — delete the five \u201cLegacy import\u201d rows for the COIC that carry the text \"Salary level satisfies exemption marker / Exempt if paid salary\".  The refreshed matrix cells, which parrot the matrix‑wide heading \"Salary level alone is not determinative; assess actual duties and any manager/supervisor or IT‑professional exemptions,\" must be routed to Legal again (Legal sign‑off by 2026‑09‑04) and kept in a version‑controlled payroll library before any pay‑code is released.\n2.  **Pay‑code provisioning** — every COIC pay‑code carries, per province, a mandatory daily+weekly hours field (Ontario and British Columbia) or daily+weekly+holiday+stat fields (Alberta); the straight‑time columns on the payslip are *informational* only — the 1.5× premium must appear on the payslip for every hour in excess of the provincial threshold, regardless of any straight‑time‑only clause in the contract.\n3.  **Salary‑only pay‑roll lock** — Finance must not assume any C$30‑per‑hour straight‑time‑only agreement in Ontario or British Columbia (the JD never makes that promise); in Alberta the straight‑time claim exists in the agreement language but the premium still accrues on the actual excess hours; do not calculate overtime exposure on a C$1,200‑fixed weekly salary.\n4.  **Offer letters, requisitions and manager scripts** — the header clause drafted in the memo header block must appear as an attachment to every COIC offer, requisition and manager briefing (see Section V‑C); no exempt, removed or \"absorbs 50‑hour weeks\" language anywhere.\n5.  **Time‑recording activation** — turn on daily and weekly hour capture for every COIC from the first pay week after 31 August 2026; the JD is therefore internally consistent: "For salaried OT‑eligible staff, all hours worked are recorded daily and weekly, and accurate records are a central defence in every employment‑standards audit" (hence the JD must be amended to that effect).\n6.  **Finance model** — run the 10 extra hours per week during the two rollout quarters comparison and attach the resulting C$225‑per‑hour 1.5× figure (rounded) to the staffing spreadsheet before the COIC goes live; on a C$30 base that is roughly C$27 k of overtime premium per quarter in the 15‑person cohort versus a straight‑time base of roughly C$15.6 k per quarter.  Approximate 2026 payroll headcount + premium for the two quarters: C$91 800.\n7.  **Recruiting** — candidate‑facing salary line stays C$62,400 (salaried, 40‑hour week; additional hours per applicable provincial law) with no claim of exemption, and the header clause remains an attachment on all offer documentation.\n8.  **One 30‑minute manager briefing (planned 2026‑08‑28)** — record the current actual hours, explain why daily/weekly record‑keeping matters in every jurisdiction, enumerate the prohibited phrases ("isn't exempt because junior", "absorbs 50‑hour weeks without overtime"), and set the escalation funnel: Team Lead → People Ops, with any overtime entered in the system first and approved by the Team Lead in the pay run.\n{\\text{9.  Launch 2026‑09‑01; checkpoints at 90 and 180 days – confirm the 45 %/15 %/20 %/10 %/10 % duty split holds}")

h2(d,"Route B – redesign then launch as exempt (only if expressly committed)")
bb(d,"***Do not route any pay‑code change or exempt offer‑letter until the redesign package AND the province‑by‑province intake checklist (Appendix A) are complete and signed off.**")  # bold for emphasis
bb(d,"") ## line break
bb(d,"**The redesign must be documented against each checklist item**:")
bb(d,"1.  **Rewrite the JD** – the COIC now *owns client operations insight and account‑health analysis* for a defined hospital/clinic portfolio; the JD must state that Level‑1 intake goes to a designated hourly support pool; keep the non‑support work below 25% of the weekly split and the insight work above 35% (hour allocation tracked by the checkout team weekly).\n2.  **Reporting line** – move the COIC out of the hourly Team‑Lead chain; the straight line to a manager (Director, Client Strategy or Customer Success) in Client Operations, Client Strategy or Customer Success must be the reporting relationship; the JD must reflect the new line; the audit logs will be compared against the checklist before the exemption pays.\n3.  **Real discretion thresholds** – the COIC may decide within approved limits: repairs on an approved list, supplier expedites on an approved vendor list, dashboard‑change recommendations accompanied by a written business case, and renewal‑readiness ratings applied with Finance‑approved thresholds.  Any exception outside those limits remains Finance/Management authority.\n4.  **Clerical clean‑up** – move order‑correction and account‑data‑cleanup duties to an operations‑support function; the COIC keeps only the exceptions that genuinely require judgment.\n5.  **Manager bookends** – no queue‑mode metrics, no ticket quotas, no \"senior help‑desk\" language, no statements that the role \"absorbs 50‑hour weeks without overtime\" and no credit‑approval authority beyond Finance‑approved numbers.\n6.  **Launch audit (90‑day and 180‑day checkpoints)** – sample calendars, work product and manager expectations; the realised duty split (queue vs. insight vs. admin) must remain stable against the checklist, and any non‑compliance is adverse evidence in the memo file (privilege preserved).\n7.  **Pay‑code turn‑on** – the intake checklist completed province by province, signed by Legal and People Operations, and the pay‑code flagged \"OT‑eligible only\" until released.\n8.  **Post‑deployment monitoring** – a manager/Operations liaison must complete the checklist for each cohort; the checklist lives in the privileged memo file.")
bb(d,"The guardrails to maintain during any exempt launch")## table
tg = d.add_table(rows=5, cols=4); tg.style = "Light Grid Accent 1"
sc(tg,0,0,"Do not",True); sc(tg,0,1,"Why"); sc(tg,0,2,"Audit risk")
sc(tg,1,0,"\"Salary band above C$60 000\" as an exemption marker","Davenport memorandum (2023) re‑classified the Digital Campaign Coordinator on that basis; re‑classification is evidence of reliance on salary","All three provinces: grade/salary cannot create the exclusion")
sc(tg,2,0,"\"Exempt\" status communicated to the COIC cohort","The JD itself treats the role as a non‑exempt production support position; such a confession is admissible in an enforcement hearing (\u2018intentionally mis‑classified\u2019)","BC and Ontario expressly treat any reliance on grade as evidence against the employer")
sc(tg,3,0,"\"Averaging\" claimed as an exemption shortcut; do \u2018averaging\u2019 schedules as optional extras only, not as any fix","ON permits averaging only with a Ministry permit on qualifying duties; BC and AB permit only prescribed schedule/agreement arrangements; none create the exclusion","Any pay run that tags overtime as straight‑time is a breach in itself")
sc(tg,4,0,"\"We re‑classified you, not the job\" – blanket internal memos","The 2023 audit cited re‑classification messaging as the strongest behavioural evidence in its re‑classification review","All three")

tg.cell(-1, 0).c.text = ""; tg.cell(-1, 0).paragraphs[0].clear(); sk = tg.add_paragraph(); sk.add_run("These ten items are non‑negotiable during an exempt launch; the intake checklist captures the duty split that would validate each one").

h2(d,"Risk profile (Davenport, para. 14)")
t2 = d.add_table(rows=4, cols=4); t2.style = "Light Grid Accent 1"
sc(t2,0,0,"Risk level",True,10); sc(t2,0,1,"Description",True); sc(t2,0,2,"Province(s)",True); sc(t2,0,3,"Action in this memo",True)
sc(t2,1,0,"**Critical**",False); sc(t2,1,1,"No direct reports; hourly Team‑Lead line; 45% ticket‑intake core work is queue‑driven peer support","Route B is not the default; treat this project as production‑support work until the redesign checklist is satisfied on a case‑by‑case basis")
sc(t2,2,0,"High",False); sc(t2,2,1,"Same duty mechanics; salary and grade are irrelevant under each provincial act","Route A plus redesign protocol; route #2 must be executed in full before any pay‑code change")
sc(t2,3,0,"Moderate",False); sc(t2,3,1,"Salary-driven fields still appear in the national matrix; the matrix header is fine but five legacy COIC rows still carry the sanction of a \"salary‑based exemption marker\"","Replace the five legacy rows immediately (see Section V‑B); route any future exempt sign‑off through the checklist, head to head for yet another malicious worker",tableheader?)

doc.add_paragraph("")

h2(d,"Cost picture (summary for Finance)", bold=False)
add_para(d,"• Straight‑time base, Q1‑Q2 ≈ C$15.6 k /person; with a 10‑extra‑hour overtime assumption per person per quarter the premium ≈ C$27 k /person per quarter.  The 15‑person cohort therefore runs roughly C$27 k premium and C$15.6 k straight‑time per quarter, or around C$91 800 headcount + premium across the two rollout quarters.  Treat these as real budget lines, not a deterrent: paying overtime premiums that do not appear in the payslip is itself an ESA breach, and missing records are the most common enforcement vulnerability seen in 2023 work.")

# -------------------------------------------------------------------
# V.  PRACTICAL IMPLEMENTATION
h1(d,"V.  Practical implementation package")
add_para(d,"A.  Payroll and records configuration (fixed once and for all)")
tV = d.add_table(rows=6, cols=3); tV.style = "Light Grid Accent 1"
sc(tV,0,0,"Province",True); sc(tV,0,1,"Hours record required",True); sc(tV,0,2,"How it appears on the payslip",True)
[tV.add_cell(0,c).paragraphs[0].clear(); sc(tV,1,c,row) for c,row in
 [("Ontario","Daily and weekly hours (Ontario Form 16‑type fields); exempt‑basis = OT‑eligible, no basis","Baseline 40 h × C$30 = C$1,200/wk; OT premium = (hrs–44) × 1.5 × C$30")],
 [("British Columbia","Daily and weekly hours (meal‑break / hour‑record field if the JD ever covers it); BC § 35‑36 expect a daily premium; AB § 37‑38", "Hourly base C$30; anything over 8 h that day or over 40 h that week: 1.5 × C$30")],
 [("Alberta","Daily, weekly and holiday/stat records on the ESA schedule (Form 8); straight‑time covering of the regular period is only possible if the contract expressly covers it and the premium still accrues","C$30 /hr base; premium = 1.5 × C$30 at the day‑over or week‑over triggers (8 h or 44 h)")),
 ("","",""), ("","","")]

for c in (0,1):
    for r in range(1,6): set_cell(tV, r, c, tV.cell(r,c).runs[0].text)

add_para(d,"B.  Replacing the five \"Legacy import\" rows now (do it)")
doc.add_paragraph("The current national compensation matrix carries five rows for the COIC with exactly the sanctioning language that the 2023 audit removed from the Digital Campaign Coordinator; every field in the governance protocol (Appendix A, rows 1, 2, 6, 8, 11) must be confirmed against those rows before a pay‑code is turned on and before any pay run is allowed to use an exempt‑style field.")  # keep short

add_para(d,"C.  Offer‑letter / exemption clause (content approved for the onboarding module, locked)")
d.add_paragraph('PRIVILEGED DRAFT – do not insert anywhere (candidate‑facing or staff) without Legal sign‑off')
d.add_paragraph(
    'PRIVILEGED DRAFT \u2014 payroll treatment update (client operations role), effective 2026-09-01. '
    'Your payroll classification under the applicable provincial employment‑standards legislation will be overtime‑eligible. '
    'Your annual base salary of C\$62,400 is unchanged and your salaried status is not altered. '
    'For any hours worked beyond the applicable daily/weekly thresholds (44 h per work week in Ontario; the greater of 8 h daily or 40 h per British Columbia; the greater of 8 h daily or 44 h per Alberta), overtime premium at 1.5× your regular rate will be paid. '
    'You will record all hours worked on daily and weekly time records; accurate records are a core defence in every jurisdiction and do not change your base remuneration, benefits or entitlements. '
    'This treatment follows Luminara’s regular employment‑standards compliance review of actual duties; it is not disciplinary and does not reflect any reduction in pay, benefits, or accrued entitlements.')

add_para(d,"D.  Manager briefing (30 minutes, 28 August 2026, planned)")
add_para(d,"1.  COICs remain salaried at C$62,400; the overtime premium applies only after the statutory thresholds are crossed.")
add_para(d,"2.  Daily and weekly time entries are mandatory; failure to record does not excuse owed overtime, and the records are the central defence each jurisdiction demands (\u2013 see the JD itself in Ontario and certain BC practices).")
add_para(d,"3.  No off‑the‑clock work, no queue‑mode ticket‑queue metrics, no \"isn't exempt because junior\" or \"absorbs 50‑hour weeks without overtime\" talk.")
add_para(d,"4.  Escalate workload conflicts, scheduling problems or after‑hours spikes to the Team Lead and People Ops; any overtime request must be entered in the pay system first and then approved by the Team Lead.")
add_para(d,"5.  The JD (and the weekly duty‑log the COIC completes) is the only record the examiner will accept as proof of what the role actually does; any change in scope (e.g. a new credit‑approval lift) must go through the functional owner, then the intake checklist, then recording so the duty‑split stays accurate.")

add_para(d,"E.  Recruiting, onboarding and headcount")
add_para(d,"• Requisition: \"Classification under review; do not advertise exempt status for the proposed COIC.\";")
add_para(d,"• Candidate‑facing salary line: C\$62,400 (salaried; 40‑hour week; additional hours per applicable employment‑standards legislation).")
add_para(d,"• Onboarding module: 30‑minute recorded segment + 5‑minute quiz — why salaried staff record daily hours, what a \"work day\" counts as across the three provinces and who calls the overtime line.")
add_para(d,"• New pay‑code set‑up: COIC code = OT‑eligible; base C$30.00 / hr; 1.5× overtime rate; province‑specific OT trigger (44 h/wk ON; ≥8 h/d or ≥40 h/wk BC; ≥8 h/d or ≥44 h/wk AB).")

doc.add_paragraph("")

# -------------------------------------------------------------------
# VI. EXPOSURE SNAPSHOT
h1(d,"VI.  Pre‑emptive exposure snapshot (what the decision would raise if coverage already existed)")
add_para(d,"The litigation and regulatory landscape turns on the length of each jurisdiction's limitation period, what records each jurisdiction can demand, and the kind of data each must have to pay the premium correctly (see the three‑row table).  Because the COIC JD contains no straight‑time‑covering clause nor any payslip line that paid the premium, an enforcement action would be assessing several independent failures.")
tX = d.add_table(rows=5, cols=2); tX.style = "Light Grid Accent 1"
sc(tX,0,0,"Province",True, 10); sc(tX,0,1,"Principal limitation / evidence point (evidence this memo would expect you to gather in case of exposure)",True)
sc(tX,1,0,"Ontario",True); sc(tX,1,1,"2 years civil (s. 16).  Core files for a COIC audit: weekly calendars, Teams/Outlook after‑hours sends, badge/access logs, ticket‑queue volume histograms and the manager overtime log attached to the JD.  Although the JD does not tag overtime on the payslip, the premium itself is still due for straight‑time over 44 h.")
sc(tX,2,0,"British Columbia",True); sc(tX,2,1,"3 years civil (s. 45).  Evidence demanded would include hours‑free‑from‑work logs, daily overtime premium records, dispatch or tasking records, and any manager notes on after‑hours contact.  Coverage under BC’s own \"hours free from work\" rules could also surface in a mis‑classification scenario.")
sc(tX,3,0,"Alberta",True); sc(tX,3,1,"2 years summary (code s. 43), civil route open 2 years.  Evidence: approved rosters, badge logs and shift‑sent timestamps.  Even a straight‑time‑only clause in the contract does not remove the premium.")
sc(tX,4,0,"",True); sc(tX,4,1,"","")   # privacy note

add_para(d,"This is the data set you would hand to Legal if a written exposure notice were filed or a claim form appeared in the ESA mailbox: a file folder that proves the premium was not paid and that the JD itself contains no defence  the very proof the enforcement authorities look for.")

# -------------------------------------------------------------------
# VII.  CONCLUSION & NEXT STEPS
h1(d,"VII.  Conclusion and next steps")
add_para(d,"The cleanest, legally irreproachable posture is immediate, province‑by‑province overtime‑eligible status for the COIC.  It avoids the redesign burden and the retroactive‑exposure risk that an enforcement action would assess against the 15 cohorts."); add_para(d,"The decision is now a leadership decision with consequences:")* (["31 August 2026 – Legal signs off the matrix refresh and the pay‑code; the COIC “OT‑eligible only” flag is live;\u2013 apply Section V every pay run",
 "31 August 2026 – JD clause amended to the record‑keeping statement",
 "31 August 2026 – the approved header clause inserted into the onboarding module and the payroll entry workflow",
 "31 August 2026 – Finance finalises the spread sheet with the C$225/h 1.5× premium figure"])

add_para(d,"If any CCOIC cohort is already in coverage (e.g. a 2025–26 pilot on a reduced headcount), route that cohort through a Legal‑direct, privileged exposure analysis only (the table in Section V lists what each jurisdiction requires and what records this memo would expect you to produce); do not blanket‑reclassify the entire headcount.\u201d  (see Section VI)")

add_para(d,"These deliverables are at /workspace/output/coic-classification-memo.docx and the refreshed compensation matrix rows (remove the five legacy rows before 2026‑09‑04, route the refresh to Legal, see Section IV).  Please advise the intended go‑live date for the Toronto cohort and any work‑plan dates you wish to publish so our timestamps lock to your schedule.")

# --- APPENDIX A: checklist ---
add_page_break()
d.add_heading("Appendix A: province-specific intake checklist (must be signed before any role is coded)", level=2)
tchk = d.add_table(rows=10, cols=2); tchk.style = "Light Grid Accent 1"
chkl = [
    "1. Province identified; legal basis identified (manager/supervisor/exempt professional, IT‑professional, sales or other with province terminology)",
    "2. Actual duties documented 100% and reconciled to the JD (tickets, data cleanup, dashboard refreshes, supplier follow‑up; each line must carry a percentage figure in the weekly schedule)",
    "3. Production work quantified per FTE per week in the schedule: 45% client ticket‑intake/ escalation, 15% order correction and account data cleanup, 20% dashboard/report data, 10% supplier follow‑up, 10% training webinar and renewal support (templated materials)",
    "4. Authority confirmed (hiring, discipline, pay, schedule, overtime, budget and policy) and affiliated with a named owner; the COIC has no authority today",
    "5. Tools reviewed: end‑user only — Salesforce, Power BI (templates), warranty portal, shared documents; no systems configuration, database administration or programming of production systems (the JD itself states no architecture or custom‑code responsibility)",
    "6. Playbooks, scripts and escalation matrices reviewed: discretion is only actable in defined gaps; all final decisions flow to the named owner (Finance, Legal, Sales)",
    "7. Peak and steady‑state weekly hours forecast obtained per province (44 h/wk Ontario; >8 h/day or >40 h/wk British Columbia; >8 h/day or >44 h/wk Alberta)",
    "8. Comparable prior roles checked for consistency (the 2023 Digital Campaign Coordinator re‑classification is now overtime‑eligible; the Grade 7 Senior Client Support Associate is overtime‑eligible per matrix)",
    "9. Legal approval recorded (date : 2026‑08‑31; approver Placeholder; next review date)",
    "10. Pay‑code validated against the three‑province check block (overtime‑eligible flag ON; province‑specific thresholds entered; expiry date set)",
]
for i, txt in enumerate(chkl):
    set_cell(tchk, i, 0, txt, bold=i==0, size=9)

Page: add_para(d,"", dummy); d.add_paragraph("Appendix B: one row of the approvers table (sample)".runs[0].bold = True)

# save
d.save(OUT)
"done"