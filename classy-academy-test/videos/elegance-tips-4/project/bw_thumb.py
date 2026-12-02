"""Black-and-white editorial thumbnail (the user's TikTok reference look, built on the niche's proven layout):
one real woman (a frame from our own video's creator) on the right, film-graded black and white, fading into a deep
charcoal on the left where 2-3 big words sit (serif + script, like the channel's quotes and Her Mindset's 2.28M thumbnail).
usage: python3 bw_thumb.py spec.json   (spec: out, photo, crop [x, y, w, h] in source px, top, script, small)"""
import sys, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageEnhance

W, H = 1280, 720
F = '/tmp/claude-0/-home-user-AISalesAgent1/0a7f1772-69b5-51de-8eba-81f1bf68cefb/scratchpad/et4/fonts/'

def bw(im, contrast=1.22, bright=1.0, gamma=0.95):
    g = ImageOps.grayscale(im)
    a = np.asarray(g, np.float32) / 255.0
    a = np.clip(a, 0, 1) ** gamma
    a = 0.5 + (a - 0.5) * contrast                                 # gentle S: lift contrast like a silver print
    a = np.clip(a * bright, 0, 1)
    return a

def build(s):
    src = Image.open(s['photo']).convert('RGB')
    x, y, w, h = s['crop']
    pw = s.get('panel_w', 760)
    ph = src.crop((x, y, x + w, y + h)).resize((pw, H), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    a = bw(ph, s.get('contrast', 1.22), s.get('bright', 1.0), s.get('gamma', 0.95))
    canvas = np.zeros((H, W), np.float32) + s.get('bg', 0.07)
    x0 = W - pw
    ramp = np.ones(pw, np.float32); f = s.get('fade', 260)
    ramp[:f] = np.linspace(0, 1, f) ** 1.6
    canvas[:, x0:] = canvas[:, x0:] * (1 - ramp) + a * ramp
    # soft vignette + film grain
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.32 * (((xx - W * 0.62) / (W * 0.75)) ** 2 + ((yy - H * 0.45) / (H * 0.85)) ** 2)
    canvas = canvas * np.clip(v, 0.55, 1)
    rng = np.random.default_rng(3); canvas = canvas + rng.normal(0, 0.018, canvas.shape).astype(np.float32)
    img = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8)).convert('RGB')
    # a hint of warmth, like a toned print
    img = Image.blend(img, Image.new('RGB', (W, H), (40, 30, 22)), 0.04)

    d = ImageDraw.Draw(img)
    cx = s.get('text_cx', 300)
    fs = ImageFont.truetype(F + 'PlayfairDisplay.ttf', s.get('top_size', 118))
    try: fs.set_variation_by_axes([s.get('top_wght', 600)])
    except Exception: pass
    fsc = ImageFont.truetype(F + 'GreatVibes-Regular.ttf', s.get('script_size', 150))
    lines = []
    if s.get('top'): lines.append((s['top'], fs, s.get('top_y', 200)))
    if s.get('script'): lines.append((s['script'], fsc, s.get('script_y', 330)))
    if s.get('small'):
        fsm = ImageFont.truetype(F + 'Cormorant.ttf', s.get('small_size', 34))
        try: fsm.set_variation_by_axes([600])
        except Exception: pass
        lines.append((s['small'], fsm, s.get('small_y', 520)))
    # shadow pass
    sh = Image.new('L', (W, H), 0); dsh = ImageDraw.Draw(sh)
    for t, f, yy_ in lines:
        dsh.text((cx + 3, yy_ + 4), t, font=f, fill=200, anchor='ma', stroke_width=2 if f is fsc else 0, stroke_fill=200)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), sh)
    d = ImageDraw.Draw(img)
    for t, f, yy_ in lines:
        sw = 1 if f is fsc else 0
        d.text((cx, yy_), t, font=f, fill=(250, 248, 244), anchor='ma', stroke_width=sw, stroke_fill=(250, 248, 244))
    if s.get('rule'):
        ry = s['rule']; d.line((cx - 70, ry, cx + 70, ry), fill=(235, 230, 222), width=2)
    img.save(s['out'], quality=95)
    print(s['out'])

if __name__ == '__main__':
    for sp in json.load(open(sys.argv[1])): build(sp)
