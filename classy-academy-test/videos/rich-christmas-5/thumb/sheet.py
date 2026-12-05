"""sheet.py OUT.jpg COLS item... ; item = path|label  -> grid of 320x180 tiles with a label under each"""
import sys
from PIL import Image, ImageDraw, ImageFont
out, cols = sys.argv[1], int(sys.argv[2]); items = sys.argv[3:]
W, H, LH = 320, 180, 30
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
rows = (len(items) + cols - 1) // cols
img = Image.new('RGB', (cols * W, rows * (H + LH)), 'white'); d = ImageDraw.Draw(img)
for i, it in enumerate(items):
    p, lab = it.split('|', 1) if '|' in it else (it, '')
    try:
        t = Image.open(p).convert('RGB'); w, h = t.size
        if abs(w / h - 4 / 3) < 0.05: t = t.crop((0, int(h * 0.125), w, int(h * 0.875)))   # hqdefault letterbox
        t = t.resize((W, H))
    except Exception: t = Image.new('RGB', (W, H), 'grey')
    x, y = (i % cols) * W, (i // cols) * (H + LH)
    img.paste(t, (x, y))
    for k, line in enumerate([lab[:52], lab[52:104]]): d.text((x + 3, y + H + 2 + k * 13), line, fill='black', font=f)
img.save(out, quality=88); print(out, img.size)
