from kit import *
import random, math
W, H = 240, 180
im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); px = im.load(); rnd = random.Random(71)
vgrad(im, (0, 0, W, 70), ['#2a3a6a', '#6a5a8c', '#e89a7a', '#f8d6a0'])
# generic riverside skyline with one very tall tower
for x0, w, h in ((0, 18, 20), (20, 14, 28), (36, 20, 18), (60, 12, 34), (74, 22, 24), (100, 10, 62), (112, 18, 30), (132, 16, 22), (150, 24, 36), (176, 14, 26), (192, 20, 40), (214, 26, 22)):
    d.rectangle([x0, 70 - h, x0 + w, 70], fill='#3a3a62')
    for wy in range(70 - h + 3, 69, 4):
        for wx in range(x0 + 2, x0 + w - 1, 3):
            if rnd.random() < .3: px[wx, wy] = hx('#ffd98a')
d.polygon([(100, 8), (105, 2), (110, 8)], fill='#3a3a62')
# river
for y in range(70, 92):
    for x in range(W):
        c = mix('#e0a080', '#4a5a8a', (y - 70) / 22)
        if (x * 2 + y * 5) % 13 == 0: c = light(c, .25)
        px[x, y] = c
d.line([(0, 70), (W, 70)], fill='#2a2a4a')
# promenade
for y in range(92, H):
    for x in range(W): px[x, y] = hx('#c9b89a' if ((x // 12 + y // 12) % 2) else '#bfae90')
d.line([(0, 92), (W, 92)], fill='#8a7a60')
# bunting
for i, x in enumerate(range(0, W, 8)):
    y = 96 + int(3 * math.sin(x / 20))
    d.polygon([(x, y), (x + 7, y), (x + 3, y + 6)], fill=['#e8453c', '#f2c94c', '#2f80d1', '#4cb050'][i % 4])
d.line([(0, 96), (W, 96)], fill='#5a4a3a')
# stalls with lanterns
for sx in (8, 168):
    m = poly_mask((W, H), [(sx, 112), (sx + 64, 112), (sx + 64, 150), (sx, 150)])
    shaded(im, m, lambda x, y: hx('#f6efe0'), outline=.4, hl=.15, sh=.15, shadow=(90, 80, 60), sh_off=(3, 3))
    for k, x in enumerate(range(sx, sx + 64, 8)):
        d.polygon([(x, 104), (x + 8, 104), (x + 8, 114), (x, 114)], fill='#e8453c' if k % 2 else '#f6efe0')
    d.line([(sx, 104), (sx + 64, 104)], fill=dark('#e8453c', .4))
    for lx in (sx + 10, sx + 32, sx + 54):
        d.ellipse([lx - 3, 116, lx + 3, 124], fill='#e8453c'); d.line([(lx, 124), (lx, 127)], fill='#f2c94c'); d.point((lx - 1, 118), fill='#ff9a8a')
# Hat Boi opera mask (painted, no real person) on the left stall
cx, cy = 40, 136
mm = Image.new('L', (W, H), 0); ImageDraw.Draw(mm).ellipse([cx - 13, cy - 16, cx + 13, cy + 14], fill=255)
def mask(x, y):
    if y >= cy + 6: return hx('#1b1b2a')
    for ex in (cx - 6, cx + 6):
        if (x - ex) ** 2 / 25 + (y - cy + 2) ** 2 / 9 < 1: return hx('#f6f5f1')
    if abs(x - cx) < 2 and y < cy - 4: return hx('#f2c94c')
    return hx('#d7262f')
shaded(im, mm, mask, outline=.4, hl=.12, sh=.12, shadow=(90, 80, 60), sh_off=(2, 2))
for ex in (cx - 6, cx + 6):
    d.rectangle([ex - 1, cy - 3, ex + 1, cy - 1], fill='#1b1b2a')
d.line([(cx - 11, cy - 8), (cx - 3, cy - 6)], fill='#1b1b2a'); d.line([(cx - 11, cy - 7), (cx - 3, cy - 5)], fill='#1b1b2a')
d.line([(cx + 11, cy - 8), (cx + 3, cy - 6)], fill='#1b1b2a'); d.line([(cx + 11, cy - 7), (cx + 3, cy - 5)], fill='#1b1b2a')
for k in range(-8, 9, 3): d.line([(cx + k, cy + 9), (cx + k, cy + 15)], fill='#1b1b2a')
d.rectangle([cx - 3, cy + 3, cx + 3, cy + 4], fill='#8a1a1a')
# Viet phuc (ao dai shape) on a stand, right stall
ax = 200
am = poly_mask((W, H), [(ax - 6, 114), (ax + 6, 114), (ax + 12, 120), (ax + 9, 124), (ax + 6, 120), (ax + 8, 150), (ax - 8, 150), (ax - 6, 120), (ax - 9, 124), (ax - 12, 120)])
shaded(im, am, lambda x, y: hx('#2f6fbf') if (x + y) % 7 else hx('#f2c94c'), outline=.4, hl=.2, sh=.15)
d.line([(ax, 150), (ax, 158)], fill='#6a5a4a'); d.line([(ax - 6, 158), (ax + 6, 158)], fill='#6a5a4a')
# start arch with distance
d.rectangle([84, 100, 88, 160], fill='#1b2a55'); d.rectangle([152, 100, 156, 160], fill='#1b2a55')
am2 = poly_mask((W, H), [(80, 98), (160, 98), (160, 112), (80, 112)])
shaded(im, am2, lambda x, y: hx('#e8453c'), outline=.4, hl=.25, sh=.2, shadow=(60, 50, 40), sh_off=(2, 2))
btxt(d, 120, 102, '42.195', '#f6f5f1', 1, center=True)
# runners passing through
for i, rx in enumerate(range(94, 150, 9)):
    y0 = 150 + (i % 2) * 6
    c = ['#f2c94c', '#2f80d1', '#e8453c', '#4cb050', '#f6f5f1', '#7a4cc2', '#f2903a'][i % 7]
    d.rectangle([rx, y0, rx + 3, y0 + 7], fill=c); d.rectangle([rx + 1, y0 - 3, rx + 2, y0 - 1], fill='#b07a4a')
    d.line([(rx + 1, y0 + 8), (rx - 1 + (i % 2) * 2, y0 + 13)], fill='#2a2a33'); d.line([(rx + 2, y0 + 8), (rx + 4 - (i % 2) * 2, y0 + 13)], fill='#2a2a33')
up(im, 4, 'g3.png')
