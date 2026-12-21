from kit import *
import random
W, H = 384, 216
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load()
rnd = random.Random(7)
# night sky
vgrad(im, (0, 0, W, 70), ['#0b1424', '#12233a', '#1a3350'])
for _ in range(40):
    x, y = rnd.randrange(W), rnd.randrange(40); px[x, y] = (150, 170, 200) if rnd.random() < .7 else (230, 236, 250)
# floodlight towers + glow
for fx in (34, 350):
    for r, a in ((46, .10), (32, .14), (20, .2), (11, .3)):
        for y in range(max(0, 18 - r), 18 + r):
            for x in range(max(0, fx - r), min(W, fx + r)):
                if (x - fx) ** 2 + (y - 18) ** 2 < r * r and y < 70 and (x + y) % 2 == 0: px[x, y] = mix(px[x, y], '#fff3c4', a)
    d.rectangle([fx - 1, 22, fx + 1, 70], fill='#3a4656')
    d.rectangle([fx - 9, 12, fx + 9, 22], fill='#4a5668'); d.rectangle([fx - 8, 13, fx + 8, 21], fill='#fff6d6')
    for gx in range(fx - 7, fx + 8, 4): d.rectangle([gx, 14, gx + 2, 20], fill='#ffffff')
# stands with crowd
d.rectangle([0, 60, W, 100], fill='#1c2b2a')
for row, y in enumerate(range(62, 98, 4)):
    d.line([(0, y + 3), (W, y + 3)], fill='#14201f')
    for x in range(row % 2, W, 3):
        if rnd.random() < .8:
            c = rnd.choice(['#1f7a45', '#1f7a45', '#e9e4d4', '#2c3f3e', '#d8a56b', '#3a5a4a'])
            px[x, y] = hx(c); px[x, y + 1] = dark(c, .35)
d.rectangle([0, 98, W, 101], fill='#e9e4d4'); d.rectangle([0, 101, W, 103], fill='#1f7a45')
# pitch with mowing stripes
for i, x in enumerate(range(-40, W + 40, 24)):
    c1, c2 = (('#2f8a45', '#2a7d3f') if i % 2 else ('#26743a', '#226a35'))
    poly = [(x, 103), (x + 24, 103), (x + 24 + 30, H), (x + 30, H)]
    ImageDraw.Draw(im).polygon(poly, fill=c1)
for _ in range(1400):
    x, y = rnd.randrange(W), rnd.randrange(104, H); px[x, y] = dark(px[x, y], .18) if rnd.random() < .5 else light(px[x, y], .1)
d.line([(0, 176), (W, 176)], fill=light('#2f8a45', .5))

def shirt_mask(cx, top, bw, bh, sl, nw):
    hb = bw // 2
    pts = [(cx - nw, top), (cx - hb - 3, top + 3), (cx - hb - sl, top + sl + 2), (cx - hb - sl + 9, top + sl + 12),
           (cx - hb, top + sl), (cx - hb + 1, top + bh), (cx + hb - 1, top + bh), (cx + hb, top + sl),
           (cx + hb + sl - 9, top + sl + 12), (cx + hb + sl, top + sl + 2), (cx + hb + 3, top + 3), (cx + nw, top)]
    m = poly_mask((W, H), pts)
    ImageDraw.Draw(m).ellipse([cx - nw, top - nw // 2 - 2, cx + nw, top + nw // 2 + 2], fill=0)
    return m

def plaque(cx, y, label):
    w = 46
    d.rectangle([cx - w // 2 + 2, y + 2, cx + w // 2 + 2, y + 15], fill=(16, 40, 24))
    d.rectangle([cx - w // 2, y, cx + w // 2, y + 13], fill='#5b3a22'); d.rectangle([cx - w // 2, y, cx + w // 2, y], fill='#8a5a34')
    d.rectangle([cx - w // 2, y + 13, cx + w // 2, y + 13], fill='#3b2414')
    btxt(d, cx, y + 3, label, '#f2c94c', 1, center=True, shadow=(40, 24, 12))

# 1927 shirt: vertical stripes, faded, button collar
SEP = (214, 196, 160)
def old_col(x, y):
    base = '#2e7d4a' if ((x - 60) // 6) % 2 == 0 else '#efe6cf'
    return mix(base, SEP, .28)
m1 = shirt_mask(96, 82, 54, 72, 20, 8)
shaded(im, m1, old_col, shadow=(8, 26, 14), sh_off=(4, 4))
# collar + buttons
d.polygon([(88, 82), (96, 92), (104, 82), (101, 81), (96, 87), (91, 81)], fill=mix('#efe6cf', SEP, .2))
d.line([(88, 82), (96, 92), (104, 82)], fill=dark(mix('#efe6cf', SEP, .2), .45))
for by in (95, 101, 107): d.rectangle([95, by, 96, by + 1], fill='#6b5a3e')
plaque(96, 162, '1927')

# arrow
for i, x in enumerate(range(146, 196, 9)):
    c = mix('#f2c94c', '#ffe9a0', i / 6)
    d.rectangle([x, 116, x + 5, 120], fill=c); d.rectangle([x, 121, x + 5, 121], fill=dark('#f2c94c', .4))
d.polygon([(198, 108), (212, 118), (198, 128)], fill='#f2c94c'); d.line([(198, 128), (212, 118)], fill=dark('#f2c94c', .45))

# 2027 shirt: hoops with fine vertical pinstripes, lace-up collar
def new_col(x, y):
    band = ((y - 50) // 14) % 2
    base = '#1f8a4c' if band == 0 else '#f3efe3'
    if (x % 5) == 0: base = dark(base, .12) if band == 0 else mix(base, '#1f8a4c', .14)
    return hx(base) if isinstance(base, str) else base
m2 = shirt_mask(262, 50, 80, 112, 22, 11)
shaded(im, m2, new_col, shadow=(8, 26, 14), sh_off=(5, 5))
# lace-up collar
cx, top = 262, 50
d.polygon([(cx - 11, top), (cx, top + 16), (cx + 11, top), (cx + 8, top - 1), (cx, top + 10), (cx - 8, top - 1)], fill='#f3efe3')
d.line([(cx - 11, top), (cx, top + 16), (cx + 11, top)], fill=dark('#f3efe3', .45))
d.rectangle([cx - 1, top + 4, cx, top + 15], fill='#173f2a')
for i, y in enumerate(range(top + 5, top + 15, 3)):
    d.point((cx - 3, y), fill='#1f8a4c'); d.point((cx + 2, y), fill='#1f8a4c')
    d.line([(cx - 2, y), (cx + 1, y + 2)], fill='#d9c9a0'); d.line([(cx + 1, y), (cx - 2, y + 2)], fill='#f6efd8')
# little hem patch (generic, no crest/logo)
btxt(d, cx + 23, 151, '100'[:0], '#173f2a')
plaque(262, 168, '2027')

# 100 YRS rosette
rx, ry = 348, 56
for t, c in ((-1, '#c9302c'), (1, '#c9302c')):
    d.polygon([(rx + t * 4, ry + 14), (rx + t * 14, ry + 44), (rx + t * 9, ry + 40), (rx + t * 6, ry + 46), (rx + t * 0, ry + 16)], fill=c)
    d.line([(rx + t * 4, ry + 14), (rx + t * 14, ry + 44)], fill=dark(c, .4))
rm = Image.new('L', (W, H), 0); rd = ImageDraw.Draw(rm)
import math
pts = []
for i in range(32):
    a = i / 32 * 2 * math.pi; r = 24 if i % 2 == 0 else 21
    pts.append((rx + r * math.cos(a), ry + r * math.sin(a)))
rd.polygon(pts, fill=255)
shaded(im, rm, lambda x, y: hx('#e8b43a'), shadow=(8, 20, 30), sh_off=(3, 3))
d.ellipse([rx - 16, ry - 16, rx + 16, ry + 16], fill='#173f2a'); d.ellipse([rx - 16, ry - 16, rx + 16, ry + 16], outline='#f6d77a')
btxt(d, rx, ry - 9, '100', '#f6d77a', 1, center=True)
btxt(d, rx, ry + 2, 'YRS', '#f3efe3', 1, center=True)
up(im, 3, 'new1.png')
