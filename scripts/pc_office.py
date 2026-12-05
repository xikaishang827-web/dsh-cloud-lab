from pathlib import Path

from docx import Document
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation

out = Path("out")
out.mkdir(exist_ok=True)

doc = Document()
doc.add_heading("PC 本地生成", level=1)
doc.add_paragraph("这段 docx 由 Windows runner 上的 python-docx 生成。")
doc.save(out / "pc.docx")

prs = Presentation()
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "PC 本地 PPT"
slide.placeholders[1].text = "python-pptx on Windows runner"
prs.save(out / "pc.pptx")

img = Image.new("RGB", (800, 400), (240, 244, 255))
draw = ImageDraw.Draw(img)
font_path = r"C:\Windows\Fonts\msyh.ttc"
try:
    font = ImageFont.truetype(font_path, 48)
except OSError:
    font = ImageFont.load_default()
draw.text((60, 150), "PC 本地绘图", font=font, fill=(30, 60, 140))
img.save(out / "pc.png")

print("generated", sorted(p.name for p in out.iterdir()))
