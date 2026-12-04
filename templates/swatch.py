"""Compare candidate palettes as small mock cards (icon disc, title, chip, bubble, a coloured word) next to the navy.

    python swatch.py out.png

Edit SETS: name -> [(label, hue, L, C), ...]. Uses palette.py (same folder) and Times New Roman if present."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import NAVY, oklch

SETS = {
    "amber gold / jade / cerulean": [("how", 78, 0.68, 0.105), ("what", 168, 0.63, 0.075), ("where", 232, 0.60, 0.075)],
    "terracotta / sage / steel": [("how", 42, 0.62, 0.10), ("what", 145, 0.62, 0.075), ("where", 245, 0.58, 0.075)],
}


def font(name, size):
    for p in (f"C:/Windows/Fonts/{name}", f"/usr/share/fonts/truetype/msttcorefonts/{name}"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


fb, fr = font("timesbd.ttf", 22), font("times.ttf", 18)
ncol = max(len(v) for v in SETS.values())
im = Image.new("RGB", (40 + ncol * 370, 170 * len(SETS) + 20), "white")
d = ImageDraw.Draw(im)
for r, (name, cols) in enumerate(SETS.items()):
    y = 20 + r * 170
    d.text((10, y), name, fill="black", font=fb)
    for i, (lab, h, L, C) in enumerate(cols):
        main, deep = oklch(L, C, h), oklch(L - 0.14, C, h)
        tint, edge, chip = oklch(0.975, 0.012, h), oklch(0.86, 0.045, h), oklch(0.93, 0.03, h)
        x = 10 + i * 370
        d.rounded_rectangle((x, y + 35, x + 350, y + 160), 12, fill="#" + tint, outline="#" + edge, width=2)
        d.ellipse((x + 12, y + 48, x + 52, y + 88), fill="#" + main)
        d.text((x + 62, y + 52), lab, fill="black", font=fb)
        d.rounded_rectangle((x + 200, y + 50, x + 340, y + 84), 17, fill="#" + chip, outline="#" + main, width=2)
        d.text((x + 215, y + 55), "chip", fill="black", font=fb)
        d.rounded_rectangle((x + 12, y + 100, x + 340, y + 150), 10, fill="white", outline="#" + main, width=2)
        d.text((x + 20, y + 104), f"main {main} tint {tint}", fill="black", font=fr)
        d.text((x + 20, y + 125), "highlighted word", fill="#" + deep, font=fb)
    d.rectangle((im.width - 25, y + 35, im.width - 10, y + 160), fill="#" + NAVY)
im.save(sys.argv[1] if len(sys.argv) > 1 else "swatch.png")
