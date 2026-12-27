from kit import *
import random, math, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'p2.png'
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(282)
# hot blue Australian afternoon
vgrad(im, (0, 0, W, 70), ['#3f8ee0', '#6fb0ee', '#a8d4f6', '#d8ecfa'])
for cx0, cy0 in ((30, 14), (150, 22)):
    for dx, dy, r in ((0, 0, 7), (8, -3, 8), (17, 0, 6)):
        d.ellipse([cx0 + dx - r, cy0 + dy - 3, cx0 + dx + r, cy0 + dy + 4], fill='#ffffff')
    d.line([(cx0 - 6, cy0 + 4), (cx0 + 23, cy0 + 4)], fill='#d8ecfa')
d.rectangle([0, 70, W, 74], fill='#4aa04e')
# gum trees and a tin-roof club pavilion
for tx, th in ((8, 30), (40, 24), (206, 34), (228, 26)):
    d.rectangle([tx, 70 - th // 2, tx + 1, 72], fill='#d8d0c0'); d.point((tx, 70 - th // 2 + 3), fill='#a89a88')
    for dx, dy, r in ((-6, -th // 2, 7), (5, -th // 2 - 3, 8), (0, -th // 2 - 9, 7), (-9, -th // 2 + 5, 5), (9, -th // 2 + 4, 5)):
        d.ellipse([tx + dx - r, 70 + dy - r // 2 - 3, tx + dx + r, 70 + dy + r // 2], fill='#6a8a5a')
        d.ellipse([tx + dx - r + 2, 70 + dy - r // 2 - 3, tx + dx + 1, 70 + dy - 1], fill='#8aa874')
pm = poly_mask((W, H), [(70, 50), (170, 50), (176, 58), (64, 58)])
shaded(im, pm, lambda x, y: hx('#c9ccd6') if x % 3 else hx('#aab0bc'), outline=.35, hl=.2, sh=.1)
bm = poly_mask((W, H), [(68, 58), (172, 58), (172, 74), (68, 74)])
shaded(im, bm, lambda x, y: hx('#f2ead6'), outline=.35, hl=.15, sh=.15)
for wx in range(76, 166, 14): d.rectangle([wx, 62, wx + 8, 68], fill='#3a5a7a'); d.point((wx + 1, 63), fill='#9ad4f2')
d.rectangle([114, 64, 126, 74], fill='#7a4a2a')
# boundary rope and oval
d.rectangle([0, 74, W, H], fill='#4aa04e')
for i, y in enumerate(range(80, H, 10)): d.rectangle([0, y, W, y + 4], fill='#43954a')
for _ in range(900):
    x, y = rnd.randrange(W), rnd.randrange(75, H); px[x, y] = dark(px[x, y], .14) if rnd.random() < .5 else light(px[x, y], .1)
d.line([(0, 78), (W, 78)], fill='#f6f5f1')
d.polygon([(20, 118), (96, 118), (104, 176), (6, 176)], fill='#d8c48a')
for _ in range(250):
    x, y = rnd.randrange(8, 102), rnd.randrange(118, 176)
    if px[x, y] == hx('#d8c48a'): px[x, y] = dark('#d8c48a', .1) if rnd.random() < .6 else light('#d8c48a', .2)
d.line([(14, 160), (100, 160)], fill='#f6f5f1')
# stumps behind the crease
for j in range(3):
    x = 46 + j * 6
    sm = Image.new('L', (W, H), 0); ImageDraw.Draw(sm).rectangle([x, 136, x + 2, 160], fill=255)
    shaded(im, sm, lambda X, Y: hx('#e8d3a0'), outline=.3, hl=.25, sh=.1, shadow=(60, 90, 50), sh_off=(2, 1))
d.rectangle([45, 134, 61, 135], fill='#b8874d')
# the bat sweeping through a cover drive: motion arcs + bat
for r, c in ((44, '#ffffff'), (40, '#e9f2e0'), (36, '#ffffff')):
    d.arc([78 - r, 120 - r, 78 + r, 120 + r], 300, 30, fill=c)
bt = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(bt)
bd.polygon([(92, 98), (100, 94), (130, 140), (122, 146)], fill=255)
bd.polygon([(88, 92), (92, 90), (98, 96), (94, 99)], fill=255)
shaded(im, bt, lambda x, y: hx('#2a2f3a') if y < 100 else hx('#e8cf98'), outline=.35, hl=.3, sh=.18, shadow=(40, 80, 40), sh_off=(3, 2))
# ball racing off towards the cover boundary
for i in range(8):
    x = 130 + i; y = 144 - i * 2
    if i % 2 == 0: d.point((x, y), fill='#ffffff')
bm2 = Image.new('L', (W, H), 0); ImageDraw.Draw(bm2).ellipse([136, 120, 144, 128], fill=255)
shaded(im, bm2, lambda x, y: hx('#c0262f'), outline=.35, hl=.35, sh=.2, shadow=(40, 80, 40), sh_off=(2, 2))
d.line([(140, 120), (140, 128)], fill='#f2d6c0')
# pile of junior kit: helmet, pads, gloves, bats
def helmet(x, y, c):
    hm = Image.new('L', (W, H), 0); hd = ImageDraw.Draw(hm)
    hd.pieslice([x, y, x + 20, y + 18], 180, 360, fill=255); hd.rectangle([x, y + 9, x + 22, y + 12], fill=255)
    shaded(im, hm, lambda X, Y: hx(c), outline=.4, hl=.35, sh=.2, shadow=(40, 80, 40), sh_off=(2, 2))
    for gx in range(x + 12, x + 23, 3): d.line([(gx, y + 12), (gx, y + 18)], fill='#c9ccd6')
    d.line([(x + 12, y + 15), (x + 22, y + 15)], fill='#c9ccd6'); d.line([(x + 12, y + 18), (x + 22, y + 18)], fill='#c9ccd6')
def pad(x, y):
    pm2 = Image.new('L', (W, H), 0); ImageDraw.Draw(pm2).rounded_rectangle([x, y, x + 12, y + 30], radius=4, fill=255)
    shaded(im, pm2, lambda X, Y: hx('#f6f5f1'), outline=.3, hl=.1, sh=.12, shadow=(40, 80, 40), sh_off=(2, 2))
    for k in range(3): d.line([(x + 3 + k * 3, y + 3), (x + 3 + k * 3, y + 27)], fill='#d8dce4')
    for k in range(3): d.rectangle([x - 1, y + 6 + k * 9, x + 13, y + 7 + k * 9], fill='#2a6ab8')
def glove(x, y):
    gm = Image.new('L', (W, H), 0); gd = ImageDraw.Draw(gm)
    gd.rounded_rectangle([x, y, x + 12, y + 14], radius=3, fill=255); gd.rectangle([x + 2, y + 14, x + 10, y + 18], fill=255)
    shaded(im, gm, lambda X, Y: hx('#f6f5f1') if Y < y + 14 else hx('#2a6ab8'), outline=.3, hl=.1, sh=.15, shadow=(40, 80, 40), sh_off=(2, 2))
    for k in range(3): d.line([(x + 3 + k * 3, y + 2), (x + 3 + k * 3, y + 11)], fill='#c9ccd6')
for k, bx in enumerate((150, 160, 170)):
    bt2 = poly_mask((W, H), [(bx, 132), (bx + 6, 132), (bx + 8, 170), (bx - 2, 170)])
    shaded(im, bt2, lambda x, y: hx('#e8cf98'), outline=.35, hl=.25, sh=.15, shadow=(40, 80, 40), sh_off=(2, 2))
    d.rectangle([bx + 1, 124, bx + 4, 132], fill='#2a2f3a')
pad(182, 136); pad(197, 138)
helmet(176, 150, '#1f3a6a'); helmet(204, 154, '#1f3a6a')
glove(146, 158); glove(214, 136)
# scoreboard sign: 1 DRIVE / 4 KITS
sm = poly_mask((W, H), [(150, 84), (230, 84), (230, 116), (150, 116)])
shaded(im, sm, lambda x, y: hx('#14304a'), outline=.45, hl=.2, sh=.2, shadow=(30, 60, 30), sh_off=(3, 3))
d.rectangle([154, 88, 226, 112], outline='#f2c94c')
btxt(d, 190, 91, '1 DRIVE', '#f6f5f1', 1, center=True)
btxt(d, 190, 102, '4 KITS', '#f2c94c', 1, center=True)
d.rectangle([166, 116, 168, 122], fill='#8a909c'); d.rectangle([212, 116, 214, 122], fill='#8a909c')
up(im, 4, OUT)
