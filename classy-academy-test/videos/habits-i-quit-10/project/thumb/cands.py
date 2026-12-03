"""Review sheet: for each clip, the best face frames (spread in time) cropped to a triptych panel (446x720 aspect).
usage: python3 thumb/cands.py mine.json OUT.jpg [n per clip] [keys...]"""
import json, sys, subprocess, io
from PIL import Image, ImageDraw
m = json.load(open(sys.argv[1])); out = sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 4
keys = sys.argv[4:] or [k for k in m if m[k]]
W, H = 223, 360; rows = []
def frame(k, t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f'src/m_{k}.mp4', '-frames:v', '1', '-f', 'image2', '-c:v', 'png', '-'], capture_output=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
for k in keys:
    picks = []
    for r in m[k]:
        if all(abs(r['t'] - p['t']) > 1.0 for p in picks): picks.append(r)
        if len(picks) == n: break
    cells = []
    for r in picks:
        im = frame(k, r['t']); w, h = im.size; x, y, fw, fh = r['face']
        ch = min(h, int(w / 0.62)); cw = int(ch * 0.62); cx = x + fw / 2; cy = y + fh * 0.9
        l = int(min(max(cx - cw / 2, 0), w - cw)); t = int(min(max(cy - ch * 0.42, 0), h - ch))
        cells.append((r, im.crop((l, t, l + cw, t + ch)).resize((W, H))))
    rows.append((k, cells))
cols = n
sh = Image.new('RGB', (cols * (W + 4), len(rows) * (H + 16)), 'black'); d = ImageDraw.Draw(sh)
for j, (k, cells) in enumerate(rows):
    for i, (r, im) in enumerate(cells):
        X, Y = i * (W + 4), j * (H + 16); sh.paste(im, (X, Y + 16)); d.text((X + 2, Y + 2), f"{k} {r['t']}s fs{int(r['fs'])}", fill='yellow')
sh.save(out, quality=88); print(out, sh.size)
