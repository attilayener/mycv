"""Rendert die Piloten (A, B, C) aus data.json nach design/pdf/out/ (PDF und PNG).

Aufruf: python3 build.py [--pal "Aqua Rosa"] [a b c]. Braucht jinja2, weasyprint, pymupdf.
Die Paletten stammen aus design/poc/shared/themes.js (eine Quelle). Foto (optional):
design/pdf/assets/photo.jpg (nicht im Repo).
"""
import argparse
import json
import re
from pathlib import Path

import pymupdf
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup
from weasyprint import HTML

here = Path(__file__).parent
out = here / "out"
out.mkdir(exist_ok=True)


def palettes() -> dict[str, dict[str, str]]:
    """Liest die Paletten aus themes.js: Name, Akzent, Beruf, Ausbildung, Hobby, Hintergrund, Flaeche, Text, Gedaempft."""
    src = (here.parent / "poc/shared/themes.js").read_text(encoding="utf-8")
    keys = ["accent", "work", "school", "life", "bg", "surface", "ink", "muted"]
    result = {}
    for name, colors in re.findall(r'\["([^"]+)"((?:,"#[0-9a-fA-F]{6}"){8})\]', src):
        result[name] = dict(zip(keys, re.findall(r"#[0-9a-fA-F]{6}", colors)))
    return result


def mix(a: str, b: str, t: float) -> str:
    """Mischt Farbe a mit b (t = Anteil von a)."""
    ca, cb = [[int(x[i:i + 2], 16) for i in (1, 3, 5)] for x in (a, b)]
    return "#" + "".join(f"{round(p * t + q * (1 - t)):02x}" for p, q in zip(ca, cb))


def tokens(p: dict[str, str]) -> dict[str, str]:
    """Leitet Soft- und Linienfarben ab (kein color-mix, WeasyPrint-sicher)."""
    t = dict(p)
    t["accent_soft"] = mix(p["accent"], p["surface"], 0.16)
    t["accent_deep"] = mix(p["accent"], p["ink"], 0.55)
    t["line"] = mix(p["ink"], p["surface"], 0.12)
    for k in ("work", "school", "life"):
        t[k + "_soft"] = mix(p[k], p["surface"], 0.16)
    return t


def signal(level: int, color: str, off: str) -> Markup:
    """Fuenf Signal-Balken wie der Sender-Empfang im Radio-Pilot."""
    hs = [4, 7, 10, 13, 16]
    bars = "".join(f'<rect x="{i * 5}" y="{16 - h}" width="3.4" height="{h}" rx="1" fill="{color if i < level else off}"/>' for i, h in enumerate(hs))
    return Markup(f'<svg class="sig" width="24" height="16" viewBox="0 0 24 16">{bars}</svg>')


def year(s: str, end: bool) -> float:
    """'03/2025' oder '2018' zu Jahresbruchteil, 'heute' zu 2026.9."""
    s = s.strip()
    if s == "heute":
        return 2026.9
    if "/" in s:
        m, y = s.split("/")
        return int(y) + (int(m) - 1) / 12 + (1 / 12 if end else 0)
    return int(s) + (0.95 if end else 0.0)


def dial(d: dict, t: dict[str, str], width: float = 170, height: float = 16) -> Markup:
    """Zeitskala 2001 bis 2026 im Stil der Radio-Skala: Beruf oben, Ausbildung unten, Nadel bei heute."""
    y0, y1 = 2001.0, 2027.0
    x = lambda v: (v - y0) / (y1 - y0) * width
    parts = [f'<rect x="0" y="{height / 2 - 1.2}" width="{width}" height="2.4" rx="1.2" fill="{t["line"]}"/>']
    for yy in range(2001, 2027):
        tall = yy % 5 == 0
        parts.append(f'<rect x="{x(yy):.2f}" y="{height / 2 - (2.6 if tall else 1.6)}" width=".5" height="{5.2 if tall else 3.2}" fill="{t["muted"]}"/>')
    for e in d["experience"]:
        a, b = [s for s in e["period"].split(" - ")]
        parts.append(f'<rect x="{x(year(a, False)):.2f}" y="1" width="{max(x(year(b, True)) - x(year(a, False)), 1.2):.2f}" height="{height / 2 - 3}" rx="1.4" fill="{t["work"]}"/>')
    for e in d["education"]:
        a, b = e["period"].split(" - ")
        parts.append(f'<rect x="{x(year(a, False)):.2f}" y="{height / 2 + 3}" width="{x(year(b, True)) - x(year(a, False)):.2f}" height="{height / 2 - 4}" rx="1.4" fill="{t["school"]}"/>')
    parts.append(f'<rect x="{x(2026.6):.2f}" y="0" width="1.2" height="{height}" rx=".6" fill="{t["accent"]}"/>')
    labels = "".join(f'<text x="{x(yy):.2f}" y="{height + 7}" font-size="3.6" fill="{t["muted"]}" text-anchor="middle">{yy}</text>' for yy in range(2005, 2026, 5))
    return Markup(f'<svg class="dial" width="{width}mm" height="{height + 8}mm" viewBox="0 0 {width} {height + 8}">{"".join(parts)}{labels}</svg>')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pal", default="Aqua Rosa")
    ap.add_argument("v", nargs="*", default=["a", "b", "c"])
    a = ap.parse_args()
    t = tokens(palettes()[a.pal])
    data = json.loads((here / "data.json").read_text(encoding="utf-8"))
    photo = here / "assets" / "photo.jpg"
    env = Environment(loader=FileSystemLoader(here), autoescape=True)
    env.globals.update(signal=signal, dial=lambda w=170, h=16: dial(data, t, w, h))
    css = ":root{" + "".join(f"--{k.replace('_', '-')}:{v};" for k, v in t.items()) + "}"
    for v in a.v:
        html = env.get_template(f"{v}.html.j2").render(d=data, t=t, css=Markup(css), v=v, photo="assets/photo.jpg" if photo.exists() else None)
        (here / f"_{v}.html").write_text(html, encoding="utf-8")
        pdf = out / f"cv-{v}.pdf"
        HTML(filename=str(here / f"_{v}.html")).write_pdf(pdf)
        doc = pymupdf.open(pdf)
        doc[0].get_pixmap(dpi=90).save(out / f"cv-{v}.png")
        print(v, "Seiten:", len(doc))


main()
