"""Thumbnails for "10 Habits I Quit That Made Me More Elegant".
Structure: Classy Academy's proven triptych (three portrait panels, wider centre, thin white dividers) and its type
(Cinzel top line, Poppins Bold big words, Cinzel small line). Learned rules kept: no logo, no asterisks, no underline,
a soft dark gradient behind the text, every face above the text.
Grade: the TikTok hook's warm low-key light - faces lit, everything else falls off into warm brown shadow.
Panels are real frames from clips used in the video (src/m_<key>.mp4), cropped around YuNet face boxes. No AI anywhere.
usage: python3 thumb/make.py   (writes thumb/out/)"""
import os, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(os.path.dirname(ROOT), 'fonts')
W, H = 1280, 720; XS = [0, 404, 866, W]
BIGCAP, MAXW = 98, 960
OUT = f'{ROOT}/thumb/out'; os.makedirs(OUT, exist_ok=True)
DET = cv2.FaceDetectorYN_create(f'{ROOT}/thumb/yunet.onnx', '', (320, 320), 0.6)

def frame(key, t):
    src = f'{ROOT}/src/m_{key}.mp4'
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(','))
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', src, '-frames:v', '1',
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(h, w, 3)

def face(a):
    DET.setInputSize((a.shape[1], a.shape[0])); _, f = DET.detect(cv2.cvtColor(a, cv2.COLOR_RGB2BGR))
    if f is None: return None
    r = max(f, key=lambda r: r[2] * r[3]); return [float(v) for v in r[:4]]

def panel(key, t, w, fx=0.5, fy=200, fh=160, box=None):
    """Scale so the face is fh px tall (never below cover scale) and put its centre at (fx*w, fy). box overrides YuNet."""
    a = frame(key, t); H0, W0 = a.shape[:2]; b = box or face(a)
    s = max(H / H0, w / W0, fh / b[3]); cx, cy = (b[0] + b[2] / 2) * s, (b[1] + b[3] / 2) * s
    im = Image.fromarray(a).resize((round(W0 * s), round(H0 * s)), Image.LANCZOS)
    L = int(min(max(0, cx - fx * w), im.width - w)); T = int(min(max(0, cy - fy), im.height - H))
    fb = ((cx - L), (cy - T), b[2] * s, b[3] * s)            # face centre and size inside the panel
    return np.asarray(im.crop((L, T, L + w, T + H))).astype(np.float32), fb

def grade(p, fb, spot=0.38, warm=1.0, lift=1.0):
    """TikTok-style warm low-key: a soft light pool on the face, the rest darker and warmer."""
    h, w = p.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    fx, fy, fw, fhh = fb
    d = np.sqrt(((xx - fx) / (fw * 1.9)) ** 2 + ((yy - fy - fhh * 0.35) / (fhh * 2.3)) ** 2)
    m = np.clip(1 - (d - 0.55) / 1.1, 0, 1); m = m * m * (3 - 2 * m)          # 1 on/near the face -> 0 far away
    p = p * (1 - spot + spot * m)[..., None]
    lum = p.mean(axis=2, keepdims=True) / 255
    sh = np.clip(1 - lum * 1.6, 0, 1)                                         # split tone: warm amber in the shadows
    p = p + sh * np.array([10, 3, -8], np.float32) * warm
    p = p * np.array([1.03, 1.0, 0.93], np.float32) ** warm * lift
    g = p.mean(axis=2, keepdims=True); p = g + (p - g) * 0.94                 # a touch less saturation
    x = np.clip(p / 255, 0, 1); x = x + 0.06 * (x - 0.5) * (1 - np.abs(2 * x - 1))   # gentle S-curve
    return np.clip(x * 255, 0, 255)

def font(name, cap, probe='H', wght=None):
    for s in range(10, 400):
        f = ImageFont.truetype(f'{FONTS}/{name}', s)
        if wght: f.set_variation_by_axes([wght])
        b = f.getbbox(probe)
        if b[3] - b[1] >= cap: return f

def build(panels, top, big, small, out, bt=430, gap=1.0):
    c = np.zeros((H, W, 3), np.float32)
    for (key, t, kw, gk), x0, x1 in zip(panels, XS, XS[1:]):
        p, fb = panel(key, t, x1 - x0, **kw); c[:, x0:x1] = grade(p, fb, **gk)
    # overall: soft edge vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.22 * np.clip((((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.45) / (H * 0.75)) ** 2) - 0.25, 0, 1)
    c = c * v[..., None]
    im = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
    # dividers: 2 px warm white with a soft glow (Classy Academy's)
    gl = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(gl)
    for x in (XS[1], XS[2]): dg.rectangle((x - 3, 0, x + 2, H), fill=90)
    im.paste(Image.new('RGB', (W, H), (255, 246, 232)), (0, 0), gl.filter(ImageFilter.GaussianBlur(4)))
    d = ImageDraw.Draw(im)
    for x in (XS[1], XS[2]): d.rectangle((x - 1, 0, x, H), fill=(246, 238, 228))
    # text
    ft = font('Cinzel.ttf', 40, 'E', 600); fb = font('Poppins-Bold.ttf', BIGCAP, 'N'); fs = font('Cinzel.ttf', 26, 'E', 600)
    while fb.getlength(big) > MAXW: fb = ImageFont.truetype(f'{FONTS}/Poppins-Bold.ttf', fb.size - 2)
    def ty(f, s, y): return y - f.getbbox(s)[1]
    y1 = bt; y2 = y1 + int(70 * gap); lines = [(ft, top, ty(ft, top, y1)), (fb, big, ty(fb, big, y2))]
    bb = fb.getbbox(big); cap = fb.getbbox('N')[3] - fb.getbbox('N')[1]; desc = max(0, bb[3] - fb.getbbox('N')[3])
    y3 = y2 + cap + max(int(46 * gap), desc + 22)              # clear of descenders (p, y, g)
    if small: lines.append((fs, small, ty(fs, small, y3)))
    # soft dark warm gradient behind the whole text block
    g = Image.new('L', (W, H), 0); dg = ImageDraw.Draw(g)
    dg.rounded_rectangle((150, bt - 40, W - 150, (y3 + 50) if small else (y2 + 150)), 110, fill=135)
    im.paste(Image.new('RGB', (W, H), (18, 11, 7)), (0, 0), g.filter(ImageFilter.GaussianBlur(60)))
    for blur, off, a in ((16, 4, 160), (4, 2, 200)):
        sh = Image.new('L', (W, H), 0); ds = ImageDraw.Draw(sh)
        for f, t, y in lines: ds.text((W / 2 + off, y + off), t, font=f, fill=a, anchor='ma')
        im.paste(Image.new('RGB', (W, H), (10, 6, 4)), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(im)
    for f, t, y in lines: d.text((W / 2, y), t, font=f, fill=(255, 255, 255), anchor='ma')
    # very light grain, like the TikTok's phone-film texture (invisible at feed size, kills the "flat digital" look)
    a = np.asarray(im).astype(np.float32); a += np.random.default_rng(7).normal(0, 2.2, (H, W, 1))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); im.save(f'{OUT}/{out}', quality=95)
    print(out, 'mean luminance', round(float(np.asarray(im.convert('L')).mean()), 1)); return im

if __name__ == '__main__':
    G = dict(spot=0.33, lift=1.15)
    LIP = ('lipstickmirror14', 1.0)    # @pontevecchioge: lipstick at a candle-lit vanity mirror (the TikTok's mirror ritual)
    EAR = ('lipstickmirror48', 12.8)   # @sophiiaisabella: black top, chunky gold earring, looking away (the TikTok's twin)
    HAT = ('youngold28', 8.9)          # @nn07gonzalez: hat, gloves, pearls, side glance, gloved hand at the brim
    PRL = ('mirrorsmilefit11', 1.9)    # @sabrinaluzph: a woman in her fifties putting on her earring in the mirror, pearls
    # T1 (recommended): the TikTok look. Sides look inward to the centre; all in black with gold.
    build([(*LIP, dict(fx=0.55, fy=205, fh=150), G), (*EAR, dict(fx=0.42, fy=225, fh=165), G), (*HAT, dict(fx=0.5, fy=225, fh=185), G)],
          'Elegant Ladies', 'Never Do This', 'let these go', 'T1_tiktok-look.jpg', bt=402)
    # T2: same words, the hat in the centre and a woman in her fifties (tests the photos against T1)
    build([(*LIP, dict(fx=0.5, fy=205, fh=150), G), (*HAT, dict(fx=0.45, fy=235, fh=200), G), (*PRL, dict(fx=0.5, fy=205, fh=150), dict(G, lift=1.09))],
          'Elegant Ladies', 'Never Do This', 'let these go', 'T2_every-age.jpg', bt=402)
    # T3: the video's own first line ("the most elegant women ... are doing less") (tests the words against T1)
    build([(*EAR, dict(fx=0.45, fy=225, fh=140), G), (*PRL, dict(fx=0.5, fy=215, fh=165), dict(G, lift=1.09)), (*HAT, dict(fx=0.5, fy=225, fh=185), G)],
          'Elegant Women', 'Do Less', "here's what to quit", 'T3_do-less.jpg', bt=402)
