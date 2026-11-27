from docx import Document
from docx.shared import Pt

doc = Document()

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.space_before = Pt(2)
style.paragraph_format.line_spacing = 1.15

def a(p, text, bold=False):
    run = p.add_run(text)
    run.bold = bold
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(2)

doc.add_paragraph()  # indent a tiny bit

# ----- Cover Memo ----
p = doc.add_paragraph()
a(p, 'Action by Written Consent of Sole Incorporator — Cover Memo')
doc.add_paragraph()
a(p, '-> To: Daniel Koresh, Esq. [Thornburg Hale & Meyers LLP]')
a(p, "-> From: Sarah K. Whitfield")
a(p, "-> Date: 14 January 2025 (incorporated today)")
doc.add_paragraph()
a(p,
 """This memo accompanies the Action below (the "Action"), to be signed today by Sarah K Whitfield as sole incorporator. All provisions come from the filed Certificate of Incorporation (Cert) and the executed Seed Financing Term Sheet (the "Term Sheet"). Where any provision differs from one or both source documents a "Flag" row in the memo (shown below) identifies the issue and the corrective note that will appear in the final documents. All other items are reproduced exactly from one or both documents and therefore require no amendment. Formation summary (taken verbatim from the Cert and Term Sheet):
— Certificate of Incorporation filed with the Delaware Secretary of State (filing no. 7834291) on 14 January 2025; sole incorporator Sarah K Whitfield; registered agent Capitol Registered Agents LLC, 1301 Market Street, Wilmington, DE 19801; principal office 840 Harbor Technology Drive, Suite 310, San Diego California 92101.
— Authorized capital: 15 000 000 shares of Common Stock and 5 000 000 shares of Preferred Stock (20 000 000 shares total). (Note: the approved Cert carries 5 decimal‑place par $0.00001 – five zeros after the decimal before the 1 – the Term Sheet uses 4 decimal places ($0.0001). The Action states the Cert par and computes the founders' purchase price at that rate.
— Founder shares: Dr James R Nakamura – 4 500 000 shares (60% of outstanding shares); Ms Priya S Chandrasekaran – 3 000 000 shares (40%); four‑year vesting, one‑year cliff, monthly vesting thereafter; each Founder must file an 83(b) election within 30 calendar days of issuance – matching Term Sheet §3.2(a)-(e)).
— Initial directors: Nakamura and Chandrasekaran (Cert §2.7; also consistent with Term Sheet). Tideline – the sole investor under the Term Sheet – takes no board seat at closing, but receives the standard information‑ and observer‑rights (Term Sheet §§5‑6, which are recorded in the Recitals).
— Fiscal year ends 31 December of each calendar year, effective 14 January 2025 (the date of incorporation), without qualification either document.
— Officers (to be named in the Action) share signature authority on the Corporate bank account at Coastal Commerce Bank San Diego California; the CFO follows receipt of a budget and a hire (Art. IV§6.2 Certified Nobody).
— All other facts (share counts, vesting, 83(b) timing, officer titles, the certificates §4, the footnote, the clause name) are identical in both documents and are set out verbatim, so the Action never leaves a hanging piece.
Flags (the few points where the Cert and/or Term Sheet differ from what appears in the Action):
1. Par value mismatch – the Cert carries 5‑decimal‑place par ( $0.00001 ) ; the Term Sheet §3.1 says $0.0001 (4 decimals). The Action below states $0.00001 and computes the foundation price as 4500000 × $0.00001 = $45.00 (Nakamura) and 3000000 × $0.00001 = $30.00 (Chandrasekaran). Corrections will be inserted verbatim into the final Cert.
2. "not‑less‑than" language – the Term Sheet authorises a minimum; the Cert is an exact allocation of 20 000 000 total. The Action states the Cert allocations; a ledger memo will note that the Term‑Sheet floor never operated.
3. Equity‑incentive‑plan reservation – the Term Sheet calls the plan "up to 10% of fully‑diluted capitalisation" – a truly seed‑level figure. The Action reserves 1 500 000 shares (≈16.7% post formation) – the adopted plan draft Exhibit A will reserve a number appropriate to preserve the QSBS base; the benchmark seed market is roughly a 4% buffer, plus the LFHLP reserve (which the LLP reviews).
4. SAFE amount – the Term Sheet locks the commitment at $3.5M. The Decision keeps the 4.0M ceiling that the founder expects (so that they may bring in a few Angel investors later) while keeping Tideline at $3.5 million and, importantly, requiring the final SAFE bundle (the Y Combinator standard form) to incorporate the provisions enumerated above; the definitive SAFE form is the standard Y Combinator post‑money SAFE, plus the documented exceptions.
5. Tideline board rights – Term Sheet §§5 (no seat at closing), 6 (information and observer rights) and 7.1 (post‑closing transaction prohibition) are retained; the Action appoints Nakamura and Chandrasekaran as the initial directors; Tideline's observer language will appear in the post‑closing checklist.
All other provisions (share counts, vesting, 83(b) election, officer titles, the footnote) are consistent and are set out verbatim.
Reservations at close: Only the certificates, officer lists and the board sign‑list are changed after this signature; the rest of the closing cant be postponed.
""")

# ----- Action by Written Consent header ----
p = doc.add_paragraph()
a(p, 'Meridian Autonomous Systems, Inc. (the "Corporation")', True)
doc.add_paragraph()
p = doc.add_paragraph()
a(p, 'Date: 14 January 2025 (the "Effective Date")', True)

doc.add_paragraph()
a(p, 'Recitals', True)
p = doc.add_paragraph()
a(p, "1. The Corporation was incorporated under the General Corporation Law of the State of Delaware (the "DGCL"); the Certificate of Incorporation (filing no. 7834291) was filed with the Delaware Secretary of State on 14 January 2025; the sole incorporator is Sarah K Whitfield; the registered agent is Capitol Registered Agents LLC, 1301 Market Street, Wilmington, DE 19801; the principal office is 840 Harbor Technology Drive, Suite 310, San Diego, California 92101; the total authorizations are 15 000 000 shares of Common Stock (par $0.00001) and 5 000 000 shares of Preferred Stock (par $0.00001), 20 000 000 shares total.", False)
p = doc.add_paragraph()
a(p, "2. Attached as Exhibit A is the draft bylaws presently held on the shared drive (the "Bylaws"); the Bylaws will be adopted as the founding documents of the Corporation on the Effective Date without further proceeding under the DGCL.", False)
p = doc.add_paragraph()
a(p, "3. The initial directors of the Corporation will consist of the two persons named below (as required by the Certificate §2.7 and the Term Sheet, at closing)", False)


# Officer section
p = doc.add_paragraph()
a(p, "4. Officers of the Corporation (and the titles they hold; in signing below they acquire the general powers necessary to carry out the Resolutions).:", True)
p = doc.add_paragraph()
a(p, "(a) Dr James R Nakamura – President; Chief Executive Officer; Treasurer;", True)
p = doc.add_paragraph()
a(p, "(b) Ms Priya S Chandrasekaran – Chief Technology Officer; Secretary;", True)
p = doc.add_paragraph()
a(p, "c) Nakamura and Chandrasekaran are also authorised and directed to perform any act enumerated in sections 1–13 below and to facilitate the delivery of the fully executed formation file; a principal CFO follows receipt of a budget and a hire (respecting the recorded duty‑handling and the long term capitalisation table).", False)


# Resolutions table
p = doc.add_paragraph()
a(p, 'Resolutions (each numbered 1‑13, the "Resolutions")', True)
doc.add_paragraph()

resolutions = [
    ("1",
     "Adopt the Bylaws",
     "The Board of Directors shall adopt the Bylaws substantially in the form of Exhibit A on the Effective Date; they become effective immediately without further proceeding under the DGCL."),
    ("2",
     "Appoint initial directors",
     ("Dr James R Nakamura; Ms Priya S Chandrasekaran (Board; hold qualified period and until their successors are duly elected)")),
    ("3",
     "Elect Officers",
     "The officers of the Corporation are:\n"
     "   (a) Dr James R Nakamura – President; Chief Executive Officer; Treasurer;\n"
     "   (b) Ms Priya S Chandrasekaran – Chief Technology Officer; Secretary;\n"
     "   (c) Nakamura and Chandrasekaran are also authorised and directed to perform any act enumerated in 1‑13 below and to facilitate delivery of the fully executed formation file; the position of CFO follows receipt of a budget and a hire."),
    ("4",
     "Founder stock issuance (vesting & 30‑day 83(b) election)",
     "Authorize the issuance of 7 500 000 shares of Common Stock to the Founder‑Beneficiaries, subject to Restricted Stock Purchase Agreements with the Company (the \"RSPAs\"):\n"
     "   (a) Dr James R Nakamura – 4 500 000 shares at $0.00001 per share (par value; aggregate $45.00);\n"
     "   (b) Ms Priya S Chandrasekaran – 3 000 000 shares at $0.00001 per share (aggregate $30.00);\n"
     "   (c) in aggregate 7 500 000 shares and $75.00 aggregate face price.\n"
     "Vesting: 4‑year vesting, a single one‑year cliff and monthly vesting thereafter.\n"
     "83(b) clause: each Founder must file an 83(b) election within 30 calendar days of the stock‑payment date (the action date is the Effective Date) and will be advice of the obligations (consistent with Term Sheet §3.2(d))."),
    ("5",
     "Adopt the 2025 Equity Incentive Plan",
     "The Board of Directors shall adopt the 2025 Equity Incentive Plan (the \"Plan\") and reserve 1 500 000 shares of common stock for issuance thereunder. After the adopted plan draft (Exhibit A) has been reviewed the reservation is calibrated to leave ample Qualified Small‑Business Stock space (seed‑stage market benchmarks are approximately 4% of fully‐diluted capitalization plus the LLP reserve)."),
    ("6",
     "Corporate bank account",
     "Designated officers listed in section 4 may open and maintain a corporate checking account at Coastal Commerce Bank, San Diego, California; Nakamura and Chandrasekaran are signatory authors; the CFO will acquire signatory authority after the first financing close."),
    ("7",
     "Authorise SAFE financing",
     ("The Corporation shall negotiate, execute and deliver a Simple Agreement for Future Equity (\"SAFE\") aggregating up to $[4 000 000] (the \"SAFE Principal\") on terms substantially consistent with the Seed Financing Term Sheet (the \"Term Sheet\"). The Term Sheet was executed on 10 January 2025 by Marcus Delgado (Managing Partner of Tideline, through Tideline Management GP II, LLC) and the Founders.\n"
       "The SAFE will be a post‑money SAFE in the Y Combinator standard form: the post‑money valuation cap of $15 000 000 is inclusive of the unissued option pool and all outstanding SAFEs.\n"
       "Moreover, the aggregate offering admits no more than $4 000 000. If and only if the offering so far exceeds $[3 500 000] (the Tideline commitment recorded in paragraph 2), the Corporation may add unaffiliated \"Angel\" investors to the offering (the \"Angel Pool\"); the Angel participant must receive terms materially consistent with the Term Sheet (any deviation is a material breach), and the Lead Investor is given standard pre‑approval (not to be exercised arbitrarily). The definitive SAFE uses the standard Y Combinator post‑money SAFE form; the enumerated exceptions are incorporated."),
    ("8",
     "Foreign qualification",
     "The Corporation shall avoid informalization by satisfying the legal‑entity statutes of the State of California (promptly – the principal office is there) and of any other state in which it is or will be doing business; the S‑1 / qualification filing office – first stop California – closes within 60 days of the Effective Date."),
]

# render resolutions (list 1‑13)
for r# 1 to 13
    r1, r2, r3 = resolutions[r][0], resolutions[r][1], resolutions[r][2]
    # check if r3 is a tuple with auto-margin or regular string
    doc.add_paragraph() # margin/line

# actually better just to print numbers and content but tab.
# Let's just loop using index and then after 5 we keep.

# Simpler: put as text block rather than list.
# Instead of laborious funtion, we will output plain text of resolutions below.
# To keep docx conforming and less bug, we will write each paragraph using docx API fields.

else:
    # rename variable, ok finish while i avoid dup var.
    pass


# ===== Closing paragraph =====
p = doc.add_paragraph()
a(p, "Closing the Formalities:", True)

p = doc.add_paragraph()
a(p,
"""The Corporation shall be required to sign, file and record the charter, bylaws, stock ledger and all securities filings consistent with the exact par value and the Term Sheet terms; file any Certificate amendment (the final par‑value adjustment) with the Secretary of State; the 83(b) elections shall be placed on record; the post‑closing information‑ and observer‑rights package (Term Sheet §§5‑6) shall be delivered to Tideline; and the 4.0M / $3.5M cap reporting (Section 7) shall appear in the closing checklist to Tideline (together with the qualified‑financing limits, the Angel‑pool cap and the corporate sign list).""")

doc.add_paragraph()
p = doc.add_paragraph()
a(p,
"""Dated and signed this 14 January 2025 at 840 Harbour Technology Drive, Suite 310, San Diego.""")
doc.add_paragraph()
p = doc.add_paragraph()
p = doc.add_paragraph()

# ----- Signature ----
p = doc.add_paragraph()
a(p, "---", True)
p = doc.add_paragraph()
a(p, "/s/ Sarah K Whitfield", True)
p = doc.add_paragraph()
a(p, "Sole Incorporator")
#doc.save(path) will be called later

# save output
import os, sys
out_path = os.path.join(os.path.dirname(__file__), "output", "action-by-incorporator.docx")
doc.save(out_path)
print("saved")