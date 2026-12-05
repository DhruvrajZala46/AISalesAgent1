# compose.py - renders Alussé-style slides and hook-text overlays (1080x1920 PNGs)
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
FS = f'{HERE}/fonts/package/files'
POP800 = f'{FS}/poppins-latin-800-normal.woff2'
POP800I = f'{FS}/poppins-latin-800-italic.woff2'
POP700I = f'{FS}/poppins-latin-700-italic.woff2'
POP400 = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
PLAY = '/tmp/claude-0/-home-user-AISalesAgent1/60bc6851-c16b-5b2f-beaa-9c7ccd24f818/scratchpad/short-b1/fonts/PlayfairDisplay.ttf'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
IMG = f'{HERE}/b/img'
OUT = f'{HERE}/slides'; os.makedirs(OUT, exist_ok=True)

def font(p, s, var=None):
    f = ImageFont.truetype(p, s)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f

_emo = ImageFont.truetype(EMO, 109)
def emoji_img(ch, h):
    im = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=_emo, embedded_color=True)
    im = im.crop(im.getbbox()); r = h / im.height
    return im.resize((max(1, int(im.width * r)), int(h)), Image.LANCZOS)

def parts(line):
    out = []
    for ch in line:
        if ord(ch) in (0xFE0F, 0x200D) and out and out[-1][0] == 'e': out[-1] = ('e', out[-1][1] + ch)
        elif ord(ch) > 0x2500: out.append(('e', ch))
        elif out and out[-1][0] == 't': out[-1] = ('t', out[-1][1] + ch)
        else: out.append(('t', ch))
    return out

def line_width(line, f, eh):
    return sum(f.getlength(s) if k == 't' else emoji_img(s, eh).width + 4 for k, s in parts(line))

def draw_lines(im, lines, f, cx, cy, lh, fill='white', stroke=0, stroke_fill='black', shadow=None, emoji_scale=0.95):
    d = ImageDraw.Draw(im); size = f.size; eh = size * emoji_scale
    y0 = cy - lh * len(lines) / 2
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        for i, l in enumerate(lines):
            x = cx - line_width(l, f, eh) / 2
            for k, s in parts(l):
                if k == 't': sd.text((x + shadow[0], y0 + i * lh + shadow[1]), s, font=f, fill=(0, 0, 0, shadow[3]), stroke_width=shadow[4], stroke_fill=(0, 0, 0, shadow[3])); x += f.getlength(s)
                else: x += emoji_img(s, eh).width + 4
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow[2])))
    for i, l in enumerate(lines):
        x = cx - line_width(l, f, eh) / 2; y = y0 + i * lh
        for k, s in parts(l):
            if k == 't':
                d.text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill); x += f.getlength(s)
            else:
                e = emoji_img(s, eh); im.alpha_composite(e, (int(x + 2), int(y + size * 0.12))); x += e.width + 4

def cover(path, w, h, ax=0.5, ay=0.35):
    im = Image.open(path).convert('RGB')
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(ax, ay))

def icon(ok, d=210):
    s = 4; im = Image.new('RGBA', (d * s, d * s), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.ellipse((0, 0, d * s - 1, d * s - 1), fill=(46, 204, 64) if ok else (200, 16, 30))
    dr.ellipse((14 * s, 14 * s, d * s - 14 * s, d * s - 14 * s), fill=(36, 190, 54) if ok else (214, 22, 38))
    lw = 30 * s
    if ok: dr.line([(d * s * .26, d * s * .52), (d * s * .43, d * s * .69), (d * s * .75, d * s * .33)], fill='white', width=lw, joint='curve')
    else:
        dr.line([(d * s * .3, d * s * .3), (d * s * .7, d * s * .7)], fill='white', width=lw)
        dr.line([(d * s * .7, d * s * .3), (d * s * .3, d * s * .7)], fill='white', width=lw)
    im = im.resize((d, d), Image.LANCZOS)
    sh = Image.new('RGBA', (d + 40, d + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((20, 26, d + 20, d + 26), fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(8)); sh.alpha_composite(im, (20, 20)); return sh

def grid_slide(name, label, bad, good):
    im = Image.new('RGBA', (W, H), 'white')
    for r, pair in enumerate((bad, good)):
        for c, (p, ax, ay) in enumerate(pair):
            im.paste(cover(f'{IMG}/{p}.jpg', W // 2, H // 2, ax, ay), (c * W // 2, r * H // 2))
    for ok, cy in ((False, int(H * .236)), (True, int(H * .75))):
        ic = icon(ok); im.alpha_composite(ic, (W // 2 - ic.width // 2, cy - ic.height // 2))
    f = font(PLAY, 66, 'SemiBold'); tw = f.getlength(label)
    box = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    bd.rounded_rectangle((W / 2 - tw / 2 - 30, H * .497 - 52, W / 2 + tw / 2 + 30, H * .497 + 50), 16, fill=(245, 241, 235, 215))
    im.alpha_composite(box)
    ImageDraw.Draw(im).text((W / 2, H * .497), label, font=f, fill=(48, 42, 38), anchor='mm')
    im.convert('RGB').save(f'{OUT}/{name}.png')

def vs_slide(name, left, right, lt='Casual', rt='Classy'):
    BG = (233, 225, 211); im = Image.new('RGBA', (W, H), BG); d = ImageDraw.Draw(im)
    fb = font(POP700I, 78); fv = font(POP400, 34); y = int(H * .23)
    d.text((W * .25, y), lt, font=fb, fill=(15, 15, 15), anchor='mm')
    d.text((W * .5, y + 6), 'vs', font=fv, fill=(25, 25, 25), anchor='mm')
    d.text((W * .75, y), rt, font=fb, fill=(15, 15, 15), anchor='mm')
    pw, ph = 450, 900; top = int(H * .30)
    for cx, (p, ax, ay) in ((W * .25, left), (W * .75, right)):
        ph_im = cover(f'{IMG}/{p}.jpg', pw, ph, ax, ay).convert('RGBA')
        m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), 22, fill=255)
        im.paste(ph_im, (int(cx - pw / 2), top), m)
    d.line([(W / 2, top + 260), (W / 2, top + ph - 120)], fill=(120, 112, 100), width=3)
    im.convert('RGB').save(f'{OUT}/{name}.png')

def hook(name, lines, style):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    if style == 'broke':
        f = font(POP800, 88); draw_lines(im, lines, f, W / 2, H * .40, 110, stroke=6, shadow=(0, 4, 6, 140, 6))
    elif style == 'vs':
        f = font(POP800I, 118); fs = font(POP800I, 70)
        # Casual / VS / Classy with smaller VS
        draw_lines(im, [lines[0]], f, W / 2, H * .385, 120, stroke=7, shadow=(0, 4, 6, 120, 7))
        draw_lines(im, [lines[1]], fs, W / 2, H * .445, 80, stroke=6)
        draw_lines(im, [lines[2]], f, W / 2, H * .505, 120, stroke=7, shadow=(0, 4, 6, 120, 7))
    elif style == 'serif':
        f = font(PLAY, 94, 'Medium'); draw_lines(im, lines, f, W / 2, H * .5, 112, shadow=(2, 4, 7, 210, 4))
    im.save(f'{OUT}/{name}.png')

if __name__ == '__main__':
    # Short 1 - "Ladies Stop Dressing Like a Broke Girl" (Alussé 8AYL5mNmDnM, 5.1M)
    hook('h1', ['Ladies Stop Dressing', '😬Like a Broke Girl😬'], 'broke')
    grid_slide('a1', 'Avoid Neon Colors', [('neon_9', .5, .3), ('neon_33', .3, .3)], [('n2_13', .5, .3), ('n2_34', .45, .3)])
    grid_slide('a2', 'Avoid Logo Overload', [('logo_11', .5, .3), ('l2_5', .5, .4)], [('t2_28', .5, .3), ('t2_41', .5, .3)])
    grid_slide('a3', 'Avoid Ripped Jeans', [('r2_5', .5, .45), ('r2_8', .5, .55)], [('t2_14', .5, .35), ('t2_40', .5, .35)])
    # Short 2 - "Casual vs Classy" (Alussé E4ffxY2VVDE, 4.0M)
    hook('h2', ['Casual 🥂', 'VS', 'Classy ⚜️'], 'vs')
    vs_slide('b1', ('ch_6', .5, .4), ('cb_46', .5, .4))
    vs_slide('b2', ('ct_10', .5, .4), ('cs_12', .55, .4))
    vs_slide('b3', ('ct_14', .5, .4), ('cs_6', .5, .4))
    # Short 3 - "Ladies, why did you stop dressing like this?" (Alussé ODp-R6F-Cl4, 1.5M)
    hook('h3', ['Ladies, why did', 'you stop dressing', 'like this?😫'], 'serif')
    print('ok')
