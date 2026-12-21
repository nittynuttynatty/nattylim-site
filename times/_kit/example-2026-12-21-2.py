from kit import *
import random
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(61)
# Australian summer sunset over water
vgrad(im, (0, 0, W, 96), ['#3a2a6a', '#a43a7a', '#f2643a', '#f6a03a', '#fbd47a'])
d.ellipse([150, 70, 186, 106], fill='#ffd86a'); d.ellipse([154, 74, 170, 88], fill='#fff0b0')
import math
for y in range(97, 120):
    for x in range(W):
        c = mix('#e07a5a', '#5a3a7a', (y - 97) / 23)
        if (x + y * 3) % 11 == 0: c = light(c, .25)
        px[x, y] = c
for y in range(98, 118, 3): d.line([(156, y), (178, y)], fill='#ffd86a')
# sand foreground
for y in range(120, H):
    for x in range(W): px[x, y] = hx('#efd29a' if y < 150 else '#e6c488')
for _ in range(700):
    x, y = rnd.randrange(W), rnd.randrange(120, H); px[x, y] = dark(px[x, y], .1) if rnd.random() < .6 else light(px[x, y], .25)
# rail
d.rectangle([10, 22, 230, 24], fill='#e9ecf2'); d.rectangle([10, 22, 230, 22], fill='#ffffff'); d.rectangle([10, 25, 230, 25], fill='#7a5a7a')
def shirt(cx, top, fill_fn, collar):
    d.arc([cx - 4, 18, cx + 4, 28], 180, 360, fill='#e9ecf2'); d.line([(cx, 26), (cx, 30)], fill='#e9ecf2')
    hb = 22
    pts = [(cx - 7, top), (cx - hb - 3, top + 3), (cx - hb - 14, top + 20), (cx - hb - 8, top + 27), (cx - hb, top + 20),
           (cx - hb + 1, top + 72), (cx + hb - 1, top + 72), (cx + hb, top + 20), (cx + hb + 8, top + 27), (cx + hb + 14, top + 20), (cx + hb + 3, top + 3), (cx + 7, top)]
    m = poly_mask((W, H), pts); ImageDraw.Draw(m).ellipse([cx - 7, top - 5, cx + 7, top + 5], fill=0)
    shaded(im, m, fill_fn, outline=.45, hl=.18, sh=.18, shadow=(90, 40, 70), sh_off=(3, 4))
    d.polygon([(cx - 7, top), (cx, top + 7), (cx + 7, top), (cx + 5, top - 1), (cx, top + 3), (cx - 5, top - 1)], fill=collar)
# 1: water + coast + sunset bands
shirt(48, 34, lambda x, y: hx('#1fa3a0') if y < 60 else hx('#f2c94c') if y < 80 else hx('#e8743a') if y < 96 else hx('#1a7d7a'), '#1a7d7a')
# 2: sunset oranges/magenta with a bridge line
def s2(x, y):
    c = mix('#f2903a', '#c93a8a', (y - 34) / 72)
    if 80 <= y <= 81 or (abs(x - 120) ** 2 / 400 + (y - 84) ** 2 / 64 > 0.9 and abs(x - 120) ** 2 / 400 + (y - 84) ** 2 / 64 < 1.15 and y < 84): c = hx('#4a1f4a')
    return c
shirt(120, 34, s2, '#4a1f4a')
# 3: harbour-green with heat-haze waves
def s3(x, y):
    c = '#7a3fbf' if ((y + (x // 6) % 3) // 6) % 2 else '#9a5ad6'
    return hx(c)
shirt(192, 34, s3, '#2a1a4a')
# banner text
d.rectangle([62, 150, 178, 166], fill='#3a2348'); d.rectangle([62, 150, 178, 150], fill='#6a3f7a')
btxt(d, 120, 155, 'SUMMER KITS', '#ffd86a', 1, center=True)
up(im, 4, 'g2.png')
