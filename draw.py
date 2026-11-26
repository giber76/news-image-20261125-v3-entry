#!/usr/bin/env python3
"""Draw the v3 broadsheet for news-image-20261125.

Fresh renderer, written from scratch in-session. Layout: broadsheet
masthead, six-figure numbers strip, region bar, 3 large illustrated
leads, 12 medium cards, 20 one-line briefs, DATE CHECK box, footer.
35 stories, six regions, all from Wednesday 25 November 2026.
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (25, 25, 25)
RED = (179, 32, 44)
GRAY = (96, 92, 80)
LIGHT_LINE = (190, 184, 168)
MX = 20                      # side margin
CW = W - 2 * MX              # content width = 984

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, text, path, size, max_w, max_lines, min_size=20):
    """Largest size <= `size` that wraps into at most `max_lines` lines."""
    s = size
    while s > min_size:
        f = F(path, s)
        if len(wrap(d, text, f, max_w)) <= max_lines:
            return f, wrap(d, text, f, max_w)
        s -= 1
    f = F(path, s)
    return f, wrap(d, text, f, max_w)


def vgrad(d, x, y, w, h, top, bottom):
    """Vertical gradient as horizontal bands."""
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w - 1, y + i)], fill=c)


def stars(d, box, n, seed, color=(255, 255, 255)):
    x0, y0, w, h = box
    rng = random.Random(seed)
    for _ in range(n):
        px, py = x0 + rng.randint(2, w - 3), y0 + rng.randint(2, h - 3)
        r = rng.choice([1, 1, 2])
        d.ellipse([px - r, py - r, px + r, py + r], fill=color)


# ---------------------------------------------------------------- scenes
def scene_hormuz(d, x, y, w, h):
    vgrad(d, x, y, w, h, (214, 96, 32), (122, 32, 22))
    # pale sun
    d.ellipse([x + w - 62, y + 14, x + w - 22, y + 54], fill=(250, 226, 160))
    # sea
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(16, 28, 40))
    d.line([(x, y + h - 34), (x + w, y + h - 34)], fill=(60, 90, 110), width=2)
    # two tankers
    for hx, hw in ((x + 8, 150), (x + w - 168, 150)):
        d.rectangle([hx, y + h - 52, hx + hw, y + h - 34], fill=(10, 12, 14))
        d.rectangle([hx + hw - 34, y + h - 68, hx + hw - 8, y + h - 52],
                    fill=(232, 232, 228))
        d.rectangle([hx + hw - 30, y + h - 64, hx + hw - 12, y + h - 56],
                    fill=(40, 90, 130))
        # flames: layered triangles
        cx = hx + hw // 2
        for col, fw, fh in (((230, 60, 20), 46, 52),
                            ((245, 140, 30), 32, 40),
                            ((250, 210, 90), 18, 28)):
            d.polygon([(cx - fw // 2, y + h - 52), (cx + fw // 2, y + h - 52),
                       (cx, y + h - 52 - fh)], fill=col)
        # smoke puffs
        for sx, sy, r in ((cx - 26, y + h - 96, 12), (cx + 6, y + h - 112, 15),
                          (cx + 30, y + h - 92, 10)):
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(90, 84, 78))


def scene_cia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(13, 22, 48))
    rng = random.Random(11)
    small = F(SANS, 11)
    for _ in range(90):
        px = x + rng.randint(2, w - 8)
        py = y + rng.randint(2, h - 8)
        d.text((px, py), rng.choice("01"),
               font=small, fill=(52, 96, 140))
    # red shield
    cx, cy = x + w // 2, y + h // 2 + 4
    d.polygon([(cx - 52, cy - 46), (cx + 52, cy - 46), (cx + 52, cy + 6),
               (cx, cy + 56), (cx - 52, cy + 6)], fill=(179, 32, 44))
    d.polygon([(cx - 44, cy - 38), (cx + 44, cy - 38), (cx + 44, cy + 4),
               (cx, cy + 46), (cx - 44, cy + 4)], fill=(196, 48, 58))
    # keyhole
    d.ellipse([cx - 11, cy - 22, cx + 11, cy], fill=(246, 241, 227))
    d.polygon([(cx - 7, cy - 2), (cx + 7, cy - 2), (cx + 13, cy + 26),
               (cx - 13, cy + 26)], fill=(246, 241, 227))
    # crack
    d.line([(cx + 52, cy - 46), (cx + 18, cy - 8), (cx + 34, cy + 10)],
           fill=(120, 18, 28), width=3)


def scene_gaza(d, x, y, w, h):
    vgrad(d, x, y, w, h, (222, 128, 52), (96, 52, 40))
    # red sun
    d.ellipse([x + w - 108, y + 18, x + w - 28, y + 98], fill=(196, 40, 36))
    stars(d, (x, y, w, h // 2), 12, 5, color=(255, 220, 180))
    # skyline
    rng = random.Random(23)
    bx = x
    while bx < x + w - 20:
        bw = rng.randint(22, 44)
        bh = rng.randint(38, 78)
        d.rectangle([bx, y + h - 26 - bh, bx + bw, y + h - 26],
                    fill=(28, 20, 18))
        for _ in range(rng.randint(1, 4)):
            wx = bx + rng.randint(3, max(4, bw - 7))
            wy = y + h - 26 - bh + rng.randint(4, max(5, bh - 10))
            d.rectangle([wx, wy, wx + 3, wy + 4], fill=(250, 200, 90))
        bx += bw + rng.randint(2, 8)
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(24, 16, 14))


def mini_scene(d, key, x, y, w, h):
    """Small 36px scene strip for a medium card."""
    if key == "riyadh":
        d.rectangle([x, y, x + w, y + h], fill=(16, 26, 52))
        d.rectangle([x + w // 2 - 9, y + 4, x + w // 2 + 9, y + h], fill=(235, 235, 230))
        for wy in (10, 18, 26):
            d.rectangle([x + w // 2 - 5, y + wy, x + w // 2 + 5, y + wy + 3],
                        fill=(250, 200, 90))
        d.ellipse([x + 18, y + 6, x + 24, y + 12], fill=(230, 60, 40))
        d.line([(x + 21, y + 9), (x + w // 2 - 12, y + 14)], fill=(230, 60, 40), width=2)
    elif key == "kyiv":
        d.rectangle([x, y, x + w, y + h], fill=(52, 96, 140))
        d.rectangle([x, y + h - 10, x + w, y + h], fill=(24, 48, 74))
        d.rectangle([x + 60, y + h - 22, x + 170, y + h - 10], fill=(40, 44, 48))
        d.rectangle([x + 150, y + h - 30, x + 160, y + h - 22], fill=(40, 44, 48))
        for dx, dy in ((158, 4), (142, 6), (156, 16), (144, 16)):
            d.line([(x + 150, y + 10), (x + dx, y + dy)],
                   fill=(250, 210, 90), width=2)
    elif key == "nato":
        d.rectangle([x, y, x + w, y + h], fill=(22, 54, 40))
        cx, cy = x + w // 2, y + h // 2
        for r in (8, 15, 22):
            d.ellipse([cx - r, cy - r, cx + r, cy + r],
                      outline=(120, 200, 140), width=1)
        d.polygon([(cx + 26, cy), (cx + 44, cy - 5), (cx + 44, cy + 5)],
                  fill=(240, 240, 235))
    elif key == "huawei":
        d.rectangle([x, y, x + w, y + h], fill=(38, 44, 56))
        d.polygon([(x + w // 2 - 40, y + 12), (x + w // 2 + 40, y + 12),
                   (x + w // 2, y + 2)], fill=(235, 235, 230))
        for cx in (x + w // 2 - 26, x + w // 2, x + w // 2 + 26):
            d.rectangle([cx - 4, y + 12, cx + 4, y + h - 4], fill=(235, 235, 230))
        d.rectangle([x + w // 2 - 44, y + h - 4, x + w // 2 + 44, y + h],
                    fill=(235, 235, 230))
    elif key == "nepal":
        d.rectangle([x, y, x + w, y + h], fill=(120, 140, 160))
        d.polygon([(x + 10, y + h), (x + 90, y + 4), (x + 170, y + h)],
                  fill=(96, 70, 52))
        d.polygon([(x + 76, y + 14), (x + 90, y + 4), (x + 104, y + 14)],
                  fill=(250, 250, 248))
        d.polygon([(x + 120, y + h), (x + 190, y + 12), (x + w - 8, y + h)],
                  fill=(70, 52, 40))
    elif key == "who":
        d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
        d.rectangle([x + w // 2 - 6, y + 6, x + w // 2 + 6, y + h - 6],
                    fill=(196, 40, 40))
        d.rectangle([x + w // 2 - 16, y + 12, x + w // 2 + 16, y + 24],
                    fill=(196, 40, 40))
        d.polygon([(x + 24, y + h), (x + 48, y + 14), (x + 72, y + h)],
                  fill=(150, 140, 120))
        d.polygon([(x + w - 72, y + h), (x + w - 48, y + 18), (x + w - 24, y + h)],
                  fill=(150, 140, 120))
    elif key == "giuliani":
        d.rectangle([x, y, x + w, y + h], fill=(18, 30, 62))
        d.polygon([(x + w // 2 - 16, y), (x + w // 2 - 6, y),
                   (x + w // 2 - 2, y + 12), (x + w // 2 - 12, y + 12)],
                  fill=(196, 40, 40))
        d.polygon([(x + w // 2 + 6, y), (x + w // 2 + 16, y),
                   (x + w // 2 + 12, y + 12), (x + w // 2 + 2, y + 12)],
                  fill=(240, 240, 235))
        d.ellipse([x + w // 2 - 13, y + 10, x + w // 2 + 13, y + 36],
                  fill=(212, 168, 60))
        d.text((x + w // 2 - 4, y + 15), "1", font=F(SERIF_B, 16),
               fill=(120, 84, 20))
    elif key == "england":
        d.rectangle([x, y, x + w, y + h], fill=(46, 110, 58))
        for sx in (x + w // 2 - 12, x + w // 2, x + w // 2 + 12):
            d.rectangle([sx - 2, y + 10, sx + 2, y + 26], fill=(240, 235, 220))
        d.rectangle([x + w // 2 - 16, y + 8, x + w // 2 + 16, y + 11],
                    fill=(240, 235, 220))
        d.ellipse([x + w - 34, y + 8, x + w - 24, y + 18], fill=(196, 40, 40))
    elif key == "sensex":
        d.rectangle([x, y, x + w, y + h], fill=(20, 24, 34))
        pts = [(x + 8, y + 8), (x + 60, y + 12), (x + 110, y + 10),
               (x + 160, y + 22), (x + 210, y + 28)]
        d.line(pts, fill=(230, 70, 60), width=3, joint="curve")
        d.polygon([(x + 210, y + 28), (x + 200, y + 22), (x + 200, y + 30)],
                  fill=(230, 70, 60))
    elif key == "seoul":
        d.rectangle([x, y, x + w, y + h], fill=(238, 234, 220))
        d.ellipse([x + w // 2 - 13, y + 5, x + w // 2 + 13, y + 31],
                  fill=(212, 168, 60))
        d.text((x + w // 2 - 6, y + 9), "W", font=F(SANS_B, 15),
               fill=(120, 84, 20))
        d.rectangle([x + 12, y + 22, x + 44, y + h - 4], fill=(90, 110, 150))
        d.rectangle([x + w - 44, y + 18, x + w - 12, y + h - 4],
                    fill=(90, 110, 150))
    elif key == "sanofi":
        d.rectangle([x, y, x + w, y + h], fill=(238, 236, 228))
        d.rounded_rectangle([x + w // 2 - 34, y + 10, x + w // 2 + 34, y + 26],
                            radius=8, fill=(240, 240, 235),
                            outline=(196, 40, 40), width=2)
        d.rounded_rectangle([x + w // 2 - 34, y + 10, x + w // 2, y + 26],
                            radius=8, fill=(196, 40, 40))
    elif key == "solomon":
        d.rectangle([x, y, x + w, y + h], fill=(52, 110, 160))
        d.rectangle([x, y + h - 9, x + w, y + h], fill=(226, 200, 140))
        for fx, col in ((x + 60, (200, 40, 40)), (x + w - 80, (40, 80, 180))):
            d.line([(fx, y + 6), (fx, y + h - 9)], fill=(60, 50, 40), width=2)
            d.polygon([(fx, y + 6), (fx + 22, y + 11), (fx, y + 16)], fill=col)


# ---------------------------------------------------------------- data
NUMBERS = [
    ("35", "STORIES"),
    ("6", "REGIONS"),
    ("$41BN", "SANOFI BUYS INSMED"),
    ("2", "TANKERS HIT IN HORMUZ"),
    ("11", "HURT IN RIYADH"),
    ("1,679", "GAZA DEATHS SINCE CEASEFIRE"),
]
REGIONS = [
    ("NORTH AMERICA", 7, (31, 78, 156)),
    ("ASIA-PACIFIC", 10, (192, 57, 43)),
    ("MIDDLE EAST", 9, (196, 148, 32)),
    ("EUROPE", 5, (46, 125, 50)),
    ("AFRICA", 3, (123, 94, 167)),
    ("LATIN AMERICA", 1, (26, 138, 138)),
]
LEADS = [
    ("hormuz", "MIDDLE EAST — STRAIT OF HORMUZ",
     "Tankers ablaze in the Strait of Hormuz",
     "Iran claims mines hit two tankers early Wednesday; no authority has confirmed it."),
    ("cia", "NORTH AMERICA — CYBER BREACH AT THE CIA",
     "CIA and spy chief hit by cyberattack",
     "Intruders hit a system US spy agencies use to sift open-source information."),
    ("gaza", "MIDDLE EAST — GAZA CITY",
     "Israeli strike kills Hamas security chief",
     "Hamas security chief Naim Abu Nakhla killed in Gaza City; two more strikes kill six."),
]
CARDS = [
    ("riyadh", "MIDDLE EAST — RIYADH",
     "Houthi drone hits Riyadh's tallest tower; 11 hurt",
     "A drone hit a tower in the capital."),
    ("kyiv", "EUROPE — UKRAINE WAR",
     "Kyiv confirms it hit a Russian ship in the Gulf of Finland",
     "Zelenskiy owns Saturday's drone strike."),
    ("nato", "EUROPE — NATO",
     "NATO to send early-warning aircraft to Poland",
     "Missiles reported landing in Poland."),
    ("huawei", "NORTH AMERICA — US COURTS",
     "Huawei guilty on 10 of 12 US charges",
     "Convicted on trade-secret theft, bank fraud."),
    ("nepal", "ASIA-PACIFIC — NEPAL",
     "Magnitude 5.6 quake shakes Nepal's Koshi Province",
     "Tremor near the Chinese border."),
    ("who", "AFRICA — CONGO EBOLA",
     "WHO pulls staff from Ebola hospital amid fighting",
     "Staff evacuated from Akwe hospital in Ituri."),
    ("giuliani", "NORTH AMERICA — WHITE HOUSE",
     "Trump gives Giuliani the Medal of Freedom",
     "Honoured at the White House ceremony."),
    ("england", "EUROPE — CRICKET",
     "England level T20 series in Australia",
     "Eight-wicket win chasing 185; series 1-1."),
    ("sensex", "ASIA-PACIFIC — MARKETS",
     "Sensex tumbles 1,484 points",
     "Nifty below 25,400 as banks and metals slide."),
    ("seoul", "ASIA-PACIFIC — CRYPTO RULES",
     "Seoul drafts sweeping digital-asset law",
     "Bank-led won stablecoins allowed."),
    ("sanofi", "EUROPE — PHARMA",
     "Sanofi buys Insmed for $41 billion",
     "Biggest pharma deal of 2026."),
    ("solomon", "ASIA-PACIFIC — DIPLOMACY",
     "Solomon Islands dumps China for Australia",
     "Historic security pact signed with Canberra."),
]
BRIEFS_LEFT = [
    "Chicago: radar fault delays flights at O'Hare, FAA says.",
    "Wall Street: Nvidia falls 7% as lawmakers demand answers.",
    "AI boom: Dell lifts forecasts after record AI-server quarter.",
    "Science: OpenAI says GPT-6 designs proteins in lab tests.",
    "Gaza aid: UN warns hardship as help struggles to reach Gaza.",
    "At the UN: Russia and Ukraine trade charges over Black Sea.",
    "Yemen: Houthis 'will not take Aden', government forces say.",
    "Yemen: Saudi strikes in the south-west leave dead and missing.",
    "Doha: US and Qatar discuss strategic cooperation.",
    "India: BJP and Akali Dal reunite for 2027 Punjab polls.",
]
BRIEFS_RIGHT = [
    "Nepal: PM's India visit hailed a 'historic milestone'.",
    "India: factory output hits a nine-month high.",
    "UAE: 11 killed in a road crash in Ras Al Khaimah.",
    "Finance: BlackRock launches Hong Kong tokenised money fund.",
    "Venezuela: government puts public debt at $237.5bn.",
    "Sudan: 19 civilians killed as RSF drones strike Damazin.",
    "Space: Shenzhou-24 launches with Pakistan's first astronaut.",
    "Ras Tanura: Houthis claim a strike on Saudi Arabia's biggest refinery.",
    "Indonesia: factory fire kills at least 26 workers.",
    "Cairo: road inferno kills at least 30 people.",
]
SCENES = {"hormuz": scene_hormuz, "cia": scene_cia, "gaza": scene_gaza}


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    y = 16
    title = F(SERIF_B, 54)
    d.text((W // 2, y), "THE WORLD IN ONE DAY", font=title, fill=INK,
           anchor="ma")
    y += 60
    date_f = F(SANS_B, 19)
    d.text((W // 2, y), "WEDNESDAY 25 NOVEMBER 2026", font=date_f, fill=RED,
           anchor="ma")
    y += 26
    tag_f = F(SANS, 12)
    d.text((W // 2, y),
           "35 STORIES  ·  SIX REGIONS  ·  ONE DAY  ·  EVERY STORY HAPPENED "
           "OR WAS FIRST REPORTED TODAY",
           font=tag_f, fill=GRAY, anchor="ma")
    y += 20
    d.line([(MX, y), (W - MX, y)], fill=INK, width=3)
    y += 5
    d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
    y += 8

    # ---- numbers strip (6 figures)
    cell = CW // 6
    num_f = F(SERIF_B, 27)
    lab_f = F(SANS_B, 10)
    top = y
    for i, (num, lab) in enumerate(NUMBERS):
        cx = MX + cell * i + cell // 2
        d.text((cx, top), num, font=num_f, fill=RED, anchor="ma")
        d.text((cx, top + 32), lab, font=lab_f, fill=INK, anchor="ma")
        if i:
            d.line([(MX + cell * i, top + 2), (MX + cell * i, top + 42)],
                   fill=LIGHT_LINE, width=1)
    y = top + 50
    d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
    y += 8

    # ---- region bar
    reg_f = F(SANS_B, 11)
    d.text((MX, y), "WHERE THE DAY HAPPENED", font=reg_f, fill=INK,
           anchor="la")
    y += 16
    total = sum(c for _, c, _ in REGIONS)
    bx = MX
    for name, count, col in REGIONS:
        seg = round(CW * count / total)
        d.rectangle([bx, y, bx + seg, y + 16], fill=col)
        cnt_f = F(SANS_B, 10)
        d.text((bx + seg // 2, y + 3), str(count), font=cnt_f,
               fill=(255, 255, 255), anchor="ma")
        bx += seg
    y += 22
    # legend
    leg = "   ·   ".join(f"{n} {c}" for n, c, _ in REGIONS)
    leg_f = F(SANS_B, 11)
    d.text((W // 2, y), leg, font=leg_f, fill=INK, anchor="ma")
    y += 20

    # ---- 3 large leads
    col_w = 320
    gap = (CW - 3 * col_w) // 2
    feat_top = y
    for i, (key, kicker, head, deck) in enumerate(LEADS):
        x = MX + i * (col_w + gap)
        SCENES[key](d, x, feat_top, col_w, 138)
        yy = feat_top + 138 + 6
        d.text((x, yy), kicker, font=F(SANS_B, 11), fill=RED, anchor="la")
        yy += 15
        hf, hlines = fit_text(d, head, SERIF_B, 30, col_w, 2, min_size=26)
        for ln in hlines:
            d.text((x, yy), ln, font=hf, fill=INK, anchor="la")
            yy += 32
        for ln in wrap(d, deck, F(SANS, 12), col_w):
            d.text((x, yy), ln, font=F(SANS, 12), fill=(60, 56, 46),
                   anchor="la")
            yy += 15
    y = feat_top + 254
    d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
    y += 8

    # ---- 12 medium cards (4 cols x 3 rows)
    card_w = 238
    card_gap = (CW - 4 * card_w) // 3
    row_h = 94
    for r in range(3):
        for c in range(4):
            key, kicker, head, deck = CARDS[r * 4 + c]
            x = MX + c * (card_w + card_gap)
            yy = y + r * (row_h + 6)
            mini_scene(d, key, x, yy, card_w, 34)
            yy += 34 + 3
            d.text((x, yy), kicker, font=F(SANS_B, 10), fill=RED, anchor="la")
            yy += 12
            hf, hlines = fit_text(d, head, SERIF_B, 16, card_w, 2, min_size=14)
            for ln in hlines:
                d.text((x, yy), ln, font=hf, fill=INK, anchor="la")
                yy += 17
            d.text((x, yy), deck, font=F(SANS, 11), fill=(60, 56, 46),
                   anchor="la")
    y = y + 3 * row_h + 2 * 6 + 6
    d.line([(MX, y), (W - MX, y)], fill=INK, width=1)
    y += 8

    # ---- briefs: 2 columns x 10
    head_f = F(SERIF_B, 16)
    d.text((MX, y), "THE REST OF THE DAY — 20 MORE STORIES", font=head_f,
           fill=INK, anchor="la")
    d.text((W - MX, y + 3), "ALL 25 NOVEMBER 2026", font=F(SANS, 10),
           fill=GRAY, anchor="ra")
    y += 22
    brief_f = F(SANS, 12)
    col_w2 = (CW - 24) // 2
    for col, items in enumerate((BRIEFS_LEFT, BRIEFS_RIGHT)):
        x = MX + col * (col_w2 + 24)
        yy = y
        for item in items:
            lead, _, rest = item.partition(": ")
            d.rectangle([x, yy + 4, x + 6, yy + 10], fill=RED)
            tx = x + 10
            d.text((tx, yy), lead + ": ", font=F(SANS_B, 12), fill=INK,
                   anchor="la")
            lw = d.textlength(lead + ": ", font=F(SANS_B, 12))
            d.text((tx + lw, yy), rest, font=brief_f, fill=(60, 56, 46),
                   anchor="la")
            yy += 13.5
    y = y + 10 * 13.5 + 6

    # ---- DATE CHECK
    d.rectangle([MX, y, W - MX, y + 24], outline=RED, width=2)
    dc = ("DATE CHECK — Every story above happened, or was first reported, "
          "on Wednesday 25 November 2026. Sources: Reuters, CNN, AP, BBC, "
          "AFP, Al Jazeera, USGS, WHO.")
    d.text((W // 2, y + 6), dc, font=F(SANS_B, 11), fill=INK, anchor="ma")
    y += 28

    # ---- footer
    d.text((W // 2, y), "THE WORLD IN ONE DAY  ·  news-image-20261125  ·  "
           "@giber-way  ·  make.fun",
           font=F(SANS, 10), fill=GRAY, anchor="ma")
    y += 10

    assert y <= H, f"layout overflow: y={y}"
    img.save("entry.png", optimize=True)
    print(f"saved entry.png, final y={y}")


if __name__ == "__main__":
    main()
