import sys
from docx import Document

md_path = sys.argv[1]
output_path = sys.argv[2]

def add_heading(doc, text, level):
    if level == 1:
        doc.add_heading(text, level=0)
    elif level == 2:
        doc.add_heading(text, level=1)
    elif level == 3:
        doc.add_heading(text, level=2)
    else:
        doc.add_paragraph(text)

doc = Document()
with open(md_path, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.rstrip('\n')
        if line.startswith('# '):
            add_heading(doc, line[2:], 1)
        elif line.startswith('## '):
            add_heading(doc, line[3:], 2)
        elif line.startswith('### '):
            add_heading(doc, line[4:], 3)
        else:
            doc.add_paragraph(line)

doc.save(output_path)
