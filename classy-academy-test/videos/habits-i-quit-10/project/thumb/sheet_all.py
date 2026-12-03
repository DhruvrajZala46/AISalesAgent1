"""Head-and-shoulders crop of the best face frame per clip, numbered sheets. usage: python3 thumb/sheet_all.py mine.json OUTPREFIX minfw"""
import json, sys, subprocess, io
from PIL import Image, ImageDraw
from concurrent.futures import ThreadPoolExecutor
m = json.load(open(sys.argv[1])); pre = sys.argv[2]; minfw = float(sys.argv[3])
items = []
for k, rows in sorted(m.items()):
    rows = [r for r in rows if r['fw'] >= minfw]
    if rows: items.append((k, rows[0]))
def cell(a):
    k, r = a
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f"{r['t']:.2f}", '-i', f'src/m_{k}.mp4', '-frames:v', '1', '-f', 'image2', '-c:v', 'png', '-'], capture_output=True).stdout
    im = Image.open(io.BytesIO(b)).convert('RGB'); W, H = im.size; x, y, w, h = r['face']
    ch = int(min(H, max(h * 4.2, 300))); cw = int(ch * 0.62)
    if cw > W: cw = W; ch = int(cw / 0.62)
    cx = x + w / 2; l = int(min(max(cx - cw / 2, 0), W - cw)); t = int(min(max(y - ch * 0.22, 0), H - ch))
    return im.crop((l, t, l + cw, t + ch)).resize((150, 242))
with ThreadPoolExecutor(8) as ex: cells = list(ex.map(cell, items))
per = 60; cols = 12
for s in range(0, len(items), per):
    chunk = list(zip(items[s:s + per], cells[s:s + per])); rows = (len(chunk) + cols - 1) // cols
    sh = Image.new('RGB', (cols * 152, rows * 256), 'black'); d = ImageDraw.Draw(sh)
    for i, ((k, r), im) in enumerate(chunk):
        X, Y = (i % cols) * 152, (i // cols) * 256; sh.paste(im, (X, Y + 14)); d.text((X + 2, Y + 1), f"{s + i} {k[:18]}", fill='yellow')
    sh.save(f'{pre}{s // per}.jpg', quality=85); print(f'{pre}{s // per}.jpg', sh.size)
json.dump([[k, r] for k, r in items], open(pre + 'index.json', 'w'))
