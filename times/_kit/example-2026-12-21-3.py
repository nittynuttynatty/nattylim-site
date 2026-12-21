from kit import *
import random
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(5)
# blue striped backdrop with vignette
for x in range(W):
    c = '#2f5fbf' if (x // 10) % 2 == 0 else '#2a55ad'
    for y in range(H): px[x, y] = hx(c)
for y in range(H):
    for x in range(W):
        dd = ((x - 120) / 120) ** 2 + ((y - 80) / 110) ** 2
        if dd > .55 and (x + y) % 2 == 0: px[x, y] = dark(px[x, y], .25)
        if dd > .9: px[x, y] = dark(px[x, y], .2)
# floor
d.rectangle([0, 160, W, H], fill='#1d3a78'); d.line([(0, 160), (W, 160)], fill='#4a7ad6')
# rail + hanger
d.rectangle([0, 10, W, 12], fill='#c9ced8'); d.rectangle([0, 10, W, 10], fill='#eef1f6'); d.rectangle([0, 13, W, 13], fill='#1a3570')
d.arc([114, 8, 124, 22], 180, 360, fill='#dfe4ec'); d.line([(124, 15), (124, 22)], fill='#dfe4ec'); d.line([(119, 22), (124, 22)], fill='#dfe4ec')
d.polygon([(120, 24), (84, 38), (86, 40), (120, 28), (154, 40), (156, 38)], fill='#8a5a34'); d.line([(84, 38), (120, 24), (156, 38)], fill='#b07a4a')
# jersey mask
cx, top, hb = 120, 30, 30
pts = [(cx - 9, top), (cx - hb - 4, top + 4), (cx - hb - 20, top + 26), (cx - hb - 12, top + 36), (cx - hb, top + 26),
       (cx - hb + 2, top + 84), (cx + hb - 2, top + 84), (cx + hb, top + 26), (cx + hb + 12, top + 36), (cx + hb + 20, top + 26), (cx + hb + 4, top + 4), (cx + 9, top)]
jm = poly_mask((W, H), pts); ImageDraw.Draw(jm).ellipse([cx - 9, top - 6, cx + 9, top + 6], fill=0)
RB = ['#e8453c', '#f28c28', '#f5d33a', '#4cb050', '#2f80d1', '#7a4cc2']
def jcol(x, y):
    k = (x - y) - (cx - 70 - top)  # diagonal band coordinate
    k = (x + (y - top) * -1) - (cx - 60)
    if 0 <= k < 18: return hx(RB[k // 3])
    c = '#f6f5f1'
    if (x * 3 + y) % 23 == 0: c = '#e6e4de'
    return hx(c)
shaded(im, jm, jcol, outline=.42, hl=.0, sh=.12, shadow=(12, 25, 60), sh_off=(4, 4))
# folds
for fx, fy, l in ((106, 70, 10), (134, 86, 12), (112, 100, 8)):
    for i in range(l):
        if px[fx + i // 3, fy + i] in (hx('#f6f5f1'), hx('#e6e4de')): px[fx + i // 3, fy + i] = hx('#d9dbe0')
# collar + zip
d.polygon([(cx - 9, top), (cx, top + 7), (cx + 9, top), (cx + 7, top - 2), (cx, top + 3), (cx - 7, top - 2)], fill='#1d2b55')
d.line([(cx, top + 7), (cx, top + 82)], fill='#c9ccd4'); d.rectangle([cx - 1, top + 8, cx + 1, top + 11], fill='#8a8f99')
# sleeve cuffs navy
d.line([(cx - hb - 19, top + 27), (cx - hb - 12, top + 35)], fill='#1d2b55', width=2)
d.line([(cx + hb + 19, top + 27), (cx + hb + 12, top + 35)], fill='#1d2b55', width=2)
# bib shorts
bm = poly_mask((W, H), [(cx - 28, top + 84), (cx + 28, top + 84), (cx + 31, top + 124), (cx + 6, top + 126), (cx, top + 104), (cx - 6, top + 126), (cx - 31, top + 124)])
shaded(im, bm, lambda x, y: hx('#1b2a55'), outline=.5, hl=.22, sh=.25, shadow=(12, 25, 60), sh_off=(4, 4))
d.rectangle([cx - 31, top + 121, cx - 6, top + 124], fill='#f6f5f1'); d.rectangle([cx + 6, top + 121, cx + 31, top + 124], fill='#f6f5f1')
# price-tag style label
d.line([(cx + hb + 6, top + 40), (cx + hb + 12, top + 52)], fill='#eef1f6')
d.rectangle([cx + hb + 8, top + 52, cx + hb + 24, top + 62], fill='#f2c94c'); d.rectangle([cx + hb + 8, top + 62, cx + hb + 24, top + 62], fill=dark('#f2c94c', .45))
btxt(d, cx + hb + 9, top + 54, '27', '#1b2a55')
up(im, 4, 'new3.png')
