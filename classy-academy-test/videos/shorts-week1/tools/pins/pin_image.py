#!/usr/bin/env python3
"""pin_image.py <photo> <out.jpg> <fonts dir> <crop x0,y0,x1,y1> <json lines>

A 1000x1500 (2:3) picture pin, the shape Pinterest shows best: one real photo, a soft dark fade at the bottom, and
2-4 short lines of text on it, plus the channel name small at the top.
lines: [[text, size, "white"|"gold"|"soft", weight], ...] drawn from the bottom up, so the last line sits lowest.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

src, out, fonts, crop, lines = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], json.loads(sys.argv[5])
W, H = 1000, 1500
COL = {"white": (255, 255, 255), "gold": (255, 201, 60), "soft": (225, 225, 225)}


def font(size, wght):
    f = ImageFont.truetype(os.path.join(fonts, "Montserrat[wght].ttf"), size)
    f.set_variation_by_axes([wght])
    return f


x0, y0, x1, y1 = map(float, crop.split(","))
im = Image.open(src).convert("RGB").crop((x0, y0, x1, y1)).resize((W, H), Image.LANCZOS)
# bottom fade for the text
fade = Image.new("L", (W, H), 0)
fd = ImageDraw.Draw(fade)
for y in range(H):
    t = max(0.0, (y - H * 0.52) / (H * 0.48))
    fd.line([(0, y), (W, y)], fill=int(215 * min(1.0, t) ** 1.3))
im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, fade)
d = ImageDraw.Draw(im)
# fit each line to the width first
fitted = []
for text, size, colour, wght in lines:
    while True:
        f = font(size, wght)
        l, t, r, b = f.getbbox(text, anchor="ls")
        if r - l <= W - 120:
            break
        size -= 2
    fitted.append((text, size, colour, f, l, r))
# draw bottom up: the gap above a line = its cap height + the descender of the line above + a little air
y = H - 70
for i in range(len(fitted) - 1, -1, -1):
    text, size, colour, f, l, r = fitted[i]
    x = W / 2 - (l + r) / 2
    d.text((x + 2, y + 3), text, font=f, anchor="ls", fill=(0, 0, 0), stroke_width=max(2, size // 18),
           stroke_fill=(0, 0, 0))
    d.text((x, y), text, font=f, anchor="ls", fill=COL[colour], stroke_width=max(2, size // 18), stroke_fill=(0, 0, 0))
    upper = fitted[i - 1][1] if i > 0 else 0
    y -= int(size * 0.78 + upper * 0.26 + 16)
# channel name, small, top
f = font(30, 800)
name = "The Classy Elegance"
l, t, r, b = f.getbbox(name, anchor="ls")
d.text((W / 2 - (l + r) / 2, 62), name, font=f, anchor="ls", fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
im.save(out, quality=90)
print(out, im.size, os.path.getsize(out))
