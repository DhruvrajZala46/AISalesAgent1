"""Big panel-shaped crops for a close look. usage: python3 thumb/look.py OUT.jpg key@t[:zoom[:cx[:ty]]] ..."""
import sys, subprocess, io
from PIL import Image, ImageDraw
out = sys.argv[1]; cells = []
for a in sys.argv[2:]:
    k, rest = a.split('@'); p = rest.split(':'); t = float(p[0]); z = float(p[1]) if len(p) > 1 else 1.0
    cx = float(p[2]) if len(p) > 2 else 0.5; ty = float(p[3]) if len(p) > 3 else 0.0
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', f'src/m_{k}.mp4', '-frames:v', '1', '-f', 'image2', '-c:v', 'png', '-'], capture_output=True).stdout
    im = Image.open(io.BytesIO(b)).convert('RGB'); W, H = im.size
    ch = H / z; cw = ch * 0.62
    if cw > W: cw = W; ch = cw / 0.62
    l = min(max(cx * W - cw / 2, 0), W - cw); t0 = min(max(ty * H, 0), H - ch)
    cells.append((a, im.crop((int(l), int(t0), int(l + cw), int(t0 + ch))).resize((360, 580), Image.LANCZOS)))
cols = min(5, len(cells)); rows = (len(cells) + cols - 1) // cols
sh = Image.new('RGB', (cols * 364, rows * 598), 'black'); d = ImageDraw.Draw(sh)
for i, (a, im) in enumerate(cells):
    X, Y = (i % cols) * 364, (i // cols) * 598; sh.paste(im, (X, Y + 18)); d.text((X + 3, Y + 3), a, fill='yellow')
sh.save(out, quality=90); print(out, sh.size)
