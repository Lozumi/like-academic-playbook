"""Figure palette module: one structural navy + up to three category hues at equal OKLCH lightness / low chroma, each
with a derived ladder. Import it from every figure script (PowerPoint builder, matplotlib, logo); copy the hex values
into TikZ \\definecolor lines. Run it to print the palette.

    python palette.py
"""
import math


def oklch(L, C, h):
    """OKLCH -> sRGB hex (clipped)."""
    a, b = C * math.cos(math.radians(h)), C * math.sin(math.radians(h))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
    f = lambda x: 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
    return "%02X%02X%02X" % tuple(max(0, min(255, round(f(v) * 255))) for v in rgb)


def to_oklch(hx):
    """sRGB hex -> (L, C, h), to audit an existing palette."""
    r, g, b = [int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda x: x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    B = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return round(L, 3), round(math.hypot(A, B), 3), round(math.degrees(math.atan2(B, A)) % 360)


NAVY = "1F3A68"                        # structure
BLACK, WHITE = "000000", "FFFFFF"      # all text black
RULE, BAND = "DEE5F0", "F3F6FB"        # navy-tinted neutrals

# category: (hue, lightness, chroma); by meaning: how = amber gold, what = jade, where = cerulean
CATS = {"how": (78, 0.68, 0.105), "what": (168, 0.63, 0.075), "where": (232, 0.60, 0.075)}


def ladder(h, L, C):
    """main, deep (coloured words), card tint, card border, chip fill."""
    return (oklch(L, C, h), oklch(L - 0.14, C, h), oklch(0.975, 0.012, h), oklch(0.86, 0.045, h),
            oklch(0.93, 0.03, h))


ROW = {k: ladder(*v) for k, v in CATS.items()}
CAT = {k: v[0] for k, v in ROW.items()}          # BC9047, 599880, 4F88A5
SECONDARY = oklch(0.55, 0.065, 330)              # 886484 muted plum, a fourth series if unavoidable
RIGHT, WRONG = CAT["what"], oklch(0.55, 0.12, 28)  # jade / muted brick AD5349

# old hex -> new hex, applied as a last pass to cloned shapes and raster overlays
LEGACY = {"F76707": CAT["how"], "2B9348": CAT["what"], "1C7ED6": CAT["where"], "7950C8": SECONDARY,
          "E03131": WRONG, "FA5252": WRONG, "40C057": RIGHT}


def recolour_png(blob, mapping, tol=14):
    """PNG bytes -> PNG bytes. Pixels that are an old colour blended with white (anti-aliased edges, tints) become the
    same blend of the new colour; alpha is kept. Neutral (grey) pixels are untouched."""
    import io
    from PIL import Image
    im = Image.open(io.BytesIO(blob)).convert("RGBA")
    pairs = [(tuple(int(o[i:i + 2], 16) for i in (0, 2, 4)), tuple(int(n[i:i + 2], 16) for i in (0, 2, 4)))
             for o, n in mapping.items()]
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0 or r == g == b:
                continue
            for oc, nc in pairs:
                j = min(range(3), key=lambda i: oc[i])          # the channel white pulls furthest
                if oc[j] >= 250:
                    continue
                t = (255 - (r, g, b)[j]) / (255 - oc[j])
                if 0 < t <= 1.02 and all(abs((r, g, b)[i] - (t * oc[i] + (1 - t) * 255)) <= tol for i in range(3)):
                    t = min(t, 1.0)
                    px[x, y] = tuple(round(t * nc[i] + (1 - t) * 255) for i in range(3)) + (a,)
                    break
    out = io.BytesIO()
    im.save(out, "PNG")
    return out.getvalue()


if __name__ == "__main__":
    print("navy", NAVY, to_oklch(NAVY))
    for k, v in ROW.items():
        print(f"{k:6s} main {v[0]} deep {v[1]} tint {v[2]} border {v[3]} chip {v[4]}  oklch {to_oklch(v[0])}")
    print("secondary", SECONDARY, "right", RIGHT, "wrong", WRONG)
