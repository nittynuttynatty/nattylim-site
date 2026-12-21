"""Detailed pixel-art toolkit for The Island Times.
Style rules (match the island): flat colour areas with a 1px outline in a darker
shade of the fill (never pure black), a lighter highlight edge on the top/left,
a darker shade band on the bottom/right, soft drop shadows, and light dithered
texture on big areas (grass, sky, road). Native size: lead 384x216 (x3),
others 240x180 (x4). Upscale with NEAREST only."""
from PIL import Image, ImageDraw
import random

def hx(c):
    c = c.lstrip('#'); return tuple(int(c[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t):
    a, b = hx(a) if isinstance(a, str) else a, hx(b) if isinstance(b, str) else b
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def dark(c, t=.35): return mix(c, (12, 14, 22), t)
def light(c, t=.3): return mix(c, (255, 252, 240), t)

G = {'0':["01110","10001","10011","10101","11001","10001","01110"],'1':["00100","01100","00100","00100","00100","00100","01110"],'2':["01110","10001","00001","00010","00100","01000","11111"],'3':["11110","00001","00001","01110","00001","00001","11110"],'4':["00010","00110","01010","10010","11111","00010","00010"],'5':["11111","10000","11110","00001","00001","10001","01110"],'6':["00110","01000","10000","11110","10001","10001","01110"],'7':["11111","00001","00010","00100","01000","01000","01000"],'8':["01110","10001","10001","01110","10001","10001","01110"],'9':["01110","10001","10001","01111","00001","00010","01100"],'Y':["10001","10001","01010","00100","00100","00100","00100"],'R':["11110","10001","10001","11110","10100","10010","10001"],'S':["01111","10000","10000","01110","00001","00001","11110"],'A':["01110","10001","10001","11111","10001","10001","10001"],'G':["01110","10001","10000","10111","10001","10001","01111"],'E':["11111","10000","10000","11110","10000","10000","11111"],'T':["11111","00100","00100","00100","00100","00100","00100"],' ':["00000"]*7,'<':["00010","00100","01000","10000","01000","00100","00010"],'M':["10001","11011","10101","10101","10001","10001","10001"],'V':["10001","10001","10001","10001","10001","01010","00100"],'U':["10001","10001","10001","10001","10001","10001","01110"],'K':["10001","10010","10100","11000","10100","10010","10001"],'B':["11110","10001","10001","11110","10001","10001","11110"],'C':["01110","10001","10000","10000","10000","10001","01110"],'D':["11100","10010","10001","10001","10001","10010","11100"],'P':["11110","10001","10001","11110","10000","10000","10000"],'W':["10001","10001","10001","10101","10101","11011","10001"],',':["00000","00000","00000","00000","00110","00100","01000"],'N':["10001","11001","10101","10011","10001","10001","10001"],'O':["01110","10001","10001","10001","10001","10001","01110"],'F':["11111","10000","10000","11110","10000","10000","10000"],'I':["01110","00100","00100","00100","00100","00100","01110"],'H':["10001","10001","10001","11111","10001","10001","10001"],'L':["10000","10000","10000","10000","10000","10000","11111"],':':["00000","00100","00100","00000","00100","00100","00000"],'.':["00000"]*5+["01100","01100"]}
def btxt(d, x, y, s, fill, k=1, center=False, shadow=None):
    w = len(s) * 6 * k - k
    if center: x = x - w // 2
    for pass_ in ([shadow, fill] if shadow else [fill]):
        off = k if (shadow and pass_ is shadow) else 0
        for i, ch in enumerate(s):
            for r, row in enumerate(G.get(ch, G[' '])):
                for c, b in enumerate(row):
                    if b == '1':
                        X = x + i*6*k + c*k + off; Y = y + r*k + off
                        d.rectangle([X, Y, X+k-1, Y+k-1], fill=pass_)
    return w

def shaded(im, mask, colour_at, outline=.5, hl=.28, sh=.22, shadow=None, sh_off=(3, 3)):
    """Paint a shape given as an 'L' mask. colour_at(x,y)->rgb. Adds drop shadow,
    left/top highlight, right/bottom shade and a darker-shade outline."""
    W, H = im.size; px = im.load(); m = mask.load()
    bb = mask.getbbox()
    if not bb: return
    x0, y0, x1, y1 = bb
    if shadow:
        for y in range(y0, y1):
            for x in range(x0, x1):
                X, Y = x + sh_off[0], y + sh_off[1]
                if m[x, y] and 0 <= X < W and 0 <= Y < H: px[X, Y] = mix(px[X, Y], shadow, .55)
    ins = lambda x, y: 0 <= x < mask.width and 0 <= y < mask.height and m[x, y]
    for y in range(y0, y1):
        for x in range(x0, x1):
            if not m[x, y]: continue
            c = colour_at(x, y)
            edge = not (ins(x-1, y) and ins(x+1, y) and ins(x, y-1) and ins(x, y+1))
            if edge: c = dark(c, outline)
            elif not ins(x-2, y) or not ins(x, y-2): c = light(c, hl)
            elif not ins(x+3, y) or not ins(x, y+3): c = dark(c, sh)
            px[x, y] = c

def poly_mask(size, pts):
    m = Image.new('L', size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); return m

def dither_fill(im, box, a, b, density=.12, seed=1):
    rnd = random.Random(seed); px = im.load(); x0, y0, x1, y1 = box
    for y in range(y0, y1):
        for x in range(x0, x1):
            px[x, y] = hx(a) if isinstance(a, str) else a
            if rnd.random() < density: px[x, y] = hx(b) if isinstance(b, str) else b

def vgrad(im, box, stops, dither=True, seed=2):
    """Banded vertical gradient with checker dithering between bands (pixel-art sky)."""
    px = im.load(); x0, y0, x1, y1 = box; n = len(stops) - 1; h = y1 - y0
    for y in range(y0, y1):
        t = (y - y0) / max(1, h - 1) * n; i = min(int(t), n - 1); f = t - i
        a, b = hx(stops[i]), hx(stops[i+1])
        for x in range(x0, x1):
            use_b = f > .66 or (dither and .33 < f <= .66 and (x + y) % 2 == 0)
            px[x, y] = b if use_b else a

def up(im, k, out): im.resize((im.width*k, im.height*k), Image.NEAREST).save(out)
