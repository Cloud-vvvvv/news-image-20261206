#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024).

Deterministic, no network. Run: python3 build_image_v2.py
Writes entry-v2.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry-v2.png")
W, H = 1024, 1024

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill, leading=None):
    """Draw wrapped paragraph, return y after last line."""
    x, y = xy
    lh = leading or int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)
INK = (26, 26, 28)
MUTED = (96, 90, 82)
RULE = (26, 26, 28)
RED = (178, 34, 34)
TEAL = (13, 110, 110)
AMBER = (196, 120, 20)
NAVY = (28, 52, 96)
LEAD_BG = (232, 222, 198)
CARD_BG = (255, 255, 255)
BOTTOM_BG = (24, 38, 60)
TICKER_BG = (26, 26, 28)


def draw_lead_art(draw, box):
    """Desert mine camp at dusk: mountains, mine headframe, sun, tents."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(238, 205, 150))
    # sun
    draw.ellipse([x1 - 110, y0 + 18, x1 - 46, y0 + 82], fill=(226, 122, 44))
    # mountains
    draw.polygon([(x0, y1), (x0 + 90, y0 + 70), (x0 + 190, y1)], fill=(150, 104, 62))
    draw.polygon([(x0 + 130, y1), (x0 + 250, y0 + 40), (x0 + 380, y1)], fill=(120, 80, 48))
    draw.polygon([(x0 + 250, y0 + 40), (x0 + 278, y0 + 62), (x0 + 222, y0 + 62)], fill=(247, 243, 234))
    # ground
    draw.rectangle([x0, y1 - 52, x1, y1], fill=(176, 128, 74))
    # mine headframe
    hx, hy = x0 + 60, y1 - 52
    draw.line([(hx, hy), (hx + 26, hy - 88)], fill=(60, 40, 24), width=6)
    draw.line([(hx + 52, hy), (hx + 26, hy - 88)], fill=(60, 40, 24), width=6)
    draw.line([(hx + 6, hy - 30), (hx + 46, hy - 30)], fill=(60, 40, 24), width=4)
    draw.rectangle([hx + 18, hy - 100, hx + 34, hy - 86], fill=(60, 40, 24))
    # camp tents
    for tx in (x0 + 150, x0 + 220, x0 + 290):
        draw.polygon([(tx, y1 - 52), (tx + 28, y1 - 84), (tx + 56, y1 - 52)], fill=(96, 64, 40))
        draw.rectangle([tx + 24, y1 - 52, tx + 32, y1 - 36], fill=(60, 40, 24))
    # warning beacon
    draw.ellipse([x1 - 34, y1 - 74, x1 - 18, y1 - 58], fill=RED)


def draw_forthood_art(draw, box):
    """Dawn sky, flag pole, low sun."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(214, 196, 168))
    draw.ellipse([x0 + 22, y0 + 14, x0 + 78, y0 + 70], fill=(226, 122, 44))
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(96, 84, 70))
    draw.line([(x0 + 150, y0 + 10), (x0 + 150, y1 - 26)], fill=(60, 56, 50), width=5)
    draw.polygon([(x0 + 150, y0 + 12), (x0 + 210, y0 + 26), (x0 + 150, y0 + 40)], fill=(178, 34, 34))
    draw.polygon([(x0 + 150, y0 + 40), (x0 + 196, y0 + 50), (x0 + 150, y0 + 60)], fill=(247, 243, 234))


def draw_hormuz_art(draw, box):
    """Sea, rescue boat, parachute over the strait."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(158, 198, 220))
    draw.rectangle([x0, y1 - 46, x1, y1], fill=(28, 80, 130))
    draw.arc([x0 + 20, y0 + 4, x0 + 120, y0 + 48], 180, 360, fill=(255, 255, 255), width=6)
    draw.line([(x0 + 46, y0 + 26), (x0 + 70, y0 + 52)], fill=(255, 255, 255), width=3)
    draw.line([(x0 + 94, y0 + 26), (x0 + 70, y0 + 52)], fill=(255, 255, 255), width=3)
    draw.ellipse([x0 + 62, y0 + 50, x0 + 78, y0 + 62], fill=(178, 34, 34))
    # uncrewed rescue boat
    draw.polygon([(x0 + 150, y1 - 46), (x0 + 250, y1 - 46), (x0 + 236, y1 - 18), (x0 + 164, y1 - 18)],
                 fill=(240, 240, 240))
    draw.rectangle([x0 + 186, y1 - 34, x0 + 214, y1 - 18], fill=(178, 34, 34))
    draw.line([(x0 + 150, y1 - 30), (x0 + 250, y1 - 30)], fill=(28, 52, 96), width=2)


def draw_zaporizhzhia_art(draw, box):
    """Night square, lit Christmas tree, snow."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(30, 42, 68))
    for sx, sy in [(x0 + 24, y0 + 18), (x0 + 90, y0 + 40), (x0 + 200, y0 + 14),
                   (x0 + 260, y0 + 44), (x0 + 150, y0 + 8), (x0 + 300, y0 + 30)]:
        draw.ellipse([sx, sy, sx + 4, sy + 4], fill=(255, 255, 255))
    cx = (x0 + x1) // 2
    draw.polygon([(cx, y0 + 12), (cx - 52, y1 - 30), (cx + 52, y1 - 30)], fill=(20, 110, 70))
    draw.polygon([(cx, y0 + 34), (cx - 40, y1 - 30), (cx + 40, y1 - 30)], fill=(28, 130, 84))
    for lx, ly in [(cx - 18, y0 + 40), (cx + 14, y0 + 56), (cx - 6, y0 + 72), (cx + 24, y0 + 84)]:
        draw.ellipse([lx, ly, lx + 8, ly + 8], fill=(255, 214, 80))
    draw.rectangle([cx - 10, y1 - 30, cx + 10, y1 - 12], fill=(96, 64, 40))


def draw_waltz_art(draw, box):
    """White House colonnade and podium."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(226, 222, 210))
    draw.rectangle([x0, y0 + 18, x1, y0 + 34], fill=(255, 255, 255))
    for px in (x0 + 36, x0 + 116, x0 + 196, x0 + 276):
        draw.rectangle([px, y0 + 34, px + 16, y1 - 24], fill=(255, 255, 255))
    draw.rectangle([x0, y1 - 24, x1, y1], fill=(180, 174, 160))
    draw.rectangle([x0 + 130, y1 - 66, x0 + 210, y1 - 24], fill=(28, 52, 96))
    draw.rectangle([x0 + 150, y0 + 4, x0 + 190, y0 + 16], fill=(178, 34, 34))


def draw_tunnel_art(draw, box):
    """Tunnel mouth, smoke, headlights in the dark."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(18, 22, 30))
    draw.pieslice([x0 + 30, y0 + 10, x1 - 30, y1 + 40], 180, 360, fill=(70, 74, 84))
    draw.pieslice([x0 + 62, y0 + 44, x1 - 62, y1 + 40], 180, 360, fill=(8, 8, 12))
    for gx in range(x0 + 40, x1 - 40, 34):
        draw.ellipse([gx, y0 + 22, gx + 10, y0 + 32], fill=(255, 214, 80))
    draw.ellipse([x0 + 120, y0 + 30, x0 + 170, y0 + 66], fill=(140, 140, 148))
    draw.ellipse([x0 + 150, y0 + 52, x0 + 210, y0 + 96], fill=(110, 110, 118))
    draw.ellipse([x0 + 90, y1 - 34, x0 + 106, y1 - 18], fill=(255, 240, 180))
    draw.ellipse([x0 + 130, y1 - 34, x0 + 146, y1 - 18], fill=(255, 240, 180))


def card(draw, box, kicker, kicker_color, art_fn, headline, body, head_size=23):
    x0, y0, x1, y1 = box
    rounded(draw, box, 14, fill=CARD_BG, outline=(210, 204, 190), width=1)
    art_h = 64
    art = (x0 + 10, y0 + 10, x1 - 10, y0 + 10 + art_h)
    art_fn(draw, art)
    draw.rectangle([art[0], art[1], art[2], art[3]], outline=(200, 194, 180), width=1)
    ty = y0 + 10 + art_h + 10
    draw.text((x0 + 14, ty), kicker, font=font(SANS_B, 13), fill=kicker_color)
    ty += 20
    ty = para(draw, (x0 + 14, ty), headline, font(SERIF, head_size),
              x1 - x0 - 28, INK, leading=head_size + 4)
    ty += 2
    # body capped at two lines so it can never spill past the card box
    lines = wrap(draw, body, font(SANS, 13), x1 - x0 - 28)[:2]
    for line in lines:
        draw.text((x0 + 14, ty), line, font=font(SANS, 13), fill=MUTED)
        ty += 17


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin

    # ---- masthead
    d.text((m, 18), "THE WORLD IN ONE PAGE", font=font(SERIF, 44), fill=INK)
    d.text((m, 70), "SUNDAY 6 DECEMBER 2026  •  NINE STORIES, ONE FRONT PAGE",
           font=font(SANS_B, 15), fill=MUTED)
    d.text((W - m - 118, 26), "★ MAKE.FUN", font=font(SANS_B, 16), fill=RED)
    d.line([(m, 100), (W - m, 100)], fill=RULE, width=3)

    # ---- lead story
    lead = (m, 114, W - m, 428)
    rounded(d, lead, 16, fill=LEAD_BG, outline=(200, 188, 160), width=1)
    art = (lead[0] + 14, lead[1] + 14, lead[0] + 430, lead[3] - 14)
    draw_lead_art(d, art)
    d.rectangle([art[0], art[1], art[2], art[3]], outline=(180, 166, 136), width=1)
    tx = lead[0] + 448
    tw = lead[2] - tx - 16
    d.text((tx, lead[1] + 16), "PAKISTAN  •  LEAD", font=font(SANS_B, 15), fill=RED)
    y = para(d, (tx, lead[1] + 42), "Gunmen storm Reko Diq mine camp",
             font(SERIF, 40), tw, INK, leading=44)
    y = para(d, (tx, y + 8),
             "Attackers seize about 30 hostages at the Barrick gold-and-copper camp "
             "in Balochistan. Eight hostages are executed before security forces "
             "retake the site and kill all seven gunmen.",
             font(SANS, 17), tw, (58, 54, 48), leading=23)
    y += 14
    d.line([(tx, y), (lead[2] - 16, y)], fill=(200, 188, 160), width=1)
    y += 12
    # number stacked above its label so the row can never overlap
    for num, lab in (("30", "HOSTAGES SEIZED"), ("8", "EXECUTED"),
                     ("7", "ATTACKERS KILLED")):
        d.text((tx, y), num, font=font(SERIF, 34), fill=RED)
        d.text((tx, y + 40), lab, font=font(SANS_B, 12), fill=INK)
        tx += 168

    # ---- four cards, 2 x 2
    gx, gy = 12, 10
    cw = (W - 2 * m - gx) // 2
    ch = 172
    cy = 442
    cards = [
        ("FORT HOOD  •  USA", RED, draw_forthood_art,
         "Hasan executed by firing squad",
         "Nidal Hasan is put to death for the 2009 Fort Hood shooting — the first "
         "US military execution since 1961."),
        ("STRAIT OF HORMUZ", TEAL, draw_hormuz_art,
         "F-16 down, pilot rescued",
         "A US fighter jet goes down near the strait. Its pilot is picked up "
         "alive by an uncrewed American drone boat."),
        ("UKRAINE", NAVY, draw_zaporizhzhia_art,
         "Drone hits Christmas tree crowd",
         "A Russian drone strike on a Christmas tree gathering in Zaporizhzhia "
         "is among 12 killed across Ukraine on Saturday."),
        ("WASHINGTON", AMBER, draw_waltz_art,
         "Waltz named press secretary",
         "Trump appoints Mike Waltz as White House press secretary, taking "
         "the podium from 1 January 2027."),
    ]
    for i, (kick, col, art_fn, head, body) in enumerate(cards):
        cx = m + (i % 2) * (cw + gx)
        cyy = cy + (i // 2) * (ch + gy)
        card(d, (cx, cyy, cx + cw, cyy + ch), kick, col, art_fn, head, body)

    # ---- bottom wide story
    bot = (m, 808, W - m, 928)
    rounded(d, bot, 16, fill=BOTTOM_BG)
    art = (bot[0] + 14, bot[1] + 14, bot[0] + 300, bot[3] - 14)
    draw_tunnel_art(d, art)
    tx = bot[0] + 330
    d.text((tx, bot[1] + 16), "CHINA  •  FUJIAN", font=font(SANS_B, 14), fill=(255, 214, 80))
    para(d, (tx, bot[1] + 40), "Tunnel fire kills 26 in Fujian",
         font(SERIF, 30), bot[2] - tx - 16, (255, 255, 255), leading=34)
    para(d, (tx, bot[1] + 84),
         "A fire in the Jikeng Tunnel traps drivers and passengers. Rescue teams "
         "work through the night as the death toll reaches 26.",
         font(SANS, 15), bot[2] - tx - 16, (210, 212, 220), leading=20)

    # ---- ticker
    tick = (m, 940, W - m, 988)
    rounded(d, tick, 10, fill=TICKER_BG)
    d.text((tick[0] + 16, tick[1] + 13), "TICKER",
           font=font(SANS_B, 15), fill=(255, 214, 80))
    d.text((tick[0] + 104, tick[1] + 13),
           "BOLTON SENTENCED TO 6 MONTHS PRISON   •   EISENKOT COALITION DEADLINE   •   GAMBIA VOTES",
           font=font(SANS_B, 14), fill=(240, 240, 240))

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
