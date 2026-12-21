from kit import *
import random
W, H = 384, 216
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(21)
# warm studio wall + wooden table
vgrad(im, (0, 0, W, 120), ['#1a2346', '#22305c', '#2b3b6c'])
for x in range(0, W, 16):
    d.line([(x, 0), (x, 120)], fill='#1f2a52')
# lamp glow top right
for r, a in ((90, .08), (60, .12), (36, .16)):
    for y in range(0, 120):
        for x in range(max(0, 300 - r), min(W, 300 + r)):
            if (x - 300) ** 2 + (y - 10) ** 2 < r * r and (x + y) % 2 == 0: px[x, y] = mix(px[x, y], '#ffe6a8', a)
for y in range(120, H):
    for x in range(W):
        c = '#7a4a2a' if ((y - 120) // 12) % 2 == 0 else '#70442a'
        if (x * 13 + y * 7) % 37 == 0: c = '#8a5734'
        px[x, y] = hx(c)
d.line([(0, 120), (W, 120)], fill='#a06a3e'); d.line([(0, 121), (W, 121)], fill='#5a341c')
# jersey fabric panel draped (navy with red/yellow band)
jm = poly_mask((W, H), [(18, 24), (206, 18), (214, 170), (24, 178)])
def jc(x, y):
    if 128 <= y + (x - 18) * 0.03 < 140: return hx('#c9213b')
    if 140 <= y + (x - 18) * 0.03 < 146: return hx('#f2c230')
    c = '#1b2b5e' if (x + y) % 6 else '#22346c'
    return hx(c)
shaded(im, jm, jc, outline=.45, hl=.15, sh=.25, shadow=(20, 12, 6), sh_off=(5, 6))
for fx in (60, 120, 170):
    for y in range(30, 165):
        if px[fx + (y // 20) % 2, y] == hx('#1b2b5e'): px[fx + (y // 20) % 2, y] = hx('#16244f')
# bib with upside-down 13 and four safety pins
bm = poly_mask((W, H), [(44, 40), (178, 36), (182, 120), (48, 124)])
shaded(im, bm, lambda x, y: hx('#f4efe2') if y > 48 else hx('#e6e0d0'), outline=.35, hl=.2, sh=.15, shadow=(10, 16, 40), sh_off=(4, 4))
t = Image.new('RGBA', (80, 60), (0, 0, 0, 0)); td = ImageDraw.Draw(t); btxt(td, 4, 4, '13', (20, 22, 28), 6)
t = t.rotate(180); im.paste(t, (72, 52), t)
for px0, py0 in ((52, 46), (170, 42), (54, 114), (172, 110)):
    d.line([(px0, py0), (px0 + 7, py0 - 1)], fill='#c9ced8'); d.line([(px0, py0 + 2), (px0 + 7, py0 + 1)], fill='#9aa3b5')
    d.rectangle([px0 + 7, py0 - 2, px0 + 9, py0 + 2], fill='#dfe4ec')
# stack of books on the table, right
books = [('#f2c230', 230, 196, 104), ('#1b2b5e', 236, 182, 98), ('#f4efe2', 228, 168, 102), ('#c9213b', 238, 154, 94), ('#1b2b5e', 232, 140, 100)]
for c, x0, y0, w in books:
    m = poly_mask((W, H), [(x0, y0), (x0 + w, y0), (x0 + w, y0 + 13), (x0, y0 + 13)])
    shaded(im, m, lambda x, y, c=c: hx(c), outline=.45, hl=.25, sh=.2, shadow=(40, 22, 10), sh_off=(3, 3))
    ink = (244, 239, 226) if c in ('#1b2b5e', '#c9213b') else (20, 22, 28)
    t = Image.new('RGBA', (24, 9), (0, 0, 0, 0)); btxt(ImageDraw.Draw(t), 1, 1, '13', ink); t = t.rotate(180); im.paste(t, (x0 + 6, y0 + 3), t)
    d.rectangle([x0 + 34, y0 + 6, x0 + w - 12, y0 + 6], fill=ink)
    d.rectangle([x0 + w - 4, y0 + 1, x0 + w - 2, y0 + 11], fill=dark(c, .2))
# numbered certificate card with stamp
cm = poly_mask((W, H), [(262, 38), (366, 34), (370, 116), (266, 120)])
shaded(im, cm, lambda x, y: hx('#efe6cf'), outline=.4, hl=.2, sh=.15, shadow=(10, 16, 40), sh_off=(4, 4))
d.rectangle([272, 46, 356, 106], outline='#c9a24a')
btxt(d, 314, 54, 'NO.', '#c9213b', 2, center=True)
btxt(d, 314, 76, '7,402', '#c9213b', 2, center=True)
for i in range(3): d.line([(276, 100 + i * 2), (352, 100 + i * 2)], fill='#d8cfb8')
up(im, 3, 'n1_1.png')
