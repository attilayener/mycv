"""Schneidet assets/portrait_4x5.jpg per Gesichtserkennung zu einem Quadrat (assets/photo.jpg).

Das Gesicht liegt horizontal mittig und vertikal bei 38,2 Prozent (goldener Schnitt).
Braucht opencv-python-headless und Pillow. Aufruf: python3 photo_crop.py
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

PHI = (1 + 5 ** 0.5) / 2
here = Path(__file__).parent / "assets"
im = Image.open(here / "portrait_4x5.jpg").convert("RGB")
gray = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
faces = cascade.detectMultiScale(gray, 1.1, 6, minSize=(150, 150))
x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
cx, cy = x + w / 2, y + h / 2
side = min(im.width, im.height, round(w * 2.55))
left = min(max(cx - side / 2, 0), im.width - side)
top = min(max(cy - side / PHI ** 2, 0), im.height - side)
crop = im.crop((round(left), round(top), round(left) + side, round(top) + side)).resize((900, 900), Image.LANCZOS)
crop.save(here / "photo.jpg", quality=90, optimize=True, progressive=True)
print(f"Gesicht ({cx:.0f},{cy:.0f}) -> Position im Ausschnitt: x {(cx - left) / side:.3f}, y {(cy - top) / side:.3f}")
