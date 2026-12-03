# lib.py - layouts measured on the channel's own videos (et4/qc: grid.jpg, grid2.jpg, quotes.jpg, anim1-4.jpg)
# All boxes in 1920x1080.
#   single clip on caramel : centred, full height, ~700 wide            (B 0:47 = 612-1308, D 1:41 = 600-1320)
#   two clips on caramel   : centred pair, full height, 606 wide each    (D 1:46 = 378-984, 984-1592)
#   three clips            : full-bleed thirds, full height              (A 0:52, B 2:32)
#   colour dots            : 3 dots, r=44, stacked at the clip's top-right (D 1:41: x 1216, y 104/220/340)
#   quote split            : inset clip left (60,44,556,988), quote centred in the rest (A 2:09)
#   quote alone            : serif + script words mixed in one line, centred (A 1:01 "True elegance whispers")
#   white card             : black script (Great Vibes), centred, written left to right (A 0:44, B 0:36)
# Motion (10 fps strips): panels unfold from their top-left corner in ~0.4 s; the first clip of a scene grows from
# ~45% at the centre; a point ends by dissolving into caramel (0.8 s) then caramel to white (0.5 s), white holds
# ~0.7 s, then the card text writes on (~1.2 s); card text fades (0.5 s) and the next scene cuts in.
import json, re, os, sys, difflib
sys.path.insert(0, os.path.dirname(__file__))
from scenes import *
from PIL import Image, ImageDraw as _ID

ROOTD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = {b['k']: b for b in json.load(open(ROOTD + '/beats.json'))['beats']}
DUR = json.load(open(ROOTD + '/beats.json'))['duration']
WORDS = json.load(open(ROOTD + '/words.json'))
def S(k): return B[k]['s']
def E(k): return B[k]['e']
def Wd(k, word, n=1):
    """time a word starts inside beat k (n-th occurrence)"""
    c = 0
    for w in WORDS:
        ww = re.sub(r'[^a-z0-9]', '', w['w'].lower())
        if S(k) - 0.35 <= w['s'] <= E(k) + 0.2 and (ww == word or (len(word) >= 3 and ww.startswith(word)) or (len(word) > 4 and difflib.SequenceMatcher(None, ww, word).ratio() > 0.78)):
            c += 1
            if c == n: return w['s']
    raise KeyError(f'{word} not in {k}')

def V(k): return 'm_' + k
ONE = (610, 0, 700, 1080)
TWO = [(354, 0, 606, 1080), (960, 0, 606, 1080)]
THREE = [(0, 0, 640, 1080), (640, 0, 640, 1080), (1280, 0, 640, 1080)]
INSET = (60, 44, 556, 988)
INSET_R = (1304, 44, 556, 988)

USED = {}          # clip key -> list of (in, out) source seconds actually used; checked so no source second repeats

def C(spec, box, t0, t1, appear='top', **kw):
    """spec: (key, tin) or (key, tin, speed)"""
    k, tin = spec[0], spec[1]; sp = spec[2] if len(spec) > 2 else 1.0
    return Clip(V(k), tin, t0, t1, box, 'cover', kw.pop('crop', None), appear, speed=sp, **kw)

def one(spec, t0, t1, name, bg='caramel', dots=None, trans='cut', grow=True, out_white=0.0, extra=()):
    L = [C(spec, ONE, t0, t1, 'grow' if grow else 'none', adur=0.5)]
    if dots: L += dot_stack(dots, t0 + 0.6, t1)
    return Scene(t0, t1, bg, L + list(extra), trans=trans, out_white=out_white, name=name)

def two(specs, ts, t0, t1, name, bg='caramel', trans='cut', out_white=0.0, extra=()):
    ts = [min(ts[0], t0 + 0.05)] + list(ts[1:])
    L = [C(sp, b, t, t1, 'top') for sp, b, t in zip(specs, TWO, ts)]
    return Scene(t0, t1, bg, L + list(extra), trans=trans, out_white=out_white, name=name)

def three(specs, ts, t0, t1, name, bg='caramel', trans='cut', out_white=0.0, extra=()):
    ts = [min(ts[0], t0 + 0.05)] + list(ts[1:])
    L = [C(sp, b, t, t1, 'top') for sp, b, t in zip(specs, THREE, ts)]
    L += [Rect(hx('F3EDE6'), (639, 0, 2, H), ts[1], t1), Rect(hx('F3EDE6'), (1279, 0, 2, H), ts[2], t1)]
    return Scene(t0, t1, bg, L + list(extra), trans=trans, out_white=out_white, name=name)

def full(spec, t0, t1, name, trans='dissolve', tdur=0.4, extra=(), out_white=0.0, logo=True):
    return Scene(t0, t1, None, [C(spec, None, t0, t1, 'none')] + list(extra), trans=trans, tdur=tdur, out_white=out_white, logo=logo, name=name)

def dot(hexcol, r=44):
    im = Image.new('RGBA', (4 * r, 4 * r), (0, 0, 0, 0)); d = _ID.Draw(im)
    d.ellipse((2, 2, 4 * r - 2, 4 * r - 2), fill=tuple(int(v) for v in hx(hexcol)) + (255,))
    return im.resize((2 * r, 2 * r), Image.LANCZOS)

def dot_stack(cols, t, t1, x=1172, ys=(60, 176, 292)):
    return [Sprite(dot(c), x, y, t + 0.15 * i, t1, fin=0.3) for i, (c, y) in enumerate(zip(cols, ys))]

def quote_lines(lines, t1, cx=960, cy=540, size=58, col=None, gap=1.35):
    """lines: [ ( [(text, 'serif'|'script'), ...], t_in ) ]  -> MixedText layers centred on (cx, cy)"""
    col = WHITE if col is None else col
    L = []; lh = size * gap; top = cy - lh * len(lines) / 2 - size * 0.55
    for i, (segs, tin) in enumerate(lines):
        L.append(MixedText(segs, size, col, cx, top + i * lh, tin, t1, wdur=0.9, fout=0.35))
    return L

def quote(lines, t0, t1, name, spec=None, side='left', trans='cut', out_white=0.0, size=58):
    """caramel quote; with spec: an inset clip on one side and the quote centred in the rest (A 2:09)"""
    L = []
    if spec:
        box = INSET if side == 'left' else INSET_R
        L.append(C(spec, box, t0, t1, 'fade', adur=0.4))
        cx = (box[0] + box[2] + 1920) / 2 if side == 'left' else box[0] / 2
        L += quote_lines(lines, t1, cx=cx, size=size)
    else:
        L += quote_lines(lines, t1, size=size)
    return Scene(t0, t1, 'caramel', L, trans=trans, out_white=out_white, name=name)

def card(text, t0, t1, name, write_at=None, size=104):
    """white card: black Great Vibes written left to right (~1.2 s), held, faded out 0.45 s"""
    T = Text(text, 'card', size, INK, W / 2, 0, write_at if write_at else t0 + 0.7, t1, wdur=1.2, fout=0.45, max_w=1600)
    w, h = T.size(); T.top = H / 2 - h / 2 - 6
    return Scene(t0, t1, 'white', [T], logo=False, trans='cut', name=name)

def title_over(spec, t0, t1, top, main, name, t_main=None):
    """the title card over a full-screen clip (B 0:18): small serif top line + white script title, soft shadow"""
    T1 = Text(top, 'serif', 40, WHITE, W / 2, 400, t0 + 0.3, t1, wdur=0.4, fout=0.4, shadow=True, fade_in=True)
    T2 = Text(main, 'script', 92, WHITE, W / 2, 452, t_main or t0 + 0.6, t1, wdur=0.9, fout=0.4, shadow=True, max_w=1500)
    return Scene(t0, t1, None, [C(spec, None, t0, t1, 'none'), Dim(0.18, t0, t1), T1, T2], trans='dissolve', tdur=0.4, name=name)


# ---- layouts measured on "7 Things Elegant Ladies Never Do in Public" (hq10/qc/E_full.jpg, E_anim1-4.jpg) ----
# rounded inset on the left + quote on the right (0:56, 2:19): inset ~ (31,54)-(699,1022) in 1920 px, corners ~48 px;
# the inset changes clip by a 0.6 s dissolve (0:58.6-0:59.2); the quote writes on line by line.
RINSET = (40, 54, 640, 972)
# five cards in a row (1:41): x 38 + 373 i, y 227, 350 x 626; each fades in ~0.4 s, ~0.6 s apart, left to right.
FIVE = [(38 + 373 * i, 227, 350, 626) for i in range(5)]
# white split (4:20): a full-height clip on the left, cream on the right, the quote in black serif + script.
WLEFT = (0, 0, 660, 1080)

def rinset(specs, cuts, lines, t0, t1, name, fout=0.0, size=66):
    """specs: clips shown one after another in the rounded inset (dissolve 0.6 s at each time in cuts)"""
    L = []; bounds = [t0] + list(cuts) + [t1]
    for i, sp in enumerate(specs):
        a, b = bounds[i], bounds[i + 1]
        L.append(C(sp, RINSET, a - (0.3 if i else 0), b + (0.3 if i < len(specs) - 1 else 0), 'fade', adur=0.6 if i else 0.4, radius=48,
                   fout=(0.6 if i < len(specs) - 1 else fout)))
    cx = (RINSET[0] + RINSET[2] + 1920) / 2
    L += quote_lines(lines, t1, cx=cx, size=size)
    return Scene(t0, t1, 'caramel', L, name=name)

def five(specs, ts, t0, t1, name, fout=0.0):
    L = [C(sp, b, t, t1, 'fade', adur=0.45, fout=fout) for sp, b, t in zip(specs, FIVE, ts)]
    return Scene(t0, t1, 'caramel', L, name=name)

def wsplit(spec, lines, t0, t1, name, size=58):
    L = [C(spec, WLEFT, t0, t1, 'none')]
    col = hx('111111'); lh = size * 1.45; cx = (WLEFT[2] + 1920) / 2; top = 540 - lh * len(lines) / 2 - size * 0.55
    for i, (segs, tin) in enumerate(lines):
        L.append(MixedText(segs, size, col, cx, top + i * lh, tin, t1, wdur=0.9, fout=0.35, shadow=False))
    return Scene(t0, t1, 'cream', L, name=name)

def today_card(t0, t1, name='in_today'):
    T = Text("In Today's Video...", 'card', 120, INK, W / 2, 0, t0 + 0.25, t1, wdur=1.2, fout=0.45, max_w=1600)
    w, h = T.size(); T.top = H / 2 - h / 2 - 6
    return Scene(t0, t1, 'cream', [T], logo=False, trans='cut', name=name)
