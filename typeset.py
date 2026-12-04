#!/usr/bin/env python3
"""NEWS-03 R4 front page: Thursday 3 December 2026 world news in one image.

Audit-driven rebuild (4 Dec 19:45 audit): winners' method = navy front-page
family, numbers strip under the masthead, 13 drawn scenes, pinned map,
date-check strip, ~29 correctly dated stories. Composition differs from the
top entries and from our R2/R3: one wide lead card + two stacked secondary
leads, then two rows of five cards, map left with briefs right.
"""
from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
NAVY = (13, 32, 54)
NAVY2 = (20, 44, 72)
CREAM = (248, 243, 231)
PAPER = (255, 253, 247)
INK = (26, 26, 26)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
RULE = (190, 180, 158)

FDIR = "/usr/share/fonts/truetype"
def F(name, size):
    return ImageFont.truetype(f"{FDIR}/{name}", size)

SERIF_B = "liberation/LiberationSerif-Bold.ttf"
SERIF_I = "liberation/LiberationSerif-Italic.ttf"
SANS = "liberation/LiberationSans-Regular.ttf"
SANS_B = "liberation/LiberationSans-Bold.ttf"
SANS_I = "liberation/LiberationSans-Italic.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def chip(x, y, label, kind):
    colors = {
        "CONFIRMED": (22, 122, 63), "OFFICIAL": (31, 95, 160),
        "REPORTED": (199, 110, 20), "CLAIM": (178, 34, 34),
        "TODAY": (107, 63, 160), "FORECAST": (15, 118, 110),
        "OFFICIAL DATA": (31, 95, 160), "DISPUTED": (150, 60, 120),
    }
    f = F(SANS_B, 9)
    w_ = d.textlength(label, font=f) + 12
    c = colors.get(kind, GREY)
    d.rounded_rectangle([x, y, x + w_, y + 15], 7, fill=c)
    d.text((x + w_ / 2, y + 7.5), label, font=f, fill=(255, 255, 255), anchor="mm")
    return w_

def pin(x, y, n):
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=RED, outline=(255, 255, 255), width=2)
    d.text((x, y), str(n), font=F(SANS_B, 10), fill=(255, 255, 255), anchor="mm")

# ---------------------------------------------------------------- scenes
def scene_mall(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(38, 52, 84))
    # skyline silhouettes
    for i, (bx, bh) in enumerate([(0.02, 0.34), (0.10, 0.46), (0.72, 0.40), (0.82, 0.52), (0.92, 0.36)]):
        d.rectangle([x + w_ * bx, y + h_ * (0.86 - bh), x + w_ * bx + w_ * 0.07, y + h_ * 0.86], fill=(24, 32, 52))
        for wy in range(3):
            d.rectangle([x + w_ * bx + 5, y + h_ * (0.86 - bh) + 6 + wy * 12, x + w_ * bx + 11, y + h_ * (0.86 - bh) + 11 + wy * 12], fill=(240, 205, 110))
    d.rectangle([x, y + h_ * 0.86, x + w_, y + h_], fill=(52, 58, 70))
    # mall block, centre
    mx, my, mw, mh = x + w_ * 0.26, y + h_ * 0.30, w_ * 0.42, h_ * 0.56
    d.rectangle([mx, my, mx + mw, my + mh], fill=(214, 200, 168))
    d.rectangle([mx, my, mx + mw, my + 7], fill=(150, 138, 110))
    for i in range(5):
        d.rectangle([mx + 12 + i * mw / 5, my + mh * 0.42, mx + 12 + i * mw / 5 + mw / 8, my + mh * 0.78], fill=(120, 150, 180))
    # fire at mall right end
    fx, fy = mx + mw * 0.86, my + mh * 0.62
    for r, c in [(30, (232, 119, 34)), (21, (240, 165, 40)), (12, (250, 215, 90))]:
        d.ellipse([fx - r, fy - r * 0.85, fx + r, fy + r * 0.85], fill=c)
    d.ellipse([fx - 30, fy - 62, fx + 14, fy - 28], fill=(70, 70, 78))
    d.ellipse([fx + 2, fy - 80, fx + 40, fy - 44], fill=(92, 92, 100))
    # drone + dashed path
    dx, dy = x + w_ * 0.88, y + h_ * 0.14
    for t in range(7):
        px = dx - t * (dx - fx) / 7
        py = dy + 10 + t * (fy - dy - 40) / 7
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 255, 255))
    d.rectangle([dx - 13, dy - 3, dx + 13, dy + 3], fill=(16, 16, 20))
    d.line([dx - 17, dy - 9, dx + 17, dy - 9], fill=(16, 16, 20), width=3)
    d.rectangle([x + 10, y + h_ - 18, x + 38, y + h_ - 5], fill=(200, 60, 40))
    d.rectangle([x + 15, y + h_ - 24, x + 28, y + h_ - 18], fill=(240, 200, 80))

def scene_train(x, y, w_, h_, sky=(240, 205, 150)):
    d.rectangle([x, y, x + w_, y + h_], fill=sky)
    d.polygon([(x, y + h_ * 0.62), (x + w_ * 0.3, y + h_ * 0.30), (x + w_ * 0.55, y + h_ * 0.62)], fill=(96, 130, 84))
    d.polygon([(x + w_ * 0.45, y + h_ * 0.62), (x + w_ * 0.75, y + h_ * 0.34), (x + w_, y + h_ * 0.62)], fill=(80, 115, 72))
    d.rectangle([x, y + h_ * 0.62, x + w_, y + h_], fill=(88, 84, 76))
    ty = y + h_ * 0.46
    d.rectangle([x + w_ * 0.08, ty, x + w_ * 0.92, ty + h_ * 0.20], fill=(34, 92, 58))
    d.rectangle([x + w_ * 0.08, ty, x + w_ * 0.92, ty + 4], fill=(200, 60, 40))
    for i in range(7):
        wx = x + w_ * 0.12 + i * w_ * 0.115
        d.rectangle([wx, ty + 4, wx + w_ * 0.07, ty + max(8, h_ * 0.12)], fill=(235, 220, 160))
    d.ellipse([x + w_ * 0.80, y + h_ * 0.08, x + w_ * 0.92, y + h_ * 0.30], fill=(250, 190, 70))

def scene_temp(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(24, 38, 66))
    vals = [0.42, 0.48, 0.52, 0.55, 0.60, 0.66, 0.74, 0.85, 1.0]
    bw = w_ * 0.075
    for i, v in enumerate(vals):
        bx = x + w_ * 0.06 + i * (bw + 4)
        bh = h_ * 0.72 * v
        c = (240, 165, 40) if i < 6 else (232, 100, 34) if i < 8 else (200, 40, 30)
        d.rectangle([bx, y + h_ * 0.86 - bh, bx + bw, y + h_ * 0.86], fill=c)
    d.line([x + w_ * 0.04, y + h_ * 0.30, x + w_ * 0.80, y + h_ * 0.30], fill=(255, 255, 255), width=2)
    text(x + w_ * 0.30, y + h_ * 0.30 - 15, "2C LINE", F(SANS_B, 9), (255, 255, 255))
    tx = x + w_ * 0.90
    d.rounded_rectangle([tx - 5, y + h_ * 0.12, tx + 5, y + h_ * 0.72], 5, outline=(255, 255, 255), width=2)
    d.rectangle([tx - 3, y + h_ * 0.20, tx + 3, y + h_ * 0.72], fill=(220, 50, 40))
    d.ellipse([tx - 9, y + h_ * 0.68, tx + 9, y + h_ * 0.88], fill=(220, 50, 40), outline=(255, 255, 255), width=2)

def scene_parliament(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(238, 226, 196))
    cx = x + w_ * 0.30
    d.pieslice([cx - w_ * 0.20, y + h_ * 0.18, cx + w_ * 0.20, y + h_ * 0.72], 180, 360, fill=(196, 160, 105))
    d.rectangle([cx - w_ * 0.24, y + h_ * 0.44, cx + w_ * 0.24, y + h_ * 0.80], fill=(214, 182, 128))
    for i in range(5):
        d.rectangle([cx - w_ * 0.20 + i * w_ * 0.09, y + h_ * 0.50, cx - w_ * 0.20 + i * w_ * 0.09 + 5, y + h_ * 0.78], fill=(150, 118, 74))
    for ring, (r, n) in enumerate([(w_ * 0.16, 9), (w_ * 0.24, 13), (w_ * 0.32, 17)]):
        for i in range(n):
            a = math.pi * (i / (n - 1))
            px = x + w_ * 0.72 + r * math.cos(a)
            py = y + h_ * 0.82 - r * 0.62 * math.sin(a)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(60, 90, 140) if i % 2 else (200, 120, 40))

def scene_bars_down(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(236, 240, 244))
    vals = [0.95, 0.88, 0.80, 0.72, 0.63, 0.52, 0.42]
    bw = w_ * 0.10
    for i, v in enumerate(vals):
        bx = x + w_ * 0.08 + i * (bw + 5)
        bh = h_ * 0.70 * v
        d.rectangle([bx, y + h_ * 0.84 - bh, bx + bw, y + h_ * 0.84], fill=(70, 120, 90))
    d.line([x + w_ * 0.06, y + h_ * 0.16, x + w_ * 0.88, y + h_ * 0.52], fill=RED, width=3)
    text(x + w_ * 0.34, y + h_ * 0.06, "SINCE 1969", F(SANS_B, 9), RED)

def scene_visa(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(32, 58, 96))
    d.rectangle([x + w_ * 0.16, y + h_ * 0.16, x + w_ * 0.52, y + h_ * 0.84], fill=(238, 232, 214))
    for i in range(4):
        d.line([x + w_ * 0.21, y + h_ * (0.32 + i * 0.13), x + w_ * 0.47, y + h_ * (0.32 + i * 0.13)], fill=(150, 150, 150), width=2)
    cx, cy, r = x + w_ * 0.72, y + h_ * 0.5, h_ * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(230, 60, 50), width=5)
    d.line([cx - r * 0.7, cy + r * 0.7, cx + r * 0.7, cy - r * 0.7], fill=(230, 60, 50), width=5)

def scene_chip(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(226, 232, 238))
    cx, cy = x + w_ * 0.5, y + h_ * 0.52
    s = h_ * 0.30
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(24, 60, 40))
    d.rectangle([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55], fill=(120, 200, 90))
    for i in range(-2, 3):
        d.line([cx + i * s * 0.4, cy - s, cx + i * s * 0.4, cy - s * 1.45], fill=(90, 90, 90), width=3)
        d.line([cx + i * s * 0.4, cy + s, cx + i * s * 0.4, cy + s * 1.45], fill=(90, 90, 90), width=3)
        d.line([cx - s, cy + i * s * 0.4, cx - s * 1.45, cy + i * s * 0.4], fill=(90, 90, 90), width=3)
        d.line([cx + s, cy + i * s * 0.4, cx + s * 1.45, cy + i * s * 0.4], fill=(90, 90, 90), width=3)
    d.rectangle([x + w_ * 0.06, y + h_ * 0.08, x + w_ * 0.30, y + h_ * 0.30], fill=(24, 44, 72))
    text(x + w_ * 0.18, y + h_ * 0.19, "AI", F(SANS_B, 11), (255, 255, 255), "mm")

def scene_tents(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(120, 150, 175))
    d.rectangle([x, y + h_ * 0.55, x + w_, y + h_], fill=(70, 105, 145))
    for i in range(26):
        rx = x + (i * 37) % int(w_)
        d.line([rx, y + 4 + (i * 13) % int(h_ * 0.4), rx - 5, y + 16 + (i * 13) % int(h_ * 0.4)], fill=(210, 225, 240), width=2)
    for i, tx in enumerate([0.10, 0.34, 0.58, 0.80]):
        bx = x + w_ * tx
        d.polygon([(bx, y + h_ * 0.86), (bx + w_ * 0.11, y + h_ * 0.58), (bx + w_ * 0.22, y + h_ * 0.86)], fill=(238, 234, 220))
        d.polygon([(bx + w_ * 0.08, y + h_ * 0.86), (bx + w_ * 0.11, y + h_ * 0.70), (bx + w_ * 0.14, y + h_ * 0.86)], fill=(120, 110, 90))
    d.line([x, y + h_ * 0.88, x + w_, y + h_ * 0.88], fill=(200, 220, 240), width=3)

def scene_boat(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(240, 205, 150))
    d.rectangle([x, y + h_ * 0.55, x + w_, y + h_], fill=(46, 96, 128))
    for i in range(5):
        wy = y + h_ * (0.62 + i * 0.08)
        d.arc([x + w_ * 0.05 + i * 8, wy - 8, x + w_ * 0.30 + i * 8, wy + 8], 0, 180, fill=(150, 195, 220), width=2)
        d.arc([x + w_ * 0.60 + i * 8, wy - 8, x + w_ * 0.85 + i * 8, wy + 8], 0, 180, fill=(150, 195, 220), width=2)
    bx, by = x + w_ * 0.18, y + h_ * 0.40
    d.polygon([(bx, by), (bx + w_ * 0.64, by), (bx + w_ * 0.54, by + h_ * 0.16), (bx + w_ * 0.10, by + h_ * 0.16)], fill=(140, 80, 40))
    for i in range(7):
        px = bx + w_ * 0.10 + i * w_ * 0.075
        d.ellipse([px, by - 9, px + 7, by - 2], fill=(40, 36, 30))
    d.ellipse([x + w_ * 0.82, y + h_ * 0.06, x + w_ * 0.94, y + h_ * 0.30], fill=(250, 190, 70))

def scene_btc(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(18, 22, 30))
    pts = [(0.06, 0.30), (0.22, 0.24), (0.36, 0.34), (0.50, 0.50), (0.64, 0.62), (0.78, 0.76), (0.92, 0.86)]
    xy = [(x + w_ * a, y + h_ * b) for a, b in pts]
    d.line(xy, fill=(240, 90, 70), width=4)
    for px, py in xy:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 180, 80))
    d.ellipse([x + w_ * 0.20, y + h_ * 0.06, x + w_ * 0.20 + 30, y + h_ * 0.06 + 30], fill=(247, 147, 26))
    text(x + w_ * 0.20 + 15, y + h_ * 0.06 + 15, "B", F(SANS_B, 16), (255, 255, 255), "mm")
    text(x + w_ * 0.94, y + h_ * 0.90, "-10%", F(SANS_B, 13), (240, 90, 70), "rm")

def scene_quake(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(220, 232, 240))
    hx, hy = x + w_ * 0.16, y + h_ * 0.34
    d.polygon([(hx - 4, hy), (hx + w_ * 0.16, hy - h_ * 0.20), (hx + w_ * 0.32 + 4, hy)], fill=(170, 70, 50))
    d.rectangle([hx, hy, hx + w_ * 0.32, hy + h_ * 0.40], fill=(245, 240, 228))
    d.rectangle([hx + w_ * 0.12, hy + h_ * 0.16, hx + w_ * 0.20, hy + h_ * 0.40], fill=(110, 80, 55))
    d.line([hx + w_ * 0.05, hy + h_ * 0.05, hx + w_ * 0.11, hy + h_ * 0.18, hx + w_ * 0.07, hy + h_ * 0.30], fill=(90, 90, 90), width=2)
    pts = []
    for i in range(25):
        px = x + w_ * 0.52 + i * w_ * 0.018
        amp = h_ * 0.30 * math.exp(-((i - 9) ** 2) / 18)
        py = y + h_ * 0.52 + (amp if i % 2 else -amp)
        pts.append((px, py))
    d.line(pts, fill=RED, width=3)
    text(x + w_ * 0.93, y + h_ * 0.14, "M5.3", F(SANS_B, 13), RED, "rm")

def scene_clipper(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(10, 18, 38))
    for i in range(20):
        sx, sy = x + (i * 53) % int(w_), y + (i * 29) % int(h_ * 0.7)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x + w_ * 0.62, y + h_ * 0.30, x + w_ * 1.05, y + h_ * 1.05], fill=(60, 110, 170))
    d.ellipse([x + w_ * 0.70, y + h_ * 0.40, x + w_ * 0.84, y + h_ * 0.56], fill=(90, 150, 100))
    cx, cy = x + w_ * 0.30, y + h_ * 0.38
    d.polygon([(cx - 22, cy - 5), (cx + 22, cy - 5), (cx + 30, cy + 5), (cx - 30, cy + 5)], fill=(210, 210, 220))
    d.rectangle([cx - 52, cy - 3, cx - 22, cy + 3], fill=(90, 140, 200))
    d.rectangle([cx + 22, cy - 3, cx + 52, cy + 3], fill=(90, 140, 200))
    d.arc([x + w_ * 0.08, y + h_ * 0.10, x + w_ * 0.78, y + h_ * 0.95], 300, 60, fill=(150, 190, 230), width=2)
    text(x + w_ * 0.08, y + h_ * 0.86, "20:14 UTC", F(SANS_B, 11), (255, 255, 255))

def scene_scales(x, y, w_, h_):
    d.rectangle([x, y, x + w_, y + h_], fill=(238, 230, 212))
    cx = x + w_ * 0.5
    d.line([cx, y + h_ * 0.16, cx, y + h_ * 0.78], fill=(120, 90, 40), width=5)
    d.line([x + w_ * 0.18, y + h_ * 0.26, x + w_ * 0.82, y + h_ * 0.26], fill=(120, 90, 40), width=4)
    d.ellipse([cx - 6, y + h_ * 0.10, cx + 6, y + h_ * 0.22], fill=(160, 120, 50))
    for sx in (0.18, 0.82):
        px = x + w_ * sx
        d.line([px, y + h_ * 0.26, px - 16, y + h_ * 0.52], fill=(120, 90, 40), width=2)
        d.line([px, y + h_ * 0.26, px + 16, y + h_ * 0.52], fill=(120, 90, 40), width=2)
        d.arc([px - 20, y + h_ * 0.44, px + 20, y + h_ * 0.62], 0, 180, fill=(160, 120, 50), width=4)
    d.rectangle([cx - w_ * 0.16, y + h_ * 0.78, cx + w_ * 0.16, y + h_ * 0.86], fill=(120, 90, 40))
    text(x + w_ * 0.93, y + h_ * 0.10, "5 YRS", F(SANS_B, 12), RED, "rm")

# ---------------------------------------------------------------- layout
M = 14  # margin
# masthead
d.rectangle([0, 0, W, 118], fill=NAVY)
text(M, 10, "THE WORLD IN ONE DAY", F(SANS_B, 13), GOLD)
text(W - M, 10, "29 SOURCED STORIES · 13 DRAWN SCENES · ALL TIMES UTC", F(SANS_B, 11), (200, 212, 228), "ra")
text(M, 26, "Thursday 3 December 2026", F(SERIF_B, 52), (255, 255, 255))
text(M, 88, "Kyiv mall hit in daylight · November first month past 2°C · Kim ends China state visit · Bitcoin falls 10%", F(SERIF_I, 16), (225, 215, 190))

# numbers strip
d.rectangle([0, 118, W, 172], fill=NAVY2)
nums = [("4", "killed in Kyiv Thu\nmall strike (25 Wed)"), ("2.05°C", "November above\npre-industrial"),
        ("550→850", "India lower-house\nseat cap backed"), ("181,000", "new US jobless claims\nlowest since 1969"),
        ("3,915", "Nepal flood missing\nnow declared dead"), ("20:14", "UTC: Europa Clipper\nflies past Earth")]
nw = W / 6
for i, (big, small) in enumerate(nums):
    x = i * nw
    if i:
        d.line([x, 126, x, 164], fill=(70, 95, 130), width=1)
    text(x + 12, 124, big, F(SERIF_B, 25), (255, 255, 255))
    for j, ln in enumerate(small.split("\n")):
        text(x + 12, 152 + j * 10, ln, F(SANS, 9.5), (185, 200, 220))

def card(x, y, w_, h_, scene, kicker, head, dek, src, kind, n, head_size=14.5, dek_size=9.5, scene_h=46, dek_lines=2):
    d.rectangle([x, y, x + w_, y + h_], fill=PAPER, outline=RULE, width=1)
    scene(x + 1, y + 1, w_ - 2, scene_h)
    pin(x + 14, y + 14, n)
    ty = y + scene_h + 5
    text(x + 8, ty, kicker, F(SANS_B, 8.5), RED)
    ty += 12
    for ln in wrap(head, F(SERIF_B, head_size), w_ - 16)[:2]:
        text(x + 8, ty, ln, F(SERIF_B, head_size), INK)
        ty += head_size + 2
    ty += 1
    for ln in wrap(dek, F(SANS, dek_size), w_ - 16)[:dek_lines]:
        text(x + 8, ty, ln, F(SANS, dek_size), (55, 55, 55))
        ty += dek_size + 2.5
    text(x + 8, y + h_ - 15, src, F(SANS_B, 7.5), GREY)
    chip(x + w_ - 8 - (d.textlength(kind, font=F(SANS_B, 9)) + 12), y + h_ - 19, kind, kind)

# lead block: wide lead + two stacked
LY = 180
LH = 250
# wide lead (Kyiv mall)
d.rectangle([M, LY, M + 648, LY + LH], fill=PAPER, outline=RULE, width=1)
scene_mall(M + 1, LY + 1, 646, 108)
pin(M + 16, LY + 16, 1)
text(M + 630, LY + 8, "4 KILLED THU", F(SANS_B, 12), (255, 255, 255), "ra")
text(M + 10, LY + 116, "UKRAINE · WAR", F(SANS_B, 10), RED)
for i, ln in enumerate(wrap("Russian drone hits Kyiv shopping mall in daylight, killing four", F(SERIF_B, 23), 624)[:2]):
    text(M + 10, LY + 131 + i * 26, ln, F(SERIF_B, 23), INK)
ty = LY + 186
for ln in wrap("A daytime drone struck Obolon's Oasis mall minutes after an all-clear; 30+ hurt. Wednesday's toll across Ukraine reached 25, with the German embassy and National Opera damaged.", F(SANS, 12), 624)[:2]:
    text(M + 10, ty, ln, F(SANS, 12), (55, 55, 55))
    ty += 15
text(M + 10, ty + 3, "WHY IT MATTERS — Third straight day of daytime Kyiv strikes; Kyiv mourns Friday.", F(SANS_B, 10.5), INK)
text(M + 10, LY + LH - 16, "THE GUARDIAN · KYIV INDEPENDENT · REUTERS", F(SANS_B, 9), GREY)
chip(M + 648 - 8 - (d.textlength("CONFIRMED", font=F(SANS_B, 9)) + 12), LY + LH - 20, "CONFIRMED", "CONFIRMED")

# stacked secondaries
SX = M + 660
card(SX, LY, 336, 116, scene_train, "CHINA · NORTH KOREA", "Kim Jong Un ends China state visit, heads home",
     "Tours Tianjin port and smart factory, then boards his armored train; first state visit since 1982.", "AP · KOREA HERALD", "CONFIRMED", 2, head_size=15, scene_h=38, dek_lines=2)
card(SX, LY + 124, 336, 116, scene_temp, "GLOBAL · CLIMATE", "November crosses 2°C heat mark for first time",
     "Copernicus puts November 2.05°C above pre-industrial — a first for any month.", "AFP · THE GUARDIAN", "CONFIRMED", 3, head_size=15, scene_h=38, dek_lines=2)

# card rows 5 + 5
CY = LY + LH + 8
CW = (W - 2 * M - 4 * 8) / 5
row1 = [
    (scene_parliament, "INDIA · PARLIAMENT", "Upper house backs 850-seat lower house", "Rajya Sabha votes 177–65 to let the Lok Sabha grow to 850 by 2029.", "THE HINDU · DD NEWS", "CONFIRMED"),
    (scene_bars_down, "US · ECONOMY", "Jobless claims lowest since 1969", "Weekly filings drop to 181,000, beating forecasts before the Fed call.", "US LABOR · BUS. TIMES", "OFFICIAL"),
    (scene_visa, "EUROPE · DIPLOMACY", "EU agrees to curb Russian visas", "Eight-step plan cuts non-essential Russian travel to a minimum.", "EU COUNCIL · KYIV IND.", "OFFICIAL"),
    (scene_chip, "US · TECH", "Senate questions Nvidia chief on chips", "Huang vows a probe into China chip diversion; warns blunt bans aid rivals.", "US SENATE · WASH. POST", "OFFICIAL"),
    (scene_tents, "GAZA · HUMANITARIAN", "Storm floods 67 Gaza tent camps", "Rain swamps shelters; 4,902 families hit, 20,000+ tents flooded.", "ANADOLU · SAVE CHILDREN", "REPORTED"),
]
row2 = [
    (scene_boat, "AFRICA · MIGRATION", "100+ feared dead off Mauritania", "Boat from Senegal capsizes; ~300 aboard, toll disputed.", "BBC · AFRICANEWS", "REPORTED"),
    (scene_btc, "MARKETS · CRYPTO", "Bitcoin falls 10% on encryption warning", "Near $52,900, lowest in over two years after US quantum-risk warning.", "CNBC · BBC", "CONFIRMED"),
    (scene_quake, "AUSTRALIA · DISASTER", "M5.3 quake shakes Mackay coast", "Offshore tremor at 12:21 Thu rattles 1,100 km of coast; no tsunami threat.", "GEOSCI. AUST. · NEW DAILY", "OFFICIAL"),
    (scene_clipper, "SPACE · SCIENCE", "Europa Clipper flies past Earth tonight", "Passes ~3,200 km off Africa at 20:14 UTC, calibrating for Jupiter.", "NASA · WASH. POST", "FORECAST"),
    (scene_scales, "EAST ASIA · JUSTICE", "Kim Keon Hee's 5-year term final", "Supreme Court upholds five years for luxury gifts; nine years in all.", "YONHAP · REUTERS", "OFFICIAL"),
]
for r, row in enumerate([row1, row2]):
    for i, (sc, k, hd, dk, sr, kd) in enumerate(row):
        card(M + i * (CW + 8), CY + r * 148, CW, 140, sc, k, hd, dk, sr, kd, 4 + r * 5 + i)

# map + briefs
MY = CY + 2 * 148 + 8
d.rectangle([M, MY, M + 392, MY + 196], fill=(238, 242, 236), outline=RULE, width=1)
text(M + 8, MY + 6, "THE DAY ON THE MAP", F(SANS_B, 11), RED)
text(M + 384, MY + 6, "PINS 1–13", F(SANS_B, 9), GREY, "ra")
# coarse continents (x,y in 392x150 box, offset)
conts = [
    [(30, 30), (80, 18), (120, 26), (128, 48), (108, 66), (92, 60), (78, 78), (60, 74), (44, 56), (28, 46)],          # N America
    [(92, 84), (112, 82), (120, 100), (108, 128), (96, 140), (88, 112)],                                              # S America
    [(176, 26), (206, 20), (224, 30), (216, 46), (196, 52), (180, 44)],                                               # Europe
    [(182, 58), (214, 54), (232, 68), (226, 100), (206, 122), (190, 104), (180, 80)],                                  # Africa
    [(224, 24), (290, 14), (348, 24), (360, 44), (330, 58), (300, 52), (286, 74), (262, 66), (240, 48)],              # Asia
    [(300, 96), (338, 92), (352, 108), (336, 124), (306, 120)],                                                       # Oceania
]
for poly in conts:
    d.polygon([(M + 8 + px, MY + 26 + py) for px, py in poly], fill=(168, 190, 150), outline=(120, 145, 105))
pins = {1: (228, 40), 2: (322, 52), 3: (196, 16), 4: (272, 62), 5: (70, 36), 6: (198, 34), 7: (90, 50),
        8: (238, 58), 9: (186, 84), 10: (106, 38), 11: (340, 108), 12: (120, 130), 13: (318, 60)}
for n, (px, py) in pins.items():
    d.ellipse([M + 8 + px - 8, MY + 26 + py - 8, M + 8 + px + 8, MY + 26 + py + 8], fill=RED, outline=(255, 255, 255), width=1)
    d.text((M + 8 + px, MY + 26 + py), str(n), font=F(SANS_B, 8), fill=(255, 255, 255), anchor="mm")
text(M + 8, MY + 182, "Pin 3 is global (climate); pin 12 flies tonight. Pins match stories 1–13.", F(SANS_I, 9), GREY)

BX = M + 404
text(BX, MY + 6, "ALSO ON THURSDAY 3 DECEMBER", F(SANS_B, 11), RED)
text(W - M, MY + 6, "16 MORE STORIES · ALL SOURCED", F(SANS_B, 9), GREY, "ra")
briefs = [
    ("SRI LANKA", "Flood toll passes 350; 366 missing, 1.1m in shelters", "DMC"),
    ("HAITI", "Salvadoran troops move on gangs in Carrefour", "FRANCE 24"),
    ("NEPAL", "3,915 August-flood missing formally declared dead", "CNN · AP"),
    ("VATICAN", "Pope condemns West Bank church arson attacks", "AP"),
    ("UN", "Famine warnings 'flashing red': Sudan 19m+ hungry", "UN NEWS"),
    ("CHESS", "Sindarov leads Gukesh 4.5–2.5 after Game 8 draw", "FIDE"),
    ("JAPAN", "Yen breaches 161/dollar; US–Japan hold FX talks", "TREASURY"),
    ("OIL", "Brent crude $91.23 Thu on US supply build", "REUTERS"),
    ("DENMARK", "Joins France's nuclear deterrence pact in Paris", "REUTERS"),
    ("SYRIA", "Navy chief killed in Saudi strike, officials say", "AP · REUTERS"),
    ("LEBANON", "UN: reasonable grounds both sides committed war crimes", "UN · OHCHR"),
    ("CONGO", "First Bundibugyo Ebola vaccine trial under way", "AFP · WHO"),
    ("US SENATE", "Epstein files bill passes unanimously", "CNBC"),
    ("BRUSSELS", "Rubio warns Russia could spread to NATO", "BBC"),
    ("FOOTBALL", "Haaland's 100th Etihad goal; City beat Leeds 2–0", "AP"),
    ("E. CHINA SEA", "Japan scrambles jets over China air patrols", "REUTERS"),
]
bw_ = (W - M - BX - 12) / 2
for i, (k, t, s) in enumerate(briefs):
    x = BX + (i % 2) * (bw_ + 12)
    y = MY + 26 + (i // 2) * 21
    text(x, y, k, F(SANS_B, 9.5), RED)
    kw = d.textlength(k + " ", font=F(SANS_B, 9.5))
    lines = wrap(t, F(SANS, 10), bw_ - kw - 52)
    text(x + kw, y, lines[0] if lines else "", F(SANS, 10), INK)
    if len(lines) > 1:
        text(x + kw, y + 11, lines[1], F(SANS, 10), INK)
    text(x + bw_, y, s, F(SANS_B, 7.5), GREY, "ra")

# date-check strip + footer
DY = MY + 204
d.rectangle([M, DY, W - M, DY + 34], fill=(250, 238, 232), outline=(210, 160, 140), width=1)
text(M + 8, DY + 5, "DATE CHECK — NOT 3 DECEMBER, LEFT OUT:", F(SANS_B, 10), RED)
text(M + 8, DY + 19, "Wednesday's strikes themselves (toll counted Thu) · Kim's 1 Dec arrival in Beijing · Buffett death 1 Dec · Estonia border closure 1 Dec · Alaska M7.4 29–30 Nov · Spain vote 29 Nov", F(SANS, 9.5), INK)
text(M, DY + 42, "Every story above happened or was first reported on Thursday 3 December 2026 (any time zone). Scenes are drawn editorial artwork, not photographs.", F(SANS_I, 9.5), GREY)
text(M, DY + 56, "CONFIRMED = 2+ outlets · OFFICIAL = agency/court data · REPORTED = one outlet · CLAIM = one side, unverified · FORECAST = scheduled.", F(SANS_I, 9.5), GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
