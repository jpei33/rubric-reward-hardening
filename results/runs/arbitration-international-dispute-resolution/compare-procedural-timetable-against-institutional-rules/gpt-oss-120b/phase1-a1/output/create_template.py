import sys
from docx import Document

doc = Document()
# Add a simple style paragraph for title
p = doc.add_paragraph('Template Document')
# Save
output_path = sys.argv[1] if len(sys.argv)>1 else 'template.docx'
doc.save(output_path)
