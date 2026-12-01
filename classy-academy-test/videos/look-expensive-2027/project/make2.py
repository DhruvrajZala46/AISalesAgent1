"""Thumbnails v2 for "How to Actually Look Expensive in 2027" (after the user's review, 1 Dec 2026).
Changes from the shared template:
- no corner logo
- no red underline
- the small line is set in Playfair Display Italic (semi-bold, larger), not wrapped in asterisks
- a soft dark gradient sits behind the whole text block, drawn over the panel dividers, so the text reads cleanly
- per-panel brightness/contrast (T1 middle panel: brightness +15%, contrast +10%)
Panels are real frames taken straight from the source clips (src/m_<key>.mp4) at a given second.
usage: python3 thumb/make2.py   (writes thumb/out2/)"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF = '/home/user/AISalesAgent1/classy-academy-test/workflow/assets/fonts/'
W, H = 1280, 720; XS = [0, 402, 851, W]
OUT = f'{ROOT}/thumb/out2'; os.makedirs(OUT, exist_ok=True)

def frame(key, t):
    src = f'{ROOT}/src/m_{key}.mp4'
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(','))
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', src, '-frames:v', '1',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return Image.frombytes('RGB', (w, h), b)

def sized(path, cap, wght=None, probe='H'):
    for s in range(10, 400):
        f = ImageFont.truetype(path, s)
        if wght: f.set_variation_by_axes([wght])
        b = f.getbbox(probe)
        if b[3] - b[1] >= cap: return f

def finish(im):  # the channel's grade (same as the shared template)
    im = ImageEnhance.Color(im).enhance(0.88); im = ImageEnhance.Contrast(im).enhance(1.04)
    im = ImageEnhance.Brightness(im).enhance(0.86); im = ImageEnhance.Sharpness(im).enhance(1.25)
    return Image.blend(im, Image.new('RGB', im.size, (205, 170, 140)), 0.05)

def face_fit(im, w, fh=96, fy=118):
    """scale/crop so the face is ~fh px tall and centred at y=fy: every face sits above the text block"""
    import cv2, numpy as np
    cc = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    f = cc.detectMultiScale(cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2GRAY), 1.1, 6, minSize=(30, 30))
    if not len(f): return None
    x, y, fw, fhh = max(f, key=lambda z: z[2]); W0, H0 = im.size
    sc = max(H / H0, w / W0, fh / fhh)
    im = im.resize((round(W0 * sc), round(H0 * sc)), Image.LANCZOS)
    fx, fyc = (x + fw / 2) * sc, (y + fhh / 2) * sc
    L = int(min(max(0, fx - w / 2), im.width - w)); T = int(min(max(0, fyc - fy), im.height - H))
    return im.crop((L, T, L + w, T + H))

def panel(src, w, cx=0.5, ty=0.05, s=1.0, bright=1.0, contrast=1.0, face=False, fh=96):
    """src = (key, second) or a PIL image. cx = centre x (0-1), ty = top of the crop (0-1 of the scaled height), s = zoom."""
    im = frame(*src) if isinstance(src, tuple) else src
    ff = face_fit(im, w, fh) if face else None
    if ff is not None:
        p = finish(ff)
        if contrast != 1.0: p = ImageEnhance.Contrast(p).enhance(contrast)
        if bright != 1.0: p = ImageEnhance.Brightness(p).enhance(bright)
        return p
    W0, H0 = im.size; sc = max(H / H0, w / W0) * s
    im = im.resize((round(W0 * sc), round(H0 * sc)), Image.LANCZOS)
    L = min(max(0, round(cx * im.width - w / 2)), im.width - w); T = min(max(0, round(ty * im.height)), im.height - H)
    p = finish(im.crop((L, T, L + w, T + H)))
    if contrast != 1.0: p = ImageEnhance.Contrast(p).enhance(contrast)
    if bright != 1.0: p = ImageEnhance.Brightness(p).enhance(bright)
    return p

def build(panels, top, big, small, out):
    c = Image.new('RGB', (W, H))
    for spec, x0, x1 in zip(panels, XS, XS[1:]):
        src, kw = spec; c.paste(panel(src, x1 - x0, **kw), (x0, 0))
    d = ImageDraw.Draw(c)
    for x in (XS[1], XS[2]): d.rectangle((x - 1, 0, x, H), fill=(236, 228, 220))
    # soft dark gradient behind the text block (over the dividers, so they fade where the text sits)
    g = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(g)
    dg.rounded_rectangle((110, 175, W - 110, 575), 120, fill=150)
    c.paste(Image.new('RGB', (W, H), (16, 11, 8)), (0, 0), g.filter(ImageFilter.GaussianBlur(70)))
    ft = sized(WF + 'CormorantSC-Regular.ttf', 48, probe='E')
    fb = sized(WF + 'Montserrat.ttf', 110, 700, 'N')
    while fb.getlength(big) > 1180: fb = ImageFont.truetype(WF + 'Montserrat.ttf', fb.size - 2); fb.set_variation_by_axes([700])
    fs = sized(f'{ROOT}/fonts/PlayfairDisplay-Italic.ttf', 33, 600, 'N')
    def top_y(f, txt, ytop): return ytop - f.getbbox(txt)[1]
    lines = [(ft, top, top_y(ft, top, 198)), (fb, big, top_y(fb, big, 292))]
    if small: lines.append((fs, small, top_y(fs, small, 470)))
    # two-layer shadow: a wide soft one and a tight one
    for blur, off, a in ((14, 4, 170), (4, 2, 210)):
        sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh)
        for f, t, y in lines: ds.text((W / 2 + off, y + off), t, font=f, fill=a, anchor='ma')
        c.paste(Image.new('RGB', (W, H), (8, 5, 4)), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(c)
    for f, t, y in lines: d.text((W / 2, y), t, font=f, fill=(255, 255, 255), anchor='ma')
    c.save(f'{OUT}/{out}', quality=95); return c

if __name__ == '__main__':
    # T1: the review's four fixes; left panel replaced (the old one came from an AI clip)
    mreal = lambda k: Image.open(f'{ROOT}/thumb/mreal/{k}.jpg').convert('RGB')
    build([(('tortoise3', 10.6), dict(face=True, fh=100)),   # ivorycamel0 (AI) and tortoise36 (360p) both replaced, 1 Dec
           (mreal('silver29'), dict(cx=0.5, ty=0.04, s=1.1, bright=1.15, contrast=1.10)),
           (mreal('plum28'), dict(cx=0.5, ty=0.04, s=1.08))],
          'Quietly Expensive', '2027 RULES', 'no matter your budget', 'T1_2027-rules.jpg')
    # T2: different faces, the search words "look expensive" + 2027. Every face sits above the text.
    build([(('tortoise23', 7.8), dict(cx=0.5, ty=0.16, s=1.2)),     # was ivorycamel48 = AI (found 1 Dec), replaced
           (('silver29', 12.8), dict(cx=0.5, ty=0.08, s=1.0, bright=1.12, contrast=1.08)),
           (('plum29', 4.4), dict(cx=0.42, ty=0.235, s=1.25))],
          'How to Look', 'EXPENSIVE', 'in 2027, at any age', 'T2_look-expensive.jpg')
    # T3: the "old rules" angle, with full faces
    build([(('hookwalk12', 2.0), dict(cx=0.5, ty=0.07, s=1.0)),
           (('over50walk14', 9.0), dict(cx=0.5, ty=0.0, s=1.0, bright=1.04)),
           (('cafe44', 13.2), dict(cx=0.55, ty=0.22, s=1.3))],
          'The Old Rules', 'ARE OUT', 'what looks expensive in 2027', 'T3_old-rules-out.jpg')
    print('ok')
