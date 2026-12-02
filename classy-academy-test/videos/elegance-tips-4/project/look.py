"""Look sheet: 4 frames per clip (10/37/63/90 %), 3 clips per row, labelled with key + duration.
usage: python3 tools/look.py OUT.jpg key ..."""
import subprocess, sys, io
from PIL import Image, ImageDraw
out, keys = sys.argv[1], sys.argv[2:]; fw, fh, per = 150, 266, 3
cells = []
for k in keys:
    p = f'src/m_{k}.mp4'
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
    fr = []
    for f in (0.1, 0.37, 0.63, 0.9):
        b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{d * f:.2f}', '-i', p, '-frames:v', '1', '-vf', f'scale={fw}:{fh}', '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
        fr.append(Image.open(io.BytesIO(b)).convert('RGB') if b else Image.new('RGB', (fw, fh)))
    cells.append((k, d, fr))
rows = (len(cells) + per - 1) // per; cw = 4 * fw + 12
s = Image.new('RGB', (per * cw, rows * (fh + 18)), 'white'); dr = ImageDraw.Draw(s)
for i, (k, d, fr) in enumerate(cells):
    x, y = (i % per) * cw, (i // per) * (fh + 18)
    dr.text((x + 2, y + 2), f'{k}  {d:.1f}s', fill='red')
    for j, im in enumerate(fr): s.paste(im, (x + j * fw, y + 16))
s.save(out, quality=85); print(out)
