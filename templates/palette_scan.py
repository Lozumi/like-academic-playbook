"""Learn the palette of a paper's figures.

    python -I palette_scan.py paper.pdf [pages, e.g. 1,3,5] [--png out_dir]

Vector figures: every drawing's fill (weighted by area) and stroke colour, quantised, neutrals dropped, with OKLCH-ish
HLS values. Raster figures (or any page): hue x lightness-band histogram of the rendered page, so pastel tints vs mid
tones vs deep tones are visible. --png also saves the rendered pages for a visual check.
Run with python -I on downloaded PDFs (untrusted input)."""
import collections, colorsys, os, sys
import fitz
from PIL import Image

src = sys.argv[1]
pages = None
out = None
args = sys.argv[2:]
if "--png" in args:
    out = args[args.index("--png") + 1]
    os.makedirs(out, exist_ok=True)
    args = [a for a in args if a not in ("--png", out)]
if args:
    pages = [int(p) - 1 for p in args[0].split(",")]


def hexof(c):
    if not c:
        return None
    if len(c) == 1:
        c = (c[0],) * 3
    if len(c) == 4:
        C, M, Y, K = c
        c = ((1 - C) * (1 - K), (1 - M) * (1 - K), (1 - Y) * (1 - K))
    return tuple(round(v * 255) for v in c[:3])


d = fitz.open(src)
vec = collections.Counter()
ras = collections.Counter()
for i, p in enumerate(d):
    if pages is not None and i not in pages:
        continue
    for dr in p.get_drawings():
        r = dr["rect"]
        for key, w in (("fill", max(r.width * r.height, 1.0)), ("color", 20)):
            rgb = hexof(dr.get(key))
            if not rgb:
                continue
            h, l, s = colorsys.rgb_to_hls(*[v / 255 for v in rgb])
            if s < 0.12 or l > 0.96 or l < 0.06:
                continue
            vec["%02X%02X%02X" % tuple(min(255, round(v / 8) * 8) for v in rgb)] += w
    pm = p.get_pixmap(dpi=60)
    im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
    if out:
        p.get_pixmap(dpi=110).save(os.path.join(out, "%s_p%02d.png" % (os.path.splitext(os.path.basename(src))[0], i + 1)))
    for px in im.getdata():
        h, l, s = colorsys.rgb_to_hls(*[v / 255 for v in px])
        if s < 0.15 or l > 0.97 or l < 0.08:
            continue
        ras[(round(h * 24) % 24 * 15, "tint" if l > 0.85 else ("mid" if l > 0.6 else "deep"))] += 1

print("vector colours by weight (neutrals dropped):")
for hx, w in vec.most_common(25):
    h, l, s = colorsys.rgb_to_hls(*[int(hx[j:j + 2], 16) / 255 for j in (0, 2, 4)])
    print(f"  #{hx}  w={w:10.0f}  H={h * 360:5.0f} L={l:.2f} S={s:.2f}")
n = sum(ras.values()) or 1
print("rendered pages, hue x band share of coloured pixels:")
print("  " + ", ".join(f"{h}deg {b} {c / n:.2f}" for (h, b), c in ras.most_common(14)))
bands = collections.Counter()
for (h, b), c in ras.items():
    bands[b] += c
print("  bands: " + ", ".join(f"{b} {c / n:.2f}" for b, c in bands.most_common()))
