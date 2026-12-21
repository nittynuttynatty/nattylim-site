from kit import *
import random, math
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(3)
# dawn sky
vgrad(im, (0, 0, W, 96), ['#2b3a6b', '#6a5a8c', '#e08a6a', '#f6c27a', '#fbe3a8'])
# sun with glow rings
sx, sy = 150, 72
for r, a in ((40, .12), (30, .18), (22, .25)):
    for y in range(sy - r, sy + r):
        for x in range(sx - r, sx + r):
            if 0 <= x < W and 0 <= y < 96 and (x - sx) ** 2 + (y - sy) ** 2 < r * r and (x + y) % 2 == 0: px[x, y] = mix(px[x, y], '#fff1c0', a)
d.ellipse([sx - 15, sy - 15, sx + 15, sy + 15], fill='#f0563a'); d.ellipse([sx - 13, sy - 14, sx + 9, sy + 6], fill='#f46b48'); d.ellipse([sx - 10, sy - 12, sx - 2, sy - 6], fill='#ff9a6e')
# distant mountains (generic)
d.polygon([(0, 96), (0, 80), (30, 70), (52, 78), (80, 64), (104, 76), (120, 72), (130, 96)], fill='#5c5a86')
d.polygon([(110, 96), (170, 82), (200, 88), (240, 74), (240, 96)], fill='#4d4b78')
for x in range(0, W):
    for y in range(64, 96):
        if px[x, y] in (hx('#5c5a86'), hx('#4d4b78')) and (x * 7 + y * 3) % 11 == 0: px[x, y] = light(px[x, y], .12)
# city skyline silhouette
for x in range(0, W, 9):
    h = rnd.randrange(4, 14); d.rectangle([x, 96 - h, x + 7, 96], fill='#3a3a62')
    for wy in range(96 - h + 2, 95, 3):
        if rnd.random() < .4: px[x + 2 + rnd.randrange(4), wy] = hx('#ffd98a')
# ground + roadside verges
d.rectangle([0, 96, W, H], fill='#5f8a4a')
for _ in range(900):
    x, y = rnd.randrange(W), rnd.randrange(97, H); px[x, y] = dark(px[x, y], .2) if rnd.random() < .6 else light(px[x, y], .15)
# road converging to sun
road = [(sx - 4, 96), (sx + 4, 96), (232, H), (60, H)]
d.polygon(road, fill='#4a4a58')
for _ in range(500):
    x, y = rnd.randrange(W), rnd.randrange(97, H)
    if px[x, y] == hx('#4a4a58'): px[x, y] = light('#4a4a58', .12) if rnd.random() < .5 else dark('#4a4a58', .15)
d.line([(sx - 4, 96), (60, H)], fill='#e9e2cc'); d.line([(sx + 4, 96), (232, H)], fill='#e9e2cc')
for i in range(7):
    t0, t1 = (i / 7) ** 1.6, ((i + .5) / 7) ** 1.6
    y0, y1 = 96 + t0 * 84, 96 + t1 * 84; x0 = sx + (146 - sx) * t0; x1 = sx + (146 - sx) * t1
    w = 1 + t0 * 4
    d.polygon([(x0 - w / 2, y0), (x0 + w / 2, y0), (x1 + w, y1), (x1 - w, y1)], fill='#f4efe0')
# roadside cones / lanterns
for t in (.25, .45):
    y = 96 + t ** 1.4 * 84; xl = sx - 4 + (60 - sx + 4) * t ** 1.4 - 6; s = 2 + int(t * 6)
    d.polygon([(xl, y - s * 2), (xl - s, y), (xl + s, y)], fill='#e9573f'); d.rectangle([xl - s + 1, y - s, xl + s - 1, y - s + 1], fill='#f4efe0')
# wind lines
for y, x, l in ((30, 20, 40), (40, 40, 28), (52, 196, 26)):
    d.line([(x, y), (x + l, y)], fill='#fff7e0'); d.line([(x + l, y), (x + l + 4, y - 3)], fill='#fff7e0')
# red tasuki sash looping across foreground
sm = Image.new('L', (W, H), 0); sd = ImageDraw.Draw(sm)
pts = []
for i in range(61):
    a = i / 60 * 2 * math.pi
    pts.append((52 + 34 * math.cos(a), 132 + 26 * math.sin(a)))
sd.line(pts, fill=255, width=9)
shaded(im, sm, lambda x, y: hx('#d7262f') if (x + y) % 9 else hx('#b81f28'), shadow=(30, 40, 30), sh_off=(3, 3))
# knot + tails
d.rectangle([44, 150, 60, 160], fill='#c22029'); d.rectangle([44, 150, 60, 151], fill='#e2474e'); d.rectangle([44, 160, 60, 160], fill=dark('#c22029', .45))
for tx, dx in ((48, -1), (56, 1)):
    d.polygon([(tx - 3, 160), (tx + 3, 160), (tx + 3 + dx * 8, 176), (tx - 3 + dx * 8, 176)], fill='#d7262f')
    for fx in range(-3, 4, 2): d.line([(tx + fx + dx * 8, 176), (tx + fx + dx * 8, 179)], fill='#f2c94c')
# stage marker sign "0"
d.rectangle([209, 110, 211, 150], fill='#8a8f99'); d.rectangle([209, 110, 209, 150], fill='#b5bac4')
d.rectangle([194, 92, 226, 120], fill='#20242e'); d.rectangle([196, 94, 224, 118], fill='#f4efe0'); d.rectangle([196, 94, 224, 95], fill='#ffffff')
d.rectangle([198, 116, 224, 118], fill='#d9d2bf')
btxt(d, 210, 99, '0', '#20242e', 2, center=True)
up(im, 4, 'new2.png')
