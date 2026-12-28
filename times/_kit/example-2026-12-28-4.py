from kit import *
import random, math, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'p4.png'
G.update({'?': ["01110", "10001", "00001", "00010", "00100", "00000", "00100"],
          '!': ["00100", "00100", "00100", "00100", "00100", "00000", "00100"]})
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(284)
# summer night at a Big Bash-style ground
vgrad(im, (0, 0, W, 80), ['#0f1430', '#1f2050', '#3a2a6a', '#5a3a7a'])
for _ in range(30):
    x, y = rnd.randrange(W), rnd.randrange(40); px[x, y] = (210, 215, 240)
# floodlight towers with glow
for fx in (18, 222):
    d.line([(fx, 22), (fx, 80)], fill='#5a5a70'); d.line([(fx + 1, 22), (fx + 1, 80)], fill='#3a3a50')
    d.rectangle([fx - 8, 12, fx + 9, 22], fill='#e9ecf2')
    for gx in range(fx - 7, fx + 9, 3):
        for gy in (14, 18): d.rectangle([gx, gy, gx + 1, gy + 1], fill='#fffbe0')
    for yy in range(0, 60):
        for xx in range(fx - 30, fx + 31):
            if 0 <= xx < W and (xx - fx) ** 2 / 900 + (yy - 17) ** 2 / 400 < 1 and (xx + yy) % 2 == 0:
                px[xx, yy] = mix(px[xx, yy], '#fff3c0', .18)
# stands with crowd, magenta/teal/orange club colours
d.rectangle([0, 56, W, 86], fill='#2a2440')
for row, y in enumerate(range(58, 85, 3)):
    for x in range(row % 2, W, 2):
        if rnd.random() < .7: px[x, y] = hx(rnd.choice(['#e8457a', '#2ac0b0', '#f28a2a', '#f6f5f1', '#7a4cc2', '#f2c94c']))
d.rectangle([0, 85, W, 88], fill='#1a1a2a')
# outfield under lights
for i, y in enumerate(range(88, H, 8)): d.rectangle([0, y, W, y + 7], fill='#3f9a4e' if i % 2 else '#368a46')
for _ in range(700):
    x, y = rnd.randrange(W), rnd.randrange(89, H); px[x, y] = dark(px[x, y], .14) if rnd.random() < .5 else light(px[x, y], .1)
# giant phone held up in the foreground
pm = Image.new('L', (W, H), 0); ImageDraw.Draw(pm).rounded_rectangle([78, 30, 162, 176], radius=8, fill=255)
shaded(im, pm, lambda x, y: hx('#2a2f3a'), outline=.45, hl=.35, sh=.25, shadow=(10, 30, 15), sh_off=(4, 4))
d.rectangle([84, 40, 156, 166], fill='#0f1a2a')
d.rectangle([110, 34, 130, 36], fill='#14181f')
# screen: the blooper clip — a dropped catch with the ball popping out of gloves
vgrad(im, (84, 52, 157, 118), ['#4a7ad8', '#7aaef0', '#bfe0f7'], seed=4)
for i, y in enumerate(range(100, 118, 4)): d.rectangle([84, y, 156, y + 3], fill='#4aa04e' if i % 2 else '#43954a')
d.rectangle([84, 98, 156, 100], fill='#f6f5f1')
# outstretched gloves (no person) and the ball spilling out
gm = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(gm)
gd.rounded_rectangle([98, 82, 112, 96], radius=4, fill=255); gd.rounded_rectangle([114, 82, 128, 96], radius=4, fill=255)
shaded(im, gm, lambda x, y: hx('#f6f5f1'), outline=.35, hl=.1, sh=.15, shadow=(30, 60, 40), sh_off=(1, 2))
for gx in (101, 104, 107, 117, 120, 123): d.line([(gx, 84), (gx, 92)], fill='#c9ccd6')
for i in range(6): d.point((118 + i * 3, 78 - i * 3 + (i * i) // 3), fill='#ffffff')
bm = Image.new('L', (W, H), 0); ImageDraw.Draw(bm).ellipse([136, 62, 144, 70], fill=255)
shaded(im, bm, lambda x, y: hx('#e8457a'), outline=.35, hl=.35, sh=.2)
for x, y in ((134, 60), (146, 60), (146, 72), (134, 72)): d.point((x, y), fill='#fff3c0')
# caption bar on the clip
d.rectangle([84, 118, 156, 150], fill='#14181f')
btxt(d, 120, 124, 'TURN OF', '#f2c94c', 1, center=True)
btxt(d, 120, 136, 'THE WEEK', '#f2c94c', 1, center=True)
# progress bar and episode dots: 8 weekly episodes
d.rectangle([88, 154, 152, 155], fill='#3a4456'); d.rectangle([88, 154, 112, 155], fill='#e8457a')
for k in range(8): d.rectangle([92 + k * 7, 159, 94 + k * 7, 161], fill='#e8457a' if k < 3 else '#3a4456')
# play button over the clip
d.polygon([(115, 42), (115, 50), (122, 46)], fill='#f6f5f1')
# fan reactions floating up beside the phone
def bub(x, y, w, s, c, tail):
    bm2 = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(bm2)
    bd.rounded_rectangle([x, y, x + w, y + 13], radius=4, fill=255); bd.polygon([tail, (x + w // 2 - 3, y + 13), (x + w // 2 + 3, y + 13)], fill=255)
    shaded(im, bm2, lambda X, Y: hx('#fffaf0'), outline=.25, hl=0, sh=.08, shadow=(10, 30, 15), sh_off=(2, 2))
    btxt(d, x + w // 2 + 1, y + 3, s, c, 1, center=True)
bub(30, 104, 26, '?!', '#e8457a', (52, 126))
bub(18, 136, 32, 'OUT?', '#2a6ab8', (46, 156))
bub(176, 100, 38, 'NO!!', '#e8457a', (182, 124))
bub(184, 136, 32, '8/10', '#2a6ab8', (186, 156)) if '/' in G else bub(184, 136, 32, 'LOL', '#2a6ab8', (186, 156))
up(im, 4, OUT)
