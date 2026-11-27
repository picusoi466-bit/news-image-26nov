"""Draw the 26 November 2026 world-news image, dense newspaper style (1024x1024 PNG).

Layout: serif masthead, a hero story with a tariff chart, 8 illustrated story
cards, a figures strip, a bright spot, and a numbered list of 21 more stories
-- 30 stories in all.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
NAVY = (11, 31, 58)
RED = (163, 22, 33)
GOLD = (200, 155, 60)
GREY = (107, 107, 107)
CARD = (255, 255, 255)
BORDER = (200, 190, 170)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_one_line(d, text, fnt, max_w):
    """Shorten text at a word boundary so it fits max_w, with an ellipsis."""
    if d.textlength(text, font=fnt) <= max_w:
        return text
    words = text.split()
    while words:
        t = " ".join(words) + "…"
        if d.textlength(t, font=fnt) <= max_w:
            return t
        words.pop()
    return "…"


def draw_icon(d, icon, x, y, s, color, fg=(255, 255, 255)):
    """Draw a pictogram inside a square of side s at (x, y)."""
    if icon == "drone":
        d.rectangle([x + s * .28, y + s * .42, x + s * .72, y + s * .58], fill=fg)
        for cx, cy in ((.18, .28), (.82, .28), (.18, .72), (.82, .72)):
            d.ellipse([x + s * (cx - .09), y + s * (cy - .09), x + s * (cx + .09), y + s * (cy + .09)], fill=GOLD)
        d.ellipse([x + s * .44, y + s * .44, x + s * .56, y + s * .56], fill=fg)
    elif icon == "flame":
        d.polygon([(x + s * .5, y + s * .08), (x + s * .82, y + s * .5), (x + s * .68, y + s * .5),
                   (x + s * .82, y + s * .78), (x + s * .5, y + s * .95), (x + s * .18, y + s * .78),
                   (x + s * .32, y + s * .5)], fill=fg)
        d.ellipse([x + s * .38, y + s * .6, x + s * .62, y + s * .86], fill=color)
    elif icon == "burst":
        import math
        cx, cy = x + s / 2, y + s / 2
        for k in range(12):
            a = k * math.pi / 6
            d.line([cx + 12 * math.cos(a), cy + 12 * math.sin(a),
                    cx + s * .48 * math.cos(a), cy + s * .48 * math.sin(a)], fill=fg, width=4)
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=fg)
    elif icon == "stars":
        import math
        cx, cy = x + s / 2, y + s / 2
        for k in range(8):
            a = k * math.pi / 4 - math.pi / 2
            sx, sy = cx + s * .34 * math.cos(a), cy + s * .34 * math.sin(a)
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=GOLD)
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=fg)
    elif icon == "storm":
        d.ellipse([x + s * .16, y + s * .22, x + s * .56, y + s * .54], fill=fg)
        d.ellipse([x + s * .44, y + s * .14, x + s * .84, y + s * .54], fill=fg)
        d.rectangle([x + s * .2, y + s * .42, x + s * .8, y + s * .54], fill=fg)
        d.polygon([(x + s * .5, y + s * .54), (x + s * .38, y + s * .84), (x + s * .52, y + s * .84),
                   (x + s * .42, y + s * .9), (x + s * .62, y + s * .54)], fill=GOLD)
    elif icon == "ballot":
        d.rectangle([x + s * .24, y + s * .2, x + s * .76, y + s * .82], fill=fg)
        d.rectangle([x + s * .42, y + s * .08, x + s * .58, y + s * .24], fill=fg)
        d.line([x + s * .34, y + s * .58, x + s * .46, y + s * .7], fill=color, width=5)
        d.line([x + s * .46, y + s * .7, x + s * .7, y + s * .38], fill=color, width=5)
    elif icon == "chart":
        d.rectangle([x + s * .16, y + s * .62, x + s * .3, y + s * .86], fill=fg)
        d.rectangle([x + s * .38, y + s * .44, x + s * .52, y + s * .86], fill=fg)
        d.rectangle([x + s * .6, y + s * .26, x + s * .74, y + s * .86], fill=fg)
        d.line([x + s * .12, y + s * .2, x + s * .86, y + s * .1], fill=GOLD, width=5)
    elif icon == "virus":
        import math
        cx, cy = x + s / 2, y + s / 2
        for k in range(8):
            a = k * math.pi / 4
            d.line([cx + s * .3 * math.cos(a), cy + s * .3 * math.sin(a),
                    cx + s * .46 * math.cos(a), cy + s * .46 * math.sin(a)], fill=fg, width=4)
        d.ellipse([cx - s * .28, cy - s * .28, cx + s * .28, cy + s * .28], fill=fg)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.text((24, 18), "T H E   W O R L D   I N   O N E   D A Y", font=font(SANS_B, 15), fill=INK)
d.text((W - 24, 18), "FINAL EDITION  ·  30 STORIES", font=font(SANS_B, 15), fill=RED, anchor="ra")
d.text((W // 2, 38), "Thursday 26 November 2026", font=font(SERIF, 62), fill=INK, anchor="ma")
d.line([24, 118, W - 24, 118], fill=INK, width=4)
d.line([24, 124, W - 24, 124], fill=INK, width=1)
d.text((W // 2, 132), "Tariffs, mines at Hormuz, a parade postponed, a dog show winner — one day, thirty stories.",
       font=font(SERIF_R, 15), fill=GREY, anchor="ma")

# ---------- hero story: US tariffs, with a chart ----------
hy0, hy1 = 162, 306
d.rectangle([24, hy0, 430, hy1], fill=NAVY)
# bar chart (left half only): EU 20%, India 25%, Vietnam 35%, China 40%
bars = [(0.20, (120, 160, 200)), (0.25, (60, 160, 140)), (0.35, (200, 60, 60)), (0.40, (200, 155, 60))]
bx, bw = 40, 46
for i, (h, col) in enumerate(bars):
    x0 = bx + i * 58
    top = hy1 - 18 - h * 220
    d.rectangle([x0, top, x0 + bw, hy1 - 18], fill=col)
d.text((284, hy0 + 14), "40%", font=font(SERIF, 60), fill=GOLD)
d.text((284, hy0 + 80), "TOP RATE PROPOSED", font=font(SANS_B, 11), fill=(255, 255, 255))
d.text((284, hy0 + 100), "EU 20% · INDIA 25%", font=font(SANS, 11), fill=(200, 200, 200))
d.ellipse([448, hy0 + 2, 470, hy0 + 24], fill=RED)
d.text((459, hy0 + 4), "1", font=font(SANS_B, 14), fill=(255, 255, 255), anchor="ma")
d.text((486, hy0 + 2), "UNITED STATES  ·  TRADE", font=font(SANS_B, 13), fill=RED)
for i, line in enumerate(wrap(d, "US unveils new tariffs on China, the EU and 14 partners", font(SERIF, 29), 514)):
    d.text((486, hy0 + 30 + i * 34), line, font=font(SERIF, 29), fill=INK)
for i, line in enumerate(wrap(d, "Headline rates of 20 to 40 percent are proposed on manufactured goods; nothing takes effect before a public hearing on 25 January.",
                              font(SANS, 15), 514)):
    d.text((486, hy0 + 106 + i * 20), line, font=font(SANS, 15), fill=GREY)

# ---------- 8 story cards ----------
cards = [
    ("UKRAINE  ·  WAR", (200, 110, 20), "Russian missiles hit Kyiv mall",
     "7 wounded, 113 drones overnight; Zelensky warns a new mass strike is coming.", "burst"),
    ("EGYPT  ·  DISASTER", (178, 34, 34), "Cairo tanker fire kills 31",
     "Ring Road crash, 27 vehicles charred, driver arrested.", "flame"),
    ("MIDDLE EAST  ·  SEA", (30, 90, 160), "Tankers hit by mines in Hormuz",
     "Two tankers explode near Khasab; 2m barrels aboard.", "burst"),
    ("KUWAIT  ·  DRONE STRIKE", (30, 60, 140), "Drone strike kills 2 Italians",
     "Iran denies it; Italy confirms the deaths.", "drone"),
    ("SAUDI ARABIA  ·  ENERGY", (190, 60, 20), "Houthi strike hits Jazan refinery",
     "Projectile kills one Nepali worker; coalition hits back.", "flame"),
    ("EUROPE  ·  POLITICS", (20, 120, 110), "EU leaders clash over budget",
     "No 2028–2034 deal; €45bn Ukraine loan at stake.", "stars"),
    ("UNITED STATES  ·  WEATHER", (30, 90, 160), "Storm postpones Macy's parade",
     "First delay in 100-year history, moved to Saturday 28 Nov.", "storm"),
    ("WORLD  ·  CLIMATE", (20, 140, 120), "Earth passes 2°C for 6 days",
     "First time on record, scientists say.", "virus"),
]
cw, ch, gap = 238, 196, 8
for idx, (kicker, color, head, detail, icon) in enumerate(cards):
    row, col = divmod(idx, 4)
    x0 = 24 + col * (cw + gap)
    y0 = 318 + row * (ch + gap)
    d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD, outline=BORDER)
    d.rectangle([x0, y0, x0 + cw, y0 + 62], fill=color)
    draw_icon(d, icon, x0 + cw // 2 - 30, y0 + 2, 58, color)
    d.ellipse([x0 + 8, y0 + 70, x0 + 28, y0 + 90], fill=RED)
    d.text((x0 + 18, y0 + 72), str(idx + 2), font=font(SANS_B, 13), fill=(255, 255, 255), anchor="ma")
    d.text((x0 + 34, y0 + 72), kicker, font=font(SANS_B, 10), fill=RED)
    for i, line in enumerate(wrap(d, head, font(SERIF, 17), cw - 16)[:2]):
        d.text((x0 + 8, y0 + 96 + i * 21), line, font=font(SERIF, 17), fill=INK)
    for i, line in enumerate(wrap(d, detail, font(SANS, 12), cw - 16)[:3]):
        d.text((x0 + 8, y0 + 140 + i * 16), line, font=font(SANS, 12), fill=GREY)

# ---------- figures strip ----------
fy0, fy1 = 730, 786
d.rectangle([24, fy0, W - 24, fy1], fill=NAVY)
d.text((36, fy0 + 20), "THE DAY\nIN FIGURES", font=font(SANS_B, 12), fill=GOLD)
figs = [("40%", "top proposed US tariff rate"), ("113", "drones fired at Ukraine"),
        ("31", "killed in Cairo tanker fire"), ("900,000", "without power in the US")]
for i, (num, label) in enumerate(figs):
    x = 200 + i * 200
    d.text((x, fy0 + 8), num, font=font(SERIF, 26), fill=(255, 255, 255))
    d.text((x, fy0 + 38), label, font=font(SANS, 11), fill=(200, 200, 200))

# ---------- bottom: bright spot + also list ----------
by = 800
d.text((24, by), "BRIGHT SPOT OF THE DAY", font=font(SANS_B, 12), fill=RED)
d.line([24, by + 20, 320, by + 20], fill=RED, width=2)
for i, line in enumerate(wrap(d, "Rocker wins the Dog Show", font(SERIF, 20), 296)):
    d.text((24, by + 30 + i * 24), line, font=font(SERIF, 20), fill=INK)
for i, line in enumerate(wrap(d, "A coonhound named Rocker takes the National Dog Show on Thanksgiving Day.",
                              font(SANS, 13), 296)):
    d.text((24, by + 84 + i * 18), line, font=font(SANS, 13), fill=GREY)
d.text((24, by + 150), "Every story was reported on 25–26 November 2026;\ndisputed claims are attributed to their source.",
       font=font(SANS, 11), fill=GREY)
d.text((24, by + 190), "Sources: BBC · Reuters · AP · AFP · ESA · FT · ONS ·\nnational outlets. Poster drawn in code; no photos.",
       font=font(SANS, 11), fill=GREY)

d.text((344, by), "ALSO ON THURSDAY 26 NOVEMBER  —  21 MORE STORIES", font=font(SANS_B, 12), fill=INK)
d.line([344, by + 20, W - 24, by + 20], fill=INK, width=2)
also = [
    "Guinea-Bissau delays elections to 2028",
    "NATO deploys AWACS over Poland",
    "Kurdish protests erupt in Iraq",
    "Qatar and Egypt discuss Gaza ceasefire",
    "Depardieu to face trial for 2018 rape",
    "Israel threatens to displace 1m in Gaza",
    "Diesel tanker sinks near Ibiza, 1 dead",
    "Myanmar defies ICJ genocide ruling",
    "Kenya court halts US-backed Ebola facility",
    "Ukraine drone attack kills 5 in Zaporizhia",
    "Blast at Bangkok oil depot injures 7",
    "UK-EU treaty texts due with 10-year clause",
    "Indonesia gold mine flood kills 13",
    "Iraq jails 8 French IS members for life",
    "Brazil and China denounce US tariffs",
    "UK sanctions Houthis over Saudi attacks",
    "Kim: widen deployment of tactical nukes",
    "Ukraine damaged 5 aircraft at Russian base",
    "Puerto Rico court cancels Luma contract",
    "ISIL suicide attack kills 2 in Hasakah",
    "Spain heads to snap vote on Sunday",
]
col_w = 322
for i, item in enumerate(also):
    col, r = divmod(i, 11)
    x = 344 + col * col_w
    y = by + 30 + r * 17
    d.text((x, y), f"{10 + i}.", font=font(SANS_B, 11), fill=RED)
    d.text((x + 26, y), fit_one_line(d, item, font(SANS, 11), col_w - 30), font=font(SANS, 11), fill=INK)

img.save("/home/hatch/workspace/makefun-bounty/newsimg/entry.png")
print("saved, size:", img.size)
print("bytes:", os.path.getsize("/home/hatch/workspace/makefun-bounty/newsimg/entry.png"))
