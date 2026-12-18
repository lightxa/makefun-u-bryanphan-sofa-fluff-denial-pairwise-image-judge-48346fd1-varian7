#!/usr/bin/env python3
"""First Snow of the Season: a golden retriever sits proudly beside a
snowdog it has sculpted from exploded sofa-cushion fluff, presenting its
masterpiece with one paw as if winter simply arrived indoors. The torn
sofa gapes behind them. Pure stdlib, deterministic, 1024x1024 PNG to
/output/entry.png (./entry.png fallback). No text."""
import math, os, random, struct, zlib

S = 2
W = H = 1024
SW, SH = W * S, H * S
buf = bytearray(SW * SH * 3)
rng = random.Random(20261218)

def C(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def put(x, y, col):
    if 0 <= x < SW and 0 <= y < SH:
        i = (y * SW + x) * 3
        buf[i:i+3] = bytes(col)

def rect(x, y, w, h, col):
    x, y, w, h = int(x*S), int(y*S), int(w*S), int(h*S)
    row = bytes(col) * max(0, min(w, SW - x))
    for yy in range(max(0, y), min(SH, y + h)):
        i = (yy * SW + max(0, x)) * 3
        buf[i:i+len(row)] = row

def ellipse(cx, cy, rx, ry, col, rot=0.0):
    cx, cy, rx, ry = cx*S, cy*S, rx*S, ry*S
    ca, sa = math.cos(rot), math.sin(rot)
    ext = math.hypot(rx, ry) + 2
    for yy in range(int(cy-ext), int(cy+ext)+1):
        for xx in range(int(cx-ext), int(cx+ext)+1):
            dx, dy = xx - cx, yy - cy
            u = (dx*ca + dy*sa) / rx
            v = (-dx*sa + dy*ca) / ry
            if u*u + v*v <= 1.0:
                put(xx, yy, col)

def circle(cx, cy, r, col):
    ellipse(cx, cy, r, r, col)

def poly(pts, col):
    pts = [(x*S, y*S) for x, y in pts]
    ys = [p[1] for p in pts]
    for yy in range(int(min(ys)), int(max(ys))+1):
        nodes = []
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                nodes.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for a, b in zip(nodes[::2], nodes[1::2]):
            for xx in range(int(a), int(b)+1):
                put(xx, yy, col)

def line(x1, y1, x2, y2, wdt, col):
    n = max(2, int(math.hypot(x2-x1, y2-y1) * S))
    for i in range(n + 1):
        t = i / n
        circle(x1 + (x2-x1)*t, y1 + (y2-y1)*t, wdt/2, col)

def rrect(x, y, w, h, r, col):
    rect(x+r, y, w-2*r, h, col); rect(x, y+r, w, h-2*r, col)
    for cx, cy in ((x+r, y+r), (x+w-r, y+r), (x+r, y+h-r), (x+w-r, y+h-r)):
        circle(cx, cy, r, col)

def puff(cx, cy, r, base='#ffffff', shade='#d9e6f2'):
    for dx, dy, rr in ((-0.55,0.15,0.62),(0.55,0.15,0.62),(0,-0.3,0.75),
                       (-0.25,0.35,0.6),(0.3,0.35,0.58)):
        circle(cx+dx*r, cy+dy*r, rr*r, C(shade))
    for dx, dy, rr in ((-0.5,0.05,0.58),(0.5,0.05,0.58),(0,-0.38,0.7),
                       (-0.2,0.25,0.55),(0.28,0.25,0.52)):
        circle(cx+dx*r, cy+dy*r, rr*r, C(base))

# ---------- room ----------
for y in range(720):                       # teal wall, soft vertical light
    t = y / 720
    rect(0, y, W, 1, (int(38+30*t), int(110+35*t), int(120+30*t)))
rect(0, 720, W, 304, C('#8a5a33'))         # wooden floor
for i in range(9):
    rect(0, 748 + i*34, W, 4, C('#744a28'))
rect(0, 706, W, 16, C('#2b6a72'))          # skirting
# window with falling snow: the dog's alibi
rrect(700, 60, 250, 300, 14, C('#f4e3c2'))
rect(716, 76, 218, 268, C('#bfe0f2'))
rect(817, 76, 14, 268, C('#f4e3c2')); rect(716, 200, 218, 14, C('#f4e3c2'))
for _ in range(46):
    circle(rng.uniform(726, 924), rng.uniform(86, 334), rng.uniform(3, 7), C('#ffffff'))
ellipse(825, 350, 120, 26, C('#ffffff'))
# framed portrait, crooked from the blast
poly([(88,96),(268,74),(282,226),(102,248)], C('#5b3a1e'))
poly([(104,110),(254,92),(266,214),(116,232)], C('#f7ead0'))
circle(185, 150, 34, C('#e8a83e')); ellipse(185, 205, 44, 26, C('#e8a83e'))
circle(172, 144, 5, C('#33241a')); circle(198, 144, 5, C('#33241a'))
ellipse(185, 162, 12, 8, C('#33241a'))

# ---------- exploded sofa ----------
SOFA, SOFA_D, SOFA_L = C('#b23a48'), C('#8c2b38'), C('#c9505e')
rrect(60, 430, 904, 250, 46, SOFA_D)       # backrest
rrect(84, 452, 856, 210, 40, SOFA)
for x in (300, 512, 724):                  # cushion seams
    rect(x, 462, 8, 190, SOFA_D)
rrect(36, 540, 130, 250, 44, SOFA)         # arms
rrect(858, 540, 130, 250, 44, SOFA)
rrect(120, 640, 784, 130, 34, SOFA_L)      # seat
rect(120, 736, 784, 14, SOFA_D)
# the gaping torn cushion, stuffing bursting out
poly([(560,470),(700,440),(760,540),(700,650),(560,640),(505,555)], C('#6e1f2a'))
for cx, cy, r in ((610,500,58),(680,545,66),(600,590,60),(665,470,44)):
    puff(cx, cy, r)
poly([(560,470),(610,540),(505,555)], SOFA_L)   # peeled fabric flaps
poly([(760,540),(690,575),(700,650)], SOFA_L)
poly([(700,440),(655,520),(610,470)], C('#d96a76'))
for _ in range(26):                        # blast puffs in the air
    puff(rng.uniform(60, 970), rng.uniform(300, 660), rng.uniform(14, 40))
# fluff drifts burying the floor
for cx, cy, r in ((120,930,120),(330,965,140),(560,945,130),(800,960,150),
                  (960,920,110),(210,880,80),(680,890,85),(60,850,70)):
    puff(cx, cy, r)

# ---------- the snowdog masterpiece ----------
SX = 792
ellipse(SX, 918, 118, 30, C('#c9d9ea'))    # shadow drift
puff(SX, 845, 105)                        # base ball
puff(SX, 712, 80)                         # belly ball
puff(SX, 596, 62)                         # head ball
ellipse(SX-58, 600, 24, 52, SOFA, rot=0.35)   # fabric ears, sofa red
ellipse(SX+58, 600, 24, 52, SOFA, rot=-0.35)
circle(SX-22, 584, 9, C('#26221f')); circle(SX+22, 584, 9, C('#26221f'))
circle(SX-19, 581, 3, C('#ffffff')); circle(SX+25, 581, 3, C('#ffffff'))
poly([(SX-6,600),(SX+64,612),(SX-6,622)], C('#f07f2e'))   # carrot nose
for y in (688, 728, 768):
    circle(SX, y, 9, C('#26221f'))        # coal buttons
line(SX+66, 700, SX+140, 622, 13, C('#6b4423'))   # stick arm waving
line(SX+140, 622, SX+162, 596, 9, C('#6b4423'))
line(SX+140, 622, SX+168, 632, 9, C('#6b4423'))
line(SX-66, 706, SX-128, 760, 13, C('#6b4423'))
rrect(SX-52, 640, 104, 26, 12, C('#2e7d8c'))      # scarf
rrect(SX+18, 660, 30, 74, 10, C('#2e7d8c'))
rect(SX+18, 712, 30, 10, C('#f2c14e'))

# ---------- the proud artist ----------
GOLD, GOLD_D, CREAM, INK = C('#eaa63c'), C('#c97f24'), C('#fbe3b0'), C('#33241a')
ellipse(400, 928, 210, 34, C('#c9d9ea'))   # shadow
# tail sweeping the fluff, mid wag
for i in range(28):
    t = i / 27
    circle(215 - 95*math.sin(t*2.2), 860 - 120*t, 34 - 12*t, GOLD_D if i % 2 else GOLD)
puff(120, 745, 34)                        # fluff kicked up by the tail
# haunches and body, chest out
ellipse(268, 820, 105, 118, GOLD, rot=0.25)
ellipse(520, 820, 105, 118, GOLD, rot=-0.25)
ellipse(400, 730, 168, 205, GOLD)
ellipse(400, 775, 112, 150, CREAM)        # chest bib
for i in range(7):                        # chest feathering
    ellipse(400, 680 + i*34, 96 - i*7, 20, CREAM if i % 2 else C('#f6d493'))
# front legs: left planted, right raised presenting the snowdog
rrect(318, 790, 56, 140, 26, GOLD)
ellipse(346, 932, 46, 24, GOLD)
for dx in (-22, 0, 22):
    line(346+dx, 918, 346+dx, 940, 6, GOLD_D)
line(478, 730, 600, 640, 58, GOLD)        # presenting foreleg
ellipse(618, 632, 44, 30, GOLD, rot=-0.5)  # paw, palm up like a show host
for dx, dy in ((-26,-14),(-4,-22),(20,-16)):
    circle(618+dx, 632+dy, 13, GOLD)
circle(618, 628, 10, C('#e58aa0'))        # paw pad
# hind paws peeking from the drift
ellipse(238, 936, 58, 26, GOLD); ellipse(560, 936, 58, 26, GOLD)
# scarf, because it is clearly winter in here
rrect(292, 520, 216, 46, 22, C('#2e7d8c'))
rect(292, 538, 216, 12, C('#f2c14e'))
rrect(452, 556, 44, 110, 14, C('#2e7d8c'))
rect(452, 634, 44, 12, C('#f2c14e'))
for dx in range(6, 44, 9):
    line(452+dx, 666, 452+dx, 690, 6, C('#2e7d8c'))
# head, chin high, utterly innocent
ellipse(272, 360, 58, 128, GOLD_D, rot=0.28)    # floppy ears
ellipse(528, 360, 58, 128, GOLD_D, rot=-0.28)
ellipse(272, 385, 34, 92, C('#b06f1c'), rot=0.28)
ellipse(528, 385, 34, 92, C('#b06f1c'), rot=-0.28)
circle(400, 370, 158, GOLD)
ellipse(400, 300, 130, 92, C('#f2b954'))        # forehead light
puff(400, 222, 42)                              # one fluff tuft, unexplained
ellipse(400, 452, 96, 72, CREAM)                # muzzle
ellipse(400, 420, 44, 30, INK)                  # nose
ellipse(386, 410, 15, 9, C('#6b5546'))
line(400, 448, 400, 472, 8, INK)
for i in range(21):                             # smug closed smile
    t = i / 20
    a = math.pi * (0.15 + 0.7*t)
    circle(400 + 58*math.cos(a), 462 + 30*math.sin(a), 6, INK)
ellipse(400, 512, 30, 20, C('#ef8fa5'))         # tongue tip, delighted
# eyes: half lidded, sliding toward the viewer, zero remorse
for ex in (322, 478):
    ellipse(ex, 352, 34, 38, C('#ffffff'))
    circle(ex + 10, 358, 17, INK)
    circle(ex + 16, 350, 6, C('#ffffff'))
    ellipse(ex, 326, 38, 20, GOLD)              # heavy proud lids
    line(ex-36, 334, ex+36, 326, 9, GOLD_D)
for ex, sgn in ((322, -1), (478, 1)):           # raised innocent brows
    line(ex-34, 292, ex+30*sgn, 278, 11, GOLD_D)
ellipse(292, 438, 34, 20, C('#f4a261'))         # blush
ellipse(508, 438, 34, 20, C('#f4a261'))
puff(300, 262, 26); puff(516, 300, 22)          # stray fluff on the ears
# sparkles of pride around the masterpiece
for cx, cy, r in ((640,520,20),(952,540,17),(668,760,15),(150,420,16)):
    poly([(cx,cy-r),(cx+r*0.28,cy-r*0.28),(cx+r,cy),(cx+r*0.28,cy+r*0.28),
          (cx,cy+r),(cx-r*0.28,cy+r*0.28),(cx-r,cy),(cx-r*0.28,cy-r*0.28)],
         C('#ffd94d'))
placed = 0
while placed < 30:                              # last drifting flakes
    fx, fy = rng.uniform(30, 990), rng.uniform(120, 880)
    if 215 < fx < 585 and 195 < fy < 565:       # keep the face clean
        continue
    puff(fx, fy, rng.uniform(9, 22))
    placed += 1

# ---------- downsample and write PNG ----------
def chunk(tag, data):
    return (struct.pack('>I', len(data)) + tag + data
            + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))

raw = bytearray()
for y in range(H):
    raw.append(0)
    for x in range(W):
        acc = [0, 0, 0]
        for dy in range(S):
            base = ((y*S+dy) * SW + x*S) * 3
            for dx in range(S):
                i = base + dx*3
                acc[0] += buf[i]; acc[1] += buf[i+1]; acc[2] += buf[i+2]
        raw += bytes(v // (S*S) for v in acc)
png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(bytes(raw), 9))
       + chunk(b'IEND', b''))
out = '/output/entry.png' if os.path.isdir('/output') else 'entry.png'
with open(out, 'wb') as f:
    f.write(png)
print(out, len(png))
