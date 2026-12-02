from docx import Document
d = Document()
s = d.styles['Normal']; s.font.size = Pt(11)

def h(t,lv): doc.add_heading(t,lv).alignment = 1
def p(s,b=False):
    x=d.add_paragraph(s)
    if b: x.runs[0].bold = True; return x

doc.add_paragraph('ENVIRONMENTAL ISSUES MEMORANDUM').runs[0].bold = True
doc.add_paragraph('Oct 2 2024').runs[0].bold = True
doc.add_paragraph('T')
doc.add_paragraph('')

# Purpose
h('Purpose')
p('greenfield caps the acquisition of a 47.3-acre former industrial site at 200 Commerce Drive, Calverley NJ (Block 412 Lots 7-9) from Ridgeline (acquired from Consolidated Solvents & Coatings, the 34-year holder of a chemical blending, solvent‑recovery and drum‑reconditioning facility 1962-1996). Purchase price $38.5M; earnest money $1.925M (5%); closing planned 15 Jan 2025.'))

# Summary
p('The memo collects the environmental data from the Seller Disclosure (28 Jul 2024), the Phase I ESA (2024-0347) and the supplemental PA (2024-0387) of Crestline Environmental Consultants, NJDEP record SRP-098742, and flags the factors that could derail underwriting, the closing date or redevelopment.')
p('')
head('Key fact patterns')
p('REC-1 – residual soil and groundwater at the old UST site (AOC-1), the solvent‑blending building (AOC-3) and the old drum‑store (AOC-5) under NJDEP case SRP-098742 with a recorded deed notice and a 2.8‑acre downstream wetland.',
   True)
p('REC-2 – the vapour‑intrusion route has never been explored; Buildings C and D sit over or adjacent to the downward plume.',
   True)
p('REC-3 – a 1,000‑gallon diesel UST recorded on a 1990 NJDEP site plan near the northeast corner of Building B, no NJDEP closure record exists, and the Seller’s disclosure that “all USTs have been properly closed and removed” is inaccurate.',
   True)
head('Data gaps')
p('The latest groundwater sampling is from October 2020 (≈4‑yr gap); no vapour data exist; the diesel UST has not been field‑located.')
def t(c, b=False):
    tc = doc.add_table(rows=1, cols=1, style='Light Shading Accent 1')
    tc.alignment = 1
    tc.rows[0].cells[0].text = c
    if b: tc.rows[0].cells[0].paragraphs[0].runs[0].bold = True
    return t
t('Budget highlights', True)
t('v ', True)
t('wetland or diesel‑UST exposure (exists, ∼35k)', True)
p('')
head('PSA excerpt (briefs)')
p('nit: Section 9.1 qualifies by seller knowledge and permits releases outside the recorded AOCs; 9.2 points to an “AS‑IS” acceptance of all environmental claims except the representations and the indemnity; 9.3 offers a cumulative $2 million cap and a 24‑month survival period, a $500 k “Material Environmental Condition” trigger in s.1 (now above the $750 k known‑condition line), the cure window (9.4) and the 60‑day ISRA extension (9.5); 9.9 acknowledges that the PLL policy ended in 2008 and lets the Buyer buy replacement insurance at his cost (9.9b).')
p(' ')
doc.add_paragraph('T  : compartment
' doc)
#Recommendations
head('Next steps')
p('full phased posting later')
doc.add_paragraph('ackies') 
# save
doc.save('environmental-issues-memo.docx')
print('ok')
