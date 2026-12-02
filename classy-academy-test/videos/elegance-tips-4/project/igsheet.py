"""Contact sheet of a search's VIDEO pins that link to an Instagram/TikTok original (traceable creator).
usage: python3 tools/igsheet.py tag [tag ...]  -> pin/ig_<tag>.jpg"""
import json, sys, os
from PIL import Image, ImageDraw
for tag in sys.argv[1:]:
    d = json.load(open(f'pin/{tag}.json'))
    keep = [(i, p) for i, p in enumerate(d) if p['videos'] and ('instagram.com' in p['src_link'] or 'tiktok.com' in p['src_link'])]
    tw, th, cols = 200, 320, 8
    rows = (len(keep) + cols - 1) // cols
    s = Image.new('RGB', (cols * tw, max(1, rows) * (th + 18)), 'white'); dr = ImageDraw.Draw(s)
    for n, (i, p) in enumerate(keep):
        x, y = (n % cols) * tw, (n // cols) * (th + 18)
        f = f'pin/{tag}_{i}.jpg'
        if os.path.exists(f):
            im = Image.open(f).convert('RGB'); im.thumbnail((tw - 4, th)); s.paste(im, (x + 2, y + 16))
        dr.text((x + 3, y + 2), f"{tag}{i} {p['w']}x{p['h']} {'IG' if 'instagram' in p['src_link'] else 'TT'}", fill='red')
    s.save(f'pin/ig_{tag}.jpg', quality=85); print(tag, len(keep))
