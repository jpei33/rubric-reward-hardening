#!/usr/bin/env python3
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)

# Title
title = doc.add_heading('Arbitrator Disclosure Issues Memo', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Case caption
doc.add_paragraph()
p = doc.add_paragraph()
run = p.add_run('Case: ')
run.bold = True
p.add_run('Cascade Thermal Systems Inc. v. Whitmore Capital Partners LLC')

p = doc.add_paragraph()
run = p.add_run('AAA Case No.: ')
run.bold = True
p.add_run('01-24-0003217')

p = doc.add_paragraph()
run = p.add_run('Arbitrator: ')
run.bold = True
p.add_run('Hon. Margaret R. Fairhaven (Ret.)')

p = doc.add_paragraph()
run = p.add_run('Date of Disclosure: ')
run.bold = True
p.add_run('June 17, 2024')

p = doc.add_paragraph()
run = p.add_run('Challenge Deadline: ')
run.bold = True
p.add_run('June 24, 2024 (7 calendar days from disclosure)')

doc.add_paragraph()  # spacer

# Executive Summary heading
doc.add_heading('Executive Summary', level=2)

exec_summary = ("Based on a review of the arbitrator's disclosure statement against the attached source documents "
" (arbitration demand, AAA rules excerpts, entity-relationship profiles, and appointment data), five significant "
 "connections were not disclosed in the arbitrator's June 17, 2024 disclosure statement, and three additional "
 "connections were disclosed only partially. These omissions, viewed collectively, raise substantial grounds "
 "for challenge under AAA Commercial Arbitration Rules R-17 and R-18, as they may give rise to justifiable "
 "doubt as to the arbitrator's impartiality or independence.")

doc.add_paragraph(exec_summary)

# Legal Standard heading
doc.add_heading('Legal Standard: AAA Rule R-17', level=2)

legal_std = ("Under AAA Commercial Arbitration Rule R-17(a), a person appointed as an arbitrator shall "
"disclose to the AAA any circumstance likely to give rise to justifiable doubt as to the arbitrator's "
"impartiality or independence. The obligation to disclose 'shall be construed broadly to further the goal "
"of ensuring that arbitrators are and remain impartial and independent.' The standard of 'justifiable doubt "
"as to the arbitrator's impartiality or independence' is intended to 'encompass all circumstances that a "
"reasonable person would consider relevant in evaluating an arbitrator's ability to render a fair and "
"unbiased determination' (Rule R-17).")

legal_std2 = ("Rule R-17(b) makes the obligation a 'continuing obligation throughout the arbitration proceeding,' requiring "
"the arbitrator to disclose any new information or change in circumstances 'as soon as practicable' and "
"'shall not await inquiry by a party or by the AAA before making any required supplemental disclosure' "
"(Rule R-17(b)).")

legal_std3 = ("Rule R-18(a) provides that any party may challenge an arbitrator on grounds that 'circumstances exist that "
"give rise to justifiable doubt as to the arbitrator's impartiality or independence,' must be made by "
"'written notice to the AAA and to the other party, stating with specificity the grounds for the challenge, "
"within seven (7) calendar days after (i) the appointment of the challenged arbitrator has been communicated "
"to the challenging party, or (ii) the circumstances giving rise to the challenge became known or should "
"reasonably have become known to the challenging party, whichever is later.")

doc.add_paragraph(legal_std)
doc.add_paragraph(legal_std2)
doc.add_paragraph(legal_std3)

doc.add_paragraph()

# Detailed Analysis heading
doc.add_heading('Detailed Analysis of Undisclosed Connections', level=2)

# === Connection 1 ===
doc.add_heading("1. Garrett T. Whitmore's Board of Trustees Service at Minnesota ADR Ethics Institute", level=3)

doc.add_paragraph("Source: Entity-relationship profiles (Section III.3, Section IV.2); appointment data (IRS Form 990 filings FY 2023).")

doc.add_paragraph("The Relationship: Per public IRS Form 990 filings, Garrett T. Whitmore, Founder and Managing Partner of Whitmore Capital Partners LLC (the respondent), serves on the Board of Trustees of the Minnesota ADR Ethics Institute. The arbitrator disclosed her own service on the advisory board of the same organization since 2021, but failed to disclose that the respondent's principal (Garrett T. Whitmore) serves on the Board of Trustees. The Board of Trustees is the Institute's governing body, responsible for 'strategic direction, budgetary oversight, and leadership appointments, including appointments to the advisory board.' Both the arbitrator and Whitmore interact through shared organizational service at a small nonprofit.")

p = doc.add_paragraph()
run = p.add_run("Why This Is Undisclosed: ")
run.bold = True
p.add_run("The arbitrator's disclosure statement (Section VI) identifies her advisory board service and Ellen Wu's advisory board service, but makes no mention of Garrett T. Whitmore's Board of Trustees service. The entity-relationship profiles' relationship matrix specifically flags this as an 'undisclosed' connection.")

# === Connection 2 ===
doc.add_heading("2. Co-authorship Between Arbitrator's Spouse and Key Expert Witness", level=3)

doc.add_paragraph("Source: Entity-relationship profiles (Section III.2); academic publication databases.")

doc.add_paragraph("The Relationship: Dr. Alan Fairhaven (the arbitrator's husband) co-authored a peer-reviewed paper titled 'Optimization of Phase-Change Heat Exchangers in High-Load Industrial Applications' with Dr. Rita Peshkov, Cascade Thermal Systems' Vice President of Research & Development and a key expert witness for the claimant. The paper was published in the Journal of Advanced Thermal Engineering (Vol. 42, Issue 3, September 2022). The subject matter -- phase-change heat exchangers in industrial applications -- is directly relevant to the ThermalCore technology at issue in this arbitration.")

p = doc.add_paragraph()
run = p.add_run("Why This Is Undisclosed: ")
run.bold = True
p.add_run("Co-authorship of a peer-reviewed journal article reflects 'sustained professional collaboration' involving 'joint research design, data collection and analysis, manuscript drafting, peer review response, and editorial revision.'")

# === Connection 3 ===
doc.add_heading("3. CLE Co-Panelist Relationship with Respondent's Lead Counsel", level=3)

doc.add_paragraph("Source: Entity-relationship profiles (Section III.6); CLE event archives.")

doc.add_paragraph("The Relationship: On October 14, 2023, the Lakeview Dispute Resolution Center hosted a CLE event titled 'Arbitrating Complex IP Licensing Disputes.' The listed panelists were:")
doc.add_paragraph("- Hon. Margaret R. Fairhaven (Ret.) -- the sole arbitrator in this matter")
doc.add_paragraph("- Dominic Hargrave -- Lead Partner, Barrow & Thistlewood LLP, and lead counsel for Whitmore Capital Partners LLC (the respondent) in this arbitration")
doc.add_paragraph("- Professor Naomi J. Strickland, University of Minnesota Law School")
doc.add_paragraph("- Marcus DelVecchio, Partner, Henning & Burwell P.A.")

doc.add_paragraph("This event occurred approximately five months before the arbitration demand was filed (March 15, 2024) and approximately eight months before the arbitrator's appointment was confirmed (June 10, 2024). The topic -- arbitrating complex IP licensing disputes -- is 'directly germane' to this arbitration, which concerns the valuation and enforceability of a technology license for Cascade's proprietary ThermalCore heat-exchange technology.")

p = doc.add_paragraph()
run = p.add_run("Why This Is Undisclosed: ")
run.bold = True
p.add_run("The arbitrator's June 17, 2024 disclosure statement does not reference this CLE event, does not identify Judge Fairhaven and Mr. Hargrave as co-panelists, and does not otherwise disclose a professional relationship with Mr. Hargrave beyond 'the arbitration matters in which Barrow & Thistlewood LLP has appeared as counsel.'")

# === Connection 4 ===
doc.add_heading("4. Indirect Financial Interest Through Fund-of-Funds Structure", level=3)

doc.add_paragraph("Source: Entity-relationship profiles (Section III.4); SEC filings and fund disclosures (March 2024).")

doc.add_paragraph("The Relationship: The arbitrator's disclosure statement states: 'I maintain a diversified investment portfolio that is managed on a discretionary basis by Northbridge Wealth Advisors' and affirmatively states she holds 'no direct equity positions in any party to this arbitration.' However, publicly available SEC filings and fund disclosure documents reveal that Northbridge Wealth Advisors manages a fund-of-funds product called the Northbridge Select Alternatives Fund, which 'allocates capital across a diversified portfolio of private equity, venture capital, and alternative investment funds.' Per the fund's most recent public filing (March 2024), the Northbridge Select Alternatives Fund holds a 2.3% limited partner interest in Whitmore Fund II LP.")

doc.add_paragraph("Whitmore Fund II LP is the Delaware limited partnership that owns Volaris Manufacturing Group LLC, the direct beneficiary of the below-market technology license at the center of this arbitration. The chain of potential interest is:")
bullets4 = [
    "> Arbitrator's investment portfolio (managed by Northbridge Wealth Advisors)",
    "> Potential allocation to Northbridge Select Alternatives Fund (managed by the same firm)",
    "> Northbridge Select Alternatives Fund holds 2.3% LP interest in Whitmore Fund II LP",
    "> Whitmore Fund II LP owns Volaris Manufacturing Group LLC",
    "> Volaris is the beneficiary of the disputed $2.8 million/year technology license (independently valued at $9.5 million/year FMV)",
]
for b in bullets4:
    doc.add_paragraph(b, style='List Bullet')

p = doc.add_paragraph()
run = p.add_run("Why This Is Undisclosed: ")
run.bold = True
p.add_run("\"No direct equity positions\" is technically accurate but functionally misleading. A 2.3% indirect interest in a fund whose value could be significantly affected by the arbitration outcome may constitute a financially material interest that a reasonable person would consider relevant.")

# === Connection 5 ===
doc.add_heading("5. Undisclosed Pending Arbitration with Respondent's Counsel", level=3)

doc.add_paragraph("Source: Entity-relationship profiles (Section III.5, Section VII); AAA case records and public arbitration databases.")

doc.add_paragraph("The Relationship: Public records indicate that the arbitrator currently has three pending (unresolved) arbitrations in which Barrow & Thistlewood LLP serves as counsel for one of the parties:")
doc.add_paragraph("1. The instant matter -- Cascade Thermal Systems Inc. v. Whitmore Capital Partners LLC (AAA Case No. 01-24-0003217)")
doc.add_paragraph("2. Orion Fabrication v. Mountain West Supply (2023) -- disclosed in the arbitrator's statement as item number 6")
doc.add_paragraph("3. Halcyon Biotech v. Stonewall Partners -- a pending arbitration in which Barrow & Thistlewood LLP represents one of the parties. This matter does not appear in the arbitrator's June 17, 2024 disclosure statement.")

doc.add_paragraph("The arbitrator's disclosure lists only two pending matters in which Barrow & Thistlewood LLP serves as counsel: this case and Orion Fabrication v. Mountain West Supply. The omission of Halcyon Biotech v. Stonewall Partners appears to be either an inadvertent error or a deliberate omission. The appointment data spreadsheet shows the Halcyon Biotech matter was appointed on April 22, 2024, with estimated remaining fees of $175,000, and is marked 'No' regarding disclosure in the arbitrator's statement.")

p = doc.add_paragraph()
run = p.add_run("Why This Is Undisclosed: ")
run.bold = True
p.add_run("The arbitrator's disclosure statement (Section IX, 'Prior and Pending Arbitrations Involving Counsel for the Parties') lists seven prior or pending arbitrations involving Barrow & Thistlewood LLP or Fielding Marsh & Collier LLP, but only two of the three pending B&T matters are included. The omitted matter (Halcyon Biotech v. Stonewall Partners) involves the same law firm that represents the respondent in this arbitration. Rule R-17(a)(iii) requires disclosure of 'any prior or pending cases in which the arbitrator has been or is involved as arbitrator, counsel, expert, or in any other capacity, with any party to the arbitration, its counsel, or representatives.' The arbitrator's pending case with Barrow & Thistlewood LLP falls squarely within this disclosure requirement. The omission -- whether inadvertent or deliberate -- undermines the completeness of the disclosure statement and gives rise to justifiable doubt about the arbitrator's thoroughness and transparency in fulfilling her continuing disclosure obligation.")

# === Connection 6 ===
doc.add_heading("6. Lakeview Dispute Resolution Center Affiliation (Incomplete Disclosure)", level=3)

doc.add_paragraph("Source: Arbitrator disclosure statement (Section II, VII); entity-relationship profiles (Section III.7, Section IV.1).")

doc.add_paragraph("The Relationship: The arbitrator disclosed her affiliation with Lakeview Dispute Resolution Center as a 'neutral on its panel of arbitrators and mediators.' The profiles note that Lakeview 'maintains a panel of approximately thirty arbitrators and mediators' and 'receives case referrals from various law firms in the Minneapolis-St. Paul metropolitan area and nationally, including from both Barrow & Thistlewood LLP and Fielding Marsh & Collier LLP.' The profiles' relationship matrix flags the Lakeview affiliation as 'disclosed by arbitrator? Yes (partial -- financial terms not disclosed).")

p = doc.add_paragraph()
run = p.add_run("Why It Is Only Partially Disclosed: ")
run.bold = True
p.add_run("The arbitrator's statement mentions Lakeview's location and that the present arbitration was 'administered by the AAA and was not referred to or through Lakeview,' and that 'Lakeview has no administrative role in this proceeding.' However, the financial terms of the affiliation are not addressed: whether Lakeview takes a percentage of the arbitrator's fees, whether it receives separate administrative fees for referred matters, or whether Lakeview's revenue model depends on maintaining referral relationships with law firms that regularly retain its affiliated neutrals. The profiles note these arrangements 'are not publicly available.'")

# === Connection 7 ===
doc.add_heading("7. Extensive Prior Simultaneous Appointments With Both Firms' Counsel", level=3)

doc.add_paragraph("Source: Entity-relationship profiles (Section III.5, Appendix); appointment data spreadsheet (20 completed arbitrations, 2021-2024).")

doc.add_paragraph("The Relationship: In the arbitrator's last 20 completed arbitrations between 2021 and 2024:")
doc.add_paragraph("- 9 involved Barrow & Thistlewood LLP as counsel (45%)")
doc.add_paragraph("- 4 involved Fielding Marsh & Collier LLP as counsel (20%)")

doc.add_paragraph("Barrow & Thistlewood clients prevailed 7 of 9 times (77.8%); Fielding Marsh clients prevailed 1 of 4 times (25.0%).")

doc.add_paragraph("While prior appointments standing alone need not be disclosed (and are not necessarily disqualifying), the extent of simultaneous representation is notable. The arbitrator has served as sole arbitrator or panel chair in matters involving counsel for both parties in this current arbitration. The profiles note that 'in 9 of the 20 completed matters involving Barrow & Thistlewood LLP, the Barrow & Thistlewood client prevailed in 7 matters, yielding a prevailing rate of 77.8%,' and 'in the 4 completed matters involving Fielding Marsh & Collier LLP, the Fielding Marsh client prevailed in 1 matter, yielding a prevailing rate of 25.0%.'")

# === Section 8 ===
doc.add_heading("8. Aggregate Assessment and Recommendations", level=2)

doc.add_paragraph("Viewed individually, each of the five undisclosed connections might be subject to differing interpretations. Viewed collectively, however, they present a compelling case that the arbitrator's disclosure statement was incomplete and that circumstances exist giving rise to justifiable doubt as to her impartiality or independence, as required by AAA Rules R-17 and R-18.")

doc.add_paragraph("The undisclosed connections fall into three categories:")
cats = [
    "Direct professional relationships not disclosed: CLE co-panelist status with respondent's lead counsel",
    "Professional collaborations with material witnesses not disclosed: Spouse's co-authorship with claimant's expert witness",
    "Financial and organizational relationships either not disclosed or disclosed incompletely: Board of Trustees relationship with respondent's organization; indirect financial interest through fund-of-funds; undisclosed pending arbitration with respondent's counsel",
]
for c in cats:
    doc.add_paragraph(c, style='List Bullet')

doc.add_paragraph("The arbitrator's disclosure statement, read as a whole, emphasizes her meticulous compliance with Rule R-17 ('I have made a diligent effort to identify all matters warranting disclosure') while failing to account for these five significant connections. The asymmetry -- disclosure of some connections (own advisory board service, Ellen Wu's advisory board service) but non-disclosure of others equally or more relevant -- is itself grounds for questioning the thoroughness of the inquiry.")

doc.add_paragraph("The Challenge Deadline is June 24, 2024 (7 calendar days from the June 17, 2024 disclosure date, per Rule R-18(a)(i)). Any party wishing to challenge the arbitrator must do so by written notice to the AAA and to the other party, stating with specificity the grounds for the challenge, within this seven-day period.")

# Recommendations
doc.add_heading('Recommendations', level=3)

doc.add_paragraph("If a party wishes to pursue a challenge, the following grounds are strongest:")

doc.add_paragraph("1. Non-disclosure of Garrett T. Whitmore's Board of Trustees service at the Minnesota ADR Ethics Institute -- "
"This is a direct organizational relationship with the respondent's principal that the arbitrator disclosed "
"for herself but not for the respondent, creating justifiable doubt.")

doc.add_paragraph("2. Non-disclosure of the CLE co-panelist relationship between the arbitrator and Dominic Hargrave -- "
"Recent professional interaction with opposing counsel on a directly germane topic, undisclosed despite "
"the arbitrator's disclosure of other professional relationships.")

doc.add_paragraph("3. Non-disclosure of the pending Halcyon Biotech v. Stonewall Partners arbitration -- "
"The arbitrator's failure to list a currently pending case in which Barrow & Thistlewood LLP (respondent's "
"counsel in this matter) is counsel, contrary to the disclosure obligation under Rule R-17(a)(iii).")

doc.add_paragraph("These three grounds are particularly strong because they involve connections the arbitrator either "
"affirmatively disclosed for herself or her allies (advisory board service) but failed to disclose for the "
"respondent (Whitmore's trustee service; Hargrave's CLE participation; pending B&T arbitration). This "
"selective disclosure pattern gives rise to an inference of bias.")

doc.add_paragraph("In the alternative, or in addition, a challenge could be based on the cumulative effect of all five "
"undisclosed connections, arguing that taken together, they demonstrate the arbitrator's disclosure was not "
"the 'diligent effort' she represented it to be, and that the cumulative circumstances give rise to justifiable "
"doubt as to impartiality or independence under the broad standard of Rule R-17.")

# Save
output_path = '$WORKSPACE_DIR/output/arbitrator-disclosure-issues-memo.docx'
doc.save(output_path)
print("Document saved successfully to " + output_path)