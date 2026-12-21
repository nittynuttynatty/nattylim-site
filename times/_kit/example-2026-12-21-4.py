from kit import *
import random, math
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(11)
# sky
vgrad(im, (0, 0, W, 60), ['#5fa8e6', '#8cc4f0', '#bfe0f7'])
for cx0, cy0 in ((40, 16), (170, 24)):
    for dx, dy, r in ((0, 0, 7), (8, -3, 8), (17, 0, 6), (8, 3, 7)):
        d.ellipse([cx0 + dx - r, cy0 + dy - r // 2, cx0 + dx + r, cy0 + dy + r // 2 + 2], fill='#ffffff')
    d.line([(cx0 - 6, cy0 + 5), (cx0 + 23, cy0 + 5)], fill='#d8ecfa')
# stands with crowd
d.rectangle([0, 44, W, 70], fill='#3a4a63')
for row, y in enumerate(range(46, 68, 3)):
    for x in range(row % 2, W, 2):
        if rnd.random() < .75: px[x, y] = hx(rnd.choice(['#f2c94c', '#2f7d4a', '#f6f5f1', '#e8453c', '#2a3a55', '#d8a56b']))
d.rectangle([0, 68, W, 71], fill='#f6f5f1'); d.rectangle([0, 71, W, 73], fill='#2a6a3a')
# outfield with stripes
for i, y in enumerate(range(73, H, 8)): d.rectangle([0, y, W, y + 7], fill='#4aa04e' if i % 2 else '#43954a')
for _ in range(900):
    x, y = rnd.randrange(W), rnd.randrange(74, H); px[x, y] = dark(px[x, y], .15) if rnd.random() < .5 else light(px[x, y], .1)
# pitch strip (perspective)
d.polygon([(70, 92), (180, 92), (210, 150), (40, 150)], fill='#d8c48a')
for _ in range(400):
    x, y = rnd.randrange(40, 210), rnd.randrange(92, 150)
    if px[x, y] == hx('#d8c48a'): px[x, y] = dark('#d8c48a', .1) if rnd.random() < .6 else light('#d8c48a', .2)
d.line([(64, 130), (190, 130)], fill='#f6f5f1')
# three sets of stumps falling progressively, bails flying
def stumps(bx, by, ang):
    for j in range(3):
        x = bx + j * 7
        a = math.radians(ang * (0.6 + 0.2 * j)); L = 30
        x2, y2 = x + L * math.sin(a), by - L * math.cos(a)
        sm = Image.new('L', (W, H), 0); ImageDraw.Draw(sm).line([(x, by), (x2, y2)], fill=255, width=5)
        shaded(im, sm, lambda x, y: hx('#e8d3a0'), outline=.3, hl=.25, sh=.12, shadow=(40, 70, 40), sh_off=(2, 1))
    return x2, y2
stumps(72, 128, 0)
d.rectangle([70, 96, 88, 98], fill='#b8874d'); d.rectangle([70, 96, 88, 96], fill='#e0b070')
stumps(116, 128, 18)
stumps(160, 128, 48)
for bx, by, r in ((118, 88, 20), (132, 80, -25), (172, 84, 35), (188, 72, -40), (200, 92, 60)):
    bm = Image.new('RGBA', (10, 4), (0, 0, 0, 0)); bd = ImageDraw.Draw(bm); bd.rectangle([0, 0, 9, 2], fill='#b8874d'); bd.rectangle([0, 0, 9, 0], fill='#e0b070')
    bm = bm.rotate(r, expand=True); im.paste(bm, (bx, by), bm)
for x, y in ((118, 84), (128, 77), (176, 80), (186, 68)):
    px[x, y] = hx('#ffffff'); px[x + 1, y - 1] = hx('#ffffff')
# ball with trail
for i in range(14):
    x = 30 + i * 2; y = 118 - i // 3
    if i % 2 == 0: d.point((x, y), fill='#f6f5f1')
d.ellipse([58, 110, 66, 118], fill='#c0262f'); d.point((60, 112), fill='#ff7a6e'); d.line([(62, 110), (62, 118)], fill='#f2d6c0')
# scoreboard
d.rectangle([12, 128, 50, 168], fill='#14181f'); d.rectangle([14, 130, 48, 166], fill='#1f2633'); d.rectangle([14, 130, 48, 131], fill='#3a4456')
btxt(d, 31, 135, '3', '#f2c94c', 4, center=True)
d.rectangle([18, 133, 20, 135], fill='#4cff7a')
# birthday cake
cx0, cy0 = 196, 146
d.ellipse([cx0 - 26, cy0 + 16, cx0 + 26, cy0 + 24], fill=(40, 90, 50))
cm = poly_mask((W, H), [(cx0 - 24, cy0), (cx0 + 24, cy0), (cx0 + 24, cy0 + 20), (cx0 - 24, cy0 + 20)])
shaded(im, cm, lambda x, y: hx('#8a4f2e') if y > cy0 + 6 else hx('#f7c6d4'), outline=.4, hl=.2, sh=.2)
for x in range(cx0 - 23, cx0 + 24, 6): d.ellipse([x, cy0 + 4, x + 5, cy0 + 10], fill='#f7c6d4')
d.line([(cx0 - 23, cy0 + 13), (cx0 + 23, cy0 + 13)], fill='#f6f5f1')
for i, x in enumerate((cx0 - 12, cx0, cx0 + 12)):
    d.rectangle([x - 1, cy0 - 12, x + 1, cy0 - 1], fill=['#f2c94c', '#6fb3e6', '#f2c94c'][i]); d.rectangle([x - 1, cy0 - 12, x - 1, cy0 - 1], fill='#ffffff')
    d.ellipse([x - 2, cy0 - 18, x + 2, cy0 - 13], fill='#ffb23d'); d.point((x, cy0 - 15), fill='#fff6c4')
    for r, a in ((6, .25),):
        for yy in range(cy0 - 22, cy0 - 9):
            for xx in range(x - r, x + r + 1):
                if (xx - x) ** 2 + (yy - cy0 + 15) ** 2 < r * r and (xx + yy) % 2 == 0: px[xx, yy] = mix(px[xx, yy], '#fff1a8', a)
up(im, 4, 'new4.png')
