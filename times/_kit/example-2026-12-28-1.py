from kit import *
import random, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'p1.png'
G.update({'X': ["10001", "10001", "01010", "00100", "01010", "10001", "10001"]})
W, H = 384, 216
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(281)
# golden-hour sky over Manila Bay
vgrad(im, (0, 0, W, 100), ['#3b4a8a', '#6a5a9a', '#c86a7a', '#f29a5a', '#fcd27a'])
d.ellipse([292, 64, 326, 98], fill='#ffe08a'); d.ellipse([297, 69, 312, 82], fill='#fff4c0')
for cx0, cy0 in ((40, 22), (190, 14)):
    for dx, dy, r in ((0, 0, 8), (10, -3, 9), (20, 0, 7)):
        d.ellipse([cx0 + dx - r, cy0 + dy - 3, cx0 + dx + r, cy0 + dy + 4], fill='#f6b8a0')
    d.line([(cx0 - 6, cy0 + 4), (cx0 + 26, cy0 + 4)], fill='#e89a8a')
# generic airliner overhead with a dotted contrail of speech bubbles
pm = poly_mask((W, H), [(236, 30), (290, 26), (298, 29), (290, 33), (240, 34)])
shaded(im, pm, lambda x, y: hx('#f6f5f1'), outline=.35, hl=.15, sh=.15)
d.polygon([(258, 31), (270, 31), (262, 42), (256, 42)], fill='#d9dce4')
d.polygon([(260, 30), (270, 30), (264, 22), (258, 22)], fill='#c9ccd6')
d.polygon([(236, 30), (242, 30), (238, 19), (234, 19)], fill='#2a9a8a'); d.line([(236, 22), (240, 29)], fill='#f2c94c')
for wx in range(246, 286, 4): d.point((wx, 29), fill='#3a4a7a')
for i, x in enumerate(range(150, 232, 7)):
    y = 34 - (i % 2)
    d.point((x, y), fill='#fff6e8'); d.point((x + 1, y), fill='#fff6e8')
# bay water and a low skyline across it
for y in range(88, 104):
    for x in range(W):
        c = mix('#e08a6a', '#4a4a8a', (y - 88) / 16)
        if (x * 3 + y * 7) % 13 == 0: c = light(c, .3)
        px[x, y] = c
for y in range(89, 103, 3): d.line([(300, y), (318, y)], fill='#ffd88a')
for x0, w, h in ((6, 10, 14), (18, 8, 22), (28, 12, 16), (44, 7, 26), (54, 14, 12), (72, 9, 20), (86, 12, 28), (102, 8, 15),
                 (114, 10, 19), (130, 6, 24), (140, 12, 13), (160, 9, 18)):
    d.rectangle([x0, 88 - h, x0 + w, 88], fill='#4a3f6e'); d.line([(x0, 88 - h), (x0, 88)], fill='#5e5384')
    for wy in range(88 - h + 3, 87, 4):
        for wx in range(x0 + 2, x0 + w - 1, 3):
            if rnd.random() < .3: px[wx, wy] = hx('#ffd98a')
# palms along the seawall
d.rectangle([0, 102, W, 106], fill='#9a8a8a'); d.line([(0, 102), (W, 102)], fill='#c8b8b0')
for tx in (190, 228, 352):
    for k in range(22): px[tx + k // 8, 102 - k] = hx('#5a3a2a'); px[tx + 1 + k // 8, 102 - k] = hx('#7a5238')
    top = (tx + 3, 80)
    for dx, dy in ((-12, 4), (-8, -2), (0, -5), (8, -2), (12, 4), (-5, 6), (6, 6)):
        d.line([top, (top[0] + dx, top[1] + dy)], fill='#2f6a3a', width=2)
        d.point((top[0] + dx, top[1] + dy + 1), fill='#1f4a2a')
# hard court (blue) with green surround and perspective lines
d.rectangle([0, 106, W, H], fill='#3f8a5a')
for _ in range(500):
    x, y = rnd.randrange(W), rnd.randrange(106, H); px[x, y] = dark(px[x, y], .12) if rnd.random() < .5 else light(px[x, y], .08)
court = [(70, 114), (314, 114), (372, 210), (12, 210)]
d.polygon(court, fill='#3a6ab8')
for _ in range(700):
    x, y = rnd.randrange(12, 372), rnd.randrange(114, 210)
    if px[x, y] == hx('#3a6ab8'): px[x, y] = light('#3a6ab8', .08) if rnd.random() < .5 else dark('#3a6ab8', .08)
d.line(court + [court[0]], fill='#f6f5f1')
d.line([(84, 114), (32, 210)], fill='#f6f5f1'); d.line([(300, 114), (352, 210)], fill='#f6f5f1')
d.line([(52, 150), (332, 150)], fill='#f6f5f1'); d.line([(192, 114), (192, 150)], fill='#f6f5f1')
# net
d.rectangle([60, 128, 324, 129], fill='#f6f5f1')
for x in range(62, 323, 3): d.line([(x, 130), (x, 141)], fill='#2a2f3a')
for y in range(131, 142, 3): d.line([(62, y), (322, y)], fill='#2a2f3a')
for nx in (58, 324): d.rectangle([nx, 124, nx + 2, 142], fill='#d9dce4'); d.point((nx, 124), fill='#ffffff')
# three microphones (podcast, press conference, on-court) speaking into the scene
def mic(x, base, h, head, stand=True):
    if stand:
        d.rectangle([x - 6, base, x + 6, base + 2], fill='#2a2f3a')
        d.rectangle([x, base - h, x + 1, base], fill='#5a606e'); d.point((x, base - h), fill='#9aa0ad')
    mm = Image.new('L', (W, H), 0); ImageDraw.Draw(mm).rounded_rectangle([x - head // 2, base - h - head * 2, x + head // 2 + 1, base - h], radius=head // 2, fill=255)
    shaded(im, mm, lambda X, Y: hx('#4a4f5e') if (X + Y) % 2 else hx('#5a606e'), outline=.4, hl=.35, sh=.25, shadow=(20, 30, 60), sh_off=(2, 2))
    d.rectangle([x - head // 2, base - h - head // 2, x + head // 2 + 1, base - h - head // 2 + 1], fill='#c9ccd6')
mic(30, 196, 26, 8)
mic(52, 204, 36, 10)
mic(78, 198, 20, 6)
# speech bubbles with hearts rising from the mics
def heart(cx, cy, c):
    for dx, dy in ((-2, 0), (-1, -1), (1, -1), (2, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (-1, 2), (0, 2), (1, 2), (0, 3), (0, 0)):
        d.point((cx + dx, cy + dy), fill=c)
def bubble(x, y, w, h, tail):
    bm = Image.new('L', (W, H), 0); bd = ImageDraw.Draw(bm)
    bd.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=255); bd.polygon([(x + 5, y + h), (x + 11, y + h), tail], fill=255)
    shaded(im, bm, lambda X, Y: hx('#fffaf0'), outline=.25, hl=.0, sh=.08, shadow=(60, 60, 110), sh_off=(2, 2))
bubble(14, 120, 22, 13, (26, 148)); heart(25, 124, '#e0402a')
bubble(46, 100, 30, 13, (52, 126)); heart(54, 104, '#e0402a'); heart(66, 104, '#e0402a')
bubble(86, 140, 18, 11, (80, 160)); heart(95, 143, '#e0402a')
# racket leaning on net post, ball at its foot
rm = Image.new('L', (W, H), 0); rd = ImageDraw.Draw(rm)
rd.ellipse([330, 112, 358, 150], fill=255); rd.ellipse([334, 116, 354, 146], fill=0)
rd.polygon([(341, 149), (347, 149), (347, 182), (341, 182)], fill=255)
shaded(im, rm, lambda x, y: hx('#e8453c') if y < 152 else hx('#2a2f3a') if y > 166 else hx('#f6f5f1'), outline=.4, hl=.3, sh=.2, shadow=(20, 40, 90), sh_off=(3, 2))
for x in range(337, 353, 3): d.line([(x, 118), (x, 144)], fill='#e9ecf2')
for y in range(120, 145, 3): d.line([(336, y), (352, y)], fill='#e9ecf2')
bm = Image.new('L', (W, H), 0); ImageDraw.Draw(bm).ellipse([354, 176, 364, 186], fill=255)
shaded(im, bm, lambda x, y: hx('#d8ec3a'), outline=.35, hl=.35, sh=.2, shadow=(20, 40, 90), sh_off=(2, 2))
d.arc([355, 177, 363, 185], 200, 340, fill='#f6f5f1')
# clapperboard: NO SCRIPT
cm = poly_mask((W, H), [(156, 160), (232, 160), (232, 200), (156, 200)])
shaded(im, cm, lambda x, y: hx('#2a2f3a'), outline=.45, hl=.25, sh=.2, shadow=(20, 30, 70), sh_off=(3, 3))
tm = poly_mask((W, H), [(155, 150), (230, 143), (231, 151), (156, 158)])
shaded(im, tm, lambda x, y: hx('#f6f5f1') if ((x - y // 3) // 8) % 2 else hx('#2a2f3a'), outline=.35, hl=.1, sh=.1)
btxt(d, 194, 166, 'NO', '#f6f5f1', 1, center=True)
btxt(d, 194, 177, 'SCRIPT', '#f2c94c', 2, center=True)
d.line([(160, 192), (228, 192)], fill='#5a606e')
up(im, 3, OUT)
