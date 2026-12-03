"""Frames of chosen windows at a readable size. usage: python3 tools/win.py OUT.jpg key@t0-t1 ... (6 frames per window)"""
import subprocess, sys, io
from PIL import Image, ImageDraw
out, args = sys.argv[1], sys.argv[2:]; w, h = 180, 320; n = 6
rows = []
for a in args:
    k, r = a.split('@'); t0, t1 = map(float, r.split('-'))
    fr = []
    for i in range(n):
        t = t0 + (t1 - t0) * i / (n - 1)
        b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f'src/m_{k}.mp4', '-frames:v', '1', '-vf', f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}', '-f', 'image2', '-c:v', 'png', '-'], capture_output=True).stdout
        fr.append(Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB', (w, h)))
    rows.append((a, fr))
im = Image.new('RGB', (n * (w + 4) + 4, len(rows) * (h + 18)), 'black'); d = ImageDraw.Draw(im)
for j, (a, fr) in enumerate(rows):
    y = j * (h + 18); d.text((4, y + 2), a, fill='yellow')
    for i, f in enumerate(fr): im.paste(f, (4 + i * (w + 4), y + 16))
im.save(out, quality=85); print(out)
