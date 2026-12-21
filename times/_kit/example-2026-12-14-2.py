from kit import *
import random, math
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(8)
vgrad(im, (0, 0, W, 78), ['#4f9fe0', '#7cc0f0', '#b8e0f8'])
# sun
for r, a in ((26, .15), (18, .25)):
    for y in range(max(0, 22 - r), 22 + r):
        for x in range(196 - r, 196 + r):
            if 0 <= x < W and (x - 196) ** 2 + (y - 22) ** 2 < r * r and (x + y) % 2 == 0: px[x, y] = mix(px[x, y], '#fff6c8', a)
d.ellipse([186, 12, 206, 32], fill='#fff1a0'); d.ellipse([188, 14, 198, 24], fill='#fffbe0')
# clouds
for cx0, cy0 in ((40, 26), (120, 14)):
    for dx, r in ((0, 6), (8, 8), (16, 6)): d.ellipse([cx0 + dx - r, cy0 - r // 2, cx0 + dx + r, cy0 + r // 2 + 2], fill='#ffffff')
# helicopter (generic red/white rescue)
hx0, hy0 = 70, 38
d.line([(hx0 - 26, hy0 - 10), (hx0 + 26, hy0 - 10)], fill='#2a2f3a'); d.line([(hx0 - 22, hy0 - 11), (hx0 + 22, hy0 - 11)], fill='#8a93a4')
d.rectangle([hx0 - 1, hy0 - 10, hx0 + 1, hy0 - 6], fill='#2a2f3a')
hm = Image.new('L', (W, H), 0); ImageDraw.Draw(hm).ellipse([hx0 - 14, hy0 - 7, hx0 + 10, hy0 + 7], fill=255); ImageDraw.Draw(hm).rectangle([hx0 + 6, hy0 - 3, hx0 + 32, hy0 + 1], fill=255)
shaded(im, hm, lambda x, y: hx('#d7262f') if y < hy0 + 1 or x > hx0 + 8 else hx('#f6f5f1'), outline=.45, hl=.25, sh=.2, shadow=None)
d.ellipse([hx0 - 12, hy0 - 5, hx0 - 3, hy0 + 1], fill='#9ad4f2'); d.point((hx0 - 10, hy0 - 4), fill='#ffffff')
d.rectangle([hx0 + 30, hy0 - 8, hx0 + 33, hy0 + 1], fill='#d7262f'); d.line([(hx0 + 27, hy0 - 9), (hx0 + 37, hy0 - 6)], fill='#2a2f3a')
d.line([(hx0 - 12, hy0 + 11), (hx0 + 6, hy0 + 11)], fill='#2a2f3a'); d.line([(hx0 - 8, hy0 + 7), (hx0 - 8, hy0 + 11)], fill='#2a2f3a'); d.line([(hx0 + 2, hy0 + 7), (hx0 + 2, hy0 + 11)], fill='#2a2f3a')
# sea
for y in range(78, 112):
    for x in range(W):
        c = mix('#2f86c9', '#1f5f9e', (y - 78) / 34)
        if (x + (y // 3) * 5) % 17 < 3 and y % 3 == 0: c = light(c, .35)
        px[x, y] = c
# surf foam band
for x in range(W):
    yy = 110 + int(2 * math.sin(x / 7))
    for y in range(yy, 116): px[x, y] = hx('#f4fbff') if (x + y) % 3 else hx('#cfeaf7')
# sand
for y in range(116, H):
    for x in range(W):
        c = '#ecd5a0' if y < 140 else '#e3c78c'
        px[x, y] = hx(c)
for _ in range(900):
    x, y = rnd.randrange(W), rnd.randrange(114, H); px[x, y] = dark(px[x, y], .12) if rnd.random() < .6 else light(px[x, y], .25)
for i in range(6):
    fx, fy = 120 + i * 9, 170 - i * 7
    d.ellipse([fx, fy, fx + 3, fy + 2], fill='#cdb07a')
# two lifesaving flags (red over yellow, split diagonally)
def flag(x, top):
    d.rectangle([x, top, x + 2, top + 76], fill='#6b4a2e'); d.rectangle([x, top, x, top + 76], fill='#9a7048')
    fm = poly_mask((W, H), [(x + 3, top + 2), (x + 33, top + 2), (x + 33, top + 24), (x + 3, top + 24)])
    shaded(im, fm, lambda X, Y: hx('#e8302e') if (X - x - 3) * 22 / 30 < (top + 24 - Y) else hx('#f5c518'), outline=.4, hl=.15, sh=.15, shadow=(120, 100, 60), sh_off=(2, 2))
    d.ellipse([x - 4, top + 74, x + 6, top + 78], fill='#cdb07a')
flag(22, 64); flag(200, 64)
# cricket stumps + bat in sand
for j in range(3):
    sm = poly_mask((W, H), [(110 + j * 6, 124), (114 + j * 6, 124), (114 + j * 6, 158), (110 + j * 6, 158)])
    shaded(im, sm, lambda x, y: hx('#f0e2bf'), outline=.35, hl=.25, sh=.12, shadow=(150, 120, 70), sh_off=(2, 1))
d.rectangle([109, 122, 128, 123], fill='#b8874d'); d.rectangle([109, 122, 128, 122], fill='#e0b070')
bt = Image.new('RGBA', (14, 44), (0, 0, 0, 0)); btd = ImageDraw.Draw(bt)
btd.rectangle([4, 0, 7, 14], fill='#1f1f2a'); btd.rectangle([2, 14, 10, 43], fill='#e8cf98'); btd.rectangle([2, 14, 3, 43], fill='#f6e6bf'); btd.rectangle([9, 14, 10, 43], fill='#c7a86c')
bt = bt.rotate(-18, expand=True); im.paste(bt, (140, 118), bt)
d.ellipse([96, 152, 103, 159], fill='#c0262f'); d.point((98, 154), fill='#ff7a6e')
up(im, 4, 'n1_2.png')
