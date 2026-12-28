from kit import *
import random, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'p3.png'
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(283)
# shop window at night: warm red wall with gold cloud pattern
vgrad(im, (0, 0, W, 150), ['#5a0f1a', '#7a1622', '#9a1f2a', '#7a1622'])
def cloud(x, y, c):
    for dx, dy, r in ((0, 0, 4), (6, -2, 5), (12, 0, 4)):
        d.arc([x + dx - r, y + dy - r, x + dx + r, y + dy + r], 180, 360, fill=c)
    d.line([(x - 4, y), (x + 16, y)], fill=c)
    d.arc([x + 2, y - 1, x + 10, y + 5], 0, 180, fill=c)
for y in range(18, 150, 26):
    for x in range((y // 26 % 2) * 22 - 10, W, 44): cloud(x, y, '#b8462e')
# hanging lanterns
for lx in (22, 218):
    d.line([(lx, 0), (lx, 14)], fill='#d8a040')
    lm = Image.new('L', (W, H), 0); ImageDraw.Draw(lm).ellipse([lx - 11, 14, lx + 11, 40], fill=255)
    shaded(im, lm, lambda x, y: hx('#e8302a'), outline=.4, hl=.3, sh=.2, shadow=(40, 5, 10), sh_off=(2, 2))
    for k in (-6, 0, 6): d.line([(lx + k, 16), (lx + k, 38)], fill='#b8201f')
    d.rectangle([lx - 6, 12, lx + 6, 15], fill='#f2c94c'); d.rectangle([lx - 6, 39, lx + 6, 42], fill='#f2c94c')
    for k in range(-3, 4, 2): d.line([(lx + k, 43), (lx + k, 50)], fill='#f2c94c')
# chrome hanging rail
d.rectangle([40, 20, 200, 22], fill='#d9dce4'); d.rectangle([40, 20, 200, 20], fill='#ffffff'); d.rectangle([40, 23, 200, 23], fill='#6a2a30')
def hanger(cx):
    d.arc([cx - 4, 16, cx + 4, 26], 180, 360, fill='#e9ecf2'); d.line([(cx, 24), (cx, 30)], fill='#e9ecf2')
    d.line([(cx - 18, 36), (cx, 30), (cx + 18, 36)], fill='#e9ecf2')
def garment(cx, top, colour_at, collar_fn=None):
    hb = 22
    pts = [(cx - 7, top), (cx - hb - 3, top + 3), (cx - hb - 14, top + 22), (cx - hb - 9, top + 62), (cx - hb - 2, top + 62), (cx - hb, top + 22),
           (cx - hb + 1, top + 80), (cx + hb - 1, top + 80), (cx + hb, top + 22), (cx + hb + 2, top + 62), (cx + hb + 9, top + 62), (cx + hb + 14, top + 22), (cx + hb + 3, top + 3), (cx + 7, top)]
    m = poly_mask((W, H), pts); ImageDraw.Draw(m).ellipse([cx - 7, top - 5, cx + 7, top + 5], fill=0)
    shaded(im, m, colour_at, outline=.45, hl=.18, sh=.2, shadow=(30, 5, 10), sh_off=(3, 4))
    return pts
# 1: black Chinese-style track top: stand collar, red frog buttons, red sleeve stripes, cloud on back hint
hanger(76)
def jk(x, y):
    if y > 60 and (x - (76 - 22) in (-8, -6, -4) or x - (76 + 22) in (4, 6, 8)): return hx('#d8282a')
    return hx('#22232a')
garment(76, 36, jk)
d.rectangle([69, 32, 83, 38], fill='#22232a'); d.rectangle([69, 32, 83, 32], fill='#3a3b44')
d.line([(76, 38), (76, 114)], fill='#4a4b54')
for by in range(46, 106, 12):
    d.line([(71, by), (81, by)], fill='#e8302a'); d.ellipse([74, by - 2, 78, by + 2], outline='#e8302a')
    d.point((70, by - 1), fill='#e8302a'); d.point((82, by - 1), fill='#e8302a')
# small embroidered cloud (generic) on the chest instead of any badge
# 2: deep red jersey with tonal dragon and gold stripes
hanger(164)
def jr(x, y):
    c = mix('#9a1622', '#7a0f1a', (y - 36) / 80)
    # tonal dragon: a winding body made of scale bands
    import math
    cy = 74 + 14 * math.sin((x - 140) / 9.0)
    if abs(y - cy) < 4: c = mix(c, '#c8303a', .55) if (x + y) % 3 else mix(c, '#e04a4a', .4)
    if abs(y - cy) == 4: c = dark(c, .15)
    if y > 60 and (x - (164 - 22) in (-8, -6, -4) or x - (164 + 22) in (4, 6, 8)): c = hx('#e8c060')
    return c
garment(164, 36, jr)
d.polygon([(157, 36), (164, 43), (171, 36), (169, 35), (164, 39), (159, 35)], fill='#e8c060')
# dragon head on the jersey (tonal)
d.ellipse([182, 60, 190, 68], fill='#c8303a'); d.point((187, 62), fill='#f2c94c'); d.line([(190, 63), (194, 61)], fill='#c8303a')
# display plinth / counter
d.rectangle([0, 150, W, H], fill='#3a1a1a')
for _ in range(300):
    x, y = rnd.randrange(W), rnd.randrange(151, H); px[x, y] = light('#3a1a1a', .08) if rnd.random() < .5 else dark('#3a1a1a', .1)
d.line([(0, 150), (W, 150)], fill='#d8a040')
# folded gift box and red envelope on the counter
gm = poly_mask((W, H), [(14, 136), (44, 136), (44, 156), (14, 156)])
shaded(im, gm, lambda x, y: hx('#e8302a'), outline=.4, hl=.25, sh=.2, shadow=(20, 5, 5), sh_off=(2, 2))
d.rectangle([28, 136, 30, 156], fill='#f2c94c'); d.rectangle([14, 144, 44, 146], fill='#f2c94c')
d.ellipse([22, 130, 29, 137], outline='#f2c94c'); d.ellipse([29, 130, 36, 137], outline='#f2c94c')
em = poly_mask((W, H), [(200, 140), (226, 140), (226, 158), (200, 158)])
shaded(im, em, lambda x, y: hx('#d8202a'), outline=.4, hl=.2, sh=.2, shadow=(20, 5, 5), sh_off=(2, 2))
d.polygon([(201, 141), (213, 149), (225, 141)], outline='#f2c94c'); d.ellipse([210, 147, 216, 153], fill='#f2c94c')
# banner
d.rectangle([58, 160, 182, 174], fill='#f2c94c'); d.rectangle([58, 160, 182, 160], fill='#fff0b0'); d.rectangle([58, 174, 182, 175], fill='#8a5a1a')
btxt(d, 120, 164, 'LUNAR NEW YEAR', '#7a0f1a', 1, center=True)
up(im, 4, OUT)
