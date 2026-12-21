from kit import *
import random
W, H = 384, 216
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(51)
# pre-dawn Singapore sky
vgrad(im, (0, 0, W, 120), ['#1b2a4a', '#3a3f6e', '#8a5a7a', '#e88a6a', '#f6c27a'])
for _ in range(25):
    x, y = rnd.randrange(W), rnd.randrange(30); px[x, y] = (200, 210, 235)
# generic city skyline (towers + a three-tower hotel silhouette shape avoided; plain towers)
for x0, w, h in ((0, 22, 40), (24, 16, 58), (42, 26, 34), (70, 14, 66), (86, 30, 46), (118, 18, 72), (138, 24, 52), (164, 12, 38),
                 (178, 28, 62), (208, 18, 44), (228, 22, 80), (252, 16, 50), (270, 30, 64), (302, 20, 42), (324, 26, 70), (352, 32, 48)):
    d.rectangle([x0, 120 - h, x0 + w, 120], fill='#2b2d4f')
    d.rectangle([x0, 120 - h, x0, 120], fill='#3d3f66')
    for wy in range(120 - h + 4, 118, 5):
        for wx in range(x0 + 3, x0 + w - 2, 4):
            if rnd.random() < .35: px[wx, wy] = hx('#ffd98a')
# tropical trees
for tx in (10, 60, 330, 372):
    d.rectangle([tx, 104, tx + 1, 124], fill='#3a2c22')
    for dx, dy in ((-8, -2), (-4, -6), (0, -8), (4, -6), (8, -2), (-6, 2), (6, 2)):
        d.ellipse([tx + dx - 5, 100 + dy - 3, tx + dx + 5, 100 + dy + 3], fill='#2f5a3a')
# elevated MRT viaduct
d.rectangle([0, 124, W, 131], fill='#9aa0ad'); d.rectangle([0, 124, W, 124], fill='#c9ced8'); d.rectangle([0, 131, W, 132], fill='#5a6070')
for px0 in range(20, W, 64): d.rectangle([px0, 132, px0 + 8, 160], fill='#8a909c'); d.rectangle([px0, 132, px0 + 1, 160], fill='#b5bac4')
# train wrapped with runners' names
def car(x0):
    m = poly_mask((W, H), [(x0, 96), (x0 + 112, 96), (x0 + 116, 100), (x0 + 116, 123), (x0, 123)])
    shaded(im, m, lambda x, y: hx('#f6f5f1') if y > 116 else hx('#f2a03a') if y < 100 else hx('#fbf3e2'), outline=.4, hl=.2, sh=.12, shadow=(20, 22, 40), sh_off=(2, 2))
    # windows
    for wx in range(x0 + 8, x0 + 108, 18): d.rectangle([wx, 101, wx + 11, 106], fill='#2b3550'); d.point((wx + 1, 102), fill='#9ad4f2')
    # rows of tiny names (unreadable lines = many names)
    for ry in range(108, 116, 2):
        x = x0 + 4
        while x < x0 + 110:
            l = rnd.randrange(3, 8)
            d.line([(x, ry), (min(x0 + 110, x + l), ry)], fill=rnd.choice(['#1b2a4a', '#3a4a6a', '#e0562a']))
            x += l + 2
    # running figures graphic on the wrap
    for fx in (x0 + 30, x0 + 74):
        d.rectangle([fx, 108, fx + 2, 110], fill='#e0562a'); d.line([(fx + 1, 111), (fx - 2, 115)], fill='#e0562a'); d.line([(fx + 1, 111), (fx + 4, 115)], fill='#e0562a')
    d.rectangle([x0 + 2, 121, x0 + 114, 122], fill='#3a3f4a')
car(6); car(124); car(242)
d.rectangle([118, 104, 123, 118], fill='#4a5060'); d.rectangle([236, 104, 241, 118], fill='#4a5060')
# park strip under the viaduct
for y in range(132, 160):
    for x in range(W):
        if px[x, y] == (0, 0, 0): px[x, y] = mix('#2f6a3e', '#3f8a4a', (y - 132) / 28)
for _ in range(500):
    x, y = rnd.randrange(W), rnd.randrange(133, 160)
    if px[x, y][1] > 90: px[x, y] = dark(px[x, y], .18) if rnd.random() < .5 else light(px[x, y], .1)
for bx in range(-6, W, 22):
    d.ellipse([bx, 146, bx + 20, 162], fill='#2a5a34'); d.ellipse([bx + 3, 147, bx + 13, 154], fill='#3f7a46')
# road with runners below
d.rectangle([0, 160, W, H], fill='#4a4a58')
for _ in range(500):
    x, y = rnd.randrange(W), rnd.randrange(161, H); px[x, y] = light('#4a4a58', .1) if rnd.random() < .5 else dark('#4a4a58', .12)
d.line([(0, 160), (W, 160)], fill='#d9d2bf')
for x in range(0, W, 28): d.rectangle([x, 196, x + 14, 198], fill='#f4efe0')
for i, rx in enumerate(range(18, 300, 26)):
    c = rnd.choice(['#e8453c', '#2f80d1', '#f2c94c', '#4cb050', '#f6f5f1', '#7a4cc2'])
    y0 = 168 + (i % 3) * 7
    d.rectangle([rx, y0, rx + 3, y0 + 6], fill=c); d.rectangle([rx + 1, y0 - 3, rx + 2, y0 - 1], fill='#c98a5a')
    s = (i % 2) * 2
    d.line([(rx + 1, y0 + 7), (rx - 1 + s, y0 + 11)], fill='#2a2a33'); d.line([(rx + 2, y0 + 7), (rx + 4 - s, y0 + 11)], fill='#2a2a33')
# big mission sign
sm = poly_mask((W, H), [(304, 140), (378, 140), (378, 206), (304, 206)])
shaded(im, sm, lambda x, y: hx('#1b2a4a'), outline=.45, hl=.2, sh=.2, shadow=(10, 10, 20), sh_off=(3, 3))
d.rectangle([308, 144, 374, 202], outline='#f2a03a')
btxt(d, 341, 150, 'MISSION', '#f6f5f1', 1, center=True)
btxt(d, 341, 164, '<2:40', '#f2a03a', 2, center=True)
btxt(d, 341, 186, 'AVG', '#9aa6c4', 1, center=True)
d.rectangle([340, 206, 342, 216], fill='#8a909c')
up(im, 3, 'g1.png')
