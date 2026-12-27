"""Build times/og.jpg (1200x630) for the newest issue in times/index.json.
Usage (from the site root): python3 times/_kit/make_og.py PIXELIFY_TTF LEAD_NATIVE_PNG
PIXELIFY_TTF: fonts/pixelify-sans-latin-wght-normal.woff2 converted to TTF (fontTools + brotli).
LEAD_NATIVE_PNG: the 384x216 native lead illustration (or the x3 1.png; it is downscaled with NEAREST)."""
import json, sys
from PIL import Image, ImageDraw, ImageFont
TTF, LEAD = sys.argv[1], sys.argv[2]
ix = json.load(open('times/index.json'))['issues'][0]
st = json.load(open(f"times/{ix['id']}/issue.json"))['stories'][0]
INK, PAPER, RED, YEL = (26, 24, 22), (239, 233, 220), (200, 60, 40), (242, 180, 60)
def font(sz, wght):
    f = ImageFont.truetype(TTF, sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
im = Image.new('RGB', (1200, 630), PAPER); d = ImageDraw.Draw(im)
d.rectangle([50, 40, 1150, 41], fill=INK); d.rectangle([50, 72, 1150, 72], fill=INK)
small = font(14, 700)
d.text((50, 61), f"NO. {ix['no']:02d}", font=small, fill=INK, anchor='lm')
d.text((600, 61), ix['week'].upper(), font=small, fill=INK, anchor='mm')
d.text((1150, 61), 'FREE EVERY MONDAY', font=small, fill=INK, anchor='rm')
d.text((600, 156), 'The Island Times', font=font(92, 700), fill=INK, anchor='mm')
d.rectangle([50, 217, 1150, 218], fill=INK); d.rectangle([50, 224, 1150, 225], fill=INK)
lead = Image.open(LEAD).convert('RGB')
if lead.width != 384: lead = lead.resize((384, 216), Image.NEAREST)
lead = lead.resize((576, 324), Image.NEAREST)
d.rectangle([50, 250, 627, 575], outline=INK); im.paste(lead, (51, 251))
d.text((660, 270), st['kicker'].upper(), font=font(12, 700), fill=RED, anchor='lm')
tf = font(27, 700); words = st['title'].split(); lines = ['']
for w in words:
    t = (lines[-1] + ' ' + w).strip()
    if d.textlength(t, font=tf) <= 480: lines[-1] = t
    else: lines.append(w)
for i, l in enumerate(lines[:3]): d.text((660, 318 + i * 48), l, font=tf, fill=INK, anchor='lm')
d.rectangle([660, 462, 1150, 560], fill=INK)
d.text((681, 489), '+ 3 MORE FROM THIS WEEK', font=font(13, 700), fill=YEL, anchor='lm')
d.text((681, 530), 'nattylim.com/times', font=font(25, 700), fill=PAPER, anchor='lm')
im.save('times/og.jpg', quality=90); print('wrote times/og.jpg', lines)
