#!/usr/bin/env python3
"""Draw the news-image-20261206 entry: 'The World in One Page' — Sunday 6 Dec 2026.

Dense-30 format: 31 unique stories (30 geographic + 1 markets card) across
9 real geographic regions, 12 cards (3 hero + 9 grid) + 19 ALSO ON rows.
Every story on this page happened, or was first reported, on 6 Dec 2026 (UTC).
Equity markets were CLOSED on Sunday: market figures are Friday 4 Dec closes,
labelled as such; BTC is a time-stamped 6 Dec snapshot, never a close.

Deterministic: fixed data, fixed fonts (DejaVu), fixed layout, no network,
no timestamps. Run: python3 draw.py  ->  writes entry.png (1024x1024, <=1 MiB).
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

# ---------------------------------------------------------------- palette
PAPER = (248, 244, 233)
INK = (26, 26, 26)
MUTED = (90, 86, 76)
RULE = (196, 188, 168)
CARD_BG = (255, 255, 255)
CARD_LINE = (210, 204, 188)
RED = (185, 28, 28)
RED_BG = (254, 226, 226)
DATE_BG = (254, 242, 242)
DATE_LINE = (185, 28, 28)

REGION_COLORS = {
    "NORTH AMERICA": (29, 78, 216),
    "EUROPE": (124, 58, 237),
    "RUSSIA-UKRAINE": (185, 28, 28),
    "AFRICA": (180, 83, 9),
    "MIDDLE EAST": (15, 118, 110),
    "SOUTH ASIA": (190, 24, 93),
    "EAST & SE ASIA": (21, 128, 61),
    "OCEANIA": (3, 105, 161),
    "LATIN AMERICA": (161, 98, 7),
    "MARKETS": (17, 24, 39),
}

TAG_COLORS = {
    "OFFICIAL": (30, 64, 175),
    "CONFIRMED": (21, 128, 61),
    "REPORTED": (146, 64, 14),
    "CLAIM": (157, 23, 77),
}

# ---------------------------------------------------------------- data
# (num, region, tag, headline, body, source, time-UTC-or-note)
HEROES = [
    (1, "MIDDLE EAST", "CONFIRMED", "HAMAS MILITARY CHIEF KILLED",
     "Gaza strike kills Hamas military chief Sobaih; 6 killed, 8 wounded.",
     "AP", "03:00 UTC"),
    (2, "NORTH AMERICA", "REPORTED", "SCHUMER TO RETIRE IN 2028",
     "Schumer, 76, tells NYT he won't seek a 6th term; in Congress since 1981.",
     "Reuters", "10:09 UTC"),
    (3, "RUSSIA-UKRAINE", "REPORTED", "127 DRONES OVER UKRAINE",
     "127 drones overnight; 117 downed by 07:30. 24 hurt in Zaporizhzhia.",
     "Ukraine Air Force", "07:30 UTC"),
]

GRID = [
    (4, "EAST & SE ASIA", "REPORTED", "BOJ TO HIKE TO 1.5%",
     "BOJ to lift its rate to 1.5% from 1.25% on 17-18 Dec.",
     "Reuters", "17-18 Dec meeting"),
    (5, "SOUTH ASIA", "REPORTED", "REKO DIQ SUSPENDED",
     "Barrick halts Reko Diq work; 8 hostages killed, 19 freed.",
     "AP", "08:53 UTC"),
    (6, "OCEANIA", "REPORTED", "BONDI: 15,000 REMEMBER",
     "15,000 mark the Hanukkah attack's 1st anniversary at Bondi.",
     "BBC", "1st anniversary"),
    (7, "MARKETS", "REPORTED", "BITCOIN REBOUNDS",
     "BTC ~$45,978, 13:52 UTC snapshot; +9.4% vs Sat close.",
     "Finnhub / Binance", "13:52 UTC snapshot"),
    (8, "EAST & SE ASIA", "REPORTED", "MH370 SEARCH RESUMES",
     "Search for the missing plane resumes after 12+ years.",
     "Reuters", "Families, Sun"),
    (9, "AFRICA", "REPORTED", "EBOLA WORKERS KILLED",
     "Two Ebola-supply workers killed in an armed attack in DR Congo.",
     "Reuters", "WHO, Sun"),
    (10, "NORTH AMERICA", "CONFIRMED", "GEORGIA BEATS TEXAS 34-17",
     "No. 1 Georgia tops No. 5 Texas; third straight SEC title.",
     "AP", "02:41 UTC"),
    (11, "EUROPE", "REPORTED", "KLAEBO'S 115TH WIN",
     "Klaebo wins Trondheim skiathlon; a record 115th World Cup win.",
     "Reuters", "12:30 UTC"),
    (12, "MIDDLE EAST", "REPORTED", "FREED AFTER 18 YEARS",
     "Cornelius and Ridley freed after 18 years in a Dubai prison.",
     "BBC", "07:34 UTC"),
]

# (num, region, tag, one-line text, source)
ALSO_ON = [
    (13, "OCEANIA", "REPORTED", "Shark kills surfer, Narooma - reported Sun", "BBC"),
    (14, "OCEANIA", "REPORTED", "Niemann wins Australian Open in playoff", "BBC"),
    (15, "MIDDLE EAST", "REPORTED", "Aleppo to get 500 MW from Turkish grid", "Reuters"),
    (16, "EUROPE", "REPORTED", "Jennifer Hudson wows Vatican concert", "AP"),
    (17, "EUROPE", "REPORTED", "Floods injure 5+ in Portugal's Azores", "Al Jazeera"),
    (18, "MIDDLE EAST", "REPORTED", "Eisenkot deadline to oust Netanyahu", "AP"),
    (19, "MIDDLE EAST", "REPORTED", "Hezbollah campaign to defend existence", "BBC"),
    (20, "EUROPE", "REPORTED", "Greece tax site offline after cyber-attack", "BBC"),
    (21, "EUROPE", "REPORTED", "Gukesh-Sindarov Game 10 under way", "Chess.com"),
    (22, "EUROPE", "CONFIRMED", "Genoa 2-2 Torino; Pellegri scores late", "Reports"),
    (23, "AFRICA", "REPORTED", "Heavy fighting in Baidoa, Somalia", "Reuters"),
    (24, "EUROPE", "REPORTED", "Pope Leo condemns attacks on Ukrainians", "Reuters"),
    (25, "MIDDLE EAST", "REPORTED", "Abu Dhabi to host F1 through 2040", "Reuters"),
    (26, "EAST & SE ASIA", "REPORTED", "China expels Japan boat near Senkaku", "Reuters"),
    (27, "MIDDLE EAST", "CLAIM", "IRGC: five tankers ablaze in Hormuz", "IRGC"),
    (28, "SOUTH ASIA", "REPORTED", "SpiceJet posts $76m loss; audit flags", "Reuters"),
    (29, "LATIN AMERICA", "REPORTED", "Milei takes Mercosur presidency", "MercoPress"),
    (30, "LATIN AMERICA", "REPORTED", "Floods kill 3 in Ecuador's San Vicente", "Rio Times"),
    (31, "RUSSIA-UKRAINE", "REPORTED", "Zelenskyy: Kyiv short of missiles", "Newsmax"),
]

MARKETS_L1 = ("FRIDAY'S CLOSE - 4 DEC:  S&P 500 7,297.07 -1.47%  -  "
              "Nasdaq 24,186.78 -2.37%  -  Dow 50,760.79 -0.77%")
MARKETS_L2 = ("FTSE 100 10,976.26 +0.46% (record)  -  DAX 25,917.05 +0.40%  -  "
              "Nikkei 225 59,944.73 -2.70%  -  Gold $3,795")
MARKETS_L3 = ("Brent $91.63  -  WTI $83.15  -  "
              "BTC ~$45,978 (13:52 UTC Sun snapshot, NOT a close)")

NUMBERS = ("THE DAY IN NUMBERS:  127 drones  -  117 downed  -  "
           "15,000 at Bondi  -  115 Klaebo wins  -  500 MW Aleppo  -  "
           "34-17 Georgia")
TIMELINE = ("THE DAY IN UTC:  03:00 Gaza strike  -  07:30 117 drones downed  -  "
            "08:53 Reko Diq halted  -  10:09 Schumer retires  -  "
            "13:52 BTC ~$45,978")

DATE_CHECK = ("DATE CHECK - NOT 6 DECEMBER:  NZ recounts (5 Dec)  -  Canada 3-1 "
              "Jamaica (5 Dec)  -  MI6: 600,000 Russians killed (5 Dec)  -  "
              "Hasan executed (5 Dec)  -  Reko Diq attack (4 Dec)  -  Fujairah "
              "tanker attacks (4-5 Dec)  -  Jikeng tunnel fire, 26 dead (5 Dec)  -  "
              "BTC below $42k (4 Dec)  -  F-16 crash near Hormuz (4 Dec)  -  "
              "Gukesh-Sindarov Game 9 draw (4 Dec)")

FOOTER = ("HOW SURE:  OFFICIAL = authority confirms  -  CONFIRMED = verified by "
          "sources  -  REPORTED = as reported  -  CLAIM = unverified claim")

# ---------------------------------------------------------------- dot-matrix world map
# Grid 96 cols (lon -180..180) x 40 rows (lat 85..-55). Land spans per row.
LAND = {
    0: [(24, 27), (52, 54), (75, 78)],
    1: [(22, 28), (51, 55), (73, 79)],
    2: [(16, 30), (32, 41), (50, 56), (62, 65), (71, 80)],
    3: [(11, 30), (33, 41), (55, 58), (61, 66), (70, 83)],
    4: [(4, 30), (34, 41), (49, 51), (60, 86)],
    5: [(3, 32), (42, 44), (48, 57), (59, 88)],
    6: [(3, 34), (42, 44), (48, 58), (59, 90)],
    7: [(4, 36), (47, 59), (60, 92)],
    8: [(5, 38), (46, 49), (50, 59), (60, 93)],
    9: [(7, 40), (46, 49), (50, 60), (61, 94)],
    10: [(9, 42), (46, 48), (49, 61), (62, 95)],
    11: [(11, 44), (48, 62), (63, 95)],
    12: [(13, 44), (45, 49), (50, 53), (54, 56), (57, 62), (63, 92), (84, 86)],
    13: [(14, 44), (45, 49), (50, 53), (54, 56), (57, 63), (64, 90), (84, 87)],
    14: [(15, 44), (45, 48), (56, 64), (65, 88), (84, 86)],
    15: [(17, 43), (44, 51), (56, 63), (64, 86), (84, 86)],
    16: [(18, 42), (44, 52), (55, 61), (63, 84)],
    17: [(19, 40), (43, 55), (57, 61), (63, 82)],
    18: [(20, 38), (43, 56), (58, 61), (64, 80)],
    19: [(21, 36), (43, 57), (65, 78)],
    20: [(23, 34), (44, 58), (67, 76)],
    21: [(24, 37), (44, 58), (69, 76), (82, 84)],
    22: [(27, 37), (45, 58), (70, 74), (82, 85)],
    23: [(28, 38), (46, 57), (70, 73), (82, 85)],
    24: [(28, 38), (47, 56), (71, 72), (82, 84)],
    25: [(29, 38), (47, 55), (72, 73)],
    26: [(29, 37), (48, 55), (72, 74)],
    27: [(30, 37), (48, 54), (73, 74), (78, 83)],
    28: [(30, 36), (49, 53), (77, 86)],
    29: [(31, 36), (49, 52), (77, 88)],
    30: [(31, 35), (49, 52), (77, 88)],
    31: [(32, 35), (49, 51), (77, 87)],
    32: [(32, 35), (78, 86)],
    33: [(32, 34), (78, 87), (93, 94)],
    34: [(32, 34), (79, 88), (93, 95)],
    35: [(32, 33), (80, 82), (93, 94)],
    36: [(32, 33)],
    37: [(32, 33)],
    38: [(32, 33)],
    39: [(32, 33)],
}

# Card number -> (lon, lat) of its place on the map. Card 7 (markets) has no pin.
PINS = {
    1: (34.5, 31.5),    # Gaza
    2: (-74.0, 40.7),   # New York / Washington
    3: (35.0, 47.8),    # Zaporizhzhia
    4: (139.7, 35.7),   # Tokyo
    5: (62.0, 29.0),    # Reko Diq, Pakistan
    6: (151.2, -33.9),  # Sydney
    8: (115.8, -32.0),  # Perth (MH370 search)
    9: (23.0, -2.0),    # DR Congo
    10: (-84.4, 33.7),  # Atlanta
    11: (10.4, 63.4),   # Trondheim
    12: (55.3, 25.2),   # Dubai
}

# ---------------------------------------------------------------- helpers
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)


def text_w(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    """Greedy word wrap; returns list of lines, each <= max_w px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, f, max_w, max_lines):
    """Wrap text; if it needs more than max_lines, drop words from the end
    (with an ellipsis marker) until it fits. Returns (lines, dropped)."""
    lines = wrap(draw, text, f, max_w)
    dropped = 0
    while len(lines) > max_lines and dropped < 40:
        words = text.replace(" ...", "").split()
        if len(words) <= 1:
            break
        words = words[:-1]
        text = " ".join(words) + " ..."
        lines = wrap(draw, text, f, max_w)
        dropped += 1
    return lines, dropped


def tag_chip(draw, x, y, tag, f):
    """Draw a tag chip; returns its width."""
    label = {"OFFICIAL": "OFFICIAL", "CONFIRMED": "CONFIRMED",
             "REPORTED": "REPORTED", "CLAIM": "CLAIM"}[tag]
    w = int(text_w(draw, label, f)) + 12
    h = 16
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=TAG_COLORS[tag])
    draw.text((x + 6, y + h / 2), label, font=f, fill=(255, 255, 255),
              anchor="lm")
    return w


def draw_card(draw, x, y, w, h, num, region, tag, headline, body, source,
              note, hero=False):
    """One story card. Returns list of problems found (empty when clean)."""
    problems = []
    rc = REGION_COLORS[region]
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=CARD_BG, outline=CARD_LINE, width=1)
    # region colour bar on top
    draw.rounded_rectangle([x, y, x + w, y + 5], radius=3, fill=rc)
    draw.rectangle([x, y + 3, x + w, y + 5], fill=rc)

    pad = 10
    inner = w - 2 * pad
    cy = y + 10
    f_region = F_SANS_B(12)
    f_num = F_SANS_B(15 if hero else 14)
    f_head = F_SANS_B(30 if hero else 28)
    f_body = F_SANS(16)
    f_src = F_SANS(11)

    # number badge + region label + tag chip
    draw.ellipse([x + pad, cy - 1, x + pad + 20, cy + 19], fill=rc)
    draw.text((x + pad + 10, cy + 9), str(num), font=f_num, fill=(255, 255, 255),
              anchor="mm")
    draw.text((x + pad + 26, cy + 9), region, font=f_region, fill=rc, anchor="lm")
    f_tag = F_SANS_B(10)
    chip_w = int(text_w(draw, tag, f_tag)) + 12
    tag_chip(draw, x + w - pad - chip_w, cy + 1, tag, f_tag)
    cy += 24

    # headline, max 2 lines
    head_lines, dropped = fit_lines(draw, headline, f_head, inner, 2)
    if dropped:
        problems.append(f"card {num}: headline trimmed")
    lh = 32 if hero else 30
    for line in head_lines:
        draw.text((x + pad, cy), line, font=f_head, fill=INK)
        cy += lh
    cy += 2

    # body: hero 2 lines (bodies trimmed to fit), grid always 2 lines
    # (headlines wrap to 2 lines at 28 px bold)
    max_body = 2
    body_lines, dropped = fit_lines(draw, body, f_body, inner, max_body)
    if dropped:
        problems.append(f"card {num}: body trimmed by {dropped} words")
    blh = 19 if hero else 18
    body_bottom = cy
    for line in body_lines:
        draw.text((x + pad, cy), line, font=f_body, fill=(51, 51, 51))
        cy += blh
        body_bottom = cy - blh + 16
    cy += 3

    # source line at the bottom
    src_text = f"Source: {source}  -  {note}"
    if text_w(draw, src_text, f_src) > inner:
        src_text = f"Source: {source}  -  {note.split(',')[0]}"
    draw.text((x + pad, y + h - 14), src_text, font=f_src, fill=MUTED)
    if body_bottom > y + h - 16:
        problems.append(f"card {num}: content overflows card bottom")
    return problems


def draw_map(draw, x0, y0, w, h):
    """Dot-matrix world map with numbered pins for cards 1-12 (no pin: 7)."""
    cols, rows = 96, 40
    dx, dy = w / cols, h / rows
    dot = (74, 78, 88)
    for r, spans in LAND.items():
        cy = y0 + (r + 0.5) * dy
        for c0, c1 in spans:
            for c in range(c0, c1 + 1):
                cx = x0 + (c + 0.5) * dx
                draw.ellipse([cx - 1.1, cy - 1.1, cx + 1.1, cy + 1.1], fill=dot)

    # pin positions in map pixels
    def to_xy(lon, lat):
        return (x0 + (lon + 180) / 360 * w, y0 + (85 - lat) / 140 * h)

    pts = {}
    for num, (lon, lat) in PINS.items():
        pts[num] = list(to_xy(lon, lat))

    # repulsion: keep pins >= 16 px apart (deterministic, 4 passes)
    for _ in range(4):
        nums = sorted(pts)
        for i, a in enumerate(nums):
            for b in nums[i + 1:]:
                ax, ay = pts[a]
                bx, by = pts[b]
                ddx, ddy = bx - ax, by - ay
                dist = (ddx ** 2 + ddy ** 2) ** 0.5
                if dist < 16 and dist > 0.01:
                    push = (16 - dist) / 2
                    ux, uy = ddx / dist, ddy / dist
                    pts[a][0] -= ux * push
                    pts[a][1] -= uy * push
                    pts[b][0] += ux * push
                    pts[b][1] += uy * push
    # clamp inside map
    for num in pts:
        pts[num][0] = max(x0 + 8, min(x0 + w - 8, pts[num][0]))
        pts[num][1] = max(y0 + 8, min(y0 + h - 8, pts[num][1]))

    f_pin = F_SANS_B(8)
    for num in sorted(pts):
        lon, lat = PINS[num]
        tx, ty = to_xy(lon, lat)
        px, py = pts[num]
        region = None
        for n, r, *_ in HEROES + GRID:
            if n == num:
                region = r
        rc = REGION_COLORS[region]
        if abs(px - tx) > 1 or abs(py - ty) > 1:
            draw.line([(tx, ty), (px, py)], fill=rc, width=1)
            draw.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=rc)
        r = 7 if num >= 10 else 6
        draw.ellipse([px - r, py - r, px + r, py + r], fill=rc,
                     outline=(255, 255, 255), width=1)
        draw.text((px, py), str(num), font=f_pin, fill=(255, 255, 255),
                  anchor="mm")

# ---------------------------------------------------------------- layout
def draw_also_row(draw, x, y, col_w, num, region, tag, text, source):
    """One ALSO ON row; returns a problem string when it overflows."""
    region_short = {"EAST & SE ASIA": "E/SE ASIA", "MIDDLE EAST": "MIDEAST",
                    "LATIN AMERICA": "LATAM", "RUSSIA-UKRAINE": "RUS-UKR",
                    "NORTH AMERICA": "N. AMERICA",
                    "SOUTH ASIA": "S. ASIA"}.get(region, region)
    f_num = F_SANS_B(14)
    f_reg = F_SANS_B(11)
    f_tag = F_SANS_B(9)
    f_txt = F_SANS(15)
    f_src = F_SANS(12)
    rc = REGION_COLORS[region]

    cursor = x
    draw.text((cursor, y + 7), str(num), font=f_num, fill=rc, anchor="lm")
    cursor += int(text_w(draw, str(num), f_num)) + 6
    draw.text((cursor, y + 7), region_short, font=f_reg, fill=MUTED, anchor="lm")
    cursor += int(text_w(draw, region_short, f_reg)) + 6
    label = {"OFFICIAL": "OFF", "CONFIRMED": "CON", "REPORTED": "REP",
             "CLAIM": "CLM"}[tag]
    chip_w = int(text_w(draw, label, f_tag)) + 8
    draw.rounded_rectangle([cursor, y + 1, cursor + chip_w, y + 14], radius=3,
                           fill=TAG_COLORS[tag])
    draw.text((cursor + 4, y + 7), label, font=f_tag, fill=(255, 255, 255),
              anchor="lm")
    cursor += chip_w + 6

    src = f" - {source}"
    avail = x + col_w - cursor - int(text_w(draw, src, f_src))
    lines, dropped = fit_lines(draw, text, f_txt, avail, 1)
    line = lines[0] if lines else ""
    draw.text((cursor, y + 7), line, font=f_txt, fill=INK, anchor="lm")
    sx = cursor + int(text_w(draw, line, f_txt))
    draw.text((sx, y + 7), src, font=f_src, fill=MUTED, anchor="lm")
    if dropped:
        return f"also-on {num}: headline trimmed by {dropped} words"
    if sx + int(text_w(draw, src, f_src)) > x + col_w:
        return f"also-on {num}: row overflows column"
    return None


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    problems = []

    # ---- masthead (0-88)
    draw.rectangle([0, 0, W, 88], fill=(26, 26, 26))
    draw.text((MARGIN, 12), "THE WORLD IN ONE PAGE", font=F_SERIF_B(36),
              fill=(248, 244, 233))
    draw.text((MARGIN, 54), "SUNDAY 6 DECEMBER 2026",
              font=F_SANS_B(19), fill=(232, 196, 106))
    draw.text((MARGIN, 74),
              "31 STORIES  -  9 REGIONS + MARKETS  -  EVERY STORY 6 DEC 2026 (UTC)",
              font=F_SANS_B(12), fill=(200, 196, 184))
    map_x, map_y, map_w, map_h = 730, 2, 280, 74
    draw_map(draw, map_x, map_y, map_w, map_h)
    draw.text((map_x, 78), "MAP: PIN = CARD No.  (7 = MARKETS, no pin)",
              font=F_SANS(9), fill=(200, 196, 184))

    y = 93
    # ---- heroes (93-251)
    hero_h = 158
    for i, card in enumerate(HEROES):
        x = MARGIN + i * (328 + 6)
        problems += draw_card(draw, x, y, 328, hero_h, *card, hero=True)
    y += hero_h + 5

    # ---- grid (256-706)
    grid_h = 146
    for r in range(3):
        for c in range(3):
            card = GRID[r * 3 + c]
            x = MARGIN + c * (328 + 6)
            problems += draw_card(draw, x, y, 328, grid_h, *card, hero=False)
        y += grid_h + 6
    y += 5 - 6  # last grid gap replaced by 5 px gap
    # y is now 711

    # ---- markets strip (711-750): three lines, 12 px
    f_mkt = F_SANS(12)
    f_mkt_b = F_SANS_B(12)
    for i, line in enumerate([MARKETS_L1, MARKETS_L2, MARKETS_L3]):
        ly = y + 2 + i * 13
        label, _, rest = line.partition(":")
        if rest:
            draw.text((MARGIN, ly), label + ":", font=f_mkt_b, fill=RED)
            lx = MARGIN + text_w(draw, label + ":", f_mkt_b)
            draw.text((lx, ly), rest, font=f_mkt, fill=INK)
        else:
            draw.text((MARGIN, ly), line, font=f_mkt, fill=INK)
        if text_w(draw, line, f_mkt) > W - 2 * MARGIN:
            problems.append(f"markets line {i + 1} overflows")
    draw.line([(MARGIN, y + 39), (W - MARGIN, y + 39)], fill=RULE, width=1)
    y += 39 + 4

    # ---- day in numbers + timeline (754-786): two lines, 13 px
    f_strip = F_SANS(13)
    f_strip_b = F_SANS_B(13)
    for i, line in enumerate([NUMBERS, TIMELINE]):
        ly = y + 2 + i * 16
        label, _, rest = line.partition(":")
        draw.text((MARGIN, ly), label + ":", font=f_strip_b, fill=INK)
        lx = MARGIN + text_w(draw, label + ":", f_strip_b)
        draw.text((lx, ly), rest, font=f_strip, fill=(51, 51, 51))
        if text_w(draw, line, f_strip) > W - 2 * MARGIN:
            problems.append(f"strip line {i + 1} overflows")
    y += 32 + 4

    # ---- ALSO ON header (790-806)
    draw.text((MARGIN, y), "ALSO ON - 19 MORE STORIES FROM 6 DECEMBER",
              font=F_SANS_B(13), fill=INK)
    draw.line([(MARGIN, y + 15), (W - MARGIN, y + 15)], fill=RULE, width=1)
    y += 16

    # ---- ALSO ON rows (806-956): 10 rows x 15 px, two columns
    col_w = (W - 2 * MARGIN - 12) // 2
    left = ALSO_ON[:10]
    right = ALSO_ON[10:]
    for i, row in enumerate(left):
        p = draw_also_row(draw, MARGIN, y + i * 15, col_w, *row)
        if p:
            problems.append(p)
    for i, row in enumerate(right):
        p = draw_also_row(draw, MARGIN + col_w + 12, y + i * 15, col_w, *row)
        if p:
            problems.append(p)
    y += 10 * 15 + 4

    # ---- DATE CHECK (961-1002)
    f_dc_h = F_SANS_B(13)
    f_dc = F_SANS(12)
    draw.rounded_rectangle([MARGIN, y, W - MARGIN, y + 41], radius=4,
                           fill=DATE_BG, outline=DATE_LINE, width=1)
    draw.text((MARGIN + 8, y + 3), "DATE CHECK - NOT 6 DECEMBER",
              font=f_dc_h, fill=RED)
    dc_lines = wrap(draw, DATE_CHECK.split(": ", 1)[1], f_dc,
                    W - 2 * MARGIN - 16)
    if len(dc_lines) > 2:
        problems.append(f"date check needs {len(dc_lines)} lines, box fits 2")
    for i, line in enumerate(dc_lines[:2]):
        draw.text((MARGIN + 8, y + 18 + i * 11), line, font=f_dc, fill=(90, 20, 20))
    y += 41 + 4

    # ---- footer (1003-1019)
    f_foot = F_SANS(12)
    fw = text_w(draw, FOOTER, f_foot)
    draw.text(((W - fw) / 2, y + 2), FOOTER, font=f_foot, fill=MUTED)
    y += 16

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out}: {W}x{H}, {size} bytes ({size / 1048576:.2f} MiB)")
    print(f"layout ends at y={y} (canvas {H})")
    if size > 1048576:
        problems.append(f"entry.png {size} bytes exceeds 1 MiB")
    if y > H:
        problems.append(f"layout overflows canvas by {y - H} px")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(" -", p)
    else:
        print("no problems")
    return problems


if __name__ == "__main__":
    main()
