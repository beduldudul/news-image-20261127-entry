#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page to entry.png (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (26, 42, 74)
RED = (178, 28, 28)
INK = (24, 24, 24)
GREY = (90, 90, 90)
PAPER = (247, 243, 232)
GOLD = (201, 162, 39)
ORANGE = (232, 116, 28)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 104], fill=NAVY)
d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=font(SERIF_B, 52),
       fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 76), "F R I D A Y  ·  2 7  N O V E M B E R  2 0 2 6",
       font=font(SANS_B, 21), fill=GOLD, anchor="ma")
d.line([28, 122, W - 28, 122], fill=INK, width=2)
d.text((W // 2, 132), "THE DAY'S WORLD NEWS — IN ONE IMAGE",
       font=font(SANS_B, 19), fill=GREY, anchor="ma")

# ---- lead illustration: Gulf night sky, towers, drone, blast ----
ix0, iy0, ix1, iy1 = 28, 168, 600, 500
# night sky gradient bands
for i, y in enumerate(range(iy0, iy1, 4)):
    t = i / ((iy1 - iy0) / 4)
    r = int(20 + 150 * t)
    g = int(28 + 70 * t)
    b = int(58 + 10 * t)
    d.rectangle([ix0, y, ix1, y + 4], fill=(r, g, b))
# blast glow
cx, cy = 495, 270
for rad, col in [(60, (232, 140, 40)), (40, (245, 180, 60)), (24, (255, 220, 120))]:
    d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
# Kuwait Towers silhouettes
for tx, th, tr in [(120, 210, 26), (210, 260, 34), (300, 180, 22)]:
    d.rectangle([tx - 7, iy1 - th, tx + 7, iy1], fill=(12, 16, 30))
    d.ellipse([tx - tr, iy1 - th - tr + 6, tx + tr, iy1 - th + tr + 6], fill=(12, 16, 30))
    d.rectangle([tx - 2, iy1 - th - tr - 26, tx + 2, iy1 - th - tr + 8], fill=(12, 16, 30))
# drone silhouette
dx, dy = 350, 195
d.rectangle([dx - 26, dy - 5, dx + 26, dy + 5], fill=(10, 10, 12))
d.ellipse([dx - 34, dy - 9, dx - 14, dy - 1], outline=(200, 200, 200), width=2)
d.ellipse([dx + 14, dy - 9, dx + 34, dy - 1], outline=(200, 200, 200), width=2)
d.ellipse([dx - 34, dy + 1, dx - 14, dy + 9], outline=(200, 200, 200), width=2)
d.ellipse([dx + 14, dy + 1, dx + 34, dy + 9], outline=(200, 200, 200), width=2)
# ground line + caption
d.rectangle([ix0, iy1 - 2, ix1, iy1], fill=(10, 12, 20))
d.text((ix0 + 10, iy1 - 30), "KUWAIT CITY — AFTER THE DRONE STRIKE",
       font=font(SANS_B, 16), fill=(255, 255, 255))

# ---- lead text ----
tx0 = 624
d.text((tx0, 168), "MIDDLE EAST", font=font(SANS_B, 20), fill=RED)
# auto-fit headline size so the two lines fit the column
hlines = ["DRONES STRIKE", "KUWAIT"]
hsize = 62
while hsize > 30:
    if max(d.textlength(ln, font=font(SERIF_B, hsize)) for ln in hlines) <= 372:
        break
    hsize -= 2
hlh = hsize + 8
for i, ln in enumerate(hlines):
    d.text((tx0, 196 + i * hlh), ln, font=font(SERIF_B, hsize), fill=INK)
sub_y = 196 + len(hlines) * hlh + 12
d.text((tx0, sub_y), "Two Italian technicians killed;",
       font=font(SANS_B, 23), fill=INK)
d.text((tx0, sub_y + 28), "Iran denies blame.",
       font=font(SANS_B, 23), fill=INK)
rule_y = sub_y + 66
d.line([tx0, rule_y, 996, rule_y], fill=GREY, width=1)
body_y = rule_y + 14
for i, ln in enumerate(wrap(d, "Gulf tensions soar — oil tops $96. US tells citizens to leave Iran at once.",
                            font(SANS, 21), 372)):
    d.text((tx0, body_y + i * 27), ln, font=font(SANS, 21), fill=INK)

d.line([28, 524, 996, 524], fill=INK, width=2)

# ---- row 2: three stories ----
cols = [
    ("GAZA", "10 KILLED IN GAZA",
     "Israeli strikes hit despite the ceasefire. Hamas weighs its response.", "flame"),
    ("UNITED STATES", "STORM HITS THANKSGIVING",
     "Macy's parade postponed; 800,000 homes lose power in the nor'easter.", "storm"),
    ("THAILAND", "BANGKOK REFINERY ABLAZE",
     "Blast injures several; Bangchak shuts every unit at the plant.", "fire"),
]
cw = 310
for i, (kick, head, body, icon) in enumerate(cols):
    x0 = 28 + i * (cw + 12)
    y = 544
    d.text((x0, y), kick, font=font(SANS_B, 17), fill=RED)
    for j, ln in enumerate(wrap(d, head, font(SERIF_B, 30), cw)):
        d.text((x0, y + 26 + j * 34), ln, font=font(SERIF_B, 30), fill=INK)
    nlines = len(wrap(d, head, font(SERIF_B, 30), cw))
    by = y + 26 + nlines * 34 + 6
    for j, ln in enumerate(wrap(d, body, font(SANS, 19), cw)):
        d.text((x0, by + j * 25), ln, font=font(SANS, 19), fill=INK)

d.line([28, 752, 996, 752], fill=INK, width=2)

# ---- row 3: three short items ----
shorts = [
    ("FRANCE", "DEPARDIEU TO STAND TRIAL",
     "Paris court orders trial over a 2018 rape allegation."),
    ("BRITAIN", "UK MIGRATION LOWEST SINCE 1997",
     "Net migration falls to its lowest level in decades."),
    ("CHESS", "GUKESH–SINDAROV DRAW",
     "Marathon Game 3 ends level in the world title match."),
]
for i, (kick, head, body) in enumerate(shorts):
    x0 = 28 + i * (cw + 12)
    y = 772
    d.text((x0, y), kick, font=font(SANS_B, 16), fill=RED)
    for j, ln in enumerate(wrap(d, head, font(SERIF_B, 26), cw)):
        d.text((x0, y + 24 + j * 30), ln, font=font(SERIF_B, 26), fill=INK)
    nlines = len(wrap(d, head, font(SERIF_B, 26), cw))
    by = y + 24 + nlines * 30 + 4
    for j, ln in enumerate(wrap(d, body, font(SANS, 18), cw)):
        d.text((x0, by + j * 24), ln, font=font(SANS, 18), fill=INK)

# ---- footer band ----
d.rectangle([0, 948, W, H], fill=NAVY)
d.text((W // 2, 962),
       "ALSO: SINNER OUT OF AUSTRALIAN OPEN  ·  CAIRO TANKER FIRE KILLS 31  ·  BLACK FRIDAY",
       font=font(SANS_B, 19), fill=(255, 255, 255), anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
import os
print("bytes:", os.path.getsize("entry.png"))
