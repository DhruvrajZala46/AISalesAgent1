# endlayers.py <outdir> <prefix> "<loop line 1>|<loop line 2>|..." -> 3 transparent 1080x1920 layers for the end card
#  L1 dim + open-loop line, L2 step 1 + arrow to the channel name, L3 step 2 + preview of the channel header with the link circled
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
SP = os.environ.get('SP', '.')  # folder that holds short-b1/fonts/PlayfairDisplay.ttf
PLAY = f'{SP}/short-b1/fonts/PlayfairDisplay.ttf'
INTER = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
W, H = 1080, 1920
out, pre, lines = sys.argv[1], sys.argv[2], sys.argv[3].split('|')
gold = (236, 205, 140, 255)
def pf(size, var='Medium'):
    f = ImageFont.truetype(PLAY, size)
    try: f.set_variation_by_name(var)
    except Exception: pass
    return f
def emoji(ch, h):
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True)
    im = im.crop(im.getbbox()); r = h / im.height
    return im.resize((int(im.width * r), int(h)), Image.LANCZOS)
def text_c(im, xy, s, f, fill='white', anchor='mm'):
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 2, xy[1] + 4), s, font=f, fill=(0, 0, 0, 230), anchor=anchor, stroke_width=3, stroke_fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, anchor=anchor)
def num(im, n, x, y):
    d = ImageDraw.Draw(im); d.ellipse((x - 38, y - 38, x + 38, y + 38), fill=gold)
    d.text((x, y + 2), str(n), font=pf(52, 'Bold'), fill=(30, 25, 20), anchor='mm')
# L1: dim + the line that opens a new loop (auto-fit to 940 px)
L1 = Image.new('RGBA', (W, H), (0, 0, 0, 150))
size = 70
while max(pf(size).getlength(l) for l in lines) > 940: size -= 2
lh = size * 1.3; y0 = 520 - lh * (len(lines) - 1) / 2 - 40
for i, l in enumerate(lines): text_c(L1, (W / 2, y0 + i * lh), l, pf(size))
L1.save(f'{out}/{pre}_L1.png')
# L2: step 1 + gold arrow down to the channel name (YouTube shows it bottom-left, ~84% height)
L2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); f2 = pf(64, 'SemiBold')
num(L2, 1, 150, 1400); text_c(L2, (200, 1400), 'Tap our name', f2, fill=gold, anchor='lm')
ad = ImageDraw.Draw(L2); pts = []
x0, y0_, x1, y1 = 120, 1450, 150, 1590
for i in range(41):
    t = i / 40
    pts.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * 60 + t ** 2 * x1, (1 - t) ** 2 * y0_ + 2 * (1 - t) * t * 1520 + t ** 2 * y1))
ad.line(pts, fill=gold, width=12, joint='curve')
ang = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0]); tip = pts[-1]; L = 52
ad.polygon([tip, (tip[0] - L * math.cos(ang - 0.5), tip[1] - L * math.sin(ang - 0.5)), (tip[0] - L * math.cos(ang + 0.5), tip[1] - L * math.sin(ang + 0.5))], fill=gold)
L2.save(f'{out}/{pre}_L2.png')
# L3: step 2 + what she will see next (cream card copying our channel header, link circled)
L3 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
cx0, cy0, cx1, cy1 = 90, 760, 860, 1120
cd = ImageDraw.Draw(L3)
cd.rounded_rectangle((cx0, cy0, cx1, cy1), 30, fill=(246, 240, 228, 245))
cd.ellipse((cx0 + 40, cy0 + 45, cx0 + 160, cy0 + 165), fill=(12, 12, 12))
cd.text((cx0 + 100, cy0 + 105), 'CE', font=pf(50, 'Medium'), fill='white', anchor='mm')
cd.text((cx0 + 190, cy0 + 75), 'TheClassyElegance', font=pf(44, 'Bold'), fill=(25, 22, 20), anchor='lm')
cd.text((cx0 + 190, cy0 + 135), 'Stories of grace, royal history...', font=ImageFont.truetype(INTER, 28), fill=(95, 90, 85), anchor='lm')
lf = ImageFont.truetype(INTER, 40); lx, ly = cx0 + 60, cy0 + 245
cd.text((lx + 10, ly), 'lnk.bio/TheClassyElegance', font=lf, fill=(30, 95, 210), anchor='lm')
tw = lf.getlength('lnk.bio/TheClassyElegance')
cd.rounded_rectangle((lx - 20, ly - 45, lx + tw + 35, ly + 45), 40, outline=(214, 40, 40), width=7)
L3.alpha_composite(emoji('\U0001F446', 110), (int(lx + tw - 40), ly + 40))
num(L3, 2, 150, 690); text_c(L3, (200, 690), 'Then tap the link', f2, fill=gold, anchor='lm')
text_c(L3, (W / 2 - 40, 1190), 'Every secret she told, from her own tapes', pf(44))
L3.save(f'{out}/{pre}_L3.png')
print(pre, 'loop size', size)
