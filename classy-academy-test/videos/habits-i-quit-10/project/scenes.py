# scenes.py - layers, scenes and the frame loop
import numpy as np, subprocess, sys, json, cv2, os
from PIL import Image
from engine import *

class Layer:
    tail = 0.45  # keep drawing a little past t1 so scene dissolves have something to show
    def live(self, t): return self.t0 <= t < self.t1 + self.tail

class Clip(Layer):
    """A footage layer. box=None -> full frame. appear: none | top (reveal from top, the panel move) | fade | grow"""
    def __init__(self, key, tin, t0, t1, box=None, mode='cover', crop=None, appear='none', adur=0.35, speed=1.0, focus=(0.5, 0.5), hold=None, radius=0, zoom=0.0, zfocus=(0.5, 0.5), fout=0.0):
        self.fout = fout   # fade the panel out over its last fout seconds (a point ends by dissolving into the caramel)
        self.key, self.tin, self.t0, self.t1 = key, tin, t0, t1; self.focus = focus; self.hold = hold; self.radius = radius; self._mask = None
        self.zoom, self.zfocus = zoom, zfocus  # slow push-in: scale grows from 1 to 1+zoom over the layer's life (keeps held frames alive)
        self.box = box or (0, 0, W, H); self.mode, self.crop = mode, crop
        self.appear, self.adur = appear, adur; self.r = None; self.speed = speed
    def live(self, t): return self.t0 <= t < (self.t1 if self.fout else self.t1 + self.tail)
    def draw(self, f, t):
        x, y, w, h = self.box
        fo = min(1.0, max(0.0, (self.t1 - t) / self.fout)) if self.fout else 1.0
        if fo <= 0: return
        if self.r is None:
            self.r = Reader(self.key, self.tin, w, h, self.mode, self.crop, dur=self.hold if self.hold else (self.t1 - self.t0) * self.speed + 1.5, focus=self.focus)
        img = self.r.get(int((t - self.t0) * FPS * self.speed)).astype(np.float32)
        if self.zoom:
            z = 1.0 + self.zoom * min(1.0, max(0.0, (t - self.t0) / max(0.1, self.t1 - self.t0)))
            ax, ay = self.zfocus[0] * w, self.zfocus[1] * h  # this point stays fixed while the image grows
            M = np.float32([[z, 0, ax * (1 - z)], [0, z, ay * (1 - z)]])
            img = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        p = 1.0 if self.appear == 'none' else ease((t - self.t0) / self.adur)
        if fo < 1:   # fading out: plain blend of the settled panel
            al = ease(fo) * (1.0 if self.appear == 'none' else min(1.0, p))
            if self.radius:
                if self._mask is None: self._mask = round_mask(w, h, self.radius)
                _paste_mask(f, img, x, y, self._mask * al)
            else: _paste(f, img, x, y, al)
            return
        if self.appear == 'top':
            hv = max(1, int(h * (0.55 + 0.45 * p)))  # grows down from its top edge while fading in
            sub = cv2.resize(img, (max(1, int(w * (0.55 + 0.45 * p))), hv)) if p < 1 else img
            sh, sw = sub.shape[:2]
            _paste(f, sub, x, y, p)
        elif self.appear == 'grow':
            s = 0.45 + 0.55 * p   # measured: the first panel of a scene grows from ~45% at the centre in ~0.9 s
            if p < 1:
                sub = cv2.resize(img, (int(w * s), int(h * s)))
                _paste(f, sub, x + (w - sub.shape[1]) // 2, y + (h - sub.shape[0]) // 2, p)
            else: _paste(f, img, x, y, 1.0)
        else:
            a = p if self.appear == 'fade' else 1.0
            if self.radius:
                if self._mask is None: self._mask = round_mask(w, h, self.radius)
                _paste_mask(f, img, x, y, self._mask * a)
            else:
                _paste(f, img, x, y, a)
    def close(self):
        if self.r: self.r.close(); self.r = None

def round_mask(w, h, r):
    from PIL import ImageDraw as _D
    m = Image.new('L', (w * 2, h * 2), 0); _D.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    return np.asarray(m.resize((w, h), Image.LANCZOS), np.float32)[..., None] / 255.0

def _paste_mask(f, img, x, y, m):
    h, w = img.shape[:2]
    fx0, fy0, fx1, fy1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if fx1 <= fx0 or fy1 <= fy0: return
    sl = (slice(fy0 - y, fy1 - y), slice(fx0 - x, fx1 - x))
    f[fy0:fy1, fx0:fx1] = f[fy0:fy1, fx0:fx1] * (1 - m[sl]) + img[sl] * m[sl]

def _paste(f, img, x, y, a):
    h, w = img.shape[:2]
    fx0, fy0, fx1, fy1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if fx1 <= fx0 or fy1 <= fy0: return
    src = img[fy0 - y:fy1 - y, fx0 - x:fx1 - x]
    if a >= 1: f[fy0:fy1, fx0:fx1] = src
    else: f[fy0:fy1, fx0:fx1] = f[fy0:fy1, fx0:fx1] * (1 - a) + src * a

class Text(Layer):
    """One line of text. wipe: left-to-right soft reveal over wdur (the channel's text move); fade-out at t1."""
    def __init__(self, txt, kind, size, col, cx, top, t0, t1, wdur=0.8, fout=0.4, max_w=None, tracking=0,
                 shadow=False, anchor='center', fade_in=False):
        self.spr = text_sprite(txt, kind, size, col, max_w, tracking, shadow)
        self.cx, self.top, self.t0, self.t1, self.wdur, self.fout = cx, top, t0, t1, wdur, fout
        self.anchor, self.fade_in = anchor, fade_in; self.tail = 0.0
    def size(self):
        s = self.spr[0] if isinstance(self.spr, tuple) else self.spr; return s.shape[1], s.shape[0]
    def draw(self, f, t):
        p = (t - self.t0) / self.wdur if self.wdur > 0 else 1
        op = 1.0
        if self.fout and t > self.t1 - self.fout: op = max(0.0, (self.t1 - t) / self.fout)
        if self.fade_in: op *= ease(p); p = 1.0
        blend_sprite(f, self.spr, self.cx, self.top, p=min(1, max(0, p)), opacity=op, anchor=self.anchor)

class MixedText(Text):
    """a quote line mixing serif and script words (the reference quote style), revealed left to right"""
    def __init__(self, segs, size, col, cx, top, t0, t1, wdur=0.9, fout=0.4, anchor='center', shadow=True):
        self.spr = mixed_sprite(segs, size, col, shadow=shadow)
        self.cx, self.top, self.t0, self.t1, self.wdur, self.fout = cx, top, t0, t1, wdur, fout
        self.anchor, self.fade_in = anchor, False; self.tail = 0.0

class HLine(Layer):
    """thin line drawn left to right (e.g. the waistline), dashed optional"""
    def __init__(self, x, y, w, t0, t1, col=None, thick=4, dur=0.6, dash=0):
        self.x, self.y, self.w, self.t0, self.t1, self.col, self.th, self.dur, self.dash = x, y, w, t0, t1, (WHITE if col is None else col), thick, dur, dash
        self.tail = 0.0
    def draw(self, f, t):
        p = ease((t - self.t0) / self.dur); n = int(self.w * p)
        if n <= 0: return
        seg = f[self.y:self.y + self.th, self.x:self.x + n]
        if self.dash:
            xs = (np.arange(n) // self.dash) % 2 == 0
            seg[:, xs] = self.col
        else: seg[:] = self.col

class Sprite(Layer):
    """a pre-made RGBA image (PIL), faded in"""
    def __init__(self, im, x, y, t0, t1, fin=0.35):
        a = np.asarray(im.convert('RGBA'), np.float32); self.spr = np.zeros_like(a); self.spr[..., :3] = a[..., :3]; self.spr[..., 3] = a[..., 3] / 255
        self.x, self.y, self.t0, self.t1, self.fin = x, y, t0, t1, fin; self.tail = 0.0
    def draw(self, f, t):
        blend_sprite(f, self.spr, self.x, self.y, opacity=ease((t - self.t0) / self.fin), anchor='left')

class Dim(Layer):
    def __init__(self, amount, t0, t1): self.a, self.t0, self.t1 = amount, t0, t1
    def draw(self, f, t): f *= (1 - self.a)

class Rect(Layer):
    """flat colour block (swatches / white side of a split)"""
    def __init__(self, col, box, t0, t1, appear='none', adur=0.35):
        self.col, self.box, self.t0, self.t1, self.appear, self.adur = col, box, t0, t1, appear, adur
    def draw(self, f, t):
        x, y, w, h = self.box; p = 1.0 if self.appear == 'none' else ease((t - self.t0) / self.adur)
        blk = np.empty((h, w, 3), np.float32); blk[:] = self.col
        if isinstance(self.col, np.ndarray) and self.col.ndim == 3: blk = self.col
        _paste(f, blk, x, y, p)

# ---- the channel's own logo: the user's uploaded file, used exactly as provided ----
LOGO_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'user_logo.jpg')
LOGO_CORNER = 140   # px square in the corner (the file is square; proportions kept)
_ul = {}
def user_logo(width):
    """Load the uploaded logo unchanged: no recolouring, no opacity change; only a proportional resize."""
    if width in _ul: return _ul[width]
    if not os.path.exists(LOGO_PATH): _ul[width] = None; return None
    im = Image.open(LOGO_PATH)
    im = im.convert('RGBA') if ('A' in im.getbands() or im.mode == 'P') else im.convert('RGB').convert('RGBA')
    h = round(width * im.height / im.width)
    a = np.asarray(im.resize((width, h), Image.LANCZOS), np.float32)
    spr = np.zeros_like(a); spr[..., :3] = a[..., :3]; spr[..., 3] = a[..., 3] / 255.0
    _ul[width] = spr; return spr

LOGO_KEYED = os.path.join(os.path.dirname(LOGO_PATH), 'user_logo_keyed.png')
_cl = {}
def corner_logo(width):
    """The corner mark: the user's logo with only its black background removed (user_logo_keyed.png), plus a faint shadow sprite."""
    if width in _cl: return _cl[width]
    if not os.path.exists(LOGO_KEYED): _cl[width] = None; return None
    from PIL import ImageFilter
    im = Image.open(LOGO_KEYED).convert('RGBA'); h = round(width * im.height / im.width)
    im = im.resize((width, h), Image.LANCZOS)
    mk = np.asarray(im, np.float32).copy(); mk[..., 3] /= 255.0
    pad = 12; sa = Image.new('L', (width + 2 * pad, h + 2 * pad), 0); sa.paste(im.getchannel('A'), (pad, pad))
    sa = np.asarray(sa.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255.0 * 0.45
    sh = np.zeros((h + 2 * pad, width + 2 * pad, 4), np.float32); sh[..., 3] = sa
    _cl[width] = (sh, mk); return _cl[width]

class UserLogo(Layer):
    """Centred logo for the black intro / outro cards; fades with the card only."""
    def __init__(self, t0, t1, width=460, fin=0.6, fout=0.6):
        self.t0, self.t1, self.w, self.fin, self.fout = t0, t1, width, fin, fout; self.tail = 0
    def draw(self, f, t):
        spr = user_logo(self.w)
        if spr is None: return
        op = ease((t - self.t0) / self.fin) if self.fin else 1.0
        if self.fout and t > self.t1 - self.fout: op *= max(0.0, (self.t1 - t) / self.fout)
        blend_sprite(f, spr, W / 2, H / 2 - spr.shape[0] / 2, opacity=op)

class Logo(Layer):
    def __init__(self, t0, t1, kind='white', size=118, pos=(44, 34), opacity=0.82, fade=0.0):
        self.t0, self.t1, self.kind, self.size, self.pos, self.op, self.fade = t0, t1, kind, size, pos, opacity, fade
    def draw(self, f, t):
        spr = logo(self.kind, self.size); op = self.op
        if self.fade: op *= ease((t - self.t0) / self.fade)
        blend_sprite(f, spr, self.pos[0], self.pos[1], opacity=op, anchor='left')

class Scene:
    def __init__(self, t0, t1, bg, layers, logo=True, trans='cut', tdur=0.3, out_white=0.0, name=''):
        self.t0, self.t1, self.bg, self.layers = t0, t1, bg, layers
        self.logo, self.trans, self.tdur, self.out_white, self.name = logo, trans, tdur, out_white, name
    def render(self, t):
        if self.bg == 'caramel': f = caramel_bg(t)
        elif self.bg == 'white': f = flat_bg(WHITE, grain=False)
        elif self.bg == 'cream': f = flat_bg(CREAM)
        elif self.bg == 'taupe': f = flat_bg(TAUPE)
        elif self.bg == 'choc': f = flat_bg(CHOC)
        elif self.bg == 'black': f = np.zeros((H, W, 3), np.float32)
        else: f = np.zeros((H, W, 3), np.float32)
        for L in self.layers:
            if L.live(t): L.draw(f, t)
        if self.logo:
            ul = corner_logo(LOGO_CORNER)
            if ul is not None:
                sh, mk = ul
                blend_sprite(f, sh, 40 - 12 + 2, 32 - 12 + 3, opacity=1.0, anchor='left')   # very soft shadow so the light mark reads on bright footage
                blend_sprite(f, mk, 40, 32, opacity=1.0, anchor='left')
        return f
    def close(self):
        for L in self.layers:
            if hasattr(L, 'close'): L.close()

def render(scenes, n0, n1, out, preview_every=None):
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                            '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    closed = set()
    for n in range(n0, n1):
        t = n / FPS
        i = max(k for k, s in enumerate(scenes) if s.t0 <= t + 1e-6) if t >= scenes[0].t0 else 0
        s = scenes[i]
        f = s.render(t)
        if s.trans == 'dissolve' and i > 0 and t < s.t0 + s.tdur:
            a = ease((t - s.t0) / s.tdur); g = scenes[i - 1].render(t); f = g * (1 - a) + f * a
        if s.out_white and t > s.t1 - s.out_white:
            a = ease((t - (s.t1 - s.out_white)) / s.out_white); f = f * (1 - a) + 255 * a
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
        for k in range(0, i - 1):
            if k not in closed: scenes[k].close(); closed.add(k)
        if n % 300 == 0: print(f'{out}: frame {n}/{n1}', flush=True)
    enc.stdin.close(); enc.wait()
    for s in scenes: s.close()
