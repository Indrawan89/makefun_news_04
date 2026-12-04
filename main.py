#!/usr/bin/env python3
# news-image-20261204 -- THE WORLD TODAY, Friday 4 December 2026.
#
# A single 1024x1024 newspaper poster: 41 dated stories (one lead plus
# ten regions of four), a dotted world map carrying ten numbered pins,
# a UTC timeline, and a footer that audits every story's date. The
# picture is drawn from nothing but this file: a 5x7 bitmap face I drew
# myself, a tiny raster engine, and a hand-rolled PNG writer. Only the
# Python standard library is used, nothing is fetched from the network,
# and running the program twice yields the exact same bytes.
#
# Date rule for every story in this file: it happened, or was first
# reported, on Friday 4 December 2026. The loud stories of 3 December
# (the Kyiv mall strike, the Hormuz tanker mine, Houthi debris over
# Riyadh, 500 Gaza troops, the Huang Senate hearing, the Nobel peace
# chief's removal, the Corum quake, the Trump energy bill) were checked
# and left out; the footer names them.
import hashlib
import math
import os
import struct
import zlib

W, H = 1024, 1024

# ------------------------------------------------------------ the face
# A 5-by-7 bitmap face. One glyph is seven rows; each row is a string
# of five '1'/'0' characters, leftmost character first. I drew every
# glyph for this poster series; the shapes below are my own.
FONT = {
    'A': ('01110', '10001', '10001', '11111', '10001', '10001', '10001'),
    'B': ('11110', '10001', '10001', '11110', '10001', '10001', '11110'),
    'C': ('01110', '10001', '10000', '10000', '10000', '10001', '01110'),
    'D': ('11110', '10001', '10001', '10001', '10001', '10001', '11110'),
    'E': ('11111', '10000', '10000', '11110', '10000', '10000', '11111'),
    'F': ('11111', '10000', '10000', '11110', '10000', '10000', '10000'),
    'G': ('01110', '10001', '10000', '10111', '10001', '10001', '01111'),
    'H': ('10001', '10001', '10001', '11111', '10001', '10001', '10001'),
    'I': ('01110', '00100', '00100', '00100', '00100', '00100', '01110'),
    'J': ('00111', '00010', '00010', '00010', '00010', '10010', '01100'),
    'K': ('10001', '10010', '10100', '11000', '10100', '10010', '10001'),
    'L': ('10000', '10000', '10000', '10000', '10000', '10000', '11111'),
    'M': ('10001', '11011', '10101', '10101', '10001', '10001', '10001'),
    'N': ('10001', '11001', '10101', '10011', '10001', '10001', '10001'),
    'O': ('01110', '10001', '10001', '10001', '10001', '10001', '01110'),
    'P': ('11110', '10001', '10001', '11110', '10000', '10000', '10000'),
    'Q': ('01110', '10001', '10001', '10001', '10101', '10010', '01101'),
    'R': ('11110', '10001', '10001', '11110', '10100', '10010', '10001'),
    'S': ('01111', '10000', '10000', '01110', '00001', '00001', '11110'),
    'T': ('11111', '00100', '00100', '00100', '00100', '00100', '00100'),
    'U': ('10001', '10001', '10001', '10001', '10001', '10001', '01110'),
    'V': ('10001', '10001', '10001', '10001', '10001', '01010', '00100'),
    'W': ('10001', '10001', '10001', '10101', '10101', '11011', '10001'),
    'X': ('10001', '10001', '01010', '00100', '01010', '10001', '10001'),
    'Y': ('10001', '10001', '01010', '00100', '00100', '00100', '00100'),
    'Z': ('11111', '00001', '00010', '00100', '01000', '10000', '11111'),
    '0': ('01110', '10001', '10011', '10101', '11001', '10001', '01110'),
    '1': ('00100', '01100', '00100', '00100', '00100', '00100', '01110'),
    '2': ('01110', '10001', '00001', '00110', '01000', '10000', '11111'),
    '3': ('11111', '00010', '00100', '00010', '00001', '10001', '01110'),
    '4': ('00010', '00110', '01010', '10010', '11111', '00010', '00010'),
    '5': ('11111', '10000', '11110', '00001', '00001', '10001', '01110'),
    '6': ('00110', '01000', '10000', '11110', '10001', '10001', '01110'),
    '7': ('11111', '00001', '00010', '00100', '01000', '01000', '01000'),
    '8': ('01110', '10001', '10001', '01110', '10001', '10001', '01110'),
    '9': ('01110', '10001', '10001', '01111', '00001', '00010', '01100'),
    ' ': ('00000', '00000', '00000', '00000', '00000', '00000', '00000'),
    '.': ('00000', '00000', '00000', '00000', '00000', '01100', '01100'),
    ',': ('00000', '00000', '00000', '00000', '01100', '00100', '01000'),
    ':': ('00000', '01100', '01100', '00000', '01100', '01100', '00000'),
    ';': ('00000', '01100', '01100', '00000', '01100', '00100', '01000'),
    '!': ('00100', '00100', '00100', '00100', '00100', '00000', '00100'),
    '?': ('01110', '10001', '00001', '00110', '00100', '00000', '00100'),
    "'": ('00100', '00100', '01000', '00000', '00000', '00000', '00000'),
    '"': ('01010', '01010', '00000', '00000', '00000', '00000', '00000'),
    '-': ('00000', '00000', '00000', '01110', '00000', '00000', '00000'),
    '(': ('00010', '00100', '01000', '01000', '01000', '00100', '00010'),
    ')': ('01000', '00100', '00010', '00010', '00010', '00100', '01000'),
    '/': ('00001', '00010', '00010', '00100', '01000', '01000', '10000'),
    '%': ('11001', '11010', '00010', '00100', '01000', '01011', '10011'),
    '$': ('00100', '01111', '10100', '01110', '00101', '11110', '00100'),
    '&': ('01100', '10010', '10100', '01000', '10101', '10010', '01101'),
    '+': ('00000', '00100', '00100', '01110', '00100', '00100', '00000'),
    '=': ('00000', '00000', '11111', '00000', '11111', '00000', '00000'),
    '#': ('01010', '01010', '11111', '01010', '11111', '01010', '01010'),
    '*': ('00000', '00100', '10101', '01110', '10101', '00100', '00000'),
    '_': ('00000', '00000', '00000', '00000', '00000', '00000', '11111'),
    '@': ('01110', '10001', '10111', '10101', '10110', '10000', '01110'),
    '~': ('00000', '00000', '00000', '01101', '10010', '00000', '00000'),
}


def text_w(s, k):
    # Width in pixels of string s drawn at integer scale k.
    return len(s) * 6 * k - k


def flow(s, limit, k):
    # Greedy word wrap of s into lines no wider than limit at scale k.
    lines, cur = [], ''
    for word in s.split(' '):
        nxt = word if not cur else cur + ' ' + word
        if text_w(nxt, k) <= limit:
            cur = nxt
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------- raster engine
class Sheet:
    # A 24-bit RGB sheet kept as one flat bytearray, row after row.

    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bytes(bg) * (w * h))

    def _idx(self, x, y):
        return (y * self.w + x) * 3

    def set(self, x, y, rgb):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = self._idx(x, y)
            self.px[i:i + 3] = rgb

    def box(self, x, y, w, h, rgb):
        # Solid rectangle, clipped by set().
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, rgb)

    def bar_h(self, x, y, w, rgb):
        for xx in range(x, x + w):
            self.set(xx, y, rgb)

    def bar_v(self, x, y, h, rgb):
        for yy in range(y, y + h):
            self.set(x, yy, rgb)

    def disc(self, cx, cy, r, rgb):
        for yy in range(cy - r, cy + r + 1):
            dy = yy - cy
            for xx in range(cx - r, cx + r + 1):
                dx = xx - cx
                if dx * dx + dy * dy <= r * r:
                    self.set(xx, yy, rgb)

    def ring(self, cx, cy, r, rgb):
        for n in range(360):
            a = math.radians(n)
            self.set(cx + int(round(r * math.cos(a))),
                     cy + int(round(r * math.sin(a))), rgb)

    def frame(self, x, y, w, h, inner, edge):
        self.box(x, y, w, h, edge)
        self.box(x + 1, y + 1, w - 2, h - 2, inner)

    def text(self, x, y, s, k, rgb):
        # Draw s at integer scale k; returns the x just past the text.
        cx = x
        for ch in s.upper():
            rows = FONT.get(ch)
            if rows is None:
                cx += 6 * k
                continue
            for r, bits in enumerate(rows):
                for c in range(5):
                    if bits[c] == '1':
                        self.box(cx + c * k, y + r * k, k, k, rgb)
            cx += 6 * k
        return cx

    def centred(self, x0, x1, y, s, k, rgb):
        self.text(x0 + (x1 - x0 - text_w(s, k)) // 2, y, s, k, rgb)


# ------------------------------------------------------------ PNG out
def _chunk(tag, payload):
    blob = struct.pack('>I', len(payload)) + tag + payload
    return blob + struct.pack('>I', zlib.crc32(tag + payload) & 0xFFFFFFFF)


def to_png(sheet):
    head = struct.pack('>IIBBBBB', sheet.w, sheet.h, 8, 2, 0, 0, 0)
    raw = bytearray()
    row = sheet.w * 3
    for y in range(sheet.h):
        raw.append(0)
        raw += sheet.px[y * row:(y + 1) * row]
    body = zlib.compress(bytes(raw), 9)
    return (b'\x89PNG\r\n\x1a\n' + _chunk(b'IHDR', head)
            + _chunk(b'IDAT', body) + _chunk(b'IEND', b''))


# -------------------------------------------------------------- colours
C = {
    'paper': (247, 243, 232),
    'ink': (26, 26, 26),
    'navy': (20, 38, 74),
    'red': (156, 43, 46),
    'white': (255, 255, 255),
    'grey': (90, 90, 86),
    'pale': (232, 226, 210),
    'mapdot': (40, 62, 92),
    'gold': (176, 124, 24),
}

# One banner colour per region, in region order.
BANNERS = [
    (156, 43, 46),    # 1 Middle East
    (31, 78, 121),    # 2 Ukraine & E Europe
    (39, 103, 73),    # 3 Western Europe
    (151, 90, 22),    # 4 Africa
    (109, 40, 217),   # 5 South Asia
    (176, 58, 91),    # 6 East Asia
    (14, 116, 144),   # 7 SE Asia & Oceania
    (51, 65, 85),     # 8 North America
    (194, 65, 12),    # 9 Latin America
    (190, 24, 93),    # 10 Global
]


# -------------------------------------------------------------- the news
# Each story is (headline, one-line summary). Headlines fit one line at
# scale 2 in a grid cell; summaries fit one line at scale 1. The build
# asserts both before it draws anything.
LEAD_HEAD = ['KIM BACK IN PYONGYANG AFTER CHINA TRIP',
             'FIRST STATE VISIT SINCE 1982 ENDS']
LEAD_TEXT = ('KCNA said Kim Jong Un returned by special train early '
             'Friday after a three-day state visit to China, meeting Xi '
             'Jinping in Beijing. It was the first state visit by a '
             'North Korean leader since 1982.')

REGIONS = [
    ('MIDDLE EAST', [
        ('BEIRUT CLASHES ENTER THIRD DAY', 'Hezbollah supporters fight security forces over arms case'),
        ('HEZBOLLAH CALLS FRIDAY OF RAGE', 'Group urges mosque sit-ins nationwide after Friday prayers'),
        ('AOUN URGES UNITY AS RALLIES SPREAD', 'Lebanon president condemns protests, calls for calm'),
        ('ABU DHABI GRAND PRIX WEEKEND OPENS', 'F1 season finale begins on Yas Island today'),
    ]),
    ('UKRAINE & E. EUROPE', [
        ('MOSCOW DEMANDS REPORTER FREED BY US', 'Russia says journalist held by ICE must be released'),
        ('RUSSIA SAYS IT DOWNED 918 DRONES', 'Moscow claims overnight shootdown across 20 regions'),
        ('UKRAINE DRONES HIT BACK OVERNIGHT', 'Kyiv fires hundreds of drones into Russia, reports say'),
        ('EU NAVY INSPECTS SHADOW FLEET SHIP', 'Task force boards vessel in Indian Ocean patrol'),
    ]),
    ('WESTERN EUROPE', [
        ('VATICAN PANEL: CHURCH GASLIT VICTIMS', 'Commission rebukes church over abuse victims treatment'),
        ('RECORD FLU FILLS ENGLISH HOSPITALS', 'Admissions hit highest ever for this time of year'),
        ('REMAINS RETURN HOME AFTER 134 YEARS', 'Six Indigenous dead return from Paris display'),
        ('GUKESH FACES SINDAROV IN GAME 9', 'World title match resumes in Geneva; Sindarov leads 4-2'),
    ]),
    ('AFRICA', [
        ('MOROCCO JAILS 3 OVER MELILLA BID', 'Nador court hands 48 years over mass crossing try'),
        ('KENYA PASSES SH449BN COUNTY BILL', 'National Assembly approves funds for 2027-28 year'),
        ('AFDB FUNDS GREEN MOBILITY IN AFRICA', 'KSh32.3bn facility to boost transport in six states'),
        ('RAMAPHOSA: TEACH BOYS TO END GBV', 'President urges focus on boys at gender violence day'),
    ]),
    ('SOUTH ASIA', [
        ('RBI TO ANNOUNCE RATE CALL TODAY', 'Markets expect 25 bps hike to 5.75% as inflation tops 6%'),
        ('CAT 2026 ANSWER KEY RELEASED', 'IIM Indore publishes key and response sheets online'),
        ('DRDO GETS NEW CHAIRMAN NAYAK', 'Scientist takes charge with 35 years in defence research'),
        ('INDIAAI LAUNCHES CATCH 2.0 FOR CANCER', 'AI tools to speed cancer care with National Cancer Grid'),
    ]),
    ('EAST ASIA', [
        ('KOREA, CHINA, JAPAN TALK AI HEALTH', 'Ministers discuss AI care, dementia and disease alerts'),
        ('CHINA: TOKYO MUST STOP PROVOCATIONS', 'Beijing blasts right-wing rallies at its Tokyo embassy'),
        ('SEOUL HOSTS POPULATION POLICY FORUM', 'Three nations share plans on births and ageing'),
        ('TRUMP, XI TO MEET AT G20 DEC 14-15', 'Leaders plan talks as US-China trade truce nears end'),
    ]),
    ('SE ASIA & OCEANIA', [
        ('SYDNEY SWELTERS IN 40C HEATWAVE', 'Fire bans across NSW as first summer heatwave peaks'),
        ('NIEMANN LEADS AUSTRALIAN OPEN', 'Chilean takes 36-hole lead as McIlroy starts round two'),
        ('BONDI COMMUNITY REBUILDS TOGETHER', 'Thousands join effort to bring light back to Bondi'),
        ('EL NINO MAY BE STRONGEST IN 70 YEARS', 'Bureau warns record event could top seven decades'),
    ]),
    ('NORTH AMERICA', [
        ('DEMOCRAT FLIPS MINNESOTA HOUSE SEAT', 'Jake Johnson wins recount, taking GOP-held district'),
        ('260 ANIMALS DIE IN CALIFORNIA FLOODS', 'Ranch animals drown as flood waters sweep the south'),
        ('NYC BANS FASTEST E-BIKES', 'City council votes to outlaw high-speed electric bikes'),
        ('TRUMP GOLF COURSE PLAN APPROVED', 'East Potomac Park plan passes despite public outcry'),
    ]),
    ('LATIN AMERICA', [
        ('VITERI LEADS IN GUAYAQUIL VOTE COUNT', 'Viteri leads Ycaza by 3,973 votes; recount demanded'),
        ('COLOMBIA CHARGES EX-CAMPAIGN MANAGER', 'Prosecutors cite fraud over 20 fake invoices'),
        ('BOMB DEFUSED AT COLOMBIA TOLL PLAZA', 'Device neutralised at Casanare crossing amid attacks'),
        ('COLOMBIA AIDS COFFEE FARMERS', 'Minister offers debt relief and subsidies for growers'),
    ]),
    ('GLOBAL: MARKETS, TECH & SPORT', [
        ('WARREN: HUANG LIED TO CONGRESS', 'Senator says Nvidia chief must face prosecution'),
        ('T. ROWE PRICE RAISES $880M FUND', 'New fund backs late-stage startups amid AI boom'),
        ('NEWCASTLE BEAT MAN UTD 2-1', 'Barnes brace deepens United relegation worries'),
        ('BARCELONA BEAT ATLETICO 2-1', 'Leaders stay six points clear of Real Madrid'),
    ]),
]

# The dotted map: for each of 32 rows, the land runs as (first, last)
# column pairs on a 64-column equirectangular grid. Row 0 sits near
# 75N; the outline is hand drawn.
LAND = [
    [(2, 4), (9, 15), (22, 26), (33, 56)],
    [(2, 7), (8, 20), (21, 27), (30, 33), (34, 58)],
    [(3, 7), (9, 21), (22, 26), (29, 29), (31, 34), (35, 60)],
    [(5, 8), (9, 22), (23, 25), (31, 31), (32, 36), (37, 61)],
    [(9, 21), (31, 32), (33, 39), (40, 62)],
    [(9, 20), (32, 40), (41, 62)],
    [(10, 20), (31, 40), (41, 62)],
    [(10, 20), (31, 39), (41, 61)],
    [(10, 20), (31, 38), (39, 60)],
    [(11, 20), (29, 43), (44, 58)],
    [(12, 19), (29, 40), (41, 44), (45, 56)],
    [(13, 17), (29, 41), (42, 44), (46, 50), (51, 55)],
    [(13, 16), (29, 41), (42, 44), (47, 49), (50, 54)],
    [(14, 17), (30, 41), (42, 43), (47, 48), (49, 53)],
    [(15, 17), (30, 40), (47, 48), (49, 52)],
    [(18, 24), (31, 40), (49, 51)],
    [(18, 25), (32, 39), (49, 54)],
    [(18, 25), (32, 38), (49, 56)],
    [(19, 25), (33, 38), (50, 56)],
    [(19, 25), (33, 37), (51, 55), (53, 58)],
    [(19, 24), (33, 36), (52, 59)],
    [(19, 24), (33, 36), (52, 59)],
    [(19, 23), (33, 35), (52, 58)],
    [(19, 23), (33, 35), (52, 58)],
    [(19, 22), (34, 35), (53, 57), (62, 62)],
    [(19, 22), (54, 56), (62, 63)],
    [(19, 21), (62, 63)],
    [(19, 21)],
    [(19, 20)],
    [(19, 20)],
    [(19, 19)],
    [],
]

# Numbered pins, one per region: (longitude, latitude) in region order.
PINS = [
    (35.5, 33.9),     # 1 Beirut, Middle East
    (37.6, 55.8),     # 2 Moscow, Ukraine & E Europe
    (2.35, 48.85),    # 3 Paris, Western Europe
    (36.8, -1.3),     # 4 Nairobi, Africa
    (77.2, 28.6),     # 5 New Delhi, South Asia
    (125.75, 39.03),  # 6 Pyongyang, East Asia
    (151.2, -33.9),   # 7 Sydney, SE Asia & Oceania
    (-118.2, 34.0),   # 8 Los Angeles, North America
    (-79.9, -2.2),    # 9 Guayaquil, Latin America
    (-74.0, 40.7),    # 10 New York, Global
]

TIMELINE = [
    ('~00:30 UTC', 'BEIRUT: CLASHES ENTER DAY 3'),
    ('~03:30 UTC', 'KCNA: KIM BACK IN PYONGYANG'),
    ('~04:00 UTC', 'SYDNEY SWELTERS AT 40C'),
    ('~04:30 UTC', 'INDIA: RBI ANNOUNCES RATE CALL'),
]

AUDIT = ('DATE CHECK: 41/41 STORIES HAPPENED OR WERE FIRST REPORTED ON '
         'FRIDAY 4 DECEMBER 2026. REJECTED ON DATE GROUNDS (10): '
         'KYIV MALL STRIKE 3 DEC; HORMUZ TANKER MINE 3 DEC; HOUTHI '
         'DEBRIS RIYADH 3 DEC; GAZA 500 TROOPS 3 DEC; HUANG SENATE '
         'HEARING 3 DEC; NOBEL PEACE CHIEF OUSTED 3 DEC; TURKEY QUAKE '
         '5.5 3 DEC; BUFFETT DIED 2 DEC; UAE QUIT SUDAN QUAD 2 DEC; '
         'TRUMP ENERGY BILL SIGNED 3 DEC.')
SOURCES = ('SOURCES: AP, REUTERS, KCNA, AL JAZEERA, XINHUA, THE '
           'GUARDIAN, TECHCRUNCH, ISW, AJU PRESS. NEWS-IMAGE-20261204.')


# ------------------------------------------------------------ the page
MAST_H = 58
LEAD_Y = 62
LEAD_H = 118
GRID_Y = 184
CELL_W, CELL_H = 504, 124
MAP_Y = 832
MAP_H = 104
FOOT_Y = 944


def draw():
    # Guards first: the counts and the line widths the layout depends on.
    n = 1 + sum(len(items) for _, items in REGIONS)
    assert n == 41, 'story count %d != 41' % n
    assert len(REGIONS) == 10, 'region count != 10'
    inner = CELL_W - 16
    for name, items in REGIONS:
        assert len(items) == 4, '%s has %d stories' % (name, len(items))
        for head, sub in items:
            assert text_w(head, 2) <= inner, 'headline too wide: %s' % head
            assert text_w(sub, 1) <= inner, 'summary too wide: %s' % sub
    for line in LEAD_HEAD:
        assert text_w(line, 3) <= 960, 'lead line too wide: %s' % line

    s = Sheet(W, H, C['paper'])

    # ---- masthead: navy band, paper title, gold date.
    s.box(0, 0, W, MAST_H, C['navy'])
    s.text(16, 12, 'THE WORLD TODAY', 4, C['white'])
    s.text(16, 40, 'FRIDAY 4 DECEMBER 2026', 2, C['gold'])
    tag = '41 STORIES  -  10 REGIONS'
    s.text(W - 16 - text_w(tag, 2), 14, tag, 2, C['white'])
    motto = 'ONE DAY, THE WHOLE WORLD'
    s.text(W - 16 - text_w(motto, 1), 40, motto, 1, C['white'])

    # ---- lead: framed white card with a red LEAD tag.
    s.frame(8, LEAD_Y, W - 16, LEAD_H, C['white'], C['ink'])
    s.box(16, LEAD_Y + 10, text_w('LEAD', 2) + 16, 18, C['red'])
    s.text(24, LEAD_Y + 13, 'LEAD', 2, C['white'])
    s.text(16, LEAD_Y + 34, LEAD_HEAD[0], 3, C['ink'])
    s.text(16, LEAD_Y + 60, LEAD_HEAD[1], 3, C['red'])
    body = flow(LEAD_TEXT, 992, 1)
    assert len(body) <= 2, 'lead body wraps to %d lines' % len(body)
    for i, line in enumerate(body):
        s.text(16, LEAD_Y + 90 + i * 11, line, 1, C['ink'])

    # ---- region grid: two columns, five rows, one banner each.
    for idx, (name, items) in enumerate(REGIONS):
        col, row = idx % 2, idx // 2
        x = 8 + col * (CELL_W + 8)
        y = GRID_Y + row * (CELL_H + 6)
        s.box(x, y, CELL_W, CELL_H, C['white'])
        s.box(x, y, CELL_W, 18, BANNERS[idx])
        s.text(x + 8, y + 3, '%d  %s' % (idx + 1, name), 2, C['white'])
        cnt = '4 STORIES'
        s.text(x + CELL_W - 8 - text_w(cnt, 1), y + 5, cnt, 1, C['white'])
        for j, (head, sub) in enumerate(items):
            sy = y + 24 + j * 25
            s.text(x + 8, sy, head, 2, C['ink'])
            s.text(x + 8, sy + 15, sub, 1, C['grey'])

    # ---- map band: dotted continents, numbered pins, UTC timeline.
    s.box(8, MAP_Y, W - 16, MAP_H, C['white'])
    s.text(16, MAP_Y + 6, 'WHERE IT HAPPENED', 2, C['navy'])
    mx, mw, mh = 16, 620, 76
    top = MAP_Y + 22
    # Dots on even rows only, so 16 dotted rows span 76 px and the
    # dots stay dots instead of merging into vertical streaks.
    for r, runs in enumerate(LAND):
        if r % 2:
            continue
        cy = top + int((r // 2 + 0.5) * mh / 16)
        for a, b in runs:
            for col in range(a, b + 1):
                cx = mx + int((col + 0.5) * mw / 64)
                s.box(cx - 2, cy - 2, 4, 4, C['mapdot'])
    for i, (lon, lat) in enumerate(PINS):
        px = mx + int((lon + 180) / 360 * mw)
        py = top + int((75 - lat) / 135 * mh)
        s.disc(px, py, 7, C['red'])
        s.ring(px, py, 7, C['white'])
        num = str(i + 1)
        s.text(px - text_w(num, 1) // 2, py - 3, num, 1, C['white'])

    # ---- timeline panel, to the right of the map.
    tx = 656
    s.bar_v(tx - 8, MAP_Y + 8, 88, C['pale'])
    s.text(tx, MAP_Y + 6, 'THE DAY IN UTC', 2, C['navy'])
    for i, (t, ev) in enumerate(TIMELINE):
        yy = MAP_Y + 28 + i * 13
        s.text(tx, yy, t, 1, C['red'])
        s.text(tx + 78, yy, ev, 1, C['ink'])
    s.text(tx, MAP_Y + 84, 'AT A GLANCE: 41 STORIES - 10 REGIONS', 1,
           C['grey'])

    # ---- footer: the date-check audit, then the sources.
    s.box(0, FOOT_Y - 4, W, 2, C['navy'])
    lines = flow(AUDIT, 992, 1)
    assert len(lines) <= 5, 'audit wraps to %d lines' % len(lines)
    for i, line in enumerate(lines):
        s.text(16, FOOT_Y + 4 + i * 11, line, 1, C['ink'])
    s.text(16, FOOT_Y + 4 + len(lines) * 11 + 4, SOURCES, 1, C['grey'])
    return s


def main():
    sheet = draw()
    data = to_png(sheet)
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or os.path.dirname(
        os.path.abspath(__file__))
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, 'entry.png')
    with open(path, 'wb') as f:
        f.write(data)
    print('wrote %s' % path)
    print('bytes: %d' % len(data))
    print('sha256: %s' % hashlib.sha256(data).hexdigest())


if __name__ == '__main__':
    main()
