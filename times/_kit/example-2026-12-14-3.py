from kit import *
import random, math
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(31)
# football-leather backdrop with pebble texture and laces-style stitching
for y in range(0, 140):
    for x in range(W):
        c = mix('#7a3f1e', '#5a2c14', y / 140)
        if (x * 5 + y * 3) % 7 == 0: c = light(c, .08)
        if (x * 3 + y * 11) % 13 == 0: c = dark(c, .12)
        px[x, y] = c
for sx in (22, 218):
    for y in range(6, 136, 6): d.line([(sx - 2, y), (sx + 2, y + 3)], fill='#f1e6cf')
    d.line([(sx, 4), (sx, 138)], fill=dark('#6a3519', .3))
# spotlight from above
for y in range(0, 140):
    for x in range(W):
        if abs(x - 120) < 24 + y * .45 and (x + y) % 2 == 0: px[x, y] = mix(px[x, y], '#ffe3a0', .16)
# turf
for y in range(138, H):
    for x in range(W): px[x, y] = hx('#3e8a3e' if (x // 12) % 2 else '#368036')
for x in range(0, W, 2):
    h = rnd.randrange(2, 6); d.line([(x, 138), (x, 138 - h)], fill='#4ea04a')
for _ in range(300):
    x, y = rnd.randrange(W), rnd.randrange(139, H); px[x, y] = dark(px[x, y], .2)
# plinth
pm = poly_mask((W, H), [(78, 120), (162, 120), (168, 156), (72, 156)])
shaded(im, pm, lambda x, y: hx('#2a2420'), outline=.4, hl=.25, sh=.2, shadow=(20, 40, 20), sh_off=(4, 3))
d.rectangle([96, 132, 144, 144], fill='#c9a24a'); d.rectangle([96, 132, 144, 132], fill='#f2d27a'); d.rectangle([96, 144, 144, 144], fill='#8a6a2a')
for i in range(3): d.line([(102, 136 + i * 3), (138, 136 + i * 3)], fill='#8a6a2a')
# generic gold cup trophy (not any real trophy design)
GOLD = '#e2b33c'
def gc(x, y):
    t = (x - 96) / 48
    c = mix('#fff0a8', GOLD, min(1, abs(t - .3) * 2.2)) if 0 <= t <= 1 else hx(GOLD)
    return c
cup = Image.new('L', (W, H), 0); cd = ImageDraw.Draw(cup)
cd.pieslice([92, 30, 148, 96], 0, 180, fill=255); cd.rectangle([92, 54, 148, 63], fill=255)
cd.rectangle([114, 90, 126, 108], fill=255); cd.polygon([(104, 108), (136, 108), (140, 120), (100, 120)], fill=255)
shaded(im, cup, gc, outline=.4, hl=.0, sh=.18, shadow=(30, 15, 5), sh_off=(4, 3))
for side in (-1, 1):
    hm = Image.new('L', (W, H), 0); hd = ImageDraw.Draw(hm)
    cx0 = 120 + side * 30
    hd.ellipse([cx0 - 10, 56, cx0 + 10, 82], outline=255, width=4)
    hd.rectangle([min(cx0, 120 + side * 22) - (0 if side > 0 else 0), 50, max(cx0, 120 + side * 22), 90], fill=0) if False else None
    shaded(im, hm, lambda x, y: hx(GOLD), outline=.4, hl=.1, sh=.1)
# rim highlight + football on top
d.rectangle([92, 54, 148, 55], fill='#fff3c4')
fm = Image.new('L', (W, H), 0); ImageDraw.Draw(fm).ellipse([104, 38, 136, 56], fill=255)
shaded(im, fm, lambda x, y: hx('#8a4520'), outline=.45, hl=.25, sh=.2)
d.line([(112, 47), (128, 47)], fill='#f6efe0')
for x in range(114, 128, 3): d.line([(x, 45), (x, 49)], fill='#f6efe0')
# sparkles
for sx, sy in ((80, 34), (162, 46), (152, 98), (86, 92), (176, 20)):
    d.point((sx, sy), fill='#fff6c8'); d.point((sx - 1, sy), fill='#f2d27a'); d.point((sx + 1, sy), fill='#f2d27a'); d.point((sx, sy - 1), fill='#f2d27a'); d.point((sx, sy + 1), fill='#f2d27a')
up(im, 4, 'n1_3.png')
