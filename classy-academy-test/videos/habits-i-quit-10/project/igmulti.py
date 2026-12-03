"""Combined contact sheet of several searches: only video pins whose source is an Instagram/TikTok post.
Landscape pins are marked L (for full-screen use). usage: python3 tools/igmulti.py OUT.jpg tag tag ..."""
import json, sys, os
from PIL import Image, ImageDraw
out, tags = sys.argv[1], sys.argv[2:]; tw, th, cols = 150, 240, 12
cells = []
for t in tags:
    d = json.load(open(f'pin/{t}.json'))
    for i, p in enumerate(d):
        if p['videos'] and ('instagram.com' in p['src_link'] or 'tiktok.com' in p['src_link']): cells.append((t, i, p))
rows = (len(cells) + cols - 1) // cols
s = Image.new('RGB', (cols * tw, max(1, rows) * (th + 14)), 'white'); dr = ImageDraw.Draw(s)
for n, (t, i, p) in enumerate(cells):
    x, y = (n % cols) * tw, (n // cols) * (th + 14)
    f = f'pin/{t}_{i}.jpg'
    if os.path.exists(f):
        im = Image.open(f).convert('RGB'); im.thumbnail((tw - 4, th)); s.paste(im, (x + 2, y + 14))
    L = 'L ' if p['w'] > p['h'] else ''
    dr.text((x + 2, y + 1), f"{L}{t}{i}", fill='red' if not L else 'blue')
s.save(out, quality=82); print(out, len(cells))
