from pathlib import Path

from docx import Document
from pptx import Presentation
from pptx.util import Inches, Pt

out = Path("out")
out.mkdir(exist_ok=True)

doc = Document()
doc.add_heading("云端渲染验证", level=1)
doc.add_paragraph("这段文字由 GitHub Actions 上的 python-docx 生成，再用 LibreOffice 转成 PDF。")
table = doc.add_table(rows=2, cols=2)
table.cell(0, 0).text = "项目"
table.cell(0, 1).text = "状态"
table.cell(1, 0).text = "docx → PDF"
table.cell(1, 1).text = "OK"
doc.save(out / "doc-demo.docx")

prs = Presentation()
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "云端 PPT 渲染"
slide.placeholders[1].text = "python-pptx 生成 → LibreOffice 转 PDF"
slide2 = prs.slides.add_slide(prs.slide_layouts[5])
slide2.shapes.title.text = "要点"
box = slide2.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8), Inches(3))
box.text_frame.text = "1. 平板没有 LibreOffice\n2. 云端可以装\n3. 产物通过 artifact 回传"
for para in box.text_frame.paragraphs:
    for run in para.runs:
        run.font.size = Pt(24)
prs.save(out / "ppt-demo.pptx")

print("generated", list(p.name for p in out.iterdir()))
