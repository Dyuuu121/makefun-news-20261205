#!/usr/bin/env python3
"""Render 'The World in One Image' for 5 December 2026 (1600x1000 PNG).

Usage: python3 make_image.py [output.png]
Requires: Pillow. Fonts: DejaVu Sans (falls back to Pillow's default).
"""
import sys
from PIL import Image, ImageDraw, ImageFont

HEADLINES = [
    ("ECONOMY", "OECD: global growth 3.2% in 2026"),
    ("EUROPE", "Lagarde tapped to chair World Economic Forum"),
    ("HORMUZ", "U.S. destroys 2nd Iranian sea drone"),
    ("UKRAINE", "Britain & France deny purported leaders call"),
    ("HEALTH", "Ebola cases top 12,500 in Africa"),
    ("INDONESIA", "62 killed in Papua unrest"),
]

BG = (13, 20, 38)
CARD = (30, 41, 59)
AMBER = (251, 191, 36)
SKY = (56, 189, 248)
WHITE = (255, 255, 255)
BODY = (226, 232, 240)


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for path in (f"/usr/share/fonts/truetype/dejavu/{name}", name):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "dec5-world-news.png"
    img = Image.new("RGB", (1600, 1000), BG)
    d = ImageDraw.Draw(img)
    d.text((60, 48), "DEC 5, 2026", font=font(28, bold=True), fill=AMBER)
    d.text((58, 92), "The World in One Image", font=font(64, bold=True), fill=WHITE)
    y = 215
    for tag, headline in HEADLINES:
        d.rounded_rectangle([60, y, 1540, y + 104], radius=18, fill=CARD)
        d.text((92, y + 16), tag, font=font(24, bold=True), fill=SKY)
        d.text((92, y + 50), headline, font=font(32), fill=BODY)
        y += 122
    img.save(out)
    print(f"wrote {out} ({img.width}x{img.height})")


if __name__ == "__main__":
    main()
