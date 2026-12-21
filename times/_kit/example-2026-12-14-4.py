from kit import *
import random
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(41)
# event hall: dark with coloured light haze
vgrad(im, (0, 0, W, H), ['#141824', '#1b2132', '#232a3e'])
for cx0, col in ((30, '#ff7a2f'), (210, '#3fa9f5')):
    for r, a in ((60, .08), (40, .12)):
        for y in range(0, 120):
            for x in range(max(0, cx0 - r), min(W, cx0 + r)):
                if (x - cx0) ** 2 + (y - 10) ** 2 < r * r and (x + y) % 2 == 0: px[x, y] = mix(px[x, y], col, a)
# truss + chequered finish banner
d.rectangle([0, 8, W, 11], fill='#5a6070');
for x in range(0, W, 8): d.line([(x, 8), (x + 4, 11)], fill='#8a90a0')
for row in range(2):
    for i, x in enumerate(range(0, W, 8)):
        c = '#f6f5f1' if (i + row) % 2 else '#151820'
        d.rectangle([x, 14 + row * 8, x + 7, 21 + row * 8], fill=c)
d.line([(0, 30), (W, 30)], fill='#0c0e14')
d.rectangle([84, 34, 156, 46], fill='#ff6a2a'); d.rectangle([84, 34, 156, 34], fill='#ff9a5e'); d.rectangle([84, 46, 156, 46], fill=dark('#ff6a2a', .45))
btxt(d, 120, 37, 'FINISH', '#151820', 1, center=True)
# floor with lane lines
d.rectangle([0, 150, W, H], fill='#2b3042')
for x in range(-60, W + 60, 30): d.line([(120 + (x - 120) * .4, 150), (x, H)], fill='#3a4058')
# hanger rail + dark running tee
d.rectangle([60, 54, 180, 56], fill='#c9ced8'); d.rectangle([60, 54, 180, 54], fill='#eef1f6')
cx, top, hb = 120, 64, 46
pts = [(cx - 10, top), (cx - hb - 4, top + 4), (cx - hb - 22, top + 24), (cx - hb - 13, top + 34), (cx - hb, top + 24),
       (cx - hb + 2, top + 80), (cx + hb - 2, top + 80), (cx + hb, top + 24), (cx + hb + 13, top + 34), (cx + hb + 22, top + 24), (cx + hb + 4, top + 4), (cx + 10, top)]
tm = poly_mask((W, H), pts); ImageDraw.Draw(tm).ellipse([cx - 10, top - 6, cx + 10, top + 6], fill=0)
shaded(im, tm, lambda x, y: hx('#2a2f3e') if (x + y) % 9 else hx('#30364a'), outline=.5, hl=.22, sh=.25, shadow=(8, 10, 16), sh_off=(4, 4))
d.arc([cx - 10, top - 6, cx + 10, top + 6], 0, 180, fill='#4a5168')
d.line([(cx - 9, top - 9), (cx, top - 14), (cx + 9, top - 9)], fill='#c9ced8'); d.line([(cx, top - 14), (cx, top - 10)], fill='#c9ced8')
# printed time + initials (freshly heat-pressed)
btxt(d, cx, top + 26, '1:14:52', '#ff7a2f', 2, center=True)
btxt(d, cx, top + 50, 'N.L.', '#f3efe3', 2, center=True)
for y in (top + 23, top + 45): d.line([(cx - 42, y), (cx + 42, y)], fill='#363c52')
# stopwatch
sx, sy = 200, 120
sm = Image.new('L', (W, H), 0); ImageDraw.Draw(sm).ellipse([sx - 18, sy - 18, sx + 18, sy + 18], fill=255)
shaded(im, sm, lambda x, y: hx('#e9ecf2'), outline=.45, hl=.2, sh=.2, shadow=(5, 6, 10), sh_off=(3, 3))
d.ellipse([sx - 14, sy - 14, sx + 14, sy + 14], fill='#f8f9fb'); d.ellipse([sx - 14, sy - 14, sx + 14, sy + 14], outline='#c9ced8')
for k in range(12):
    import math
    a = k / 12 * 2 * math.pi; d.point((sx + 11 * math.cos(a), sy + 11 * math.sin(a)), fill='#5a6070')
d.line([(sx, sy), (sx, sy - 10)], fill='#ff6a2a'); d.line([(sx, sy), (sx + 6, sy + 3)], fill='#20242e')
d.rectangle([sx - 3, sy - 24, sx + 3, sy - 19], fill='#c9ced8'); d.rectangle([sx - 4, sy - 26, sx + 4, sy - 24], fill='#ff6a2a')
# medal ribbon on left
d.polygon([(30, 96), (40, 96), (48, 124), (38, 124)], fill='#3fa9f5'); d.polygon([(44, 96), (54, 96), (46, 124), (36, 124)], fill='#ff7a2f')
mm = Image.new('L', (W, H), 0); ImageDraw.Draw(mm).ellipse([30, 120, 54, 144], fill=255)
shaded(im, mm, lambda x, y: hx('#e2b33c'), outline=.4, hl=.25, sh=.2, shadow=(5, 6, 10), sh_off=(3, 3))
d.ellipse([36, 126, 48, 138], outline='#fff0a8')
up(im, 4, 'n1_4.png')
