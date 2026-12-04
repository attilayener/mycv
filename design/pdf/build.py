"""Rendert die Piloten (A, B, C) aus data.json nach design/pdf/out/ (PDF und PNG).

Aufruf: python3 build.py [a b c]. Braucht jinja2, weasyprint und pymupdf.
Foto (optional): design/pdf/assets/photo.jpg (nicht im Repo).
"""
import json
import sys
from pathlib import Path

import pymupdf
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

here = Path(__file__).parent
out = here / "out"
out.mkdir(exist_ok=True)
data = json.loads((here / "data.json").read_text(encoding="utf-8"))
photo = here / "assets" / "photo.jpg"
env = Environment(loader=FileSystemLoader(here), autoescape=True)
for v in sys.argv[1:] or ["a", "b", "c"]:
    html = env.get_template("template.html.j2").render(d=data, v=v, photo=photo.name and f"assets/{photo.name}" if photo.exists() else None)
    (here / f"_{v}.html").write_text(html, encoding="utf-8")
    pdf = out / f"cv-{v}.pdf"
    HTML(filename=str(here / f"_{v}.html")).write_pdf(pdf)
    doc = pymupdf.open(pdf)
    doc[0].get_pixmap(dpi=90).save(out / f"cv-{v}.png")
    print(v, "Seiten:", len(doc))
