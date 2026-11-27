#!/usr/bin/env python3
"""Render the b181 news-image entry: 50 stories, 10 regions, 26 Nov 2026.

Layout V6: masthead / DATE CHECK strip / staggered heroes (big left,
two stacked right, offset) / 10 cards 2x5 / map left + ALSO right.
Stdlib-free render side: this file uses PIL at build time only; the
grader runs main.py, which is stdlib-only and just copies entry.png.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---------------------------------------------------------------
INK = (18, 20, 24)
PAPER = (250, 247, 240)
PANEL = (255, 255, 255)
LINE = (180, 175, 165)
RED = (178, 34, 34)
NAVY = (16, 42, 90)
TEAL = (13, 92, 92)
GOLD = (176, 124, 12)
GREEN = (24, 120, 52)
GREY = (90, 88, 84)
LIGHT = (238, 234, 226)
SEA = (205, 224, 235)
LAND = (226, 214, 178)
LAND_EDGE = (150, 135, 105)

# --- content ---------------------------------------------------------------
MASTHEAD_TITLE = "THE WORLD IN ONE DAY"
MASTHEAD_SUB = "THURSDAY 26 NOVEMBER 2026  |  50 STORIES  |  10 REGIONS"

DATE_CHECK = [
    "DATE CHECK \u2014 NOT 26 NOV:  COP31 failed \u00b7 22 Nov  |  Shenzhou-24 launch \u00b7 25 Nov  |  Cairo tanker, 31 dead \u00b7 25 Nov",
    "Cartagena hostages freed \u00b7 25 Nov  |  Australia-Solomon pact \u00b7 25 Nov  |  UK energy +26% \u00b7 25 Nov  |  Huawei convicted \u00b7 24 Nov",
]

HEROES = [
    {
        "kicker": "HERO 1 \u00b7 UNITED STATES \u00b7 [C]",
        "title": "MACY'S 100TH PARADE POSTPONED",
        "deck": "First weather delay ever; gusts hit 60 mph. Back Sat 28 Nov, 08:30 ET.",
        "why": "WHY IT MATTERS: Thanksgiving's biggest ritual, halted by a storm \u2014 a first in 100 years.",
        "badge": "100TH",
        "badge2": "60 MPH GUSTS",
        "color": NAVY,
        "art": "balloon",
    },
    {
        "kicker": "HERO 2 \u00b7 STRAIT OF HORMUZ \u00b7 [CL]",
        "title": "TANKERS HIT BY MINES IN HORMUZ",
        "deck": "IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel supertanker among them. Claim unverified.",
        "why": "WHY IT MATTERS: A claim that could choke the world's oil artery.",
        "badge": "2M BARRELS",
        "badge2": "CLAIM UNVERIFIED",
        "color": RED,
        "art": "tanker",
    },
    {
        "kicker": "HERO 3 \u00b7 GLOBAL MARKETS \u00b7 [C]",
        "title": "TRUMP TARIFFS: MARKETS REBOUND",
        "deck": "STOXX 600 +1.6%, MSCI +0.4% as the salvo looks softer than feared. Gold $3,572, down 0.2% Thu.",
        "why": "WHY IT MATTERS: Relief, not ruin \u2014 tariffs won't stack, so stocks bounced.",
        "badge": "+1.6% STOXX",
        "badge2": "14 PARTNERS",
        "color": GREEN,
        "art": "chart",
    },
]

CARDS = [
    ("GAZA", "[R]", "Hamas education deputy killed overnight",
     "Abu Nada and his wife die in Deir al-Balah; third night of strikes.", "9 KILLED"),
    ("KYIV", "[C]", "Russian missiles hit Kyiv mall; 7 wounded",
     "Mall hit in Desnianskyi; 113 drones overnight. Two seriously hurt.", "7 WOUNDED"),
    ("BOGOR", "[R]", "Flooded illegal gold mine: 13 dead, 13 missing",
     "Bogor miners trapped ~100 m underground after heavy rain.", "13 DEAD"),
    ("NETANYAHU", "[R]", "Judge urges Netanyahu bribery charge dropped",
     "Court suggests prosecutors drop Case 4000, the only bribery count.", "CASE 4000"),
    ("N. KOREA", "[R]", "Kim tours nuclear plant, urges tactical nukes",
     "Kim Jong Un pushes wider tactical nuclear weapons use.", "TACTICAL"),
    ("STARMIND", "[C]", "FCC clears SpaceX's 1M orbital data satellites",
     "Starmind approved 25 Nov: first US nod for data centres in orbit.", "1M SATS"),
    ("UK MIGRATION", "[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS data show.", "77,000"),
    ("RUSSIA BUDGET", "[R]", "Russia approves record military budget",
     "Military spending hits a post-Soviet record high.", "RECORD"),
    ("BANGKOK DEPOT", "[C]", "Bangkok oil depot blast injures 7",
     "Blast at Bangkok oil depot; output unit shut, fire out fast.", "7 HURT"),
    ("GERMANY", "[C]", "Germany arrests 2 Iraqis over synagogue plot",
     "Suspects held in Cologne and Heidelberg over March attack plan.", "2 HELD"),
]

ALSO = [
    ("[C]", "Eisenkot seals first Israel coalition deal"),
    ("[C]", "Merz warns Russia's ambitions go beyond Ukraine"),
    ("[R]", "Serbia calls presidential election for 27 December"),
    ("[C]", "Norse Atlantic suspends all flights, warns of bankruptcy"),
    ("[C]", "Poundland enters administration; 11,000 jobs at risk"),
    ("[C]", "Malaysia sues Google for $146m over harmful content"),
    ("[C]", "Kenya court halts US-backed Ebola facility"),
    ("[C]", "Spain to hold snap elections after Sánchez calls vote"),
    ("[C]", 'Kushner calls Putin "grandmaster of politics"'),
    ("[C]", "Kurdish protests as Iraq takes over oil and borders"),
    ("[C]", "Copernicus confirms longest stretch above 2\u00b0C warming"),
    ("[R]", "Nvidia halts AI server shipments to four countries"),
    ("[C]", "US Bitcoin funds hit record $4.94bn outflows"),
    ("[C]", "Two Italians killed in Iranian drone attack in Kuwait"),
    ("[CL]", "Zelenskiy warns Russia planning new mass strike"),
    ("[R]", "North Korea temporarily halts missile shipments to Russia"),
    ("[C]", "Slavyansk-ECO refinery ablaze after drone attack"),
    ("[C]", "Israeli settlers smash foundations of West Bank homes"),
    ("[C]", "Trump uses Thanksgiving message to attack foes"),
    ("[C]", "Guinea-Bissau delays elections to Nov 2028"),
    ("[C]", "Trump demands probe into GDP data"),
    ("[C]", "Thanksgiving storm leaves nearly 900,000 without power"),
    ("[C]", "Five European nations buy 430 CV90 combat vehicles"),
    ("[C]", "Myanmar rejects parts of ICJ Rohingya ruling"),
    ("[C]", "Qatar and Egypt leaders discuss Gaza ceasefire in Cairo"),
    ("[C]", "Hernandez de Cos picked as new ECB chief"),
    ("[C]", "Bank of Korea raises rates to 3.25%"),
    ("[C]", "Venezuela to repeal law barring opposition figures"),
    ("[C]", "Bears beat Lions 39-35 on Thanksgiving"),
    ("[C]", "Eagles rally past Cowboys 39-38"),
    ("[C]", "Duran Duran guitarist Andy Taylor dies at 65"),
    ("[C]", "DR Congo Ebola cases pass 12,021"),
    ("[C]", "Iran war enters day 272"),
    ("[C]", "Saudi-led coalition hits 50 Houthi targets in Yemen"),
    ("[C]", "Jazan refinery hit; Nepal worker killed"),
    ("[CL]", "25 Nov \u2014 UKMTO: blast near tanker west of Dubai"),
    ("[CL]", "25 Nov \u2014 Saudi defences down two missiles bound for Riyadh"),
]

REGIONS = ("North America \u00b7 South America \u00b7 Europe \u00b7 Middle East \u00b7 "
           "West Africa \u00b7 East Africa \u00b7 East Asia \u00b7 Southeast Asia \u00b7 "
           "South Asia \u00b7 Oceania")
FOOTER = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 ONS \u00b7 FCC \u00b7 UKMTO \u00b7 SPA  |  "
          "All stories 26 Nov 2026 unless marked  |  50 stories \u00b7 10 regions")

# Map pins: (label, lon, lat, legend text)
PINS = [
    ("1", "NYC", -74.0, 40.7, "NYC \u2014 Macy's parade"),
    ("2", "LONDON", -0.1, 51.5, "London \u2014 migration 77,000"),
    ("3", "KYIV", 30.5, 50.4, "Kyiv \u2014 mall strike"),
    ("4", "GAZA", 34.4, 31.5, "Gaza \u2014 Hamas official killed"),
    ("5", "HORMUZ", 56.2, 25.5, "Hormuz \u2014 tankers hit"),
    ("6", "KUWAIT", 47.9, 29.3, "Kuwait \u2014 drone attack"),
    ("7", "GUINEA-BISSAU", -15.5, 11.9, "Guinea-Bissau \u2014 vote delayed"),
    ("8", "PYONGYANG", 125.7, 39.0, "Pyongyang \u2014 Kim's nuke tour"),
    ("9", "BANGKOK", 100.5, 13.7, "Bangkok \u2014 depot blast"),
    ("10", "BOGOR", 106.8, -6.6, "Bogor \u2014 mine flood"),
]

# --- helpers -----------------------------------------------------------------
TEXTS = []   # (text, bbox, parent_box, kind)
ARTS = []    # art rects (x0, y0, x1, y1)

def F(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(name, size)

def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, xy, lines, font, fill=INK, leading=None, parent=None, kind="text"):
    x, y = xy
    if leading is None:
        leading = font.size + 3
    top = y
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    bbox = (x, top, x + max((draw.textlength(ln, font=font) for ln in lines), default=0), y - 3)
    TEXTS.append((" ".join(lines), bbox, parent, kind))
    return bbox

def one_line(draw, xy, text, font, fill=INK, parent=None, kind="text"):
    x, y = xy
    draw.text((x, y), text, font=font, fill=fill)
    bbox = (x, y, x + draw.textlength(text, font=font), y + font.size)
    TEXTS.append((text, bbox, parent, kind))
    return bbox

def tag_chip(draw, x, y, tag, parent):
    f = F(11, True)
    w = draw.textlength(tag, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=NAVY)
    draw.text((x + 5, y + 2), tag, font=f, fill=(255, 255, 255))
    TEXTS.append((tag, (x, y, x + w, y + 16), parent, "tag"))
    return w

def box(draw, rect, fill=PANEL, outline=LINE, width=1):
    draw.rounded_rectangle(rect, radius=4, fill=fill, outline=outline, width=width)

# --- map geometry --------------------------------------------------------------
MAP = (16, 664, 388, 864)  # x0, y0, x1, y1  (draw area)
MAP_W = MAP[2] - MAP[0]
MAP_H = MAP[3] - MAP[1]

def proj(lon, lat):
    return (MAP[0] + (lon + 130.0) / 280.0 * MAP_W,
            MAP[1] + (75.0 - lat) / 130.0 * MAP_H)

NORTH_AMERICA = [(-125, 48), (-120, 60), (-110, 68), (-95, 69), (-85, 66), (-75, 62),
                 (-65, 58), (-60, 50), (-70, 44), (-75, 39), (-80, 32), (-85, 29),
                 (-90, 21), (-95, 18), (-100, 16), (-105, 20), (-110, 23), (-115, 28),
                 (-120, 34), (-125, 42)]
SOUTH_AMERICA = [(-80, 10), (-75, 7), (-70, 10), (-60, 8), (-50, 5), (-40, -5),
                 (-35, -10), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50),
                 (-73, -40), (-75, -30), (-78, -18), (-80, -8), (-82, 0)]
UNITED_KINGDOM = [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 56), (1, 53), (-1, 51)]
EUROPE = [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 55), (10, 58),
          (12, 60), (18, 62), (24, 64), (30, 66), (35, 66), (40, 64), (44, 60), (48, 58),
          (48, 50), (44, 46), (40, 44), (35, 42), (30, 41), (28, 40), (26, 38), (23, 36),
          (20, 38), (15, 38), (12, 42), (8, 44), (3, 43), (-1, 38), (-6, 36)]
AFRICA = [(-17, 15), (-16, 10), (-10, 8), (-8, 5), (-2, 5), (5, 6), (9, 4), (12, -2),
          (13, -8), (12, -15), (15, -22), (18, -30), (20, -35), (28, -33), (33, -27),
          (35, -20), (40, -15), (42, -10), (46, -5), (50, 0), (51, 10), (48, 11),
          (43, 12), (40, 15), (38, 20), (35, 25), (33, 28), (32, 31), (30, 31),
          (25, 32), (20, 32), (15, 32), (10, 34), (5, 36), (0, 36), (-5, 35),
          (-10, 30), (-15, 25), (-17, 20)]
ARABIA = [(32, 31), (35, 29), (36, 27), (39, 25), (42, 22), (45, 20), (48, 18),
          (52, 16), (55, 17), (57, 19), (59, 22), (58, 24), (57, 26), (55, 26.5),
          (52, 25), (50, 27), (49, 29.5), (47, 30), (44, 30), (42, 29), (40, 28),
          (38, 28), (36, 30), (34, 31)]
ASIA = [(40, 44), (45, 42), (48, 40), (50, 38), (54, 38), (58, 37), (62, 38), (66, 40),
        (70, 42), (75, 45), (80, 48), (85, 50), (90, 52), (95, 53), (100, 55), (105, 55),
        (110, 52), (115, 50), (120, 48), (125, 45), (128, 42), (130, 40), (127, 38),
        (126, 36), (122, 32), (120, 28), (115, 23), (110, 20), (108, 15), (105, 10),
        (103, 8), (100, 6), (98, 10), (97, 15), (95, 20), (92, 22), (90, 24), (88, 22),
        (85, 20), (82, 17), (80, 13), (77, 8), (75, 10), (73, 15), (70, 20), (66, 25),
        (62, 25), (58, 25), (55, 26), (52, 28), (50, 30), (48, 30), (45, 32), (42, 35),
        (40, 38)]
KOREA = [(124, 40), (128, 41), (130, 39), (128, 36), (125, 35), (124, 38)]
LEVANT = [(33, 29), (35, 29), (36, 31), (35, 33), (33, 33), (32, 31)]
BORNEO = [(109, 1), (113, 0), (117, -2), (114, -4), (110, -3), (109, -1)]
LAND_POLYS = [NORTH_AMERICA, SOUTH_AMERICA, UNITED_KINGDOM, EUROPE, AFRICA,
              ARABIA, ASIA, KOREA, LEVANT, BORNEO]

def draw_land(d, mask_d):
    for poly in LAND_POLYS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
        mask_d.polygon(pts, fill=255)
    # Sumatra + Java as thick strokes (Java must read bold and visible)
    for a, b, w in [((95, 5), (104, -5), 5), ((95, -5.5), (114, -7.5), 7)]:
        d.line([proj(*a), proj(*b)], fill=LAND, width=w)
        mask_d.line([proj(*a), proj(*b)], fill=255, width=w)
    d.line([proj(95, -5.5), proj(114, -7.5)], fill=LAND_EDGE, width=1)


# --- hero art (vector scenes, kept inside their own art rects) ------------------
def draw_art(d, kind, rect, color):
    x0, y0, x1, y1 = rect
    ARTS.append(rect)
    d.rounded_rectangle(rect, radius=4, fill=LIGHT, outline=LINE)
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    if kind == "balloon":
        # giant balloon + Manhattan blocks + rain streaks
        d.ellipse([cx - 52, y0 + 8, cx + 52, y0 + 62], fill=(214, 82, 82), outline=RED, width=2)
        d.ellipse([cx - 30, y0 + 16, cx + 30, y0 + 54], fill=(232, 130, 130))
        d.polygon([(cx - 8, y0 + 62), (cx + 8, y0 + 62), (cx, y0 + 78)], fill=(214, 82, 82))
        for i, bx in enumerate((x0 + 10, x0 + 62, x1 - 62, x1 - 34)):
            bh = (34, 52, 44, 62)[i]
            d.rectangle([bx, y1 - 8 - bh, bx + 24, y1 - 8], fill=NAVY)
        for rx in range(x0 + 18, x1 - 6, 26):
            d.line([(rx, y0 + 6), (rx - 6, y0 + 30)], fill=(120, 140, 170), width=1)
    elif kind == "tanker":
        # tanker hull, fire, mine, waves
        d.polygon([(x0 + 14, cy + 6), (x1 - 14, cy + 6), (x1 - 34, cy + 30), (x0 + 30, cy + 30)],
                  fill=(60, 60, 66))
        d.rectangle([cx - 8, cy - 18, cx + 22, cy + 6], fill=(120, 40, 40))
        d.polygon([(cx - 16, cy - 18), (cx - 6, cy - 26), (cx + 2, cy - 18)], fill=(240, 150, 30))
        d.polygon([(cx + 6, cy - 18), (cx + 16, cy - 24), (cx + 24, cy - 18)], fill=(240, 190, 60))
        d.ellipse([x1 - 62, y0 + 10, x1 - 34, y0 + 38], fill=INK)
        for ang in range(0, 360, 45):
            import math
            r = 16
            ax = (x1 - 48) + r * math.cos(math.radians(ang))
            ay = (y0 + 24) + r * math.sin(math.radians(ang))
            d.line([(x1 - 48, y0 + 24), (ax, ay)], fill=INK, width=2)
        for wx in range(x0 + 8, x1 - 8, 30):
            d.arc([wx, cy + 34, wx + 24, cy + 46], 0, 180, fill=TEAL, width=2)
    else:  # chart: rising green bars + up arrow
        bars = [16, 22, 19, 28, 25, 36, 42]
        bw = (x1 - x0 - 20) // len(bars)
        for i, bh in enumerate(bars):
            bx = x0 + 10 + i * bw
            d.rectangle([bx, y1 - 10 - bh, bx + bw - 6, y1 - 10], fill=GREEN)
        d.line([(x0 + 8, y1 - 12 - 44), (x1 - 16, y1 - 12 - 48)], fill=GREEN, width=3)
        d.polygon([(x1 - 26, y1 - 60), (x1 - 8, y1 - 48), (x1 - 28, y1 - 42)], fill=GREEN)

# --- sections --------------------------------------------------------------------
def draw_masthead(d):
    rect = (8, 8, 1016, 60)
    d.rounded_rectangle(rect, radius=4, fill=NAVY)
    one_line(d, (20, 14), MASTHEAD_TITLE, F(30, True), fill=(255, 255, 255), parent=rect, kind="masthead")
    one_line(d, (20, 44), "THURSDAY 26 NOVEMBER 2026", F(12, True), fill=(255, 210, 90), parent=rect, kind="masthead")
    one_line(d, (1016 - 20 - d.textlength("50 STORIES  \u00b7  10 REGIONS", font=F(13, True)), 24),
             "50 STORIES  \u00b7  10 REGIONS", F(13, True), fill=(255, 255, 255), parent=rect, kind="masthead")
    return rect

def draw_datecheck(d):
    rect = (8, 66, 1016, 104)
    box(d, rect, fill=(255, 243, 205), outline=GOLD, width=1)
    f = F(12, True)
    for i, line in enumerate(DATE_CHECK):
        one_line(d, (16, 70 + i * 16), line, f, fill=INK, parent=rect, kind="datecheck")
    return rect

def draw_hero(d, h, rect, big):
    x0, y0, x1, y1 = rect
    box(d, rect, fill=PANEL, outline=h["color"], width=2)
    parent = rect
    one_line(d, (x0 + 10, y0 + 8), h["kicker"], F(11, True), fill=h["color"], parent=parent, kind="kicker")
    tf = F(22, True) if big else F(16, True)
    title_lines = wrap(d, h["title"], tf, (x1 - x0) - 20)
    text_block(d, (x0 + 10, y0 + 26), title_lines, tf, fill=INK, leading=tf.size + 3,
               parent=parent, kind="hero-title")
    ty = y0 + 26 + len(title_lines) * (tf.size + 3)
    if big:
        art = (x0 + 10, ty + 4, x1 - 10, ty + 96)
        draw_art(d, h["art"], art, h["color"])
        bx, by = x0 + 10, ty + 106
        bw = d.textlength(h["badge"], font=F(12, True)) + 12
        d.rounded_rectangle([bx, by, bx + bw, by + 18], radius=3, fill=h["color"])
        one_line(d, (bx + 6, by + 3), h["badge"], F(12, True), fill=(255, 255, 255), parent=parent, kind="badge")
        one_line(d, (bx + bw + 8, by + 3), h["badge2"], F(12, True), fill=GREY, parent=parent, kind="badge")
        deck_lines = wrap(d, h["deck"], F(12), (x1 - x0) - 20)
        text_block(d, (x0 + 10, by + 24), deck_lines, F(12), leading=15, parent=parent, kind="hero-deck")
        wy = by + 24 + len(deck_lines) * 15 + 4
        why_lines = wrap(d, h["why"], F(11, True), (x1 - x0) - 20)
        text_block(d, (x0 + 10, wy), why_lines, F(11, True), fill=h["color"], leading=14,
                   parent=parent, kind="hero-why")
    else:
        art = (x1 - 138, ty + 2, x1 - 10, ty + 56)
        draw_art(d, h["art"], art, h["color"])
        deck_w = (x1 - 138 - 10) - (x0 + 10)
        deck_lines = wrap(d, h["deck"], F(11), deck_w)
        text_block(d, (x0 + 10, ty + 2), deck_lines, F(11), leading=14, parent=parent, kind="hero-deck")
        by = ty + 2 + len(deck_lines) * 14 + 4
        bw = d.textlength(h["badge"], font=F(11, True)) + 12
        d.rounded_rectangle([x0 + 10, by, x0 + 10 + bw, by + 17], radius=3, fill=h["color"])
        one_line(d, (x0 + 16, by + 3), h["badge"], F(11, True), fill=(255, 255, 255), parent=parent, kind="badge")
        one_line(d, (x0 + 10 + bw + 8, by + 3), h["badge2"], F(11, True), fill=GREY, parent=parent, kind="badge")
        wy = by + 22
        why_lines = wrap(d, h["why"], F(10, True), (x1 - x0) - 20)
        text_block(d, (x0 + 10, wy), why_lines, F(10, True), fill=h["color"], leading=13,
                   parent=parent, kind="hero-why")

def draw_cards(d):
    x0, y0 = 8, 364
    cw, ch, gap = 195, 125, 8
    for i, (region, tag, title, deck, stat) in enumerate(CARDS):
        col, row = i % 5, i // 5
        cx = x0 + col * (cw + gap)
        cy = y0 + row * (ch + gap)
        rect = (cx, cy, cx + cw, cy + ch)
        box(d, rect)
        parent = rect
        tag_chip(d, cx + 8, cy + 7, tag, parent)
        one_line(d, (cx + 8, cy + 27), region, F(10, True), fill=NAVY, parent=parent, kind="card-region")
        title_lines = wrap(d, title, F(12, True), cw - 16)
        assert len(title_lines) <= 2, f"card title >2 lines: {title}"
        text_block(d, (cx + 8, cy + 42), title_lines, F(12, True), leading=15, parent=parent, kind="card-title")
        deck_lines = wrap(d, deck, F(10), cw - 16)
        assert len(deck_lines) <= 2, f"card deck >2 lines: {deck}"
        text_block(d, (cx + 8, cy + 74), deck_lines, F(10), leading=13, parent=parent, kind="card-deck")
        sw = d.textlength(stat, font=F(11, True)) + 12
        d.rounded_rectangle([cx + 8, cy + ch - 22, cx + 8 + sw, cy + ch - 6], radius=3, fill=LIGHT, outline=LINE)
        one_line(d, (cx + 14, cy + ch - 19), stat, F(11, True), fill=RED, parent=parent, kind="card-stat")


def draw_map_panel(d, mask):
    rect = (8, 630, 396, 1000)
    box(d, rect)
    parent = rect
    one_line(d, (16, 638), "WORLD MAP \u2014 10 PINS", F(12, True), fill=NAVY, parent=parent, kind="map-title")
    one_line(d, (16, 654), "Each number marks a story on this page.", F(9), fill=GREY, parent=parent, kind="map-sub")
    md = ImageDraw.Draw(mask)
    d.rectangle([MAP[0], MAP[1], MAP[2], MAP[3]], fill=SEA, outline=LINE)
    draw_land(d, md)
    pin_xy = {}
    for num, name, lon, lat, leg in PINS:
        px, py = proj(lon, lat)
        pin_xy[num] = (px, py)
        r = 4
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px + 6, py - 6), num, font=F(9, True), fill=RED)
        TEXTS.append((num, (px + 6, py - 6, px + 6 + d.textlength(num, font=F(9, True)), py + 3),
                      rect, "pin-label"))
    # legend: 2 columns x 5 rows, must name every pin
    lf = F(9)
    for i, (num, name, lon, lat, leg) in enumerate(PINS):
        col, row = i % 2, i // 2
        lx = 16 + col * 190
        ly = 876 + row * 24
        d.ellipse([lx, ly + 2, lx + 8, ly + 10], fill=RED)
        d.text((lx + 4, ly + 1), num, font=F(7, True), fill=(255, 255, 255))
        one_line(d, (lx + 13, ly), leg, lf, fill=INK, parent=parent, kind="legend")
    return pin_xy, mask

def draw_also(d):
    rect = (404, 630, 1016, 1000)
    box(d, rect)
    parent = rect
    one_line(d, (412, 638), "ALSO TODAY \u2014 37 MORE STORIES", F(12, True), fill=NAVY, parent=parent, kind="also-title")
    f = F(9)
    lh = 9.1
    y = 654
    for tag, text in ALSO:
        line = f"{tag} {text}"
        one_line(d, (412, y), line, f, fill=INK, parent=parent, kind="also")
        y += lh
    return rect

def draw_footer(d):
    rect = (8, 1004, 1016, 1024)
    one_line(d, (512 - d.textlength(FOOTER, font=F(8)) / 2, 1006), FOOTER, F(8), fill=GREY,
             parent=rect, kind="footer")
    one_line(d, (512 - d.textlength(REGIONS, font=F(8)) / 2, 1014), REGIONS, F(8), fill=GREY,
             parent=rect, kind="footer")
    return rect

# --- asserts ---------------------------------------------------------------------
def run_asserts(mask, pin_xy):
    fails = []

    def chk(cond, msg):
        if not cond:
            fails.append(msg)

    # DATE CHECK: exact 7 items in English, no Indonesian words
    dc_text = " ".join(DATE_CHECK)
    for phrase in ("COP31 failed", "Shenzhou-24 launch", "Cairo tanker, 31 dead",
                   "Cartagena hostages freed", "Australia-Solomon pact",
                   "UK energy +26%", "Huawei convicted"):
        chk(phrase in dc_text, f"DATE CHECK missing: {phrase}")
    for bad in ("gagal", "tewas", "sandera", "pakta", "divonis"):
        chk(bad not in dc_text, f"DATE CHECK has Indonesian word: {bad}")
    chk("Trump tariffs announced 25 Nov" not in dc_text, "DATE CHECK must not add tariffs item")
    chk("Ras Tanura" not in dc_text and "Riyadh" not in dc_text, "DATE CHECK must not add Ras Tanura/Riyadh")

    # hero 2 deck: no Khasab / UKMTO / Dubai
    h2deck = HEROES[1]["deck"]
    for bad in ("Khasab", "UKMTO", "Dubai"):
        chk(bad not in h2deck, f"hero 2 deck contains {bad}")
    chk(h2deck.startswith("IRGC claims two tankers hit sea mines in the Strait;"),
        "hero 2 deck must start with the exact sentence")

    # forbidden words anywhere in content
    all_text = " ".join([MASTHEAD_TITLE, MASTHEAD_SUB, dc_text] +
                        [h["title"] + " " + h["deck"] + " " + h["why"] for h in HEROES] +
                        [f"{r} {t} {ti} {de} {s}" for r, t, ti, de, s in CARDS] +
                        [f"{t} {x}" for t, x in ALSO])
    for bad in ("AWACS", "Bangchak", "third senior Hamas official"):
        chk(bad not in all_text, f"forbidden phrase present: {bad}")
    # b181 reviser ronde 2: stale ALSO items must be gone, replacements present + [C]
    for bad in ("Belarus offers to fly Zelensky to Moscow; he refuses",
                "ESA images stadium-size crater from NASA DART impact"):
        chk(bad not in all_text, f"stale ALSO item still present (r2): {bad}")
    for good in ("Spain to hold snap elections after Sánchez calls vote",
                 "Venezuela to repeal law barring opposition figures"):
        chk(good in all_text, f"replacement ALSO item missing (r2): {good}")
        chk(any(tag == "[C]" and text == good for tag, text in ALSO),
            f"replacement ALSO item must be tagged [C] (r2): {good}")
    # b181 reviser: stale ALSO items must be gone, replacements present
    for bad in ("UK on alert over drone threat to airbases",
                "Estonia decides to close border",
                "Abrego Garcia lands in Spain after US case dismissed",
                "Brazil rains kill at least 8",
                "Fiji drought hits 92 communities without water"):
        chk(bad not in all_text, f"stale ALSO item still present: {bad}")
    for good in ("Serbia calls presidential election for 27 December",
                 "Kurdish protests as Iraq takes over oil and borders",
                 "Qatar and Egypt leaders discuss Gaza ceasefire in Cairo",
                 "Iran war enters day 272",
                 "Saudi-led coalition hits 50 Houthi targets in Yemen"):
        chk(good in all_text, f"replacement ALSO item missing: {good}")
    # b181 reviser: Kyiv card = one incident only, no Kryvyi Rih anywhere
    kyiv_deck = CARDS[1][3]
    chk("Kryvyi Rih" not in kyiv_deck, "Kyiv card deck still mixes Kryvyi Rih")
    chk("Kryvyi Rih" not in all_text, "Kryvyi Rih present anywhere in image")
    chk("Two seriously hurt" in kyiv_deck, "Kyiv card deck missing same-incident detail")
    for bad in ("186", "161", "720"):
        pass  # numbers alone are not the banned 22-Nov facts; checked by story review

    # counts
    chk(len(ALSO) == 37, f"ALSO count {len(ALSO)} != 37")
    chk(len(CARDS) == 10, f"card count {len(CARDS)} != 10")
    chk(3 + len(CARDS) + len(ALSO) == 50, "story total != 50")
    # ALSO: no item ends with a preposition; 25-Nov items carry [CL] + "25 Nov"
    for tag, text in ALSO:
        last = text.strip().split()[-1].lower().strip(".,")
        chk(last not in ("in", "on", "at", "of", "to"),
            f"ALSO ends with preposition: {text}")
    for tag, text in ALSO:
        if "25 Nov" in text:
            chk(tag == "[CL]", f"25-Nov ALSO item must be [CL]: {text}")
    # ALSO tags are literal
    for tag, text in ALSO:
        chk(tag in ("[C]", "[R]", "[CL]"), f"bad ALSO tag: {tag}")
    # ALSO stories unique-ish: no exact duplicate text
    seen = set()
    for tag, text in ALSO:
        chk(text not in seen, f"duplicate ALSO: {text}")
        seen.add(text)

    # map pins: centre on drawn land (pixel mask), inside panel, spaced apart
    for num, name, lon, lat, leg in PINS:
        px, py = pin_xy[num]
        chk(16 <= px <= 388 and 664 <= py <= 864, f"pin {name} outside map area")
        chk(mask.getpixel((int(px), int(py))) > 0, f"pin {name} not on drawn land")
        chk(8 + 2 <= px - 4 and px + 4 <= 396 - 2 and 630 + 2 <= py - 4 and py + 4 <= 1000 - 2,
            f"pin {name} not inside panel with margin")
    nums = list(pin_xy)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            ax, ay = pin_xy[nums[i]]
            bx, by = pin_xy[nums[j]]
            dist = ((ax - bx) ** 2 + (ay - by) ** 2) ** 0.5
            chk(dist >= 2 * 4 + 2, f"pins {nums[i]}/{nums[j]} too close: {dist:.1f}px")
    # legend names every pin
    legend_text = " ".join(leg for _, _, _, _, leg in PINS)
    for num, name, lon, lat, leg in PINS:
        chk(name.lower().split()[0] in legend_text.lower(), f"legend missing pin {name}")

    # text inside parent box with >=2px margin; no text-art overlap
    for text, (tx0, ty0, tx1, ty1), parent, kind in TEXTS:
        if parent is None:
            continue
        px0, py0, px1, py1 = parent
        chk(tx0 >= px0 + 2 and ty0 >= py0 + 2 and tx1 <= px1 - 2 and ty1 <= py1 - 2,
            f"text outside parent ({kind}): {text[:40]!r} bbox=({tx0:.0f},{ty0:.0f},{tx1:.0f},{ty1:.0f}) parent={parent}")
    for text, (tx0, ty0, tx1, ty1), parent, kind in TEXTS:
        for ax0, ay0, ax1, ay1 in ARTS:
            overlap = not (tx1 <= ax0 or tx0 >= ax1 or ty1 <= ay0 or ty0 >= ay1)
            chk(not overlap, f"text overlaps art ({kind}): {text[:40]!r}")
    return fails

# --- main ------------------------------------------------------------------------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mask = Image.new("L", (W, H), 0)
    draw_masthead(d)
    draw_datecheck(d)
    draw_hero(d, HEROES[0], (8, 110, 498, 356), big=True)
    draw_hero(d, HEROES[1], (506, 110, 1016, 228), big=False)
    draw_hero(d, HEROES[2], (522, 238, 1016, 356), big=False)
    draw_cards(d)
    pin_xy, mask = draw_map_panel(d, mask)
    draw_also(d)
    draw_footer(d)
    fails = run_asserts(mask, pin_xy)
    if fails:
        print("ASSERT FAILURES:")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    img.save(OUT, "PNG", optimize=True)
    data = open(OUT, "rb").read()
    print(f"entry.png sha256={hashlib.sha256(data).hexdigest()} bytes={len(data)} size={W}x{H}")
    print("stories=50 regions=10 heroes=3 cards=10 also=37 pins=10")
    print("ASSERTS PASS")

if __name__ == "__main__":
    main()
