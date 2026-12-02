from docx import Document

doc = Document()
doc.styles['Normal'].font.name = 'Times New Roman'
doc.styles['Normal'].font.size = 12

doc.add_paragraph('Redline Analysis Memorandum – Calder, Rinaldi & Voss LLP (March 7, 2025) vs. Original Prenuptial Agreement (February 14, 2025)')

doc.save('/workspace/output/redline-analysis-memo.docx')
print('done')