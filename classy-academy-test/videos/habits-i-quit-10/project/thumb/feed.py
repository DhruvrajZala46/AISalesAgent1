"""Feed test: our thumbnails among the niche's biggest real thumbnails, at YouTube's desktop-grid size (320x180)
and phone search-list size (168x94), light and dark mode."""
import json
from PIL import Image, ImageDraw, ImageFont
F = '../fonts/Poppins-SemiBold.ttf'
d = {r['id']: r for r in json.load(open('../thumbres/thumbstats.json'))}
comp = ['-TF0mxGZHKM', '4ouRqv9-OX0', 'FL8Ws9qJqOE', 'My7qteRU9k0', 'HICszZ5xQdc', 'Bem1vltlYN0', 'Yw_Y7z20Th4', 'TdyH4LBbRkE', 'A-JRkjQs2XI']
ours = [('thumb/out/T1_tiktok-look.jpg', 'T1'), ('thumb/out/T2_every-age.jpg', 'T2'), ('thumb/out/T3_do-less.jpg', 'T3')]
items = [(f'../thumbres/th/{i}.jpg', d[i]['t'], d[i]['ch']) for i in comp]
TT = '10 Habits I Quit That Made Me More Elegant'
for k, (p, n) in zip((1, 6, 10), ours): items.insert(k, (p, f'{n}: {TT}', 'The Classy Elegance'))
def grid(mode, out, tw=320, th=180, cols=4):
    bg, fg, sub = ((255, 255, 255), (15, 15, 15), (96, 96, 96)) if mode == 'light' else ((15, 15, 15), (241, 241, 241), (170, 170, 170))
    rows = (len(items) + cols - 1) // cols; cw, ch = tw + 16, th + 70
    im = Image.new('RGB', (cols * cw + 16, rows * ch + 16), bg); dr = ImageDraw.Draw(im); f = ImageFont.truetype(F, 13); fs = ImageFont.truetype(F, 11)
    for i, (p, t, c) in enumerate(items):
        x, y = 16 + (i % cols) * cw, 16 + (i // cols) * ch
        im.paste(Image.open(p).convert('RGB').resize((tw, th), Image.LANCZOS), (x, y))
        tt = t if len(t) < 46 else t[:44] + '...'; dr.text((x, y + th + 8), tt, font=f, fill=fg); dr.text((x, y + th + 28), c, font=fs, fill=sub)
    im.save(out, quality=92); print(out, im.size)
grid('light', 'qc/feed_desktop_light.jpg'); grid('dark', 'qc/feed_desktop_dark.jpg')
# phone search list: 168x94 thumbnails, one per row
def phone(mode, out):
    bg, fg = ((255, 255, 255), (15, 15, 15)) if mode == 'light' else ((15, 15, 15), (241, 241, 241))
    im = Image.new('RGB', (2 * 400, 6 * 104 + 8), bg); dr = ImageDraw.Draw(im); f = ImageFont.truetype(F, 12)
    for i, (p, t, c) in enumerate(items):
        x, y = (i // 6) * 400 + 8, (i % 6) * 104 + 8
        im.paste(Image.open(p).convert('RGB').resize((168, 94), Image.LANCZOS), (x, y))
        words = t.split(); lines = ['']
        for w in words:
            if len(lines[-1] + ' ' + w) > 30: lines.append(w)
            else: lines[-1] = (lines[-1] + ' ' + w).strip()
        for j, l in enumerate(lines[:3]): dr.text((x + 178, y + 4 + j * 17), l, font=f, fill=fg)
    im.save(out, quality=92); print(out, im.size)
phone('light', 'qc/feed_phone_light.jpg'); phone('dark', 'qc/feed_phone_dark.jpg')
