"""make.py -> out/T1.jpg T2.jpg T3.jpg (1280x720) from real frames of clips used in the video.
Each: a 16:9 slice of one frame, upscaled (Lanczos, no AI), a light warm grade, a soft dark gradient where the
text sits, and 2-3 words in Anton (white, soft shadow). No logo, no underline, no badge."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
import numpy as np

D = os.path.dirname(os.path.abspath(__file__))
ANTON = f'{D}/fonts/Anton-Regular.ttf'
W, H = 1280, 720


def slice_(src, x0, y0, w):
    im = Image.open(src).convert('RGB')
    h = round(w * 9 / 16)
    return im.crop((x0, y0, x0 + w, y0 + h)).resize((W, H), Image.LANCZOS)


def grade(im, warm=1.0, con=1.08, sat=1.10, bri=1.0, sharpen=True):
    if sharpen: im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bri)
    a = np.asarray(im).astype(np.float32)
    a[..., 0] *= 1 + 0.04 * warm; a[..., 2] *= 1 - 0.05 * warm
    # vignette
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    v = 1 - 0.28 * np.clip(r - 0.55, 0, 1) ** 1.4
    a *= v[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def gradient(im, side='bottom', strength=0.72, reach=0.55):
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    if side == 'bottom': t = np.clip((yy / H - (1 - reach)) / reach, 0, 1)
    elif side == 'top': t = np.clip(((1 - yy / H) - (1 - reach)) / reach, 0, 1)
    elif side == 'left': t = np.clip(((1 - xx / W) - (1 - reach)) / reach, 0, 1)
    elif side == 'bottomleft':
        t = np.clip(np.maximum((yy / H - (1 - reach)) / reach, 0) * 0.6 + np.maximum(((1 - xx / W) - (1 - reach)) / reach, 0) * 0.6, 0, 1)
    m = (t ** 1.6) * strength
    a *= (1 - m)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def text(im, lines, x, y, size, color=(255, 255, 255), lead=0.96, shadow=10, track=0, align='left'):
    """lines drawn top-down from (x, y); each line's cap height fills `size` px"""
    f = ImageFont.truetype(ANTON, size)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    fg = Image.new('RGBA', im.size, (0, 0, 0, 0)); df = ImageDraw.Draw(fg)
    cy = y; boxes = []
    for ln in lines:
        bb = df.textbbox((0, 0), ln, font=f)
        lw = bb[2] - bb[0]
        lx = x if align == 'left' else x - lw // 2
        df.text((lx - bb[0], cy - bb[1]), ln, font=f, fill=color + (255,))
        ds.text((lx - bb[0] + 4, cy - bb[1] + 6), ln, font=f, fill=(20, 10, 0, 200))
        boxes.append((lx, cy, lx + lw, cy + bb[3] - bb[1]))
        cy += int((bb[3] - bb[1]) * (1 + (1 - lead) + 0.12))
    sh = sh.filter(ImageFilter.GaussianBlur(shadow))
    out = Image.alpha_composite(im.convert('RGBA'), sh)
    out = Image.alpha_composite(out, fg)
    return out.convert('RGB'), boxes


def build(spec, out):
    im = slice_(spec['src'], *spec['crop'])
    im = grade(im, **spec.get('grade', {}))
    im = gradient(im, **spec.get('grad', {}))
    im, boxes = text(im, spec['lines'], *spec['pos'], **spec.get('txt', {}))
    im.save(out, quality=95)
    return boxes


SRC = f'{D}/src'
SPECS = {
    # T1: the gilded club dining room (clubdining37, used at 2:11 for "a quiet lunch at their private club")
    'T1': dict(src=f'{SRC}/clubdining37_7.0.png', crop=(0, 200, 720), grade=dict(warm=0.8, con=1.10, sat=1.08),
               grad=dict(side='bottomleft', strength=0.80, reach=0.62), lines=['MEMBERS', 'ONLY'], pos=(60, 400, 150)),
    # T2: the big white house in the snow (nighthouse17, used near the end)
    'T2': dict(src=f'{SRC}/nighthouse17_3.8.png', crop=(0, 150, 720), grade=dict(warm=1.0, con=1.10, sat=1.08),
               grad=dict(side='top', strength=0.55, reach=0.5), lines=['NO MANSION', 'NEEDED'], pos=(52, 34, 132)),
    # T3: the tall lit tree between columns (bigtree5, used at 3:49 for the second tree)
    'T3': dict(src=f'{SRC}/bigtree5_4.1.png', crop=(0, 175, 720), grade=dict(warm=0.9, con=1.10, sat=1.06),
               grad=dict(side='left', strength=0.80, reach=0.62), lines=['TWO', 'TREES?'], pos=(64, 210, 176)),
}

if __name__ == '__main__':
    os.makedirs(f'{D}/out', exist_ok=True)
    for k in (sys.argv[1:] or SPECS):
        print(k, build(SPECS[k], f'{D}/out/{k}.jpg'))
