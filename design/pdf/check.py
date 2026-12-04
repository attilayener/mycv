"""Layout-Pruefung der gerenderten Piloten: Seitenzahl, Text ausserhalb der Seite, ueberlappender Text.

Aufruf: python3 check.py [a b c ...]. Rueckgabe 1 bei Befunden. Misst die Boxen von WeasyPrint (px, 96 dpi).
"""
import sys
from pathlib import Path

from weasyprint import HTML
from weasyprint.formatting_structure import boxes

here = Path(__file__).parent
MM = 96 / 25.4
PAGE_W, PAGE_H = 210 * MM, 297 * MM
MARGIN = 6 * MM


def text_boxes(box):
    """Alle nicht leeren Textboxen, auch unter absolut positionierten Elementen."""
    if isinstance(box, boxes.TextBox) and box.text.strip():
        yield box
    for child in getattr(box, "children", []):
        yield from text_boxes(child)


def rect(b):
    return b.position_x, b.position_y, b.position_x + b.width, b.position_y + b.height


def main() -> int:
    problems = 0
    for v in sys.argv[1:] or ["a", "b", "c", "d", "e", "f"]:
        f = here / f"_{v}.html"
        if not f.exists():
            continue
        doc = HTML(filename=str(f)).render()
        msgs = []
        if len(doc.pages) != 1:
            msgs.append(f"{len(doc.pages)} Seiten statt 1")
        tbs = list(text_boxes(doc.pages[0]._page_box))
        for b in tbs:
            x0, y0, x1, y1 = rect(b)
            if x0 < MARGIN * .5 or x1 > PAGE_W - MARGIN * .5 or y1 > PAGE_H - MARGIN * .5 or y0 < 0:
                msgs.append(f"Text nah am Rand oder ausserhalb: '{b.text.strip()[:30]}' ({x0 / MM:.0f},{y0 / MM:.0f})mm")
        for i, a in enumerate(tbs):
            ax0, ay0, ax1, ay1 = rect(a)
            for b in tbs[i + 1:]:
                bx0, by0, bx1, by1 = rect(b)
                w, h = min(ax1, bx1) - max(ax0, bx0), min(ay1, by1) - max(ay0, by0)
                if w > 2 and h > 5:
                    msgs.append(f"Ueberlappung: '{a.text.strip()[:24]}' mit '{b.text.strip()[:24]}' bei ({max(ax0, bx0) / MM:.0f},{max(ay0, by0) / MM:.0f})mm")
        print(f"{v}: {'OK' if not msgs else str(len(msgs)) + ' Befunde'}")
        for m in msgs[:12]:
            print("   ", m)
        problems += len(msgs)
    return 1 if problems else 0


sys.exit(main())
