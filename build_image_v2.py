"""Build the Dec 6 2026 world-news image, v1 (1024x1024 PNG).

Fresh build in the style of the Dec 4/Dec 5 v2 entries: a fully
illustrated lead story, four illustrated news cards, one wide
illustrated bottom story, and a ticker strip. Deterministic: fixed
text, fixed geometry, no network, no timestamps, no randomness.
Run: python3 build_image_v2.py -> entry-v2.png (Pillow only).

Stories verified 2026-12-06 ~07:10 Beijing (23:10 UTC Dec 5):
- Reko Diq mine attack, Balochistan: 8 killed (1 Australian, 2 South
  Africans, 5 Pakistanis), ~30 hostages taken, BLF claimed it (CNN).
- Fort Hood shooter Nidal Hasan executed by firing squad Dec 5, first
  US military execution since 1961 (AP via Vocemundi).
- US F-16 downed near Strait of Hormuz, pilot rescued (Guardian wire).
- Russian drone strike on people at a Christmas tree in Zaporizhzhia,
  8 killed and 59 hurt across Ukraine on Saturday (Guardian).
- Trump names UN ambassador Mike Waltz White House press secretary
  from 1 January 2027.
- Fujian Jikeng Tunnel fire: truck caught fire late Dec 4, 26 dead
  (22 at scene, 4 in hospital), driver detained (CCTV/Xinhua).
- Ticker: Bolton jailed 6 months; Eisenkot coalition deadline Dec 6;
  Gambia votes, Barrow seeks third term.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 24, 38)
NAVY = (18, 35, 63)
NAVY2 = (28, 52, 88)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GOLD_L = (232, 196, 90)
TEAL = (38, 90, 86)
TEAL_L = (214, 232, 228)
GREY = (90, 96, 108)
BODY = (50, 56, 70)
CARD = (255, 252, 246)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += lh
    return y


def pill(draw, x, y, text, fill, fg=(255, 255, 255), size=17):
    fnt = font(SANS_B, size)
    tw = draw.textlength(text, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 22, y + 28], radius=14, fill=fill)
    draw.text((x + 11, y + 4), text, font=fnt, fill=fg)
    return x + tw + 22


def burst(draw, cx, cy, r1, r2, n=14, color=(232, 126, 32)):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=color)


def cloud(draw, x, y, s, color=(220, 226, 235)):
    draw.ellipse([x, y, x + 52 * s, y + 20 * s], fill=color)
    draw.ellipse([x + 14 * s, y - 10 * s, x + 52 * s, y + 14 * s], fill=color)
    draw.ellipse([x + 34 * s, y - 4 * s, x + 66 * s, y + 16 * s], fill=color)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((28, 14), "THE WORLD  •  IN ONE PICTURE", font=font(SANS_B, 20), fill=GOLD_L)
d.text((28, 40), "6 DECEMBER 2026", font=font(SERIF_B, 56), fill=(247, 243, 234))
d.text((28, 96), "Sunday  •  The day's world news, summed up in a single image",
       font=font(SANS, 18), fill=(200, 208, 220))
_rt = "9 STORIES  •  1 DAY"
d.text((996 - d.textlength(_rt, font=font(SANS_B, 20)), 92), _rt,
       font=font(SANS_B, 20), fill=GOLD_L)
d.rectangle([0, 118, W, 124], fill=GOLD)

# ---------- lead: Reko Diq mine attack ----------
d.rounded_rectangle([28, 138, 996, 392], radius=10, fill=NAVY)
d.rounded_rectangle([28, 138, 560, 392], radius=10, fill=NAVY)
d.rectangle([28, 330, 560, 392], fill=NAVY)  # square off the split
pill(d, 48, 156, "PAKISTAN  •  LEAD STORY", RED)
para(d, 48, 196, "Gunmen storm mine, seize ~30 hostages",
     font(SERIF_B, 34), (247, 243, 234), 480, leading=42)
para(d, 48, 294, "Eight killed at Barrick's Reko Diq mine camp — one "
     "Australian, two South Africans, five Pakistanis.",
     font(SANS, 18), (200, 208, 220), 480, leading=24)
pill(d, 48, 352, "MOST HOSTAGES FREED", GOLD, fg=INK, size=16)

# lead illustration: desert mine at dusk, headframe, dust, low sun
d.rectangle([560, 138, 996, 392], fill=(24, 44, 74))
d.ellipse([880, 158, 946, 224], fill=(232, 196, 90))       # low sun
d.ellipse([896, 174, 930, 208], fill=(247, 220, 140))
cloud(d, 600, 168, 1.0, color=(150, 165, 190))
cloud(d, 720, 150, 0.8, color=(150, 165, 190))
# desert ground
d.polygon([(560, 392), (996, 392), (996, 330), (560, 352)], fill=(120, 90, 60))
d.polygon([(560, 392), (996, 392), (996, 362), (560, 376)], fill=(96, 70, 46))
# mine headframe tower
d.rectangle([640, 220, 700, 360], fill=(12, 22, 40))
d.polygon([(640, 220), (700, 220), (682, 180), (658, 180)], fill=(16, 28, 50))
d.line([640, 360, 700, 220], fill=(232, 196, 90), width=3)
d.line([700, 360, 640, 220], fill=(232, 196, 90), width=3)
d.rectangle([664, 196, 676, 208], fill=(232, 196, 90))
# conveyor + truck
d.polygon([(700, 330), (880, 300), (880, 312), (700, 342)], fill=(30, 50, 80))
d.rectangle([820, 312, 900, 348], fill=(201, 162, 39))
d.ellipse([836, 348, 856, 368], fill=(12, 22, 40))
d.ellipse([872, 348, 892, 368], fill=(12, 22, 40))
# dust puffs
d.ellipse([760, 300, 820, 330], fill=(190, 170, 140))
d.ellipse([800, 288, 850, 314], fill=(210, 192, 160))

# ---------- middle cards 2x2 ----------
def card(x, y, w, h, thumb_bg):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, outline=(200, 192, 172), width=2, fill=CARD)
    d.rounded_rectangle([x + 14, y + 14, x + 98, y + 98], radius=8, fill=thumb_bg)
    return x + 112, y + 14


def big_number(x, y, text, color):
    fnt = font(SERIF_B, 34)
    d.text((x - d.textlength(text, font=fnt), y), text, font=fnt, fill=color)


CW, CH, GX, GY = 474, 156, 20, 16
Y0 = 406

# --- USA: Fort Hood execution ---
cx, cy = card(28, Y0, CW, CH, (214, 224, 238))
# US flag in the thumb
for i in range(7):
    d.rectangle([42, 420 + i * 12, 112, 420 + i * 12 + 6],
                fill=(178, 34, 34) if i % 2 == 0 else (255, 255, 255))
d.rectangle([42, 420, 70, 456], fill=(18, 35, 63))
for sx in (48, 56, 64):
    for sy in (428, 440, 450):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
pill(d, cx, cy, "USA", RED, size=15)
big_number(28 + CW - 14, cy - 4, "SINCE 1961", RED)
para(d, cx, cy + 34, "Fort Hood shooter executed", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "Nidal Hasan shot by firing squad — first US military execution since 1961.",
     font(SANS, 16), BODY, 330, leading=21)

# --- Strait of Hormuz: F-16 down ---
cx, cy = card(522, Y0, CW, CH, (214, 224, 238))
# sea + jet + rescue boat
d.rectangle([536, 470, 608, 504], fill=(150, 180, 210))
d.polygon([(548, 452), (600, 440), (596, 452), (560, 458)], fill=(30, 50, 80))
d.polygon([(560, 452), (548, 436), (566, 448)], fill=(30, 50, 80))
d.ellipse([596, 436, 606, 446], fill=(232, 126, 32))
d.polygon([(544, 486), (566, 476), (596, 476), (600, 486)], fill=(178, 34, 34))
d.rectangle([566, 466, 574, 478], fill=(178, 34, 34))
for wy in (480, 492):
    d.arc([536, wy, 608, wy + 12], 0, 180, fill=(120, 150, 180), width=2)
pill(d, cx, cy, "HORMUZ", (120, 60, 20), size=15)
big_number(522 + CW - 14, cy - 4, "PILOT SAFE", (120, 60, 20))
para(d, cx, cy + 34, "US jet downed near Hormuz", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "F-16 goes down in the Strait; pilot rescued as Gulf tensions run high.",
     font(SANS, 16), BODY, 330, leading=21)

# --- Ukraine: Christmas tree strike ---
cx, cy = card(28, Y0 + CH + GY, CW, CH, (233, 228, 216))
# Christmas tree in the thumb
d.polygon([(77, 592), (52, 636), (102, 636)], fill=(38, 90, 60))
d.polygon([(77, 612), (48, 656), (106, 656)], fill=(30, 76, 50))
d.rectangle([72, 656, 82, 668], fill=(120, 80, 40))
for ox, oy in [(66, 622), (86, 634), (72, 646), (90, 620)]:
    d.ellipse([ox, oy, ox + 6, oy + 6], fill=(201, 162, 39))
burst(d, 100, 596, 14, 6, color=(232, 126, 32))
pill(d, cx, cy, "UKRAINE", RED, size=15)
big_number(28 + CW - 14, cy - 4, "8 KILLED", RED)
para(d, cx, cy + 34, "Drones hit Christmas tree crowd", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "Strike in Zaporizhzhia as Russia bombs Ukraine; 8 killed, 59 hurt on Saturday.",
     font(SANS, 16), BODY, 330, leading=21)

# --- Washington: Waltz press secretary ---
cx, cy = card(522, Y0 + CH + GY, CW, CH, (214, 232, 228))
# podium + microphone
d.rectangle([552, 640, 592, 668], fill=(18, 35, 63))
d.rectangle([546, 632, 598, 640], fill=(28, 52, 88))
d.ellipse([562, 606, 582, 626], fill=(232, 196, 90))
d.line([572, 626, 572, 640], fill=(90, 96, 108), width=4)
d.ellipse([590, 616, 600, 626], fill=(90, 96, 108))
d.line([595, 626, 600, 640], fill=(90, 96, 108), width=3)
pill(d, cx, cy, "WASHINGTON", NAVY2, size=15)
big_number(522 + CW - 14, cy - 4, "JAN 1", NAVY2)
para(d, cx, cy + 34, "Waltz named press secretary", font(SERIF_B, 23), INK, 330, leading=27)
para(d, cx, cy + 88, "Trump picks UN ambassador Mike Waltz for the job, starting 1 Jan 2027.",
     font(SANS, 16), BODY, 330, leading=21)

# ---------- bottom wide: Fujian tunnel fire ----------
BY = Y0 + 2 * CH + 2 * GY + 4  # 758
d.rounded_rectangle([28, BY, 996, BY + 158], radius=10, outline=(170, 200, 195), width=2, fill=TEAL_L)
pill(d, 48, BY + 14, "CHINA  •  FUJIAN", TEAL, size=15)
para(d, 48, BY + 50, "Tunnel fire kills 26 in Fujian",
     font(SERIF_B, 28), INK, 580, leading=34)
para(d, 48, BY + 92, "A truck caught fire in the Jikeng Tunnel in Ningde late on "
     "Friday; 22 died at the scene, four more in hospital.",
     font(SANS, 17), BODY, 560, leading=22)
# illustration: tunnel mouth, truck, flames, smoke
d.rectangle([640, BY + 14, 976, BY + 136], fill=(226, 238, 234))
d.pieslice([660, BY + 14, 956, BY + 200], 180, 360, fill=(70, 78, 90))
d.pieslice([680, BY + 34, 936, BY + 200], 180, 360, fill=(30, 36, 48))
d.rectangle([660, BY + 108, 956, BY + 118], fill=(90, 96, 108))
for i in range(6):
    d.rectangle([680 + i * 46, BY + 112, 700 + i * 46, BY + 114], fill=(255, 255, 255))
# truck inside the tunnel mouth
d.rectangle([740, BY + 76, 830, BY + 108], fill=(201, 162, 39))
d.rectangle([830, BY + 84, 862, BY + 108], fill=(178, 34, 34))
d.ellipse([756, BY + 104, 774, BY + 118], fill=(12, 22, 40))
d.ellipse([836, BY + 104, 854, BY + 118], fill=(12, 22, 40))
burst(d, 800, BY + 62, 26, 12, color=(232, 126, 32))
burst(d, 800, BY + 62, 16, 8, color=(240, 190, 60))
d.ellipse([760, BY + 30, 800, BY + 52], fill=(120, 128, 140))
d.ellipse([800, BY + 22, 846, BY + 48], fill=(150, 158, 170))

# ---------- ticker + footer ----------
d.rectangle([0, 928, W, 962], fill=NAVY)
d.text((28, 938), "ALSO:  Bolton jailed 6 months  •  Eisenkot's deadline to form a government  •  Gambia votes",
       font=font(SANS, 16), fill=(220, 226, 235))
d.text((28, 976), "Sources: CNN  •  AP  •  Reuters  •  The Guardian  —  6 Dec 2026",
       font=font(SANS, 15), fill=GREY)

img.save("entry-v2.png", optimize=True)
print("saved entry-v2.png", img.size)
