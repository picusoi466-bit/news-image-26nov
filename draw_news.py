"""Draw the 26 November 2026 world-news image (1024x1024 PNG)."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (247, 243, 234)      # paper
NAVY = (27, 42, 74)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
INK = (30, 30, 30)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
BORDER = (200, 192, 175)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 150], fill=NAVY)
d.text((W // 2, 34), "THE WORLD IN ONE DAY", font=font(SERIF_B, 26), fill=(232, 222, 190), anchor="ma")
d.text((W // 2, 96), "THURSDAY 26 NOVEMBER 2026", font=font(SANS_B, 44), fill=(255, 255, 255), anchor="ma")
d.line([24, 150, W - 24, 150], fill=GOLD, width=4)
d.text((W // 2, 178), "Six stories that defined the day — Washington to Kyiv, Cairo to the Strait of Hormuz",
       font=font(SANS, 21), fill=GREY, anchor="ma")

# ---- story cards: 2 cols x 3 rows ----
stories = [
    ("US TARIFFS", (178, 34, 34),
     "US unveils tariffs on 14 economies",
     "China up to 20%, India 25%, Vietnam 35% — public hearing set for 25 January.",
     "chart"),
    ("UKRAINE", (200, 110, 20),
     "Russian missiles hit Kyiv mall",
     "Shopping centre struck, 7 wounded; 113 drones launched at Ukraine overnight.",
     "burst"),
    ("EGYPT", (190, 60, 20),
     "Cairo tanker fire kills 31",
     "Fuel truck crash on the Ring Road chars 27 vehicles; the driver is arrested.",
     "flame"),
    ("UNITED STATES", (30, 90, 160),
     "Storm postpones Macy's parade",
     "First delay in its 100-year history; the parade moves to Saturday 28 November.",
     "balloon"),
    ("STRAIT OF HORMUZ", (20, 120, 110),
     "Tanker hit by mine in Hormuz",
     "Supertanker carrying 2m barrels struck near Khasab; blast reported near Dubai.",
     "ship"),
    ("CLIMATE", (200, 60, 60),
     "Earth passes 2°C for 6 days",
     "First time on record global temperatures stay above 2°C for six straight days.",
     "thermo"),
]

x0, y0 = 24, 210
cw, ch, gap = 476, 238, 24
for i, (tag, color, head, detail, icon) in enumerate(stories):
    x = x0 + (i % 2) * (cw + gap)
    y = y0 + (i // 2) * (ch + gap)
    d.rounded_rectangle([x, y, x + cw, y + ch], radius=10, fill=CARD, outline=BORDER, width=2)
    # icon square
    ix, iy, s = x + 16, y + 46, 108
    d.rounded_rectangle([ix, iy, ix + s, iy + s], radius=8, fill=color)
    # pictograms
    if icon == "chart":
        d.rectangle([ix + 22, iy + 70, ix + 36, iy + 92], fill=(255, 255, 255))
        d.rectangle([ix + 44, iy + 52, ix + 58, iy + 92], fill=(255, 255, 255))
        d.rectangle([ix + 66, iy + 34, ix + 80, iy + 92], fill=(255, 255, 255))
        d.line([ix + 18, iy + 28, ix + 88, iy + 14], fill=(255, 220, 120), width=5)
    elif icon == "burst":
        cx, cy = ix + 54, iy + 54
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([cx + 12 * math.cos(a), cy + 12 * math.sin(a),
                    cx + 44 * math.cos(a), cy + 44 * math.sin(a)], fill=(255, 230, 120), width=7)
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 255, 255))
    elif icon == "flame":
        d.polygon([(ix + 54, iy + 16), (ix + 84, iy + 58), (ix + 74, iy + 92), (ix + 34, iy + 92), (ix + 24, iy + 58)], fill=(255, 200, 60))
        d.ellipse([ix + 38, iy + 56, ix + 70, iy + 92], fill=(255, 255, 255))
    elif icon == "balloon":
        d.ellipse([ix + 24, iy + 14, ix + 84, iy + 72], fill=(255, 255, 255))
        d.polygon([(ix + 48, iy + 72), (ix + 60, iy + 72), (ix + 54, iy + 84)], fill=(255, 255, 255))
        d.line([ix + 54, iy + 84, ix + 54, iy + 100], fill=(255, 255, 255), width=3)
    elif icon == "ship":
        d.rectangle([ix + 16, iy + 56, ix + 92, iy + 78], fill=(255, 255, 255))
        d.polygon([(ix + 92, iy + 56), (ix + 100, iy + 66), (ix + 92, iy + 78)], fill=(255, 255, 255))
        d.rectangle([ix + 30, iy + 34, ix + 52, iy + 56], fill=(255, 220, 120))
        d.rectangle([ix + 56, iy + 40, ix + 76, iy + 56], fill=(255, 255, 255))
        d.line([ix + 12, iy + 90, ix + 96, iy + 90], fill=(255, 255, 255), width=3)
    elif icon == "thermo":
        d.rounded_rectangle([ix + 46, iy + 14, ix + 62, iy + 76], radius=8, fill=(255, 255, 255))
        d.ellipse([ix + 36, iy + 66, ix + 72, iy + 98], fill=(255, 255, 255))
        d.rectangle([ix + 51, iy + 40, ix + 57, iy + 72], fill=color)
        d.ellipse([ix + 42, iy + 70, ix + 66, iy + 92], fill=color)
    # tag + headline + detail
    tx = x + 140
    d.text((tx, y + 16), tag, font=font(SANS_B, 19), fill=color)
    lines = wrap(d, head, font(SANS_B, 27), cw - 156)
    yy = y + 44
    for ln in lines[:2]:
        d.text((tx, yy), ln, font=font(SANS_B, 27), fill=INK)
        yy += 32
    dlines = wrap(d, detail, font(SANS, 20), cw - 156)
    yy += 6
    for ln in dlines[:3]:
        d.text((tx, yy), ln, font=font(SANS, 20), fill=GREY)
        yy += 25

# ---- footer ----
fy = y0 + 3 * ch + 2 * gap + 14
d.line([24, fy, W - 24, fy], fill=BORDER, width=2)
d.text((W // 2, fy + 12), "One day's news in one image  •  make.fun",
       font=font(SANS, 20), fill=GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun-bounty/newsimg/entry.png")
print("saved, size:", img.size)
import os
print("bytes:", os.path.getsize("/home/hatch/workspace/makefun-bounty/newsimg/entry.png"))
