#!/usr/bin/env python3
"""news-image-20261204 v15: one 1024x1024 image summing up Friday 4 December 2026 (build22 FINAL rebuild, 4 Dec ~17:35 WIB: FP1 final Verstappen 1:26.381; BTC $50,590 at 10:16Z; Sydney cool change in; Abby Choi verdict + ICC P-1100/Alston + 9 Friday-purity swaps; EU retail print not yet propagated, shown as due).

Drawn entirely with PIL vector shapes and text. No network, no randomness,
no system clock: every story below happened or was first reported on
4 December 2026 in some time zone, or is scheduled for that day and is
labelled SCHEDULED. Scenes are drawings, not photos.
"""
import os
import sys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 232)
INK = (24, 24, 28)
NAVY = (27, 42, 74)
NAVY_D = (18, 30, 56)
RED = (178, 34, 34)
RED_D = (140, 24, 24)
GOLD = (184, 134, 11)
TEAL = (13, 110, 110)
GREY = (92, 92, 96)
LINE = (196, 188, 168)
CARD = (255, 253, 247)
SKY = (174, 205, 226)
OCEAN = (30, 58, 95)
LAND = (216, 203, 160)
LAND_D = (190, 172, 122)
GREEN = (46, 125, 50)
ORANGE = (214, 110, 20)
PURPLE = (94, 53, 140)
PINK = (190, 80, 110)

STATUS_COLOR = {
    "CONFIRMED": GREEN,
    "REPORTED": (156, 106, 8),
    "SCHEDULED": NAVY,
    "FORECAST": TEAL,
}

# ---------------------------------------------------------------- data
# region, field, status, kicker, headline, body, why, source, pin label
LEADS = [
    dict(
        region="E.EUROPE", field="war", status="CONFIRMED",
        kicker="KYIV, UKRAINE",
        headline="Kyiv mourns: flags half-mast after 3 days of strikes",
        body=("Kyiv's day of mourning: flags half-mast. 13 died "
              "in Kyiv on 2-3 Dec; 33 nationwide in 3 days. Thu: a "
              "strike hit an Obolon mall after the all-clear: 5 dead, "
              "29 hurt. Wed: German embassy, National Opera hit. "
              "Kyiv quiet by 02:45 EET. Berlin summoned Moscow's "
              "envoy, pledged IRIS-T; Moscow summoned UK, French "
              "envoys over a 'fake' transcript."),
        why="A capital grieves in public while the war's air campaign grinds on.",
        source="Kyiv Independent; Kyiv city military administration",
        scene="kyiv",
    ),
    dict(
        region="E.ASIA", field="diplomacy", status="REPORTED",
        kicker="PYONGYANG / BEIJING",
        headline="Kim Jong Un rides home at dawn, ending China state visit",
        body=("Kim crossed the border home at dawn Friday on his private train, "
              "after leaving Tianjin Thursday. The first DPRK state visit to "
              "China in over four decades ends; KCNA: ties advanced to a 'new "
              "higher stage'. Xi-Kim talks: Beijing, Tue 1 Dec. Wang Huning "
              "saw him off."),
        why="Beijing and Pyongyang publicly deepen their alliance.",
        source="Reuters via KCNA, 4 Dec",
        scene="train",
    ),
    dict(
        region="N.AMERICA", field="economy", status="SCHEDULED",
        kicker="WASHINGTON - DUE TODAY 13:30Z",
        headline="US jobs report due: +86k to +92k payrolls expected",
        body=("November jobs report lands today 13:30Z (08:30 ET). Consensus: "
              "+86k to +92k payrolls, unemployment 4.1%, wages +0.3% m/m; Oct "
              "added +165k. Last big release before Fed 8-9 Dec (25bp hike ~92% "
              "priced). Consensus, not a result."),
        why="One print can move the Fed - and every market watching it.",
        source="BLS schedule; Dow Jones / Newsquawk consensus",
        scene="jobs",
    ),
]

CARDS = [
    dict(pin=4, region="OCEANIA", field="weather", status="CONFIRMED",
         kicker="SYDNEY", tag="41.1C",
         headline="Sydney peaks at 41.1C",
         body="Overnight low 25.5C, warmest since 2017. Fri peak: Airport 41.1C, Richmond 40.8C. Severe heatwave warning; total fire ban; cool change Fri evening: 75F, light rain.",
         source="BOM; weather.com Fri", icon="sun"),
    dict(pin=5, region="SE ASIA", field="humanitarian", status="REPORTED",
         kicker="SUMATRA - THU COUNT, FRI SEARCH", tag="770 DEAD",
         headline="Sumatra floods: 770 dead",
         body="BNPB Thu validated 770 dead, 463 missing (Aceh 277, N. Sumatra 299, W. Sumatra 194; 50 districts); ~1.1m displaced, 3.3m affected. Search continues Fri; regional toll tops 1,300.",
         source="BNPB Thu briefing; Xinhua", icon="rain"),
    dict(pin=6, region="C.ASIA", field="sport", status="SCHEDULED",
         kicker="GENEVA - CHESS", tag="5-3",
         headline="Chess Game 9 today 14:00Z",
         body="Sindarov (Uzbekistan) leads Gukesh (India) 5-3 after 8 games, has White; needs 2.5 pts from 6. Game 8 drawn in 41 moves. Sat is a rest day. Prize fund $2.5m.",
         source="FIDE; chessworld.net", icon="chess"),
    dict(pin=7, region="E.ASIA", field="markets", status="CONFIRMED",
         kicker="TOKYO / SEOUL - FRI CLOSE", tag="-5.0%",
         headline="Asia reverses into a deep red close",
         body="Kospi closed -5.0% at 5,242 after rising ~3% intraday; Nikkei -2.7% to 59,945, below 60,000. Samsung -6.1%, SoftBank -7.0%; KOSDAQ sidecar halt. ASX +0.4% bucked trend; US jobs due 13:30Z.",
         source="Reuters; TradingKey, Fri close", icon="chart"),
    dict(pin=8, region="MIDEAST", field="humanitarian", status="REPORTED",
         kicker="GAZA", tag="22,500 TENTS",
         headline="Storm floods Gaza; boy drowns",
         body="Storm since Wed: 22,500 tents flooded/damaged, 67 sites, 5,000+ families; boy, 5, drowned at Khan Younis. Crews answered 558 of 3,100+ calls. UN chief Thu urged Israel to admit aid + pumps.",
         source="Gaza media office Thu; UN", icon="tent"),
    dict(pin=9, region="W.EUROPE", field="transport", status="REPORTED",
         kicker="ITALY - GENERAL STRIKE", tag="ALL DAY",
         headline="Italy stops for strike day",
         body="24-hour general strike under way Fri: rail out to 21:00, air staff 00:00-23:59. 23 Milan flights cancelled by Thu eve; no national total by Fri evening. ~70,000 passengers hit.",
         source="ENAC; AirHelp; local reports", icon="crowd"),
    dict(pin=10, region="N.AMERICA", field="economy", status="SCHEDULED",
         kicker="CANADA / USA DATA", tag="13:30Z",
         headline="Canada jobs; Michigan due",
         body="Canada Nov jobs expected +20k, unemployment 6.6%. Michigan Dec sentiment seen 52.6-53 vs 51.5; Canada Ivey PMI est. 58.",
         source="Economic calendar", icon="gauge"),
    dict(pin=11, region="S.ASIA", field="culture", status="REPORTED",
         kicker="NEW DELHI", tag="108 DAYS",
         headline="India Biennale opens today",
         body="108-day art & architecture festival 'Tat Tvam Asi', 4 Dec-21 Mar 2027. Main venue Purana Qila; target 5 million visitors; 1-day pass Rs100.",
         source="PIB / Ministry of Culture", icon="arch"),
    dict(pin=12, region="MIDEAST", field="sport", status="CONFIRMED",
         kicker="ABU DHABI - F1 FINALE", tag="1:26.381",
         headline="Verstappen tops FP1",
         body="Yas Marina FP1 Fri: Verstappen fastest in 1:26.381; FP2 13:00Z Fri, 58-lap race Sun. Antonelli already champion (title won in Mexico City); Mercedes took teams' title.",
         source="Crash.net; Autosport FP1 live", icon="f1"),
    dict(pin=13, region="MIDEAST", field="war", status="REPORTED",
         kicker="RIYADH - THU 01:59, REPORTED FRI", tag="4 HURT",
         headline="Houthi debris hits Riyadh",
         body="Debris from an intercepted Houthi missile hit a Riyadh tower Thu 01:59, injuring 4 (SPA/Reuters). Same day Gen. al-Saud + 3 officers died at a Saudi base: officially an accident; officials tell AP/Reuters it was a Houthi strike.",
         source="Reuters; AP; Al Jazeera", icon="ship"),
    dict(pin=14, region="SE ASIA", field="humanitarian", status="REPORTED",
         kicker="PAPUA, INDONESIA", tag="38+ DEAD",
         headline="Papua toll disputed",
         body="Ministry via Amnesty: 38+ dead, 80 injured, 9,172 displaced. Rights commission: ~40. Local media: 53. Verification pending; riots began 1-2 Dec.",
         source="Amnesty International; Reuters", icon="crowd"),
    dict(pin=15, region="AFRICA", field="diplomacy", status="REPORTED",
         kicker="ADDIS ABABA - THU VOTE", tag="APR 2027",
         headline="Ethiopia votes Abiy president",
         body="Lawmakers Thu approved merging head of state + government. PM Abiy Ahmed to be sworn in as president 9 Apr 2027: six-year term, one re-election allowed.",
         source="Reuters, 3 Dec", icon="parl"),
]

# status, region, field, text (source inside the text)
BRIEFS = [
    ("REPORTED", "W.EUROPE", "climate",
     "ECB co-authored study (Thu): summer extremes cut EU output EUR112bn (0.66% GVA); EUR304bn by 2030 (Nature)."),
    ("REPORTED", "S.AMERICA", "diplomacy",
     "Mercosur heads meet Fri in Montevideo: Milei takes chair from Orsi; Brazil + Argentina lack ambassadors in each other's capitals (EFE)."),
    ("REPORTED", "S.AMERICA", "crime",
     "Brazil Amazon: crime groups in 423 of 773 municipalities (54.7%), up from 178 in 2023 (FBSP, Thu)."),
    ("REPORTED", "C.ASIA", "sport",
     "World Boxing Cup Finals, Tashkent (Thu): Uzbekistan top, 8 golds; India 12 medals, no gold (World Boxing)."),
    ("REPORTED", "N.AMERICA", "tech",
     "Nvidia's Huang told a Senate panel Thu some chips were smuggled to China; Trump defended him Fri 01:33 IST (Senate; Inshorts)."),
    ("CONFIRMED", "E.EUROPE", "war",
     "At least 33 civilians killed across Ukraine over 3 days of attacks (officials via situ.news)."),
    ("REPORTED", "E.EUROPE", "war",
     "Overnight into Fri: drones reportedly hit Russia's Sverdlov explosives plant, a GRAU arsenal + Temryuk port (ASTRA; unconfirmed)."),
    ("SCHEDULED", "N.AMERICA", "tech",
     "Trump due Fri in Phoenix to break ground on TSMC Phase 5: $265bn US chip programme, 21,000 jobs (AP)."),
    ("REPORTED", "MIDEAST", "energy",
     "Hormuz mine claims continue Fri: Iran's 5th claim in a week, no ship named; CENTCOM says main routes clear (Reuters/Fars)."),
    ("SCHEDULED", "N.AMERICA", "justice",
     "Ex-Trump adviser John Bolton, 78, faces sentencing Fri 14:30Z in Maryland: prosecutors seek 5 years, defence probation (AP; AFP)."),
    ("REPORTED", "SE ASIA", "justice",
     "The Hague Fri: ex-UN rapporteur Philip Alston (P-1100) begins testifying in Duterte ICC trial on Davao killings, 2007-09 (Abogado)."),
    ("REPORTED", "W.EUROPE", "politics",
     "EU ministers Thu set 2027 asylum pool: 30,000 relocations or EUR600m; pledges so far 10,732 + EUR156.6m (Council of EU)."),
    ("REPORTED", "S.ASIA", "humanitarian",
     "Nepal Thu declared 3,915 August-flood missing dead; toll now 5,366. Fri, 100 days on: girls pulled from school (AP; Plan Intl)."),
    ("SCHEDULED", "W.EUROPE", "economy",
     "Eurozone Oct retail sales due Fri 10:00Z: consensus +0.4% m/m after Sep -0.7% (Eurostat)."),
    ("CONFIRMED", "E.ASIA", "justice",
     "Hong Kong Fri: jury convicts Abby Choi's ex-husband Alex Kwong, his father + brother of her 2023 murder; all jailed for life (AP)."),
    ("REPORTED", "SE ASIA", "justice",
     "Sara Duterte testifies Fri Day 49: disputes P30m income figure, says P86.67m; Diokno presses SALN signature + 26 Jun amendment (ANC)."),
    ("REPORTED", "E.ASIA", "politics",
     "S. Korea Supreme Court Thu upheld ex-first lady Kim Keon Hee's 5-year bribery sentence; total term now 9 years (Reuters)."),
    ("REPORTED", "S.AMERICA", "diplomacy",
     "Edmundo Gonzalez landed outside Caracas Thu night after 2+ years in exile; Machado + crowds chanted 'elections now' (AP/BBC)."),
    ("REPORTED", "E.EUROPE", "politics",
     "Thu: Vucic's SNS voted unanimously to boycott Serbia's 27 Dec presidential election, clearing Student List nominee Saicic (AP)."),
    ("REPORTED", "N.AMERICA", "energy",
     "Trump Thu signed bipartisan permitting overhaul: most federal reviews capped at 60 days, lawsuits 150; vowed Keystone XL completion (IANS)."),
    ("REPORTED", "MIDEAST", "diplomacy",
     "Thu: US Gen. Jeffers: Gaza force to deploy up to 500 troops to Rafah within 60 days; Morocco, Kosovo, Albania signed (Reuters)."),
    ("REPORTED", "GLOBAL", "climate",
     "WMO Thu: strongest El Nino since 1950 nears Dec-Jan peak; Pacific +3.6C Dec-Feb, near-100% odds through Mar 2027 (WMO)."),
    ("CONFIRMED", "S.ASIA", "economy",
     "RBI hikes 50bp to 6% Fri (5-1 vote), bigger than 25bp seen; raises FY27 GDP forecast to 7.5%, CPI seen 5.3%; Sensex +1% (RBI; IANS)."),
    ("CONFIRMED", "SE ASIA", "disaster",
     "Singapore Fri: MOM confirms worker, 24, died in Thu Jurong Island silo blast; 5 stable, 1 discharged; biomass work stopped (CNA)."),
    ("REPORTED", "GLOBAL", "markets",
     "Bitcoin near $50,590 Fri, lowest since Aug 2024, down from over $59,000 Wed; intraday low $50,100 (Finnhub 10:16Z; AP)."),
]

NUMBERS = [
    ('13', 'DEAD IN KYIV\n2-3 DEC'),
    ('DAWN', 'KIM CROSSES\nBORDER HOME'),
    ('+86-92K', 'US PAYROLLS\nEXPECTED'),
    ('5,366', 'NEPAL FLOOD\nTOLL NOW'),
    ('770', 'SUMATRA FLOOD\nDEAD (THU)'),
    ('22,500', 'GAZA TENTS\nFLOODED'),
]

UTC_STRIP = [
    ("00:00", "Kyiv mourning begins"),
    ("DAWN", "Kim crosses border"),
    ("09:30", "F1 Practice 1"),
    ("10:00", "EU retail sales"),
    ("13:30", "US + Canada jobs"),
    ("14:00", "Chess Game 9"),
]

DATE_CHECK_DROPPED = [
    "Sumatra floods began late Nov - Thu toll is news",
    "Oazis strike, Xi-Kim talks, Hasina vow - 1-3 Dec",
    "Sudan Kalogi strikes - documented before 4 Dec",
    "Hormuz mine claims began 29 Nov, unconfirmed",
    ]
DATE_CHECK_NOTYET = [
    "NFP result - 13:30Z today",
    "EU retail print - due 10:00Z",
    "Chess Game 9 + Bolton sentence - tonight",
    "Mercosur outcome - tonight",
]

HOW_TO_READ = [
    ("CONFIRMED", "happened today, on record"),
    ("REPORTED", "reported today, early"),
    ("SCHEDULED", "due today, not a result"),
    ("FORECAST", "official alert for today"),
]

# pin positions on the map panel, as fractions of the map rect
PINS = {
    1: (0.565, 0.24),   # Kyiv
    2: (0.822, 0.29),   # Pyongyang
    3: (0.225, 0.38),   # Washington
    4: (0.898, 0.80),   # Sydney
    5: (0.775, 0.58),   # Indonesia
    6: (0.495, 0.29),   # Geneva (shifted north in v2)
    7: (0.872, 0.35),   # Tokyo
    8: (0.575, 0.395),  # Gaza
    9: (0.482, 0.19),   # Eurozone
    10: (0.188, 0.22),  # Michigan / N.America data
    11: (0.685, 0.45),  # New Delhi
    12: (0.648, 0.452),  # Abu Dhabi
    13: (0.618, 0.348),  # Saudi Arabia
    14: (0.845, 0.60),  # Papua
    15: (0.542, 0.545),  # Addis Ababa
}

# ---------------------------------------------------------------- counts
ALL_REGIONS = ([s["region"] for s in LEADS] + [c["region"] for c in CARDS]
               + [b[1] for b in BRIEFS])
ALL_FIELDS = ([s["field"] for s in LEADS] + [c["field"] for c in CARDS]
              + [b[2] for b in BRIEFS])
TOTAL_STORIES = len(LEADS) + len(CARDS) + len(BRIEFS)
REGION_COUNTS = Counter(ALL_REGIONS)
FIELD_SET = sorted(set(ALL_FIELDS))
assert TOTAL_STORIES == 40, TOTAL_STORIES
assert sum(REGION_COUNTS.values()) == TOTAL_STORIES
assert len(FIELD_SET) >= 12, FIELD_SET
assert len(CARDS) == 12 and len(BRIEFS) == 25 and len(LEADS) == 3
assert sorted(c["pin"] for c in CARDS) == list(range(4, 16))
assert sorted(PINS) == list(range(1, 16))

REGION_ORDER = ["E.EUROPE", "W.EUROPE", "E.ASIA", "C.ASIA", "S.ASIA",
                "SE ASIA", "MIDEAST", "N.AMERICA", "OCEANIA", "AFRICA",
                "S.AMERICA", "GLOBAL"]
assert set(REGION_ORDER) == set(REGION_COUNTS), REGION_COUNTS

# ---------------------------------------------------------------- fonts
def font(name, size):
    return ImageFont.truetype(str(HERE / "fonts" / name), size)

SERIF = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANSB = "DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------- helpers
def tw(d, text, f):
    return d.textbbox((0, 0), text, font=f)[2]

def fit(d, text, fname, size, max_w, min_size=8):
    """Shrink font until text fits max_w; hard-fail if it never does."""
    s = size
    while s > min_size:
        f = font(fname, s)
        if tw(d, text, f) <= max_w:
            return f
        s -= 1
    f = font(fname, min_size)
    assert tw(d, text, f) <= max_w, f"text too wide: {text!r}"
    return f

def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if tw(d, trial, f) <= max_w:
            cur = trial
        else:
            assert cur, f"single word too wide: {wd!r}"
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    for ln in lines:
        assert tw(d, ln, f) <= max_w, f"wrapped line too wide: {ln!r}"
    return lines

def draw_wrapped(d, x, y, text, f, max_w, fill, leading=None, max_lines=None):
    lines = wrap(d, text, f, max_w)
    if max_lines is not None:
        assert len(lines) <= max_lines, f"too many lines ({len(lines)}>{max_lines}): {text[:60]!r}"
    lh = leading or int(f.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y

def text_in_box(d, x, y, w, h, text, f, fill, align="left", anchor_mid=False):
    bbox = d.textbbox((0, 0), text, font=f)
    twd, tht = bbox[2] - bbox[0], bbox[3] - bbox[1]
    assert twd <= w, f"text {text!r} wider than box {w}"
    assert tht <= h, f"text {text!r} taller than box {h}"
    if align == "center":
        tx = x + (w - twd) / 2 - bbox[0]
    elif align == "right":
        tx = x + w - twd - bbox[0]
    else:
        tx = x - bbox[0]
    ty = y + (h - tht) / 2 - bbox[1] if anchor_mid else y - bbox[1]
    d.text((tx, ty), text, font=f, fill=fill)
    return tx, ty

def pill(d, x, y, text, color):
    f = font(SANSB, 10)
    w = tw(d, text, f) + 14
    d.rounded_rectangle([x, y, x + w, y + 16], radius=8, fill=color)
    text_in_box(d, x, y, w, 16, text, f, (255, 255, 255), align="center", anchor_mid=True)
    return x + w

def pin_badge(d, cx, cy, num, r=11):
    assert 2 * r >= 16, "map pin smaller than 16px"
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    f = font(SANSB, 11)
    text_in_box(d, cx - r, cy - r, 2 * r, 2 * r, str(num), f, (255, 255, 255),
                align="center", anchor_mid=True)

# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 64, 92))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(30, 36, 54))
    # buildings
    bx = x + 8
    heights = [0.42, 0.55, 0.38, 0.6, 0.46, 0.52, 0.4]
    bw = (w - 90) / len(heights)
    for i, hf in enumerate(heights):
        top = y + h * (0.86 - hf)
        d.rectangle([bx, top, bx + bw - 3, y + h * 0.86], fill=(96, 110, 140))
        for wy in range(int(top) + 6, int(y + h * 0.86) - 6, 11):
            d.rectangle([bx + 4, wy, bx + 8, wy + 5], fill=(240, 214, 130))
            if bw > 22:
                d.rectangle([bx + 13, wy, bx + 17, wy + 5], fill=(240, 214, 130))
        bx += bw
    # dome
    dx = x + w * 0.30
    d.pieslice([dx - 16, y + h * 0.16, dx + 16, y + h * 0.42], 180, 360, fill=GOLD)
    d.line([dx, y + h * 0.16, dx, y + h * 0.08], fill=GOLD, width=2)
    # flag pole at half-mast (right side, clear of buildings)
    fx = x + w - 34
    d.line([fx, y + 6, fx, y + h * 0.9], fill=(230, 230, 230), width=3)
    fy = y + h * 0.34
    d.rectangle([fx, fy, fx + 26, fy + 8], fill=(0, 91, 187))
    d.rectangle([fx, fy + 8, fx + 26, fy + 16], fill=(255, 213, 0))
    # candles
    for i in range(5):
        cx = x + 18 + i * 16
        cy = y + h - 12
        d.rectangle([cx - 2, cy - 8, cx + 2, cy], fill=(245, 240, 220))
        d.ellipse([cx - 2, cy - 13, cx + 2, cy - 7], fill=(255, 170, 40))

def scene_train(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 190, 220))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(120, 130, 140))
    # sun
    d.ellipse([x + w - 44, y + 8, x + w - 16, y + 36], fill=(255, 190, 60))
    # mountains
    d.polygon([(x, y + h * 0.55), (x + w * 0.25, y + h * 0.2), (x + w * 0.5, y + h * 0.55)], fill=(110, 140, 160))
    d.polygon([(x + w * 0.4, y + h * 0.55), (x + w * 0.68, y + h * 0.26), (x + w, y + h * 0.55)], fill=(96, 128, 150))
    # rails
    ry = y + h * 0.82
    d.line([x + 4, ry, x + w - 4, ry], fill=(60, 60, 60), width=3)
    for i in range(9):
        rx = x + 10 + i * (w - 20) / 8
        d.line([rx, ry - 3, rx, ry + 5], fill=(80, 66, 50), width=3)
    # train body
    tx, ty = x + 14, y + h * 0.46
    twd, tht = w - 28, h * 0.3
    d.rounded_rectangle([tx, ty, tx + twd, ty + tht], radius=8, fill=(34, 92, 52))
    d.rectangle([tx, ty + tht * 0.55, tx + twd, ty + tht * 0.72], fill=(240, 240, 235))
    for i in range(6):
        wx = tx + 12 + i * (twd - 24) / 6
        d.rectangle([wx, ty + 7, wx + 20, ty + tht * 0.45], fill=(200, 225, 240))
    for i in range(4):
        cx = tx + 22 + i * (twd - 44) / 3
        d.ellipse([cx - 8, ry - 12, cx + 8, ry + 2], fill=(30, 30, 30))
    # two flags above the train: China red, North Korea blue-white-red
    fx = x + 16
    d.line([fx, y + 6, fx, y + h * 0.44], fill=(40, 40, 40), width=2)
    d.rectangle([fx, y + 7, fx + 30, y + 25], fill=(222, 41, 16))
    d.ellipse([fx + 4, y + 10, fx + 10, y + 16], fill=(255, 222, 0))
    fx2 = x + 56
    d.line([fx2, y + 6, fx2, y + h * 0.44], fill=(40, 40, 40), width=2)
    d.rectangle([fx2, y + 7, fx2 + 30, y + 25], fill=(255, 255, 255))
    d.rectangle([fx2, y + 11, fx2 + 30, y + 21], fill=(237, 28, 39))
    d.rectangle([fx2, y + 7, fx2 + 30, y + 11], fill=(2, 79, 162))
    d.rectangle([fx2, y + 21, fx2 + 30, y + 25], fill=(2, 79, 162))

def scene_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 228))
    # bar chart
    base = y + h * 0.82
    d.line([x + 16, base, x + w * 0.62, base], fill=INK, width=2)
    d.line([x + 16, y + 10, x + 16, base], fill=INK, width=2)
    bars = [0.3, 0.45, 0.38, 0.62, 0.55]
    bw = (w * 0.62 - 24) / len(bars)
    for i, hf in enumerate(bars):
        bx = x + 22 + i * bw
        top = base - hf * h * 0.62
        col = NAVY if i < 4 else (255, 255, 255)
        d.rectangle([bx, top, bx + bw - 6, base], fill=col, outline=NAVY, width=2)
    # expected bar dashed marker + ?
    ex = x + 22 + 4 * bw
    d.line([ex - 2, base - 0.55 * h * 0.62 - 8, ex + bw - 4, base - 0.55 * h * 0.62 - 8], fill=RED, width=2)
    f = font(SERIF, 20)
    text_in_box(d, ex, y + 6, bw, 24, "?", f, RED, align="center")
    # briefcase
    bx, by = x + w * 0.68, y + h * 0.34
    bw2, bh2 = w * 0.27, h * 0.4
    d.rounded_rectangle([bx, by, bx + bw2, by + bh2], radius=6, fill=(110, 72, 36), outline=(70, 44, 20), width=2)
    d.arc([bx + bw2 * 0.3, by - 14, bx + bw2 * 0.7, by + 10], 180, 360, fill=(70, 44, 20), width=4)
    d.line([bx, by + bh2 * 0.5, bx + bw2, by + bh2 * 0.5], fill=(70, 44, 20), width=2)
    d.rectangle([bx + bw2 / 2 - 7, by + bh2 * 0.5 - 5, bx + bw2 / 2 + 7, by + bh2 * 0.5 + 5], fill=GOLD)

SCENES = {"kyiv": scene_kyiv, "train": scene_train, "jobs": scene_jobs}

def icon_draw(d, kind, x, y, s):
    """Small square scene icon, s = side length."""
    if kind == "sun":
        d.rectangle([x, y, x + s, y + s], fill=(255, 240, 200))
        d.ellipse([x + s * 0.3, y + s * 0.3, x + s * 0.7, y + s * 0.7], fill=(255, 160, 20))
        for dx, dy in [(0.5, 0.08), (0.5, 0.92), (0.08, 0.5), (0.92, 0.5), (0.2, 0.2), (0.8, 0.8), (0.8, 0.2), (0.2, 0.8)]:
            d.line([x + s * 0.5, y + s * 0.5, x + s * dx, y + s * dy], fill=(255, 160, 20), width=3)
        d.line([x + 4, y + s - 6, x + s - 4, y + s - 6], fill=RED, width=3)
    elif kind == "rain":
        d.rectangle([x, y, x + s, y + s], fill=(205, 225, 240))
        d.ellipse([x + s * 0.15, y + s * 0.12, x + s * 0.6, y + s * 0.5], fill=(110, 130, 150))
        d.ellipse([x + s * 0.4, y + s * 0.18, x + s * 0.88, y + s * 0.52], fill=(110, 130, 150))
        for i in range(4):
            rx = x + s * (0.25 + i * 0.17)
            d.line([rx, y + s * 0.58, rx - 4, y + s * 0.85], fill=(30, 100, 190), width=3)
    elif kind == "chess":
        d.rectangle([x, y, x + s, y + s], fill=(240, 232, 210))
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x + c * s / 4, y + r * s / 4, x + (c + 1) * s / 4, y + (r + 1) * s / 4], fill=(150, 120, 80))
        # pawn
        px = x + s * 0.5
        d.ellipse([px - 7, y + s * 0.18, px + 7, y + s * 0.18 + 14], fill=INK)
        d.polygon([(px - 10, y + s * 0.72), (px + 10, y + s * 0.72), (px + 5, y + s * 0.38), (px - 5, y + s * 0.38)], fill=INK)
        d.rectangle([px - 12, y + s * 0.72, px + 12, y + s * 0.82], fill=INK)
    elif kind == "chart":
        d.rectangle([x, y, x + s, y + s], fill=(235, 242, 235))
        base = y + s * 0.85
        d.line([x + 6, base, x + s - 6, base], fill=INK, width=2)
        for i, hf in enumerate([0.35, 0.5, 0.42, 0.62]):
            bx = x + 5 + i * (s - 10) / 4
            d.rectangle([bx, base - hf * s * 0.7, bx + (s - 10) / 4 - 2, base], fill=GREEN)
        d.line([x + 8, y + s * 0.55, x + s * 0.5, y + s * 0.35, x + s - 10, y + s * 0.18], fill=RED, width=3)
    elif kind == "tent":
        d.rectangle([x, y, x + s, y + s], fill=(200, 215, 230))
        for i in range(5):
            rx = x + 8 + i * (s - 16) / 4
            d.line([rx, y + 4, rx - 4, y + s * 0.3], fill=(70, 120, 180), width=2)
        d.polygon([(x + s * 0.15, y + s * 0.8), (x + s * 0.5, y + s * 0.35), (x + s * 0.85, y + s * 0.8)], fill=(235, 230, 215), outline=(120, 110, 90), width=2)
        d.polygon([(x + s * 0.42, y + s * 0.8), (x + s * 0.5, y + s * 0.55), (x + s * 0.58, y + s * 0.8)], fill=(90, 80, 60))
        d.rectangle([x, y + s * 0.82, x + s, y + s], fill=(90, 130, 170))
    elif kind == "cart":
        d.rectangle([x, y, x + s, y + s], fill=(240, 240, 225))
        d.polygon([(x + s * 0.2, y + s * 0.3), (x + s * 0.85, y + s * 0.3), (x + s * 0.78, y + s * 0.62), (x + s * 0.28, y + s * 0.62)], outline=NAVY, width=3)
        d.line([x + s * 0.1, y + s * 0.22, x + s * 0.2, y + s * 0.3], fill=NAVY, width=3)
        d.line([x + s * 0.28, y + s * 0.62, x + s * 0.3, y + s * 0.72], fill=NAVY, width=3)
        d.line([x + s * 0.78, y + s * 0.62, x + s * 0.72, y + s * 0.72], fill=NAVY, width=3)
        d.ellipse([x + s * 0.28, y + s * 0.74, x + s * 0.28 + 9, y + s * 0.74 + 9], fill=NAVY)
        d.ellipse([x + s * 0.66, y + s * 0.74, x + s * 0.66 + 9, y + s * 0.74 + 9], fill=NAVY)
        d.rectangle([x + s * 0.35, y + s * 0.18, x + s * 0.5, y + s * 0.3], fill=RED)
        d.rectangle([x + s * 0.55, y + s * 0.14, x + s * 0.68, y + s * 0.3], fill=GOLD)
    elif kind == "brief":
        d.rectangle([x, y, x + s, y + s], fill=(240, 235, 220))
        bx, by, bw, bh = x + s * 0.14, y + s * 0.32, s * 0.72, s * 0.44
        d.rounded_rectangle([bx, by, bx + bw, by + bh], radius=5, fill=(110, 72, 36), outline=(70, 44, 20), width=2)
        d.arc([bx + bw * 0.32, by - 12, bx + bw * 0.68, by + 8], 180, 360, fill=(70, 44, 20), width=4)
        d.rectangle([bx + bw / 2 - 6, by + bh * 0.42, bx + bw / 2 + 6, by + bh * 0.42 + 9], fill=GOLD)
    elif kind == "gauge":
        d.rectangle([x, y, x + s, y + s], fill=(238, 238, 240))
        d.pieslice([x + s * 0.1, y + s * 0.2, x + s * 0.9, y + s * 1.0], 180, 360, fill=(255, 255, 255), outline=NAVY, width=2)
        d.pieslice([x + s * 0.1, y + s * 0.2, x + s * 0.9, y + s * 1.0], 180, 250, fill=(240, 170, 60))
        cx, cy = x + s * 0.5, y + s * 0.6
        d.line([cx, cy, cx + s * 0.22, cy - s * 0.2], fill=RED, width=3)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=INK)
    elif kind == "arch":
        d.rectangle([x, y, x + s, y + s], fill=(245, 232, 215))
        d.arc([x + s * 0.18, y + s * 0.14, x + s * 0.82, y + s * 0.78], 180, 360, fill=(160, 90, 40), width=5)
        d.line([x + s * 0.18, y + s * 0.46, x + s * 0.18, y + s * 0.85], fill=(160, 90, 40), width=5)
        d.line([x + s * 0.82, y + s * 0.46, x + s * 0.82, y + s * 0.85], fill=(160, 90, 40), width=5)
        d.line([x + s * 0.08, y + s * 0.85, x + s * 0.92, y + s * 0.85], fill=(160, 90, 40), width=4)
        d.ellipse([x + s * 0.42, y + s * 0.4, x + s * 0.58, y + s * 0.56], fill=PINK)

    elif kind == "f1":
        d.rectangle([x, y, x + s, y + s], fill=(30, 30, 44))
        # chequered flag strip
        for r in range(2):
            for c in range(6):
                if (r + c) % 2 == 0:
                    d.rectangle([x + 4 + c * (s - 8) / 6, y + 4 + r * 7, x + 4 + (c + 1) * (s - 8) / 6, y + 11 + r * 7], fill=(255, 255, 255))
        # car body + wheels
        d.polygon([(x + s * 0.1, y + s * 0.68), (x + s * 0.3, y + s * 0.55), (x + s * 0.55, y + s * 0.52),
                   (x + s * 0.8, y + s * 0.6), (x + s * 0.9, y + s * 0.68)], fill=RED)
        d.rectangle([x + s * 0.78, y + s * 0.4, x + s * 0.92, y + s * 0.5], fill=RED)
        d.ellipse([x + s * 0.16, y + s * 0.64, x + s * 0.16 + 12, y + s * 0.64 + 12], fill=(10, 10, 10))
        d.ellipse([x + s * 0.68, y + s * 0.64, x + s * 0.68 + 12, y + s * 0.64 + 12], fill=(10, 10, 10))
    elif kind == "ship":
        d.rectangle([x, y, x + s, y + s], fill=(200, 220, 235))
        d.polygon([(x + s * 0.12, y + s * 0.62), (x + s * 0.88, y + s * 0.62), (x + s * 0.76, y + s * 0.8),
                   (x + s * 0.24, y + s * 0.8)], fill=(70, 80, 95))
        d.rectangle([x + s * 0.3, y + s * 0.42, x + s * 0.55, y + s * 0.62], fill=(100, 112, 130))
        d.line([x + s * 0.42, y + s * 0.42, x + s * 0.42, y + s * 0.2], fill=(50, 55, 65), width=3)
        d.rectangle([x, y + s * 0.82, x + s, y + s], fill=(60, 110, 160))
        d.text((x + s * 0.62, y + s * 0.16), "?", font=font(SERIF, 16), fill=RED)
    elif kind == "crowd":
        d.rectangle([x, y, x + s, y + s], fill=(245, 235, 220))
        for i, fx in enumerate((0.24, 0.5, 0.76)):
            cx = x + s * fx
            d.ellipse([cx - 6, y + s * 0.3, cx + 6, y + s * 0.3 + 12], fill=INK)
            d.rectangle([cx - 7, y + s * 0.52, cx + 7, y + s * 0.85], fill=NAVY if i != 1 else RED)
        d.line([x + 4, y + s * 0.88, x + s - 4, y + s * 0.88], fill=INK, width=2)
    elif kind == "parl":
        d.rectangle([x, y, x + s, y + s], fill=(235, 240, 225))
        d.polygon([(x + s * 0.1, y + s * 0.34), (x + s * 0.5, y + s * 0.12), (x + s * 0.9, y + s * 0.34)], fill=(120, 90, 40))
        for i in range(4):
            cx = x + s * (0.22 + i * 0.19)
            d.rectangle([cx - 3, y + s * 0.38, cx + 3, y + s * 0.74], fill=(150, 125, 80))
        d.rectangle([x + s * 0.1, y + s * 0.76, x + s * 0.9, y + s * 0.84], fill=(120, 90, 40))
        d.rectangle([x + s * 0.44, y + s * 0.16, x + s * 0.56, y + s * 0.26], fill=GREEN)

# ---------------------------------------------------------------- map
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCEAN)
    def P(fx, fy):
        return (x + fx * w, y + fy * h)
    # faint graticule
    for gf in (0.25, 0.5, 0.75):
        d.line([x + gf * w, y, x + gf * w, y + h], fill=(44, 72, 108), width=1)
    for gf in (0.33, 0.66):
        d.line([x, y + gf * h, x + w, y + gf * h], fill=(44, 72, 108), width=1)
    land = [
        # North America
        [(0.02, 0.22), (0.06, 0.10), (0.14, 0.06), (0.24, 0.08), (0.30, 0.16),
         (0.28, 0.26), (0.24, 0.34), (0.20, 0.44), (0.16, 0.48), (0.14, 0.40),
         (0.10, 0.34), (0.05, 0.30)],
        # South America
        [(0.16, 0.52), (0.22, 0.50), (0.26, 0.58), (0.25, 0.72), (0.21, 0.88),
         (0.185, 0.94), (0.17, 0.76), (0.155, 0.62)],
        # Africa
        [(0.44, 0.40), (0.50, 0.36), (0.56, 0.40), (0.585, 0.50), (0.56, 0.66),
         (0.525, 0.82), (0.49, 0.78), (0.46, 0.62), (0.44, 0.50)],
        # Europe
        [(0.435, 0.20), (0.47, 0.12), (0.52, 0.10), (0.565, 0.14), (0.56, 0.24),
         (0.52, 0.30), (0.485, 0.33), (0.46, 0.29), (0.44, 0.26)],
        # Asia (with India triangle)
        [(0.56, 0.12), (0.68, 0.06), (0.82, 0.05), (0.90, 0.10), (0.905, 0.20),
         (0.86, 0.30), (0.83, 0.40), (0.79, 0.38), (0.76, 0.48), (0.72, 0.42),
         (0.695, 0.53), (0.665, 0.44), (0.63, 0.36), (0.585, 0.30), (0.565, 0.22)],
        # Japan hint
        [(0.855, 0.30), (0.875, 0.25), (0.888, 0.30), (0.865, 0.36)],
        # SE Asia islands
        [(0.75, 0.54), (0.81, 0.55), (0.80, 0.61), (0.75, 0.60)],
        [(0.83, 0.58), (0.87, 0.59), (0.86, 0.64), (0.83, 0.63)],
        # Australia
        [(0.80, 0.68), (0.88, 0.65), (0.93, 0.71), (0.92, 0.80), (0.87, 0.87),
         (0.815, 0.83), (0.795, 0.75)],
    ]
    for poly in land:
        d.polygon([P(fx, fy) for fx, fy in poly], fill=LAND, outline=LAND_D, width=1)
    # pins last, on top
    for num, (fx, fy) in sorted(PINS.items()):
        cx, cy = P(fx, fy)
        pin_badge(d, cx, cy, num, r=10)
    f = font(SANSB, 10)
    text_in_box(d, x + 6, y + h - 16, 200, 14, "PINS MATCH CARD NUMBERS 1-15", f, (220, 230, 245))

# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16
    CW = W - 2 * M

    # ---- masthead
    f_kick = font(SANSB, 11)
    text_in_box(d, M, 10, CW, 14, "ONE DAY OF WORLD NEWS  -  EVERY STORY HAPPENED OR WAS FIRST REPORTED TODAY, OR IS DUE TODAY",
                f_kick, GREY, align="center")
    f_title = fit(d, "Friday 4 December 2026", SERIF, 44, CW)
    text_in_box(d, M, 22, CW, 46, "Friday 4 December 2026", f_title, INK, align="center")
    d.line([M, 70, M + CW, 70], fill=INK, width=3)
    d.line([M, 74, M + CW, 74], fill=INK, width=1)

    # ---- navy banner with honest counts
    by = 78
    d.rectangle([M, by, M + CW, by + 24], fill=NAVY)
    banner = (f"{TOTAL_STORIES} STORIES  -  {len(REGION_COUNTS)} REGIONS  -  "
              f"{len(FIELD_SET)} FIELDS  -  3 LEADS  -  12 CARDS  -  25 BRIEFS")
    fb = fit(d, banner, SANSB, 15, CW - 20)
    text_in_box(d, M, by, CW, 24, banner, fb, (255, 255, 255), align="center", anchor_mid=True)

    # ---- standfirst (red, 3 leads)
    sy = 106
    stand = ("Kyiv mourns after three days of strikes  -  Kim Jong Un rides home from China at dawn  -  "
             "America waits on today's jobs report")
    fs = font(SERIF, 13)
    lines = wrap(d, stand, fs, CW)
    assert len(lines) <= 2
    yy = sy
    for ln in lines:
        text_in_box(d, M, yy, CW, 15, ln, fs, RED_D, align="center")
        yy += 15
    sy2 = yy

    # ---- six key numbers
    ny = sy2 + 5
    cell_w = CW / 6
    for i, (big, small) in enumerate(NUMBERS):
        cx = M + i * cell_w
        d.rectangle([cx + 2, ny, cx + cell_w - 2, ny + 44], fill=CARD, outline=LINE, width=1)
        d.rectangle([cx + 2, ny, cx + cell_w - 2, ny + 4], fill=RED if i in (0, 5) else NAVY)
        fb2 = fit(d, big, SERIF, 20, cell_w - 12)
        text_in_box(d, cx + 2, ny + 5, cell_w - 4, 22, big, fb2, INK, align="center")
        fsm = font(SANSB, 8)
        ly = ny + 28
        for ln in small.split("\n"):
            text_in_box(d, cx + 2, ly, cell_w - 4, 8, ln, fsm, GREY, align="center")
            ly += 8

    # ---- region chips (sum asserted)
    cy = ny + 49
    chip_total = sum(REGION_COUNTS[r] for r in REGION_ORDER)
    assert chip_total == TOTAL_STORIES, chip_total
    fch = font(SANSB, 10)
    cx = M
    for r in REGION_ORDER:
        label = f"{r} {REGION_COUNTS[r]}"
        wch = tw(d, label, fch) + 16
        assert cx + wch <= M + CW, f"chips overflow at {r}"
        d.rounded_rectangle([cx, cy, cx + wch, cy + 18], radius=9, fill=(255, 255, 255), outline=NAVY, width=1)
        text_in_box(d, cx, cy, wch, 18, label, fch, NAVY, align="center", anchor_mid=True)
        cx += wch + 6

    # ---- Friday in UTC strip
    uy = cy + 22
    d.rectangle([M, uy, M + CW, uy + 28], fill=NAVY_D)
    fu = font(SANSB, 10)
    text_in_box(d, M + 8, uy, 110, 28, "FRIDAY IN UTC", fu, GOLD, anchor_mid=True)
    ux = M + 118
    slot = (CW - 118) / len(UTC_STRIP)
    for t, what in UTC_STRIP:
        ft = fit(d, t, SANSB, 11, slot - 6)
        text_in_box(d, ux, uy + 1, slot - 4, 13, t, ft, (255, 255, 255), align="center")
        fw = fit(d, what, SANS, 8, slot - 6)
        text_in_box(d, ux, uy + 15, slot - 4, 11, what, fw, (200, 212, 232), align="center")
        ux += slot

    # ---- three lead cards
    ly = uy + 34
    lead_h = 214
    lead_w = (CW - 16) / 3
    for i, s in enumerate(LEADS):
        x = M + i * (lead_w + 8)
        d.rectangle([x, ly, x + lead_w, ly + lead_h], fill=CARD, outline=LINE, width=1)
        # scene (top, fixed height; never overlaps text below)
        sc_h = 52
        SCENES[s["scene"]](d, x + 6, ly + 6, lead_w - 12, sc_h)
        # pin + kicker + status pill row
        pin_badge(d, x + 17, ly + sc_h + 18, i + 1, r=11)
        fk = fit(d, s["kicker"], SANSB, 10, lead_w - 120)
        text_in_box(d, x + 32, ly + sc_h + 10, lead_w - 120, 12, s["kicker"], fk, RED_D)
        pill(d, x + lead_w - 86, ly + sc_h + 10, s["status"], STATUS_COLOR[s["status"]])
        # headline serif: largest size whose wrap stays within 2 lines
        fh = font(SERIF, 17)
        for sz in range(24, 16, -1):
            cand = font(SERIF, sz)
            if len(wrap(d, s["headline"], cand, lead_w - 16)) <= 2:
                fh = cand
                break
        hy = draw_wrapped(d, x + 8, ly + sc_h + 28, s["headline"], fh, lead_w - 16, INK,
                          leading=int(fh.size * 1.12), max_lines=2)
        # body
        fbd = font(SANS, 8)
        byy = draw_wrapped(d, x + 8, hy + 2, s["body"], fbd, lead_w - 16, (40, 40, 44),
                           leading=10, max_lines=6)
        assert byy <= ly + lead_h - 34, f"lead {i+1} body overflows card"
        # why it matters
        fwhy = font(SANSB, 9)
        wy = draw_wrapped(d, x + 8, ly + lead_h - 34, "WHY IT MATTERS: " + s["why"], fwhy,
                          lead_w - 16, NAVY, leading=11, max_lines=2)
        assert wy <= ly + lead_h - 12, f"lead {i+1} why overflows"
        # source
        fsrc = font(SANS, 8)
        text_in_box(d, x + 8, ly + lead_h - 11, lead_w - 16, 10, "Source: " + s["source"], fsrc, GREY)

    # ---- map + how to read + date check row
    my = ly + lead_h + 8
    map_h = 100
    map_w = 480
    draw_map(d, M, my, map_w, map_h)
    hx = M + map_w + 8
    hw = 248
    d.rectangle([hx, my, hx + hw, my + map_h], fill=CARD, outline=LINE, width=1)
    fh2 = font(SERIF, 13)
    text_in_box(d, hx + 10, my + 5, hw - 20, 16, "HOW TO READ", fh2, INK)
    ry = my + 24
    for st, meaning in HOW_TO_READ:
        pill(d, hx + 10, ry, st, STATUS_COLOR[st])
        fm = font(SANS, 9)
        ry = draw_wrapped(d, hx + 104, ry + 1, meaning, fm, hw - 114, (40, 40, 44), leading=11, max_lines=2)
        ry += 2
    assert ry <= my + map_h - 12, "how-to-read overflows"
    fday = font(SANSB, 8)
    text_in_box(d, hx + 10, my + map_h - 12, hw - 20, 10,
                "THU = broke Thu evening, dominating Fri.", fday, GREY)

    dx = hx + hw + 8
    dw = CW - map_w - hw - 16
    d.rectangle([dx, my, dx + dw, my + map_h], fill=(253, 248, 235), outline=GOLD, width=1)
    fh5 = font(SERIF, 13)
    text_in_box(d, dx + 10, my + 5, dw - 20, 16, "DATE CHECK", fh5, RED_D)
    fd = font(SANS, 7)
    yy = my + 20
    yy = draw_wrapped(d, dx + 10, yy, "Left out - not 4 December:", font(SANSB, 8), dw - 20, INK, leading=9, max_lines=1)
    for item in DATE_CHECK_DROPPED:
        yy = draw_wrapped(d, dx + 14, yy, "- " + item, fd, dw - 24, (60, 55, 40), leading=7, max_lines=1)
    yy = draw_wrapped(d, dx + 10, yy + 1, "Not yet known (due today):", font(SANSB, 8), dw - 20, INK, leading=8, max_lines=1)
    for item in DATE_CHECK_NOTYET:
        yy = draw_wrapped(d, dx + 14, yy, "- " + item, fd, dw - 24, (60, 55, 40), leading=7, max_lines=1)
    assert yy <= my + map_h - 2, "date check overflows"

    # ---- supporting cards 3x3
    gy = my + map_h + 8
    card_h = 68
    card_w = (CW - 16) / 3
    for i, c in enumerate(CARDS):
        col, row = i % 3, i // 3
        x = M + col * (card_w + 8)
        y = gy + row * (card_h + 6)
        d.rectangle([x, y, x + card_w, y + card_h], fill=CARD, outline=LINE, width=1)
        icon_draw(d, c["icon"], x + 6, y + 5, 26)
        pin_badge(d, x + 52, y + 14, c["pin"], r=9)
        fk = fit(d, c["kicker"], SANSB, 9, card_w - 150)
        text_in_box(d, x + 64, y + 6, card_w - 150, 11, c["kicker"], fk, RED_D)
        # number tag right
        ftag = font(SANSB, 10)
        twd = tw(d, c["tag"], ftag) + 12
        d.rectangle([x + card_w - twd - 6, y + 5, x + card_w - 6, y + 21], fill=NAVY)
        text_in_box(d, x + card_w - twd - 6, y + 5, twd, 16, c["tag"], ftag, (255, 255, 255),
                    align="center", anchor_mid=True)
        fh3 = font(SERIF, 10)
        for sz in range(13, 9, -1):
            cand = font(SERIF, sz)
            if len(wrap(d, c["headline"], cand, card_w - 70)) <= 2:
                fh3 = cand
                break
        hy = draw_wrapped(d, x + 64, y + 18, c["headline"], fh3, card_w - 70, INK,
                          leading=11, max_lines=2)
        assert hy <= y + 32, f"card {c['pin']} headline overflows"
        fbd = font(SANS, 8)
        byy = draw_wrapped(d, x + 6, y + 33, c["body"], fbd, card_w - 12, (40, 40, 44),
                           leading=8, max_lines=3)
        # status + source line
        src = c["status"] + " - " + c["source"]
        fsrc = fit(d, src, SANS, 7, card_w - 12, min_size=7)
        text_in_box(d, x + 6, y + card_h - 9, card_w - 12, 8, src, fsrc, STATUS_COLOR[c["status"]])
        assert byy <= y + card_h - 10, f"card {c['pin']} body overflows"

    # ---- bottom: briefs full width, 4 columns
    by2 = gy + 4 * card_h + 3 * 6 + 8
    bot_h = 1024 - by2 - 20
    d.rectangle([M, by2, M + CW, by2 + bot_h], fill=CARD, outline=LINE, width=1)
    fh4 = font(SERIF, 13)
    text_in_box(d, M + 10, by2 + 4, CW - 20, 16, "THE DAY IN BRIEF - 25 MORE STORIES (status in brackets)", fh4, INK)
    col_w = (CW - 20 - 4 * 8) / 5
    fb3 = font(SANS, 7)
    cols = [BRIEFS[0:5], BRIEFS[5:10], BRIEFS[10:15], BRIEFS[15:20], BRIEFS[20:25]]
    for ci, col in enumerate(cols):
        bx = M + 10 + ci * (col_w + 8)
        yy = by2 + 20
        for st, _rg, _fl, text in col:
            full = f"({st}) {text}"
            yy = draw_wrapped(d, bx, yy, full, fb3, col_w, (35, 35, 38), leading=7, max_lines=5)
            yy += 3
        assert yy <= by2 + bot_h - 2, f"brief column {ci} overflows"

    # ---- footer
    fy = 1024 - 18
    ff = font(SANS, 9)
    text_in_box(d, M, fy, CW, 12,
                "Friday 4 December 2026  -  times UTC  -  scenes are drawings, not photos  -  statuses defined above; scheduled items are expectations, not results",
                ff, GREY, align="center")

    return img

def output_path():
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env) / "entry.png"
    if Path("/output").is_dir():
        return Path("/output/entry.png")
    return HERE / "entry.png"

def main():
    img = build()
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, format="PNG", compress_level=9)
    print(f"wrote {out} ({out.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
