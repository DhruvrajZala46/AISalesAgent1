"""nmake.py -> T1.jpg T2.jpg T3.jpg (1280x720), the three niche-proven thumbnail types, from real photos of
Robin LaMonte (@robinlamonte, her own Instagram reel covers). No AI: crop, Lanczos resize, light grade, a background
cut-out mask (rembg, masking only) for T3, and words.
T1 = dark panel + big portrait + bold white condensed caps (Ana Vogue 320x, Madre 298x)
T2 = full-bleed warm Christmas room + elegant serif words (Return to Elegance 4.52x, Ana Vogue holiday 2.54x)
T3 = soft taupe card + cut-out woman + thin tall dark condensed words (Lucrative Elegance 202-347x)"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

S = '/tmp/claude-0/-home-user-AISalesAgent1/0a7f1772-69b5-51de-8eba-81f1bf68cefb/scratchpad'
F = f'{S}/xthumb/fonts'
SRC = f'{S}/nthumb/src'
B = f'{S}/nthumb/build'
W, H = 1280, 720


def font(name, size, wght=None):
    f = ImageFont.truetype(f'{F}/{name}', size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def grade(im, warm=1.0, con=1.06, sat=1.06, bri=1.0, sharp=70):
    if sharp: im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=sharp, threshold=2))
    im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bri)
    a = np.asarray(im).astype(np.float32)
    a[..., 0] *= 1 + 0.035 * warm; a[..., 2] *= 1 - 0.045 * warm
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def fit(word, fname, width, wght=None, track=0):
    """largest size whose drawn width <= width"""
    lo, hi = 20, 600
    while lo < hi:
        m = (lo + hi + 1) // 2
        if tw(word, font(fname, m, wght), track) <= width: lo = m
        else: hi = m - 1
    return lo


def tw(word, f, track=0):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    if not track: b = d.textbbox((0, 0), word, font=f); return b[2] - b[0]
    return sum(d.textlength(c, font=f) for c in word) + track * (len(word) - 1)


def draw_line(canvas, word, f, x, y, fill, shadow=None, track=0, align='left', width=None):
    """draws `word` with its cap top at y; returns the cap height"""
    d = ImageDraw.Draw(canvas)
    b = d.textbbox((0, 0), word, font=f)
    w = tw(word, f, track); h = b[3] - b[1]
    if align == 'center': x = x + (width - w) // 2
    if shadow:
        sh = Image.new('RGBA', canvas.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        _put(ds, word, f, x + shadow[0], y - b[1] + shadow[1], shadow[2], track)
        sh = sh.filter(ImageFilter.GaussianBlur(shadow[3]))
        canvas.alpha_composite(sh)
        d = ImageDraw.Draw(canvas)
    _put(d, word, f, x, y - b[1], fill, track)
    return h


def _put(d, word, f, x, y, fill, track):
    if not track: d.text((x, y), word, font=f, fill=fill); return
    for c in word:
        d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + track


# ---------- T1: dark panel + big portrait (Ana Vogue "RICH WOMAN STYLE SECRETS" 320x) ----------
def t1(mirror=False):
    im = Image.open(f'{SRC}/rl/Dfrn1gjhBLx.jpg').convert('RGB')        # 1218x2160, face (521,689,399,484)
    ph = im.crop((1, 540, 1217, 1692)).resize((760, 720), Image.LANCZOS)  # face ~300 px tall
    ph = grade(ph, warm=1.0, con=1.05, sat=1.04, bri=1.02)
    c = Image.new('RGBA', (W, H), (12, 10, 9, 255))
    # photo on the right, its left edge fading into the black panel
    m = np.ones((H, 760), np.float32)
    ramp = 170
    m[:, :ramp] = np.linspace(0, 1, ramp)[None, :] ** 1.3
    c.paste(ph, (W - 760, 0), Image.fromarray((m * 255).astype(np.uint8)))
    # words: OLD / MONEY / TRADITIONS stacked (Ana Vogue), white, last word gold
    x0, x1 = 40, 590
    lines = [('OLD', (255, 255, 255, 255)), ('MONEY', (255, 255, 255, 255)), ('TRADITIONS', (232, 196, 122, 255))]
    s = fit('TRADITIONS', 'Anton-Regular.ttf', x1 - x0)
    f = font('Anton-Regular.ttf', s)
    d = ImageDraw.Draw(c)
    cap = d.textbbox((0, 0), 'OLD', font=f); ch = cap[3] - cap[1]
    gap = int(ch * 0.22)
    y = (H - (3 * ch + 2 * gap)) // 2
    sh = (4, 7, (0, 0, 0, 200), 6)
    for i, (w, col) in enumerate(lines):
        draw_line(c, w, f, x0, y + i * (ch + gap), col, sh, align='center', width=x1 - x0)
    return c.convert('RGB')


# ---------- T2: warm Christmas room, full bleed (Return to Elegance / Ana Vogue holiday) ----------
def t2():
    im = Image.open(f'{SRC}/rl/DfPSE5wRbE0.jpg').convert('RGB')        # 1218x2160, face (213,398,173,249)
    im = im.transpose(Image.FLIP_LEFT_RIGHT)                             # she stands on the right, the tree on the left
    ph = im.crop((0, 300, 1218, 300 + 685)).resize((W, H), Image.LANCZOS)
    ph = grade(ph, warm=1.2, con=1.08, sat=1.08, bri=0.98)
    yy, xx = np.mgrid[0:H, 0:W]
    t = np.clip((1 - xx / W - 0.40) / 0.60, 0, 1) ** 1.1                # from the left edge to ~60% across
    bl = np.asarray(ph.filter(ImageFilter.GaussianBlur(7))).astype(np.float32)
    a = np.asarray(ph).astype(np.float32)
    tb = np.clip(t * 1.6, 0, 1)[..., None]
    a = a * (1 - tb) + bl * tb                                          # soft focus behind the words (like a wide aperture)
    a *= (1 - 0.66 * t)[..., None]
    c = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert('RGBA')
    x0, x1 = 52, 650
    top, big = 'QUIET', 'LUXURY'
    fb = font('PlayfairDisplay[wght].ttf', fit(big, 'PlayfairDisplay[wght].ttf', x1 - x0, 800), 800)
    trk = 10
    ft = font('PlayfairDisplay[wght].ttf', fit(top, 'PlayfairDisplay[wght].ttf', tw(big, fb), 600, trk), 600)
    d = ImageDraw.Draw(c)
    hb = d.textbbox((0, 0), big, font=fb); hb = hb[3] - hb[1]
    ht = d.textbbox((0, 0), top, font=ft); ht = ht[3] - ht[1]
    gap = 26
    y = (H - (ht + gap + hb)) // 2 - 10
    # a wide, soft dark glow behind the words so they read over the lit tree
    glow = Image.new('RGBA', c.size, (0, 0, 0, 0))
    draw_line(glow, top, ft, x0, y, (0, 0, 0, 150), track=trk)
    draw_line(glow, big, fb, x0, y + ht + gap, (0, 0, 0, 150))
    glow = glow.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(26))
    c.alpha_composite(glow)
    sh = (3, 6, (0, 0, 0, 210), 7)
    draw_line(c, top, ft, x0, y, (236, 200, 128, 255), sh, track=trk)
    draw_line(c, big, fb, x0, y + ht + gap, (255, 255, 255, 255), sh)
    return c.convert('RGB')


# ---------- T3: taupe card + cut-out (Lucrative Elegance) ----------
def t3():
    bg = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W * 0.62) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    base = np.array([186, 173, 161], np.float32); edge = np.array([168, 155, 143], np.float32)
    k = np.clip(r / 0.75, 0, 1)[..., None]
    bg = base * (1 - k) + edge * k
    c = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
    cut = Image.open(f'{B}/cut_w2_15.png').convert('RGBA')               # 1217x2160, face (651,414,164,235)
    reg = cut.crop((330, 300, 1150, 950))                                # head to chest
    s = 760 / reg.height
    reg = reg.resize((round(reg.width * s), 760), Image.LANCZOS)
    rgb = grade(reg.convert('RGB'), warm=0.6, con=1.05, sat=1.03, bri=1.03)
    reg = Image.merge('RGBA', (*rgb.split(), reg.split()[3]))
    # soft contact shadow
    shadow = Image.new('RGBA', c.size, (0, 0, 0, 0))
    al = reg.split()[3].point(lambda v: int(v * 0.35))
    px = W - reg.width + 70; py = 8
    shadow.paste((60, 45, 35, 255), (px + 14, py + 8), al)
    c.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14)))
    c.alpha_composite(reg, (px, py))
    x0, x1 = 44, 570
    col = (56, 50, 46, 255)
    d = ImageDraw.Draw(c)
    f1 = font('Oswald[wght].ttf', fit('HIGH-CLASS', 'Oswald[wght].ttf', x1 - x0, 380), 380)
    f2 = font('Oswald[wght].ttf', fit('HOLIDAYS', 'Oswald[wght].ttf', x1 - x0, 380), 380)
    h1 = d.textbbox((0, 0), 'HIGH', font=f1); h1 = h1[3] - h1[1]
    h2 = d.textbbox((0, 0), 'HOLIDAYS', font=f2); h2 = h2[3] - h2[1]
    gap = int(h1 * 0.24)
    y = (H - (h1 + gap + h2)) // 2
    draw_line(c, 'HIGH-CLASS', f1, x0, y, col)
    draw_line(c, 'HOLIDAYS', f2, x0, y + h1 + gap, col)
    return c.convert('RGB')


if __name__ == '__main__':
    for n, fn in (('T1', t1), ('T2', t2), ('T3', t3)):
        fn().save(f'{B}/{n}.jpg', quality=93); print(n)
