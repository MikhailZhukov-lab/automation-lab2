from pathlib import Path
import json,re,zipfile
from docx import Document
import pymupdf
root=Path(__file__).resolve().parents[1]
name=root/'Лабораторна_8_Жуков_Михайло_Варіант_1.docx'
doc=Document(name); counts=json.loads((root/'artifacts/report-counts.json').read_text(encoding='utf-8'))
assert doc.styles['Normal'].font.name=='Times New Roman'
assert doc.styles['Normal'].font.size.pt==14
assert doc.styles['Normal'].paragraph_format.line_spacing==1.5
assert abs(doc.styles['Normal'].paragraph_format.first_line_indent.cm-1.25)<.01
sec=doc.sections[0]
assert abs(sec.left_margin.cm-2.5)<.01
assert all(abs(v.cm-1.5)<.01 for v in [sec.right_margin,sec.top_margin,sec.bottom_margin])
assert abs(sec.page_width.cm-21)<.01 and abs(sec.page_height.cm-29.7)<.01
for kind,count in counts.items():
    values=[int(re.match(kind+r' (\d+) -',p.text)[1]) for p in doc.paragraphs if re.match(kind+r' (\d+) -',p.text)]
    assert values==list(range(1,count+1)),(kind,values)
for p in doc.paragraphs:
    if p.runs and p.runs[0].font.name=='Consolas': assert p.paragraph_format.keep_with_next
text='\n'.join(p.text for p in doc.paragraphs)
assert not re.search(r'\b(?:ми|Отже)\b|[—–]|не тільки',text,re.I)
assert 'Жуков Михайло Володимирович' in text
with zipfile.ZipFile(name) as z:
    assert not any(re.match(r'word/(header|footer)\d+.xml',n) for n in z.namelist())
pdf=pymupdf.open(name.with_suffix('.pdf'))
assert 'Ужгород-2026' in pdf[0].get_text(), 'Title overflow'
assert pdf[1].get_text().startswith('1. Мета'), 'Body starts on wrong page'
for i,page in enumerate(pdf):
    assert page.get_text().strip(),f'Empty page {i+1}'
    for block in page.get_text('blocks'):
        assert block[0]>=65 and block[2]<=560,(i+1,block)
for i,page in enumerate(pdf):
    if 'Висновки' in page.get_text(): assert page.get_text().startswith('Висновки')
(root/'artifacts/layout').mkdir(exist_ok=True)
for i in range(len(pdf)):
    pdf[i].get_pixmap(matrix=pymupdf.Matrix(.9,.9)).save(root/f'artifacts/layout/page-{i+1:02}.png')
print('Verified:',len(pdf),'pages;',counts,'; margins, fonts, captions, no headers, no prohibited wording.')
