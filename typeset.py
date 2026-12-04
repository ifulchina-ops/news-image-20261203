#!/usr/bin/env python3
"""News-03 R3 front page: Thursday 3 Dec 2026 world news in one 1024x1024 PNG.
Legibility-first layout: dominant lead + 2 leads, 12 pictured stories,
25 also-stories in two measured columns, UTC timeline, numbers strip, map.
All scenes are PIL gradient + silhouette drawings; no external images.
Layout is measured: every block asserts it fits its box (WARN list).
"""
from PIL import Image, ImageDraw, ImageFont
import math, os, random

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (92, 88, 80)
RED = (179, 38, 30)
BLUE = (29, 78, 137)
GREEN = (27, 110, 62)
AMBER = (166, 106, 0)
PURPLE = (106, 44, 122)
RULE = (40, 40, 40)
HAIR = (196, 188, 172)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")
WARN = []

def tw(text, font):
    return d.textlength(text, font=font)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, text, font, maxw, lh, fill=INK, max_lines=None, tag=""):
    lines = wrap(text, font, maxw)
    if max_lines and len(lines) > max_lines:
        WARN.append(f"OVERFLOW {tag}: {len(lines)} lines > {max_lines} :: {text[:60]}")
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def chip(x, y, text, color, font=None):
    font = font or F(SANS_B, 8.5)
    w_ = tw(text, font) + 9
    d.rounded_rectangle([x, y, x + w_, y + 13], 3, fill=color)
    d.text((x + 4.5, y + 2), text, font=font, fill=(255, 255, 255))
    return x + w_ + 6

def kicker(x, y, text, color=RED, size=9.5):
    d.text((x, y), text, font=F(SANS_B, size), fill=color)
    return x + tw(text, F(SANS_B, size)) + 8

def gradient(x, y, w_, h, top, bot):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        d.line([(x, y + i), (x + w_, y + i)], fill=c)

def skyline(x, y, w_, h, color=(24, 26, 34), seed=7):
    rng = random.Random(seed)
    bx = x
    base = y + h
    while bx < x + w_ - 6:
        bw = rng.randint(10, 26)
        bh = rng.randint(int(h * 0.3), int(h * 0.85))
        d.rectangle([bx, base - bh, min(bx + bw, x + w_), base], fill=color)
        for wy in range(base - bh + 4, base - 4, 7):
            for wx in range(bx + 3, min(bx + bw, x + w_) - 3, 6):
                if rng.random() < 0.35:
                    d.rectangle([wx, wy, wx + 2, wy + 3], fill=(240, 205, 120))
        bx += bw + rng.randint(1, 4)

def smoke(x, y, r, n=5):
    for i in range(n):
        cx, cy = x + i * r * 0.55, y - i * r * 0.38
        rr = r * (0.7 + i * 0.16)
        d.ellipse([cx - rr, cy - rr * 0.7, cx + rr, cy + rr * 0.7],
                  fill=(70, 70, 76, 120))

# ------------------------------------------------------------------- scenes
def scene_kyiv(x, y, w_, h):
    gradient(x, y, w_, h, (44, 62, 96), (214, 130, 84))
    d.ellipse([x + w_ * 0.72, y + h * 0.08, x + w_ * 0.72 + 30, y + h * 0.08 + 30],
              fill=(250, 214, 140))
    skyline(x, y, w_, h, seed=11)
    smoke(x + w_ * 0.30, y + h * 0.62, 14)
    smoke(x + w_ * 0.58, y + h * 0.55, 10)
    for dx, dy in [(0.18, 0.22), (0.42, 0.15), (0.64, 0.28)]:
        cx, cy = x + w_ * dx, y + h * dy
        d.line([(cx - 7, cy), (cx + 7, cy)], fill=(18, 18, 22), width=2)
        d.line([(cx, cy - 5), (cx, cy + 5)], fill=(18, 18, 22), width=2)
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(18, 18, 22))

def scene_climate(x, y, w_, h):
    gradient(x, y, w_, h, (250, 226, 170), (238, 140, 80))
    d.ellipse([x + 10, y + 4, x + 40, y + 34], fill=(252, 196, 84))
    vals = [0.3, 0.45, 0.6, 0.82, 1.0]
    bw = (w_ - 110) / len(vals)
    for i, v in enumerate(vals):
        bh = (h - 8) * v
        d.rectangle([x + 52 + i * bw, y + h - 4 - bh, x + 52 + (i + 1) * bw - 5, y + h - 4],
                    fill=(196, 60, 40) if i == len(vals) - 1 else (232, 130, 80))
    d.text((x + w_ - 52, y + 4), "2.05°C", font=F(SANS_B, 13), fill=(150, 30, 20))

def scene_court(x, y, w_, h):
    gradient(x, y, w_, h, (42, 56, 86), (98, 110, 136))
    base = y + h - 5
    d.rectangle([x + 10, base - 4, x + w_ - 10, base], fill=(230, 228, 222))
    n = 7
    cw = (w_ - 50) / n
    for i in range(n):
        cx = x + 25 + i * cw
        d.rectangle([cx, y + 14, cx + cw - 8, base - 4], fill=(238, 236, 230))
    d.polygon([(x + 8, y + 14), (x + w_ / 2, y + 3), (x + w_ - 8, y + 14)],
              fill=(238, 236, 230))

def scene_chart(x, y, w_, h):
    gradient(x, y, w_, h, (26, 32, 48), (52, 64, 92))
    pts = [(x + 8, y + 5), (x + w_ * 0.3, y + 8), (x + w_ * 0.5, y + 6),
           (x + w_ * 0.68, y + h * 0.55), (x + w_ * 0.85, y + h - 5), (x + w_ - 8, y + h - 8)]
    d.line(pts, fill=(244, 96, 80), width=3)
    d.text((x + 8, y + h - 14), "BTC -11%", font=F(SANS_B, 10), fill=(244, 180, 60))

def scene_hearing(x, y, w_, h):
    gradient(x, y, w_, h, (58, 66, 92), (120, 128, 150))
    base = y + h - 4
    d.rectangle([x + 8, base - 3, x + w_ - 8, base], fill=(232, 230, 224))
    n = 5; cw = (w_ - 32) / n
    for i in range(n):
        cx = x + 16 + i * cw
        d.rectangle([cx, y + 11, cx + cw - 7, base - 3], fill=(236, 234, 228))
    d.polygon([(x + 6, y + 11), (x + w_ / 2, y + 3), (x + w_ - 6, y + 11)], fill=(236, 234, 228))

def scene_port(x, y, w_, h):
    gradient(x, y, w_, h, (240, 190, 120), (150, 170, 200))
    d.rectangle([x, y + h - 9, x + w_, y + h], fill=(52, 96, 140))
    for gx in (0.2, 0.55):
        cx = x + w_ * gx
        d.line([(cx, y + h - 9), (cx, y + 5)], fill=(30, 34, 44), width=3)
        d.line([(cx, y + 5), (cx + 32, y + 5)], fill=(30, 34, 44), width=3)
        d.line([(cx + 28, y + 5), (cx + 28, y + 14)], fill=(30, 34, 44), width=2)
        d.rectangle([cx + 22, y + 14, cx + 34, y + 21], fill=(196, 60, 40))

def scene_tanker(x, y, w_, h):
    gradient(x, y, w_, h, (250, 214, 150), (170, 190, 214))
    d.rectangle([x, y + h - 10, x + w_, y + h], fill=(46, 88, 132))
    d.polygon([(x + 18, y + h - 10), (x + 26, y + h - 19), (x + w_ - 30, y + h - 19),
               (x + w_ - 16, y + h - 10)], fill=(34, 38, 48))
    d.rectangle([x + w_ - 52, y + h - 27, x + w_ - 38, y + h - 19], fill=(34, 38, 48))
    d.ellipse([x + w_ * 0.42, y + h - 14, x + w_ * 0.42 + 13, y + h - 6], fill=(250, 240, 200))

def scene_tents(x, y, w_, h):
    gradient(x, y, w_, h, (96, 116, 150), (190, 200, 212))
    d.rectangle([x, y + h - 7, x + w_, y + h], fill=(110, 140, 168))
    for tx in (0.12, 0.42, 0.68):
        cx = x + w_ * tx
        d.polygon([(cx, y + h - 7), (cx + 16, y + h - 24), (cx + 32, y + h - 7)],
                  fill=(238, 234, 226))
        d.polygon([(cx + 13, y + h - 7), (cx + 16, y + h - 17), (cx + 19, y + h - 7)],
                  fill=(60, 64, 72))
    for rx in range(int(x + 8), int(x + w_ - 8), 14):
        d.line([(rx, y + 3), (rx - 3, y + 12)], fill=(220, 232, 244), width=2)

def scene_ship(x, y, w_, h):
    gradient(x, y, w_, h, (70, 84, 112), (160, 172, 190))
    d.rectangle([x, y + h - 9, x + w_, y + h], fill=(44, 84, 126))
    d.polygon([(x + 22, y + h - 9), (x + 34, y + h - 18), (x + w_ - 40, y + h - 18),
               (x + w_ - 24, y + h - 9)], fill=(30, 34, 44))
    d.rectangle([x + w_ * 0.45, y + 2, x + w_ * 0.45 + 7, y + h - 16], fill=(30, 34, 44))
    d.polygon([(x + w_ * 0.45 + 7, y + 2), (x + w_ * 0.45 + 20, y + 5),
               (x + w_ * 0.45 + 7, y + 8)], fill=RED)

def scene_dome(x, y, w_, h):
    gradient(x, y, w_, h, (250, 220, 160), (240, 170, 100))
    base = y + h - 4
    d.rectangle([x + 14, base - 12, x + w_ - 14, base], fill=(240, 236, 228))
    d.pieslice([x + w_ / 2 - 26, y + 2, x + w_ / 2 + 26, y + 30], 180, 360, fill=(240, 236, 228))
    for i in range(7):
        cx = x + 24 + i * (w_ - 48) / 6
        d.rectangle([cx, base - 10, cx + 4, base - 2], fill=(120, 110, 96))

def scene_pact(x, y, w_, h):
    gradient(x, y, w_, h, (60, 80, 130), (150, 170, 205))
    d.rectangle([x + 16, y + 5, x + 54, y + 24], fill=(198, 12, 48))
    d.rectangle([x + 27, y + 5, x + 33, y + 24], fill=(255, 255, 255))
    d.rectangle([x + 16, y + 12, x + 54, y + 17], fill=(255, 255, 255))
    d.rectangle([x + w_ - 54, y + 5, x + w_ - 16, y + 24], fill=(255, 255, 255))
    d.rectangle([x + w_ - 54, y + 5, x + w_ - 42, y + 24], fill=(0, 85, 164))
    d.rectangle([x + w_ - 28, y + 5, x + w_ - 16, y + 24], fill=(239, 65, 53))
    d.rectangle([x + 12, y + 5, x + 14, y + h - 4], fill=(40, 40, 44))
    d.rectangle([x + w_ - 14, y + 5, x + w_ - 12, y + h - 4], fill=(40, 40, 44))

def scene_base(x, y, w_, h):
    gradient(x, y, w_, h, (120, 150, 110), (200, 205, 160))
    d.rectangle([x + w_ * 0.3, y + h - 16, x + w_ * 0.62, y + h - 5], fill=(210, 204, 190))
    d.polygon([(x + w_ * 0.28, y + h - 16), (x + w_ * 0.46, y + 2),
               (x + w_ * 0.64, y + h - 16)], fill=(150, 90, 60))
    d.rectangle([x + w_ * 0.72, y + 5, x + w_ * 0.72 + 3, y + h - 6], fill=(50, 50, 54))
    d.polygon([(x + w_ * 0.72 + 3, y + 5), (x + w_ * 0.72 + 19, y + 9),
               (x + w_ * 0.72 + 3, y + 13)], fill=(0, 71, 171))

def scene_vial(x, y, w_, h):
    gradient(x, y, w_, h, (30, 60, 66), (70, 130, 120))
    vx = x + w_ * 0.38
    d.rounded_rectangle([vx, y + 8, vx + 24, y + h - 3], 4, fill=(235, 245, 245))
    d.rectangle([vx + 2, y + 13, vx + 22, y + h - 5], fill=(120, 200, 180))
    d.rectangle([vx + 4, y + 3, vx + 20, y + 8], fill=(200, 60, 50))
    d.line([(vx + 36, y + 4), (vx + 58, y + 16)], fill=(235, 245, 245), width=4)
    d.ellipse([x + 14, y + 6, x + 28, y + 20], outline=(160, 220, 200), width=2)
    d.ellipse([x + 19, y + 11, x + 23, y + 15], fill=(160, 220, 200))

def scene_quake(x, y, w_, h):
    gradient(x, y, w_, h, (40, 44, 58), (90, 96, 116))
    mid = y + h * 0.58
    pts = []
    for i in range(25):
        px = x + 8 + i * (w_ - 16) / 24
        amp = 2 if i < 8 or i > 17 else (10 if i % 2 else -10)
        pts.append((px, mid + amp * (0.5 + 0.5 * math.sin(i))))
    d.line(pts, fill=(250, 210, 90), width=2)
    d.text((x + 8, y + 3), "M5.3", font=F(SANS_B, 11), fill=(255, 255, 255))

def scene_space(x, y, w_, h):
    gradient(x, y, w_, h, (10, 14, 34), (34, 48, 84))
    for sx, sy in [(0.1, 0.2), (0.3, 0.12), (0.55, 0.3), (0.8, 0.15), (0.9, 0.4), (0.2, 0.5)]:
        d.ellipse([x + w_ * sx, y + h * sy, x + w_ * sx + 2, y + h * sy + 2],
                  fill=(255, 255, 255))
    d.pieslice([x + 6, y + h - 20, x + 80, y + h + 26], 180, 330, fill=(90, 150, 220))
    d.arc([x + 20, y + 1, x + w_ - 20, y + h - 4], 200, 340, fill=(250, 210, 90), width=2)
    cx, cy = x + w_ * 0.72, y + h * 0.30
    d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=(240, 240, 240))
    d.rectangle([cx - 21, cy - 3, cx - 6, cy + 3], fill=(120, 160, 220))
    d.rectangle([cx + 6, cy - 3, cx + 21, cy + 3], fill=(120, 160, 220))

def render_scene(fn, x, y, w_, h):
    """Draw a scene on its own tile and paste it, so nothing spills outside."""
    global d
    sub = Image.new("RGB", (int(w_), int(h)), PAPER)
    keep = d
    d = ImageDraw.Draw(sub, "RGBA")
    fn(0, 0, int(w_), int(h))
    d = keep
    img.paste(sub, (int(x), int(y)))

# ---------------------------------------------------------------- masthead
d.text((18, 4), "THE WORLD TODAY", font=F(SERIF_B, 40), fill=INK)
r1 = "THURSDAY 3 DECEMBER 2026"
d.text((W - 18 - tw(r1, F(SANS_B, 16)), 8), r1, font=F(SANS_B, 16), fill=INK)
r2 = "40 verified stories · all times UTC"
d.text((W - 18 - tw(r2, F(SANS, 11.5)), 29), r2, font=F(SANS, 11.5), fill=MUTED)
d.line([(18, 50), (W - 18, 50)], fill=RULE, width=3)
d.line([(18, 55), (W - 18, 55)], fill=RULE, width=1)

# ------------------------------------------------------------ numbers strip
nums = [("6 dead", "KYIV THU"), ("2.05°C", "NOVEMBER"), ("-11%", "BITCOIN"),
        ("$95.53", "BRENT"), ("20,000+", "TENTS FLOODED"), ("177-65", "RAJYA SABHA"),
        ("3,915", "DECLARED DEAD"), ("918", "DRONES CLAIMED")]
ny = 58
d.rectangle([18, ny, W - 18, ny + 36], fill=(24, 24, 28))
cw = (W - 36) / 8
for i, (v, lab) in enumerate(nums):
    cx = 18 + i * cw
    if i:
        d.line([(cx, ny + 5), (cx, ny + 31)], fill=(90, 90, 96), width=1)
    d.text((cx + (cw - tw(v, F(SANS_B, 16))) / 2, ny + 3), v, font=F(SANS_B, 16),
           fill=(255, 255, 255))
    d.text((cx + (cw - tw(lab, F(SANS_B, 7.5))) / 2, ny + 23), lab, font=F(SANS_B, 7.5),
           fill=(200, 198, 190))

# ------------------------------------------------------------------- leads
LY = 98
LX, LW = 18, 576
kx = kicker(LX, LY, "EUROPE · WAR")
chip(kx, LY - 1, "CONFIRMED", GREEN)
y = para(LX, LY + 15, "Third day of daylight strikes on Kyiv: 6 dead, 53 hurt",
         F(SERIF_B, 27), LW, 30, max_lines=2, tag="lead1-head")
render_scene(scene_kyiv, LX, y + 3, LW, 48)
y = y + 3 + 48 + 5
y = para(LX, y, "Thu drones hit Kyiv + oblast, incl. Obolon Oasis mall (4 dead there). "
                "Wed: 24 killed, 90+ hurt; German embassy damaged. UN: among the most "
                "intense since 2022. Fri: day of mourning.",
         F(SANS, 11.5), LW, 14.5, max_lines=3, tag="lead1-body")
d.text((LX, y + 1), "Reuters · AP · CNN · Kyiv Independent", font=F(SANS_B, 9), fill=MUTED)
LEAD1_BOT = y + 14

RX, RW = 612, 394
d.line([(602, LY), (602, 344)], fill=HAIR, width=1)
kx = kicker(RX, LY, "WORLD · CLIMATE", BLUE)
chip(kx, LY - 1, "OFFICIAL DATA", BLUE)
y = para(RX, LY + 15, "November is the first month above 2°C", F(SERIF_B, 17.5), RW, 20,
         max_lines=2, tag="lead2-head")
render_scene(scene_climate, RX, y + 3, RW, 25)
y = y + 3 + 25 + 4
y = para(RX, y, "Copernicus: Nov 2.05°C above pre-industrial, beating Dec 2023 by 0.27°C. "
                "15 days above 2°C; 28 Nov peak 2.3°C. WMO: record El Niño peaks Dec-Jan.",
         F(SANS, 10), RW, 12.5, max_lines=2, tag="lead2-body")
d.text((RX, y + 1), "Copernicus · AP · WMO", font=F(SANS_B, 8.5), fill=MUTED)
y += 16
d.line([(RX, y), (RX + RW, y)], fill=HAIR, width=1)
y += 5
kx = kicker(RX, y, "EAST ASIA · JUSTICE", BLUE)
chip(kx, y - 1, "OFFICIAL", BLUE)
y = para(RX, y + 15, "Court makes Kim Keon Hee's 5 years final", F(SERIF_B, 17.5), RW, 20,
         max_lines=2, tag="lead3-head")
render_scene(scene_court, RX, y + 3, RW, 23)
y = y + 3 + 23 + 4
y = para(RX, y, "Supreme Court Thu upheld 5 years for luxury gifts — golden turtle, "
                "jewellery, $100,000 painting. 9 years total with earlier 4-year term.",
         F(SANS, 10), RW, 12.5, max_lines=2, tag="lead3-body")
d.text((RX, y + 1), "Reuters · Yonhap", font=F(SANS_B, 8.5), fill=MUTED)
LEAD3_BOT = y + 14
print("lead bots:", LEAD1_BOT, LEAD3_BOT)

# --------------------------------------------------------------------- map
def draw_map(x, y, w_, h):
    d.rectangle([x, y, x + w_, y + h], fill=(222, 229, 236), outline=HAIR)
    d.text((x + 7, y + 4), "WHERE IT HAPPENED", font=F(SANS_B, 9), fill=BLUE)
    def P(lon, lat):
        return (x + (lon + 170) / 360 * w_, y + 15 + (72 - lat) / 120 * (h - 17))
    land = (165, 180, 195)
    polys = [
        [(-165, 66), (-120, 70), (-85, 66), (-60, 46), (-75, 35), (-97, 26), (-117, 33), (-125, 48)],
        [(-78, 8), (-50, -5), (-35, -8), (-58, -34), (-72, -50), (-75, -20)],
        [(-17, 15), (10, 33), (32, 31), (51, 12), (40, -15), (18, -34), (12, -18), (-8, 5)],
        [(-10, 44), (0, 51), (18, 56), (30, 60), (28, 71), (60, 69), (100, 77), (170, 66),
         (158, 52), (142, 42), (122, 31), (108, 16), (100, 6), (92, 16), (80, 13), (72, 20),
         (58, 26), (48, 30), (36, 36), (22, 37), (8, 44)],
        [(113, -22), (122, -17), (132, -11), (142, -11), (150, -22), (147, -38), (138, -35),
         (129, -32), (115, -34)],
    ]
    for poly in polys:
        d.polygon([P(lon, lat) for lon, lat in poly], fill=land)
    pins = [(30.5, 50.4), (127, 37.5), (56.5, 26.5), (34.3, 31.4), (149.2, -21.1),
            (117.2, 39.1), (-72.3, 18.5), (30.2, 1.6)]
    for lon, lat in pins:
        px, py = P(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    labels = [("KYIV", 30.5, 50.4, 6, -11), ("SEOUL", 127, 37.5, 6, -5),
              ("HORMUZ", 56.5, 26.5, 6, 1), ("GAZA", 34.3, 31.4, -32, -3),
              ("MACKAY", 149.2, -21.1, 6, -3), ("HAITI", -72.3, 18.5, -34, -4),
              ("TIANJIN", 117.2, 39.1, -46, 3), ("BUNIA", 30.2, 1.6, 6, 3)]
    for name, lon, lat, dx, dy in labels:
        px, py = P(lon, lat)
        d.text((px + dx, py + dy), name, font=F(SANS_B, 8), fill=INK)

MAP_Y = max(LEAD1_BOT, LEAD3_BOT) + 7
draw_map(18, MAP_Y, W - 36, 52)

# ---------------------------------------------------------------- timeline
TY = MAP_Y + 59
d.line([(18, TY), (W - 18, TY)], fill=RULE, width=2)
d.text((18, TY + 4), "THURSDAY IN UTC", font=F(SANS_B, 9.5), fill=RED)
tl = [("OVERNIGHT", "Taneco strike"), ("01:15", "Seoul court ruling"),
      ("02:21", "Mackay M5.3"), ("MORNING", "Kyiv Obolon strike"),
      ("09:16", "Rajya Sabha 177-65"), ("15:00", "Huang grilled"),
      ("EVENING", "Syria navy chief"), ("20:14", "Europa Clipper")]
tw_ = (W - 36) / 8
for i, (t, lab) in enumerate(tl):
    cx = 18 + i * tw_ + tw_ / 2
    d.ellipse([cx - 3.5, TY - 3.5, cx + 3.5, TY + 3.5], fill=RED)
    d.text((cx - tw(t, F(SANS_B, 9.5)) / 2, TY + 17), t, font=F(SANS_B, 9.5), fill=INK)
    para(cx - tw_ / 2 + 3, TY + 28, lab, F(SANS, 8.5), tw_ - 6, 10, fill=MUTED,
         max_lines=2, tag=f"tl{i}")
TL_BOT = TY + 46

# ------------------------------------------------------------ pictured grid
pictured = [
    ("MARKETS", None, "Bitcoin plunges 11% on encryption warning",
     "Below $53,000 to ~$52,300, lowest since Aug 2024. $2.56bn liquidated/24h; NSA/CISA Wed warning.",
     "CoinDesk", scene_chart),
    ("US · CHIPS", None, "Senators grill Huang in public over China chips",
     "3-hour hearing Thu: computers smuggled into China with Nvidia chips; Lutnick subpoena authorized.",
     "Reuters", scene_hearing),
    ("ASIA · DIPLOMACY", None, "Kim ends first state visit to China since 1982",
     "Thu: Tianjin port + Haihe Dairy with Wang Huning. Left Thu night.",
     "Reuters · KCNA", scene_port),
    ("GULF", ("CLAIM", AMBER), "Iran says tanker hit mine leaving Hormuz",
     "IRGC navy Thu. Brent $95.53 at 02:05 GMT, up a 3rd day.",
     "Reuters", scene_tanker),
    ("GAZA", None, "Storm floods 20,000+ Gaza tents; boy, 5, drowns",
     "67 sites, 4,902 families. Samir al-Najjar, 5, drowned Wed. 65% of 2.1m in tents.",
     "BBC · UN", scene_tents),
    ("MIDDLE EAST", ("DISPUTED", PURPLE), "Syria's navy chief killed in Saudi Arabia",
     "Brig. Gen. Mohammed al-Saud + 3 officers Thu. Officials: Houthi strike. Governments: training error.",
     "AP · Reuters", scene_ship),
    ("INDIA", None, "India votes to expand parliament to 850 seats",
     "Rajya Sabha Thu 177-65; Lok Sabha Tue 363-166. 33% women's reservation.",
     "Hindu BusinessLine", scene_dome),
    ("EUROPE · DEFENCE", None, "Denmark signs French nuclear deterrence pact",
     "Frederiksen-Macron Thu, Paris. ~12 allies. No warheads on Danish soil.",
     "Reuters", scene_pact),
    ("CARIBBEAN", None, "Haiti + Salvadoran troops seize Carrefour base",
     "Power plant + coast guard HQ secured. 2,000+ Salvadoran troops in Haiti.",
     "Reuters", scene_base),
    ("HEALTH", None, "First Bundibugyo Ebola vaccine trial under way",
     "First doses Mon-Tue, Bunia (ChAdOx1 BDBV). 200 volunteers; Gavi 1.5m doses; 6,000+ dead.",
     "AFP · WHO", scene_vial),
    ("AUSTRALIA", None, "M5.3 quake shakes Mackay, Queensland",
     "02:21 GMT Thu, 5km deep. 1,000+ felt reports; no injuries.",
     "ABC Australia", scene_quake),
    ("SPACE", None, "Europa Clipper slingshots past Earth",
     "20:14 UTC Thu, ~3,200km west of Africa. All 9 instruments on. Jupiter orbit Apr 2030.",
     "NASA JPL", scene_space),
]

GY = TL_BOT + 7
d.text((18, GY), "THE DAY IN PICTURES — 12 MORE STORIES", font=F(SANS_B, 11.5), fill=INK)
d.line([(18, GY + 16), (W - 18, GY + 16)], fill=RULE, width=1)
GY += 19
COLW = (W - 36 - 3 * 10) / 4
ROWH = 88
for i, (kick, ch, head, body, src, scene) in enumerate(pictured):
    r, c = divmod(i, 4)
    x = 18 + c * (COLW + 10)
    y = GY + r * (ROWH + 6)
    if c:
        d.line([(x - 5, y), (x - 5, y + ROWH)], fill=HAIR, width=1)
    render_scene(scene, x, y, COLW, 21)
    ky = y + 23
    kx = kicker(x, ky, kick, RED, 8)
    if ch:
        chip(kx, ky - 1, ch[0], ch[1], F(SANS_B, 7))
    hy = para(x, ky + 10, head, F(SERIF_B, 12.5), COLW, 12.5, max_lines=2, tag=f"pic{i}-head")
    by = para(x, hy + 1, body, F(SANS, 9), COLW, 9.8, fill=(40, 40, 40),
              max_lines=2, tag=f"pic{i}-body")
    if by > y + ROWH - 8:
        WARN.append(f"PIC{i} body ends {by:.0f} beyond cell {y + ROWH:.0f}")
    d.text((x, y + ROWH - 8), src, font=F(SANS_B, 7), fill=MUTED)
GRID_BOT = GY + 3 * ROWH + 2 * 6

# ------------------------------------------------------------- also-stories
also = [
    ("NIZHNEKAMSK", "Ukraine FP-1 drones hit Taneco refinery 1,000km+ from front; Moscow claims 918 drones downed", None),
    ("WASHINGTON", "White House won't say if Trump will sign Epstein files bill II; Senate passed Wed unanimously, House 419-4", None),
    ("KATHMANDU", "Nepal declares 3,915 August-flood missing dead; toll 5,366", None),
    ("RAFAH", "Up to 500 stabilization troops to Gaza within 60 days (US general)", None),
    ("NOUADHIBOU", "IOM: 100+ feared dead, boat capsized off Mauritania", "WED"),
    ("WASHINGTON", "Army review: radars missed drone that killed 6 US troops at Port Shuaiba, Kuwait", None),
    ("MOSCOW", "Russia summons UK + French ambassadors over purported Macron-Burnham call; London + Paris: fake", None),
    ("JERUSALEM", "Eisenkot back on track to unseat Netanyahu", None),
    ("OSLO", "Norway Labour ousts Nobel Peace Prize committee head Frydnes", None),
    ("RIYADH", "Houthi missile debris hits office tower; 4 injured", None),
    ("BLACK SEA", "Russia says it struck 2 weapons cargo vessels SW of Odesa", "CLAIM"),
    ("BEIJING", "AVIC unveils light stealth fighter, crewed + uncrewed", None),
    ("WASHINGTON", "Treasury cuts Pakistani bank's UAE branches from dollar access over Iran sanctions evasion", None),
    ("WASHINGTON", "CNBC: Nvidia chips helped train Iranian satellite AI that targeted US bases", None),
    ("KYIV", "12 children + teens returned from Russian-occupied territory", None),
    ("MANCHESTER", "Haaland's 100th Etihad goal in 102 home games; City beat Leeds 2-0", "WED"),
    ("SUVA", "Fiji declares national disaster as El Niño drought bites", None),
    ("CALIFORNIA", "Powerful storm lashes southern California", None),
    ("MARKETS", "Four Satoshi-era wallets move 50 BTC each amid $2.5bn liquidations", None),
    ("MARKETS", "Palo Alto + CrowdStrike jump 13-14% on encryption warning", None),
    ("ROME", "FAO: farm output up 62% since 2000, yet 645m still hungry", None),
    ("PARIS", "Netherlands signed French forward-deterrence framework Wed", "WED"),
    ("KHARKIV", "Wed bus-station strike killed 6; Zaporizhzhia 5 dead", "WED"),
    ("WASHINGTON", "Justices hear challenge to AR-15-style rifle bans", None),
    ("MOSCOW", "Russia claims Ukraine attacked ships from Albanian ports", None),
]

AY = GRID_BOT + 9
d.line([(18, AY), (W - 18, AY)], fill=RULE, width=2)
d.text((18, AY + 4), "ALSO TODAY — 25 MORE STORIES", font=F(SANS_B, 11.5), fill=INK)
d.text((W - 18 - tw("WED = Wednesday story, reported Thu", F(SANS, 9)), AY + 6),
       "WED = Wednesday story, reported Thu", font=F(SANS, 9), fill=MUTED)
AY += 21
ACOLW = (W - 36 - 16) / 2
AFONT = F(SANS, 10)
ABFONT = F(SANS_B, 10)
PITCH = 18.5
half = (len(also) + 1) // 2
cols = [also[:half], also[half:]]
for ci, col in enumerate(cols):
    x = 18 + ci * (ACOLW + 16)
    if ci:
        d.line([(x - 8, AY), (x - 8, AY + half * PITCH)], fill=HAIR, width=1)
    for ri, (place, text, tag) in enumerate(col):
        y = AY + ri * PITCH
        d.text((x, y), place, font=ABFONT, fill=RED)
        pw = tw(place, ABFONT)
        tagw = 30 if tag else 0
        first_w = ACOLW - pw - tagw
        words, l1, l2 = ("— " + text).split(), "", ""
        for w_ in words:
            if tw((l1 + " " + w_).strip(), AFONT) <= first_w:
                l1 = (l1 + " " + w_).strip()
            else:
                l2 = (l2 + " " + w_).strip()
        d.text((x + pw + 4, y), l1, font=AFONT, fill=INK)
        if l2:
            l2lines = wrap(l2, AFONT, ACOLW)
            if len(l2lines) > 1:
                WARN.append(f"ALSO {place}: needs 3 lines :: {text[:50]}")
            d.text((x, y + 9.5), l2lines[0], font=AFONT, fill=INK)
        if tag:
            chip(x + ACOLW - 27, y, tag, AMBER if tag == "WED" else PURPLE, F(SANS_B, 6.5))
ALSO_BOT = AY + half * PITCH

# ------------------------------------------------------------------- footer
FY = ALSO_BOT + 4
d.line([(18, FY), (W - 18, FY)], fill=RULE, width=1)
d.text((18, FY + 4), "Sources: Reuters · AP · AFP · BBC · CNN · NASA JPL · Copernicus · WMO · WHO · UN · CoinDesk · Yonhap · KCNA · ABC Australia — all 40 stories verified for Thu 3 Dec 2026; claims + disputes labelled.",
       font=F(SANS, 8.5), fill=MUTED)

print("MAP_Y", MAP_Y, "TL_BOT", TL_BOT, "GRID_BOT", GRID_BOT, "ALSO_BOT", ALSO_BOT, "FOOTER_END", FY + 16)
for w_ in WARN:
    print("WARN:", w_)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes")
small = img.resize((300, 300), Image.LANCZOS)
small.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview300.png"))
print("preview300 saved")
