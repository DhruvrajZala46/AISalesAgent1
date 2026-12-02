"""Winter thumbnails v2 (user brief, 2 Dec 2026).
- 1280x720, 3 panels (427/426/427 px) split by two 2 px crisp white lines.
- Every panel: one front-facing, eyes-open, sharp frame showing a 2-colour winter combo, cropped waist-up at the SAME
  scale (face FH px tall) with the eyes at EYE_Y (about 22% from the top), so all three faces sit on one line above the text.
- Grade: each panel's brightness is normalised to the same target, then contrast +11%, saturation +7%, slight warmth.
- Scrim: a feathered horizontal dark band behind the text only (32%-72% of the height, peak rgba(0,0,0,0.38)).
- Text inside a 7.5% side margin; no logo, no asterisks, no underline.
usage: python3 thumb/thumbv2.py [--sheet]"""
import os, sys, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF = '/home/user/AISalesAgent1/classy-academy-test/workflow/assets/fonts/'
W, H = 1280, 720
XS = [(0, 427), (429, 855), (857, 1280)]          # panel x ranges; 2 px white lines at 427-428 and 855-856
FH, EYE_Y = 92, 158                               # face height (px) and eye line (22% of 720)
MARGIN = int(W * 0.075)
OUT = f'{ROOT}/thumb/out3'; os.makedirs(OUT, exist_ok=True)
FC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
EC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye_tree_eyeglasses.xml')

def src(k):
    for d in ('wcc', 'le27'):
        p = f'{ROOT}/../{d}/src/m_{k}.mp4'
        if os.path.exists(p): return p

def frame(k, t):
    p = src(k)
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p],
                                   capture_output=True, text=True).stdout.split(','))
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ss', f'{t:.2f}', '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(h, w, 3)

def face(a):
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    f = FC.detectMultiScale(g, 1.08, 5, minSize=(40, 40))
    if not len(f): return None
    x, y, w, h = max(f, key=lambda z: z[2])
    eyes = EC.detectMultiScale(g[y:y + int(h * 0.6), x:x + w], 1.08, 4, minSize=(int(w * 0.1), int(w * 0.1)))
    sharp = cv2.Laplacian(g[y:y + h, x:x + w], cv2.CV_64F).var()
    return (x, y, w, h), len(eyes), sharp

MANUAL = {('plumgreycoat21', 8.9): (283, 90, 125, 125), ('plumgreycoat21', 9.2): (285, 90, 125, 125)}   # face boxes read off a grid (glasses fool the detector)

def panel(k, t, pw, dx=0.0):
    """waist-up crop: face FH px tall, eyes on EYE_Y; dx shifts the crop sideways (fraction of the panel width).
    If the head sits too close to the top of the source frame, the plain wall above it is extended (top rows repeated, blurred)."""
    a = frame(k, t); info = face(a)
    if (k, t) in MANUAL: info = (MANUAL[(k, t)], 2, cv2.Laplacian(cv2.cvtColor(a, cv2.COLOR_RGB2GRAY), cv2.CV_64F).var())
    (x, y, w, h), ne, sh = info
    sc = FH / h; H0, W0 = a.shape[:2]
    sc = max(sc, H / H0, pw / W0)
    im = Image.fromarray(a).resize((round(W0 * sc), round(H0 * sc)), Image.LANCZOS)
    ex, ey = (x + w / 2) * sc, (y + h * 0.40) * sc       # eye line ~40% down the face box
    pad = 0
    if ey - EYE_Y < 0:
        pad = int(EYE_Y - ey) + 1
        top = im.crop((0, 0, im.width, 6)).resize((im.width, pad)).filter(ImageFilter.GaussianBlur(6))
        ext = Image.new('RGB', (im.width, im.height + pad)); ext.paste(top, (0, 0)); ext.paste(im, (0, pad)); im = ext; ey += pad
    L = int(min(max(0, ex - pw / 2 + dx * pw), im.width - pw)); T = int(min(max(0, ey - EYE_Y), im.height - H))
    return im.crop((L, T, L + pw, T + H)), dict(scale=round(sc, 2), eyes=ne, sharp=round(sh), face=h, eye_y=round(ey - T), wall_ext=pad)

def grade(im, target=150.0):
    a = np.asarray(im, np.float32)
    lum = (a @ np.array([0.299, 0.587, 0.114], np.float32)).mean()
    a = np.clip(a * (target / max(lum, 1.0)) ** 0.85, 0, 255)          # equal visual brightness across panels
    im = Image.fromarray(a.astype(np.uint8))
    im = ImageEnhance.Contrast(im).enhance(1.11)
    im = ImageEnhance.Color(im).enhance(1.07)
    im = Image.blend(im, Image.new('RGB', im.size, (236, 214, 190)), 0.04)  # a touch of warmth
    return ImageEnhance.Sharpness(im).enhance(1.2)

def sized(path, cap, wght=None, probe='H'):
    for s in range(10, 400):
        f = ImageFont.truetype(path, s)
        if wght: f.set_variation_by_axes([wght])
        b = f.getbbox(probe)
        if b[3] - b[1] >= cap: return f

def build(panels, top, big, small, out):
    c = Image.new('RGB', (W, H), 'white'); meta = []
    for (k, t, dx), (x0, x1) in zip(panels, XS):
        p, m = panel(k, t, x1 - x0, dx); c.paste(grade(p), (x0, 0)); meta.append((k, t, m))
    # feathered scrim: transparent -> 0.38 -> transparent, 32%-72% of the height, behind the text only
    y = np.arange(H, dtype=np.float32); a0, a1 = 0.32 * H, 0.72 * H; mid = (a0 + a1) / 2
    prof = np.clip(1 - np.abs(y - mid) / ((a1 - a0) / 2), 0, 1); prof = 0.38 * (np.sin(prof * np.pi / 2) ** 1.4)
    alpha = Image.fromarray((np.repeat(prof[:, None], W, 1) * 255).astype(np.uint8))
    c.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), alpha)
    d = ImageDraw.Draw(c)
    for x in (427, 855): d.rectangle((x, 0, x + 1, H), fill=(255, 255, 255))
    ft = sized(f'{ROOT}/fonts/Cormorant.ttf', 38, 650, 'E')   # semi-bold serif caps, tracked
    fb = sized(WF + 'Montserrat.ttf', 112, 700, 'N')
    while fb.getlength(big) > W - 2 * MARGIN - 40: fb = ImageFont.truetype(WF + 'Montserrat.ttf', fb.size - 2); fb.set_variation_by_axes([700])
    fs = sized(f'{ROOT}/fonts/PlayfairDisplay-Italic.ttf', 34, 600, 'N')
    def top_y(f, txt, ytop): return ytop - f.getbbox(txt)[1]
    def track(f, txt, sp): return sum(f.getlength(ch) for ch in txt) + sp * (len(txt) - 1)
    lines = [(fb, big, top_y(fb, big, 306)), (fs, small, top_y(fs, small, 456))]
    tsp = 7; ty = top_y(ft, top, 252); tw = track(ft, top, tsp)
    for blur, off, al in ((14, 4, 150), (4, 2, 190)):
        sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh)
        for f, t, yy in lines: ds.text((W / 2 + off, yy + off), t, font=f, fill=al, anchor='ma')
        x = W / 2 - tw / 2
        for ch in top: ds.text((x + off, ty + off), ch, font=ft, fill=al); x += ft.getlength(ch) + tsp
        c.paste(Image.new('RGB', (W, H), (8, 5, 4)), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(c)
    for f, t, yy in lines: d.text((W / 2, yy), t, font=f, fill=(255, 255, 255), anchor='ma')
    x = W / 2 - tw / 2
    for ch in top: d.text((x, ty), ch, font=ft, fill=(255, 255, 255)); x += ft.getlength(ch) + tsp
    bw = fb.getlength(big)
    c.save(f'{OUT}/{out}', quality=95)
    return meta, dict(headline_w=round(bw), left_gap=round((W - bw) / 2), margin=MARGIN)

T1 = [('plumgreyb0', 30.25, 0.0), ('plumgreycoat21', 8.9, 0.0), ('greyoverplum29', 19.25, 0.0)]
T2 = [('greyoverplum29', 16.75, 0.0), ('ivorycamel15', 4.0, 0.0), ('burgbag4', 12.5, 0.0)]
T3 = [('plumgreyb0', 28.75, 0.0), ('plumgreycoat21', 9.2, 0.0), ('ivorycamel15', 4.25, 0.0)]

if __name__ == '__main__':
    for spec, top, big, small, out in ((T1, 'WINTER COLOR COMBOS', 'LOOK EXPENSIVE', 'no matter your budget', 'T1_winter-combos_v2.jpg'),
                                       (T2, 'STOP WEARING', 'ONLY BLACK', '8 winter colors that look expensive', 'T2_only-black_v2.jpg'),
                                       (T3, '8 WINTER', 'COLOR COMBOS', 'that instantly look expensive', 'T3_color-combos_v2.jpg')):
        meta, txt = build(spec, top, big, small, out); print(out, txt)
        for m in meta: print('   ', m)
