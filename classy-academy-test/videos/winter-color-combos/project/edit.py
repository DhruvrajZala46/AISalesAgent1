# edit.py - the edit: every scene timed to the voice (beats.json / words.json)
import json, re, os, sys, difflib
sys.path.insert(0, os.path.dirname(__file__))
from scenes import *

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
        ww = re.sub(r'[^a-z]', '', w['w'].lower())
        if S(k) - 0.35 <= w['s'] <= E(k) + 0.2 and (ww == word or (len(word) >= 3 and ww.startswith(word)) or (len(word) > 4 and difflib.SequenceMatcher(None, ww, word).ratio() > 0.78)):
            c += 1
            if c == n: return w['s']
    raise KeyError(f'{word} not in {k}')

M = lambda m, s=0: m * 60 + s  # source timecode helper

# ---------------- layout helpers ----------------
FULL = None
def full(key, tin, t0, t1, mode='cover', focus=(0.5, 0.5), crop=None, appear='none', **kw):
    return Clip(key, tin, t0, t1, None, mode, crop, appear, focus=focus, **kw)

PANEL3 = [(140, 110, 520, 860), (700, 110, 520, 860), (1260, 110, 520, 860)]
PANEL2 = [(250, 110, 690, 860), (980, 110, 690, 860)]

def card(n, title, t0, t1):
    """White number card; black script writes on left to right (~1.2 s), fades out 0.4 s."""
    txt = f'{n}. {title}'
    T = Text(txt, 'script', 112, INK, W / 2, 0, t0 + 0.30, t1, wdur=1.25, fout=0.4, max_w=1500)
    w, h = T.size(); T.top = H / 2 - h / 2 - 8
    return Scene(t0, t1, 'white', [T], logo=False, trans='cut', name=f'card{n}')

def quote_lines(lines, cx, ytop, col, gap=18, wdur=0.55, t1=None):
    """lines: [(text, kind, size, t_in)] stacked, centred on cx"""
    out = []; y = ytop
    for txt, kind, size, tin in lines:
        T = Text(txt, kind, size, col, cx, y, tin, t1, wdur=wdur, fout=0.0, max_w=1050)
        out.append(T); y += T.size()[1] * (0.62 if kind == 'serif' else 0.7) + gap
    tot = y - ytop
    return out, tot

def centred_quote(lines, cx, cy, col, t1):
    tmp, tot = quote_lines(lines, cx, 0, col, t1=t1)
    Ls, _ = quote_lines(lines, cx, cy - tot / 2 - 20, col, t1=t1)
    return Ls

def split(clips, side_bg, lines, t0, t1, trans='dissolve', out_white=0.0, name='split'):
    """Clip on the left third, caramel (or white) on the right two-thirds with the principle line."""
    layers = list(clips)
    col = WHITE if side_bg == 'caramel' else INK
    layers += centred_quote(lines, 640 + 640, H / 2, col, t1)
    return Scene(t0, t1, side_bg, layers, logo=True, trans=trans, out_white=out_white, name=name)

def L(key, tin, t0, t1, i=0, n=1, appear='none', focus=(0.5, 0.5), crop=None, **kw):
    """left-third clip"""
    return Clip(key, tin, t0, t1, (0, 0, 640, 1080), 'cover', crop, appear, focus=focus, **kw)

def framed(key, tin, t0, t1, ratio=4 / 3, appear='none', crop=None, focus=(0.5, 0.5), h=780, **kw):
    w = int(h * ratio); return Clip(key, tin, t0, t1, ((W - w) // 2, (H - h) // 2 + 10, w, h), 'cover', crop, appear, focus=focus, **kw)

def white_quote(lines, t0, t1, trans='cut', out_white=0.0):
    Ls = centred_quote(lines, W / 2, H / 2, INK, t1)
    return Scene(t0, t1, 'white', Ls, logo=False, trans=trans, out_white=out_white, name='wquote')

def swatch(col, label, box, t0, t1):
    x, y, w, h = box
    tex = np.empty((h, w, 3), np.float32); tex[:] = col
    tex += np.random.default_rng(int(col.sum())).normal(0, 3.0, (h, w, 1)).astype(np.float32)
    lab_col = INK if col.mean() > 150 else WHITE
    R = Rect(tex, box, t0, t1, appear='none')
    T = Text(label, 'caps', 46, lab_col, x + w / 2, y + h / 2 - 40, t0 + 0.15, t1, wdur=0.6, fout=0, tracking=9)
    return [R, T]

CH, AR, HW, HP, SP, BC, SS, RW, OE, CN = ('charade_fhd', 'Aristocr1940', 'HowtoBeW1949', 'HabitPat1954', 'SpeechPl1949',
                                          'BodyCare1948', 'story_of_shoes_2', 'royal-wedding-1951', 'OfficeEt1950', 'Careofth1951')
FB = 'fitblur'
FH, HB, GO, DF = 'FashionH1940', 'HarpersBazaa', 'Girlonth1940', 'Designfo1956'


# ---------------- 2027 video: extra layouts (all measured/derived from the reference videos) ----------------
from PIL import ImageDraw as _ID
GOLD = hx('C5A789'); GREY = hx('8A8580')
def V(key): return 'm_' + key
def FS(key, tin, t0, t1, **kw): return Clip(V(key), tin, t0, t1, None, FB, **kw)
def PN(key, tin, t0, t1, box, **kw): return Clip(V(key), tin, t0, t1, box, 'cover', kw.pop('crop', None), 'top', **kw)
def FRm(key, tin, t0, t1, h=900, **kw): return framed(V(key), tin, t0, t1, ratio=9 / 16, h=h, **kw)
P4 = [(110, 150, 400, 700), (560, 150, 400, 700), (1010, 150, 400, 700), (1460, 150, 400, 700)]

def rsplit(key, tin, t0, t1, lines, side='caramel', name='rsplit', trans='dissolve', out_white=0.0, **kw):
    """newer reference layout (7 Things Never Do in Public 0:49): rounded-corner clip on the left, the line on the right"""
    c = Clip(V(key), tin, t0, t1, (150, 120, 480, 840), 'cover', kw.pop('crop', None), 'fade', radius=34, **kw)
    col = WHITE if side == 'caramel' else INK
    return Scene(t0, t1, side, [c] + centred_quote(lines, 1250, H / 2, col, t1), trans=trans, out_white=out_white, name=name)

def compare(L, R, labL, labR, t0, t1, tR, name='compare', top=None, lines=None, trans='dissolve'):
    """white comparison screen (reference: Look Expensive 0:40 '$40' split): two clips, a label under each"""
    (kL, inL, kwL), (kR, inR, kwR) = L, R
    h, w = 760, 428; y = 120 if not top else 150
    xs = (430, 1062)
    layers = [Clip(V(kL), inL, t0, t1, (xs[0], y, w, h), 'cover', kwL.pop('crop', None), 'fade', **kwL),
              Clip(V(kR), inR, tR, t1, (xs[1], y, w, h), 'cover', kwR.pop('crop', None), 'fade', **kwR)]
    layers += [Text(labL, 'serif', 46, INK, xs[0] + w / 2, y + h + 14, t0 + 0.2, t1, wdur=0.5, fout=0),
               Text(labR, 'script', 66, INK, xs[1] + w / 2, y + h + 4, tR + 0.2, t1, wdur=0.6, fout=0)]
    if top: layers.append(Text(top, 'caps', 40, INK, W / 2, 50, t0 + 0.1, t1, wdur=0.6, fout=0, tracking=10))
    for ln in (lines or []):   # (side, frac_y, t, dashed, label)
        side, fy, tl, dash, lab = ln; x0 = xs[0] if side == 'L' else xs[1]
        col = GREY if dash else GOLD
        layers.append(HLine(x0 - 30, int(y + h * fy), w + 60, tl, t1, col=col, thick=5, dash=18 if dash else 0))
        if lab: layers.append(Text(lab, 'caps', 30, col, x0 + w + 40, int(y + h * fy) - 22, tl + 0.3, t1, wdur=0.4, fout=0, tracking=6, anchor='left'))
    return Scene(t0, t1, 'white', layers, logo=False, trans=trans, name=name)

def colour_pairs(pairs, times, t0, t1, name='pairs'):
    """cream screen: each colour pair = two touching squares + its name in spaced capitals, one per spoken pair"""
    L = []; n = len(pairs); cw = 150; gap = 70; tot = n * 2 * cw + (n - 1) * gap; x0 = (W - tot) // 2
    for i, ((c1, c2, lab), tt) in enumerate(zip(pairs, times)):
        x = x0 + i * (2 * cw + gap)
        for j, c in enumerate((c1, c2)):
            L.append(Rect(hx(c), (x + j * cw, 300, cw, 380), tt - 0.1, t1, appear='fade'))
        L.append(Text(lab, 'caps', 30, INK, x + cw, 715, tt + 0.1, t1, wdur=0.5, fout=0, tracking=5))
    return Scene(t0, t1, 'cream', L, trans='dissolve', name=name)

def circles(items, t0, t1, name='temp'):
    """white screen: colour circles side by side (items: [(hex, label, t)]), touching in pairs"""
    L = []; r = 150
    n = len(items); xs = [W / 2 + (i - (n - 1) / 2) * (2 * r - 10) for i in range(n)]
    for (c, lab, tt), cx in zip(items, xs):
        im = Image.new('RGBA', (2 * r * 2, 2 * r * 2), (0, 0, 0, 0)); d = _ID.Draw(im)
        d.ellipse((4, 4, 4 * r - 4, 4 * r - 4), fill=tuple(int(v) for v in hx(c)) + (255,), outline=(205, 200, 192, 255), width=4)
        im = im.resize((2 * r, 2 * r), Image.LANCZOS)
        L.append(Sprite(im, int(cx - r), 330, tt - 0.1, t1))
        L.append(Text(lab, 'caps', 30, INK, cx, 680, tt + 0.1, t1, wdur=0.5, fout=0, tracking=6))
    return Scene(t0, t1, 'white', L, logo=False, trans='dissolve', name=name)

def swap_card(pairs, t0, t1, name='swap'):
    """white card: the nervous phrase in grey serif, struck through, then the elegant one in script"""
    L = []; y = 250
    for (old, new, t_old, t_new) in pairs:
        T = Text(old, 'serif', 50, GREY, W / 2, y, t_old, t1, wdur=0.5, fout=0); w, h = T.size(); L.append(T)
        L.append(HLine(int(W / 2 - w / 2 + 10), y + int(h * 0.52), w - 20, t_old + 0.6, t1, col=GREY, thick=3, dur=0.4))
        L.append(Text(new, 'script', 92, INK, W / 2, y + 70, t_new, t1, wdur=0.8, fout=0))
        y += 330
    return Scene(t0, t1, 'white', L, logo=False, trans='dissolve', name=name)
# ---------------- "8 Winter Color Combos That Instantly Make You Look Expensive" ----------------
# No blurred sidebars: every single vertical clip sits in a rounded frame on caramel/white, or in a full-bleed grid.
import subprocess as _sp
_DUR = {}
def dur(k):
    if k not in _DUR:
        _DUR[k] = float(_sp.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{SRC}/{V(k)}.mp4'], capture_output=True, text=True).stdout or 0)
    return _DUR[k]

# clean windows inside multi-outfit clips (checked at 0.5 s steps): a segment never plays past the end of its window
WIN = {'babyblue31': [(7.0, 8.2), (9.3, 10.9), (23.2, 26.0)], 'blueshirt2': [(2.0, 2.7), (3.2, 5.9)], 'charcoalblack3': [(0.3, 1.4)],
       'hoops25': [(0.3, 1.6), (1.8, 3.5), (3.6, 4.6), (4.8, 5.5), (7.6, 8.6), (9.7, 10.9)], 'camelblack24': [(1.5, 7.0), (15.0, 28.8)],
       'ivorycamel20': [(4.0, 8.1)], 'plumgreyb0': [(10.0, 20.0), (24.0, 34.6)], 'greyoverplum29': [(4.0, 7.0), (10.0, 22.4)],
       'beigeburg29': [(4.5, 12.5)], 'burgbag4': [(12.0, 23.5)], 'forestbrown11': [(8.6, 13.9)],
       'olivecream15': [(5.0, 13.0), (15.0, 24.3)], 'olivecoat34': [(1.2, 6.9), (8.3, 11.7)], 'olivejeans1': [(1.7, 6.9)], 'bluecharcoal30': [(2.2, 8.6)], 'tortoise3': [(0.0, 4.4), (4.5, 7.6), (8.0, 9.6), (9.8, 11.5)], 'charcoalblack14': [(0.25, 1.6), (1.8, 11.0)], 'hookwalk36': [(0.0, 3.9), (4.9, 5.9), (6.5, 7.3), (8.4, 12.6)]}
def win_end(k, tin):
    for a_, b_ in WIN.get(k, [(0.0, dur(k) - 0.2)]):
        if a_ - 0.05 <= tin < b_: return b_
    raise ValueError(f'{k} in-point {tin} is outside its clean windows {WIN.get(k)}')

def segs(spec, box, t0, t1, appear='top', radius=0):
    """a panel that plays one clip, then cross-fades to the next when it runs out (spec: (k, tin[, speed]) or a list of them)"""
    spec = spec if isinstance(spec, list) else [spec]; out = []; t = t0
    for i, sg in enumerate(spec):
        k, tin = sg[0], sg[1]; sp = sg[2] if len(sg) > 2 else 1.0
        avail = (win_end(k, tin) - tin) / sp; last = i == len(spec) - 1
        end = t1 if last else min(t1, t + avail)
        out.append(Clip(V(k), tin, t, t1 if (last or end >= t1) else end + 0.4, box, 'cover', None, appear if i == 0 else 'fade', speed=sp, radius=radius))
        if end >= t1: break
        t = end
    return out

def P(keys, t0, t1, ts, boxes, crops=None):
    """progressive panels; the first panel is up at scene start"""
    ts = [min(ts[0], t0 + 0.05)] + list(ts[1:])
    L = []
    for kk, t, b in zip(keys, ts, boxes): L += segs(kk, b, t, t1, 'top')
    return L

def labels(texts, ts, boxes, t1, col=None):
    col = WHITE if col is None else col
    return [Text(s, 'caps', 30, col, b[0] + b[2] / 2, b[1] + b[3] + 18, t + 0.2, t1, wdur=0.5, fout=0, tracking=6) for s, t, b in zip(texts, ts, boxes)]

FB3 = [(0, 0, 640, 1080), (640, 0, 640, 1080), (1280, 0, 640, 1080)]
CFBOX = (707, 90, 506, 900)

def CF(spec, t0, t1, bg='caramel', name='cf', trans='dissolve'):
    """one vertical clip (or a chain), rounded, centred on the caramel (or white) backdrop"""
    return Scene(t0, t1, bg, segs(spec, CFBOX, t0, t1, 'fade', radius=30), trans=trans, name=name)

def RS(spec, t0, t1, lines, side='caramel', name='rsplit', trans='dissolve'):
    """rounded clip (or a chain) on the left, the line on the right"""
    col = WHITE if side == 'caramel' else INK
    return Scene(t0, t1, side, segs(spec, (150, 120, 480, 840), t0, t1, 'fade', radius=34) + centred_quote(lines, 1250, H / 2, col, t1), trans=trans, name=name)

def dot(hexcol, r):
    im = Image.new('RGBA', (4 * r, 4 * r), (0, 0, 0, 0)); d = _ID.Draw(im)
    d.ellipse((3, 3, 4 * r - 3, 4 * r - 3), fill=tuple(int(v) for v in hx(hexcol)) + (255,), outline=(246, 240, 232, 255), width=5)
    return im.resize((2 * r, 2 * r), Image.LANCZOS)

def swatch_row(items, t, t1, y=1004, col=None):
    """the 3-dot colour recipe under a lookbook: small circles, each with its name in spaced capitals"""
    col = WHITE if col is None else col; r = 17; out = []
    texts = [Text(lab, 'caps', 28, col, 0, y - 2, t + 0.15, t1, wdur=0.4, fout=0, tracking=6, anchor='left') for _, lab in items]
    widths = [2 * r + 14 + T.size()[0] for T in texts]; gap = 64
    x = (W - (sum(widths) + gap * (len(items) - 1))) / 2
    for (hexcol, _), T, wdt in zip(items, texts, widths):
        out.append(Sprite(dot(hexcol, r), int(x), int(y), t, t1, fin=0.3)); T.cx = x + 2 * r + 14; out.append(T); x += wdt + gap
    return out

def dark_grid(keys, t0, t1, name='grid', dim=0.0, extra=()):
    """full-bleed 3-panel grid with thin light dividers (the magazine layout)"""
    L = []
    for i, (k, b) in enumerate(zip(keys, FB3)): L += segs(k, b, t0 + i * 0.12, t1, 'fade')
    L += [Rect(hx('ECE4DC'), (639, 0, 2, H), t0, t1), Rect(hx('ECE4DC'), (1279, 0, 2, H), t0, t1)]
    if dim: L.append(Dim(dim, t0, t1))
    return Scene(t0, t1, 'black', L + list(extra), trans='dissolve', name=name)

def formula(t0, t1, items, title_t, tbars=None):
    """white board: the 60-30-10 rule. items: [(clip, t_in, share, hexcol, bar_label, caption, ink)]; bars appear at tbars"""
    L = [Text('the 60 · 30 · 10 rule', 'script', 96, INK, W / 2, 34, title_t, t1, wdur=0.8, fout=0)]
    x0, tot = 210, 1500; x = x0
    for n_, (key, tt, share, hexcol, lab, cap, ink) in enumerate(items):
        bw = int(tot * share); cx = x + bw / 2; pw, ph = 300, 520; tb = tbars[n_] if tbars else tt
        L += segs(key, (int(cx - pw / 2), 195, pw, ph), tt, t1, 'top', radius=22)
        L.append(Rect(hx(hexcol), (x, 735, bw - 6, 84), tb + 0.1, t1, appear='fade'))
        L.append(Text(lab, 'caps', 30, ink, cx, 760, tb + 0.3, t1, wdur=0.4, fout=0, tracking=6))
        L.append(Text(cap, 'serif', 40, INK, cx, 850, tt + 0.4, t1, wdur=0.5, fout=0))
        x += bw
    return Scene(t0, t1, 'white', L, logo=False, trans='dissolve', name='formula')

def palettes(t0, t1, warm, cool, tw, tc):
    """white board: warm vs cool undertone palettes; warm/cool: [(hex, label, t)]"""
    L = [Text('your skin undertone', 'script', 92, INK, W / 2, 60, t0 + 0.3, t1, wdur=0.8, fout=0),
         Text('WARM', 'caps', 34, INK, 520, 300, tw, t1, wdur=0.4, fout=0, tracking=10),
         Text('COOL', 'caps', 34, INK, 1400, 300, tc, t1, wdur=0.4, fout=0, tracking=10)]
    for group, cx0 in ((warm, 520), (cool, 1400)):
        for i, (hexcol, lab, tt) in enumerate(group):
            cx = cx0 + (i - 1) * 250
            L.append(Sprite(dot(hexcol, 100), int(cx - 100), 420, tt - 0.1, t1, fin=0.35))
            L.append(Text(lab, 'caps', 28, INK, cx, 660, tt + 0.1, t1, wdur=0.4, fout=0, tracking=6))
    L.append(Rect(hx('D9D2C9'), (959, 300, 2, 420), t0, t1))
    return Scene(t0, t1, 'white', L, logo=False, trans='dissolve', name='undertone')

def pairs_note(sc_, notes):
    """small grey/gold notes under colour pairs: notes [(pair_index, n_pairs, text, t, gold?)]"""
    for i, n, txt, tt, gold in notes:
        cw, gap = 150, 70; tot = n * 2 * cw + (n - 1) * gap; x = (W - tot) // 2 + i * (2 * cw + gap)
        sc_.layers.append(Text(txt, 'script', 58, GOLD if gold else GREY, x + cw, 770, tt, sc_.t1, wdur=0.6, fout=0))
    return sc_

START = 0.0
IVORY, CAMEL, GOLDC = 'F1E8D6', 'C19A6B', 'C9A24B'
PLUM, CHAR, BLACK, PEARL = '5A2238', '4A4A50', '151515', 'EDE6DA'
FOREST, CHOC = '24412F', '4A2E22'
ICY, ESPR = 'BCD3E6', '3B2A20'
NAVY, OAT, COGNAC = '1F2A44', 'D9C8AE', '9A5B2E'
OLIVE, CRAN, TAUPE, FIRE = '5E6B3A', '7B1E2E', 'B5A391', 'D0161B'

def build():
    sc = []
    # ---------- HOOK (opens moving at 0:00, no black card) ----------
    tw = Wd('H1', 'walks') - 0.6; twarm = Wd('H1', 'warm') - 0.2
    sc.append(dark_grid([('charcoalblack30', 0.5), ('allblack26', 0.3, 0.8), ('charcoalblack14', 1.5)], 0.0, tw, name='dark_coats'))
    sc.append(CF([('hookwalk36', 0.3, 0.9), ('hookwalk36', 8.4, 0.9)], tw, twarm, name='one_woman'))
    sc.append(Scene(twarm, S('H2') - 0.1, 'caramel',
                    P([('ivorycamel15', 4.0), ('camelblack24', 26.0), ('tortoise23', 14.0)], twarm, S('H2'), [twarm, Wd('H1', 'luminous') - 0.1, Wd('H1', 'expensive') - 0.3], PANEL3),
                    name='luminous'))
    tc = min(Wd('H2', 'colors') - 0.2, S('H2') + 2.4)
    s_ = colour_pairs([(IVORY, CAMEL, 'IVORY & CAMEL'), (PLUM, CHAR, 'PLUM & CHARCOAL'), (FOREST, CHOC, 'FOREST & CHOCOLATE'), (ICY, ESPR, 'ICY BLUE & ESPRESSO')],
                      [tc, tc + 0.45, tc + 0.9, tc + 1.35], S('H2') - 0.1, S('H3') - 0.1, name='the_colours')
    s_.layers.append(Text("it isn't the price of the coat", 'script', 76, INK, W / 2, 110, S('H2') + 0.2, s_.t1, wdur=0.9, fout=0))
    sc.append(s_)
    tpol = Wd('H3', 'polished') - 0.3; tcoat = Wd('H3', 'style') - 0.2
    T1 = Text('The Classy Elegance', 'serif', 46, WHITE, W / 2, 330, S('H3') + 0.1, tpol, wdur=0.3, fout=0.4, shadow=True, fade_in=True)
    T2 = Text('8 Winter Color Combos', 'script', 112, WHITE, W / 2, 400, Wd('H3', 'eight') - 0.2, tpol, wdur=0.7, fout=0.4, shadow=True)
    T3 = Text('That Look Expensive', 'script', 118, WHITE, W / 2, 540, Wd('H3', 'combinations') - 0.1, tpol, wdur=0.7, fout=0.4, shadow=True)
    sc.append(dark_grid([[('camelblack24', 15.0), ('ivorycamel15', 0.5)], ('plumgreyb0', 24.0, 0.8), [('emeraldcoat41', 0.4), ('forestbrown11', 9.0)]], S('H3') - 0.1, tpol, name='title', dim=0.3, extra=(T1, T2, T3)))
    sc.append(Scene(tpol, tcoat, 'caramel',
                    P([[('babyblue31', 7.0), ('babyblue31', 9.3)], ('beigeburg29', 5.8), ('olivecoat34', 9.0)], tpol, tcoat + 0.1, [tpol, Wd('H3', 'matter') - 0.2, Wd('H3', 'best') - 0.2], PANEL3),
                    name='fresh_combos'))
    k1, k2, k3, k4 = tcoat + 0.1, tcoat + 0.9, tcoat + 1.6, tcoat + 2.3
    sc.append(Scene(tcoat, S('H4') - 0.1, 'caramel',
                    P([('allblack26', 2.0), ('tortoise23', 20.0), ('navycream39', 0.5), ('charcoalblack30', 0.8)], tcoat, S('H4'), [k1, k2, k3, k4], P4) +
                    labels(['BLACK', 'CAMEL', 'NAVY', 'CHARCOAL'], [k1, k2, k3, k4], P4, S('H4')), name='coats_you_own'))
    sc.append(Scene(S('H4') - 0.1, E('H4') + 0.45, 'caramel',
                    P([[('beigeburg29', 5.8), ('silverplum21', 0.8)], ('burgbag4', 14.8)], S('H4') - 0.1, E('H4') + 0.5, [S('H4'), Wd('H4', 'december') - 0.2], PANEL2), name='teaser_7'))

    # ---------- 1. WINTER WHITE & CAMEL ----------
    sc.append(card(1, 'Winter White & Camel', E('H4') + 0.45, E('A1') + 0.45))
    tg = Wd('A2', 'gloomy') - 0.3
    sc.append(RS([('tortoise3', 4.5, 0.75), ('tortoise3', 9.8, 0.8)], E('A1') + 0.45, tg, [('Camel and black,', 'serif', 54, E('A1') + 0.6), ('a classic.', 'script', 100, Wd('A2', 'classic') - 0.3)], name='camel_black'))
    tsw = Wd('A3', 'swap') - 0.2; tsoft = Wd('A3', 'soft') - 0.3
    sc.append(RS([('charcoalblack14', 0.25, 0.5), ('charcoalblack14', 2.0, 0.8)], tg, tsw, [('Black near the face', 'serif', 54, tg + 0.2), ('can feel heavy.', 'script', 96, Wd('A2', 'heavy') - 0.3)], name='heavy'))
    sc.append(compare(('tortoise3', 9.9, dict(speed=0.5, hold=1.5, zoom=0.05, zfocus=(0.5, 0.3))), ('camelblack24', 22.8, dict(speed=0.85)), 'black near the face', 'ivory near the face',
                      tsw, tsoft, Wd('A3', 'winter') - 0.2, name='black_vs_ivory'))
    sc.append(RS(('ivorycamel15', 0.6), tsoft, S('A4') - 0.1, [('Like soft natural light,', 'serif', 54, tsoft + 0.2), ('a rested glow.', 'script', 100, Wd('A3', 'glowing') - 0.4)], name='soft_light'))
    ticy = Wd('A4', 'icy') - 0.3
    sc.append(white_quote([('One small detail:', 'serif', 56, S('A4') + 0.2), ('the shade of white.', 'script', 120, Wd('A4', 'shade') - 0.3)], S('A4') - 0.1, ticy, trans='dissolve'))
    s_ = colour_pairs([('EEF3F8', CAMEL, 'ICY WHITE & CAMEL'), (IVORY, CAMEL, 'CREAMY IVORY & CAMEL')], [ticy + 0.1, Wd('A4', 'creamy') - 0.3], ticy, S('A5') - 0.1, name='white_shades')
    sc.append(pairs_note(s_, [(0, 2, 'slightly harsh', Wd('A4', 'harsh') - 0.2, False), (1, 2, 'seamless', Wd('A4', 'seamlessly') - 0.3, True)]))
    tdr = Wd('A5', 'drape') - 0.3
    a1, a2, a3 = S('A5') + 0.1, Wd('A5', 'belted') - 0.2, Wd('A5', 'gold') - 0.2
    sc.append(Scene(S('A5') - 0.1, tdr, 'caramel',
                    P([('ivorycamel15', 0.4), [('ivorycamel20', 4.0), ('camelblack24', 15.0)], ('tortoise23', 14.0)], S('A5') - 0.1, tdr, [a1, a2, a3], PANEL3) +
                    swatch_row([(IVORY, 'IVORY'), (CAMEL, 'CAMEL'), (GOLDC, 'GOLD')], a1 + 0.4, tdr), name='lookbook_1'))
    sc.append(RS([('camelblack24', 24.0, 0.8), ('ivorycamel15', 6.0)], tdr, S('A6') - 0.1, [('Or simply drape', 'serif', 54, tdr + 0.2), ('a soft ivory layer.', 'script', 96, Wd('A5', 'ivory') - 0.3)], name='drape'))
    sc.append(CF(('plumgreyb8', 1.2), S('A6') - 0.1, E('A6') + 0.45, name='deeper_tones'))

    # ---------- 2. DEEP PLUM & HEATHER CHARCOAL ----------
    sc.append(card(2, 'Deep Plum & Charcoal', E('A6') + 0.45, E('B1') + 0.45))
    tpl = Wd('B2', 'plum') - 0.2
    sc.append(Scene(E('B1') + 0.45, S('B3') - 0.1, 'caramel',
                    P([('burgbag4', 14.6), ('plumgreyb8', 3.0)], E('B1') + 0.45, S('B3'), [E('B1') + 0.5, tpl], PANEL2) +
                    labels(['BURGUNDY', 'DEEP PLUM'], [E('B1') + 0.5, tpl], PANEL2, S('B3')), name='burgundy_plum'))
    tso = Wd('B3', 'softens') - 0.4
    s_ = colour_pairs([(PLUM, BLACK, 'PLUM & BLACK'), (PLUM, CHAR, 'PLUM & HEATHER CHARCOAL')], [S('B3') + 0.1, Wd('B3', 'heather') - 0.3], S('B3') - 0.1, tso, name='plum_pairs')
    sc.append(pairs_note(s_, [(0, 2, 'swallows the colour', Wd('B3', 'swallow') - 0.2, False), (1, 2, 'calm and refined', Wd('B3', 'mood') - 0.2, True)]))
    sc.append(RS(('greyoverplum29', 10.8), tso, S('B4') - 0.1, [('Charcoal softens plum,', 'serif', 54, tso + 0.2), ('quietly expensive.', 'script', 100, Wd('B3', 'calm') - 0.3)], name='softens'))
    b1, b2, b3 = Wd('B4', 'brunettes') - 0.2, Wd('B4', 'blondes') - 0.2, Wd('B4', 'silver') - 0.2
    sc.append(Scene(S('B4') - 0.1, S('B5') - 0.1, 'caramel',
                    P([('plumgreyb8', 0.5), ('greyoverplum29', 14.5), ('silverplum21', 0.8)], S('B4') - 0.1, S('B5'), [b1, b2, b3], PANEL3) +
                    labels(['BRUNETTE', 'BLONDE', 'SILVER HAIR'], [b1, b2, b3], PANEL3, S('B5')), name='every_hair'))
    c1, c2, c3 = S('B5') + 0.1, Wd('B5', 'layer') - 0.2, Wd('B5', 'pearl') - 0.2
    sc.append(Scene(S('B5') - 0.1, S('B6') - 0.1, 'caramel',
                    P([[('plumgreyb0', 11.5), ('plumgreyb0', 25.0)], ('greyoverplum29', 13.0), ('pearlstuds49', 7.8)], S('B5') - 0.1, S('B6'), [c1, c2, c3], PANEL3) +
                    swatch_row([(PLUM, 'PLUM'), (CHAR, 'CHARCOAL'), (PEARL, 'PEARL')], c1 + 0.4, S('B6')), name='lookbook_2'))
    sc.append(CF(('emeraldcoat41', 0.3), S('B6') - 0.1, E('B6') + 0.45, name='countryside'))

    # ---------- 3. FOREST GREEN & CHOCOLATE BROWN ----------
    sc.append(card(3, 'Forest Green & Chocolate', E('B6') + 0.45, E('C1') + 0.45))
    tun = Wd('C2', 'unlike') - 0.3; tch = Wd('C2', 'chocolate') - 0.2
    s_ = colour_pairs([(FOREST, CHOC, 'FOREST GREEN & CHOCOLATE')], [E('C1') + 0.6], E('C1') + 0.45, tun, name='nature_pair')
    sc.append(pairs_note(s_, [(0, 1, 'two deep colours from nature', Wd('C2', 'nature') - 0.3, True)]))
    sc.append(Scene(tun, S('C3') - 0.1, 'caramel',
                    P([('emeraldcoat41', 0.6, 0.6), ('forestbrown14', 0.4, 0.8)], tun, S('C3'), [tun + 0.05, tch], PANEL2) +
                    labels(['FOREST GREEN', 'CHOCOLATE BROWN'], [tun + 0.05, tch], PANEL2, S('C3')), name='forest_choc'))
    sc.append(RS(('forestbrown14', 2.2, 0.8), S('C3') - 0.1, S('C4') - 0.1, [('It never begs for attention.', 'serif', 52, S('C3') + 0.2), ('It simply attracts it.', 'script', 96, Wd('C3', 'simply') - 0.3)], name='attracts'))
    tfo = Wd('C4', 'forest') - 0.3; tbo = Wd('C4', 'boots') - 0.4
    sc.append(RS([('forestbrown11', 8.6), ('forestbrown14', 0.4)], S('C4') - 0.1, tfo, [('Start with', 'serif', 56, S('C4') + 0.3), ('a chocolate coat.', 'script', 100, Wd('C4', 'chocolate') - 0.3)], name='choc_coat'))
    sc.append(RS(('emeraldcoat41', 0.4, 0.65), tfo, tbo, [('Add one forest piece:', 'serif', 54, tfo + 0.2), ('a knit, a scarf, a bag.', 'script', 90, Wd('C4', 'fitted') - 0.3)], name='forest_piece'))
    sc.append(CF([('hoops25', 9.7, 0.6), ('hoops25', 0.3, 0.7)], tbo, S('C5') - 0.1, name='gold_hoops'))
    sc.append(RS([('hoops25', 1.8, 0.6), ('hoops25', 4.8, 0.7), ('emeraldcoat41', 5.0, 0.8)], S('C5') - 0.1, S('C6') - 0.1, [("It doesn't shout.", 'serif', 56, S('C5') + 0.3), ('It whispers expensive.', 'script', 96, Wd('C5', 'whispers') - 0.3)], name='whispers'))
    sc.append(CF(('bluecharcoal30', 2.2), S('C6') - 0.1, E('C6') + 0.45, name='nobody_wears'))

    # ---------- 4. ICY BLUE & ESPRESSO ----------
    sc.append(card(4, 'Icy Blue & Espresso', E('C6') + 0.45, E('D1') + 0.45))
    tes = Wd('D2', 'espresso') - 0.2
    sc.append(Scene(E('D1') + 0.45, S('D3') - 0.1, 'caramel',
                    P([[('babyblue31', 7.0, 0.8), ('babyblue31', 9.3, 0.8), ('bluecharcoal30', 2.2)], ('blueshirt2', 3.2, 0.6)], E('D1') + 0.45, S('D3'), [E('D1') + 0.5, tes], PANEL2) +
                    swatch_row([(ICY, 'ICY BLUE'), (ESPR, 'ESPRESSO')], tes + 0.2, S('D3')), name='blue_brown'))
    tbr = Wd('D3', 'favorite') - 0.9; tct = Wd('D3', 'contrast') - 0.2
    s_ = colour_pairs([(ICY, ESPR, 'ICY BLUE & ESPRESSO')], [S('D3') + 0.1], S('D3') - 0.1, tct, name='blue_pair')
    sc.append(pairs_note(s_, [(0, 1, 'airy and rich', S('D3') + 1.2, True)]))
    sc.append(RS([('blueshirt2', 3.2, 0.7), ('babyblue31', 23.2, 0.8)], tct, tbr, [('Crisp, unexpected,', 'serif', 54, tct + 0.2), ('effortlessly high-end.', 'script', 90, Wd('D3', 'effortlessly') - 0.3)], name='crisp'))
    sc.append(RS(('bluecharcoal30', 2.2), tbr, S('D4') - 0.1, [('Or icy blue', 'serif', 56, tbr + 0.3), ('with deep charcoal.', 'script', 96, Wd('D3', 'charcoal') - 0.3)], name='blue_charcoal'))
    tla = Wd('D4', 'layer') - 0.3; tfr = Wd('D4', 'fresh') - 0.3
    sc.append(RS([('babyblue31', 7.0, 0.75), ('babyblue31', 9.3, 0.75), ('babyblue31', 23.2, 0.8)], S('D4') - 0.1, tla, [('A powder-blue knit,', 'serif', 54, S('D4') + 0.2), ('espresso trousers.', 'script', 96, Wd('D4', 'espresso') - 0.3)], name='powder_blue'))
    sc.append(RS([('blueshirt2', 2.0, 0.5), ('blueshirt2', 3.2, 0.7)], tla, tfr, [('A pale blue collar', 'serif', 54, tla + 0.2), ('under a chocolate knit.', 'script', 90, Wd('D4', 'chocolate') - 0.3)], name='collar'))
    sc.append(Scene(tfr, S('D5') - 0.1, 'caramel',
                    P([('babyblue31', 9.3, 0.6), ('blueshirt2', 3.6, 0.6), ('bluecharcoal30', 4.0)], tfr, S('D5'), [tfr + 0.05, tfr + 0.6, tfr + 1.2], PANEL3) +
                    swatch_row([(ICY, 'ICY BLUE'), (ESPR, 'ESPRESSO'), (CHAR, 'CHARCOAL')], tfr + 0.8, S('D5')), name='lookbook_4'))
    sc.append(CF(('navycream39', 0.4), S('D5') - 0.1, E('D5') + 0.45, name='plain_navy'))

    # ---------- 5. OATMEAL, NAVY & COGNAC ----------
    sc.append(card(5, 'Navy, Oatmeal & Cognac', E('D5') + 0.45, E('E1') + 0.45))
    sc.append(Scene(E('E1') + 0.45, S('E3') - 0.1, 'caramel',
                    P([('navymono16', 0.4), ('navymono10', 0.6)], E('E1') + 0.45, S('E3'), [E('E1') + 0.5, Wd('E2', 'head') - 0.2], PANEL2), name='navy_uniform'))
    sc.append(formula(S('E3') - 0.1, S('E4') - 0.1,
                      [([('navycream39', 0.8), ('navymono16', 0.4), ('navymono10', 0.6)], Wd('E3', 'tailored') - 0.4, 0.6, NAVY, '60% NAVY', 'coat and trousers', WHITE),
                       (('ivorycamel15', 2.0, 0.8), Wd('E3', 'soft') - 0.3, 0.3, OAT, '30% OATMEAL', 'near the face', INK),
                       (('cognacbag35', 0.4), Wd('E3', 'final') - 0.3, 0.1, COGNAC, '10%', 'cognac leather', WHITE)], Wd('E3', 'stylist') - 0.2,
                      tbars=[Wd('E3', 'rule') - 1.7, Wd('E3', 'rule') - 1.3, Wd('E3', 'rule') - 0.5]))
    sc.append(RS([('navycream39', 0.3), ('cognacbag35', 3.0)], S('E4') - 0.1, S('E5') - 0.1, [('Cognac wakes up the navy,', 'serif', 52, S('E4') + 0.3), ('balanced and put together.', 'script', 86, Wd('E4', 'balanced') - 0.3)], name='wakes_up'))
    tso_ = Wd('E5', 'some') - 0.3
    sc.append(CF([('ivorycamel15', 0.3, 0.7), ('hoops25', 1.8, 0.6)], S('E5') - 0.1, tso_, name='skin'))
    sc.append(palettes(tso_, S('E6') - 0.1,
                       [(OAT, 'OATMEAL', Wd('E5', 'oatmeal') - 0.2), (CAMEL, 'CAMEL', Wd('E5', 'camel') - 0.2), (CHOC, 'CHOCOLATE', Wd('E5', 'chocolate') - 0.2)],
                       [(ICY, 'ICY BLUE', Wd('E5', 'icy') - 0.2), (PLUM, 'PLUM', Wd('E5', 'plum') - 0.2), (CHAR, 'CHARCOAL', Wd('E5', 'charcoal') - 0.2)],
                       Wd('E5', 'warm') - 0.3, Wd('E5', 'cool') - 0.3))
    sc.append(CF([('olivejeans1', 1.7), ('olivecream15', 5.0)], S('E6') - 0.1, E('E6') + 0.45, name='weekends'))

    # ---------- 6. OLIVE, IVORY & GOLD ----------
    sc.append(card(6, 'Olive, Ivory & Gold', E('E6') + 0.45, E('F1') + 0.45))
    tus = Wd('F2', 'usually') - 0.3
    sc.append(CF([('hoops25', 3.6, 0.6), ('hoops25', 7.6, 0.6), ('olivejeans1', 1.7)], E('F1') + 0.45, tus, name='coffee'))
    sc.append(compare(('olivejeans1', 1.7, dict(speed=0.55)), ('olivecoat34', 2.4, dict(speed=0.8)), 'olive & dark denim', 'olive & soft ivory',
                      tus, S('F3') - 0.1, Wd('F2', 'swap') - 0.2, name='olive_compare'))
    sc.append(RS(('texture7', 11.6), S('F3') - 0.1, S('F4') - 0.1, [('Ivory lifts the olive,', 'serif', 54, S('F3') + 0.2), ('calm, clean, intentional.', 'script', 88, Wd('F3', 'calm') - 0.3)], name='ivory_lifts'))
    f1, f2, f3 = S('F4') + 0.1, Wd('F4', 'moss') - 0.2, Wd('F4', 'gold') - 0.2
    sc.append(Scene(S('F4') - 0.1, S('F5') - 0.1, 'caramel',
                    P([[('olivecream15', 15.0), ('olivecoat34', 2.4)], [('olivecoat34', 8.6), ('texture7', 3.0)], [('hoops25', 9.7, 0.6), ('hoops25', 1.8, 0.6), ('hoops25', 0.3, 0.7)]], S('F4') - 0.1, S('F5'), [f1, f2, f3], PANEL3) +
                    swatch_row([(OLIVE, 'OLIVE'), (IVORY, 'IVORY'), (GOLDC, 'GOLD')], f1 + 0.4, S('F5')), name='lookbook_6'))
    sc.append(CF([('beigeburg29', 5.8), ('burgbag4', 12.0)], S('F5') - 0.1, E('F5') + 0.45, name='red_december'))

    # ---------- 7. CRANBERRY & WARM TAUPE ----------
    sc.append(card(7, 'Cranberry & Warm Taupe', E('F5') + 0.45, E('G1') + 0.45))
    sc.append(Scene(E('G1') + 0.45, S('G3') - 0.1, 'caramel',
                    P([('redblack2', 10.6), ('redblack8', 10.8)], E('G1') + 0.45, S('G3'), [E('G1') + 0.5, Wd('G2', 'harsh') - 0.3], PANEL2), name='fire_red'))
    tdp, tpr, tcm = Wd('G3', 'deepen') - 0.2, Wd('G3', 'pair') - 0.3, Wd('G3', 'calms') - 0.3
    s_ = colour_pairs([(FIRE, BLACK, 'FIRE RED & BLACK')], [S('G3') + 0.1], S('G3') - 0.1, tdp, name='red_pair_1')
    sc.append(pairs_note(s_, [(0, 1, 'a little harsh', S('G3') + 0.8, False)]))
    sc.append(CF(('beigeburg29', 9.4, 0.8), tdp, tpr, name='deepen_red'))
    s_ = colour_pairs([(CRAN, TAUPE, 'CRANBERRY & WARM TAUPE')], [tpr + 0.1], tpr, tcm, name='red_pair_2')
    sc.append(pairs_note(s_, [(0, 1, 'refined', Wd('G3', 'warm') - 0.2, True)]))
    sc.append(RS(('burgbag4', 14.6), tcm, S('G4') - 0.1, [('Taupe calms the red:', 'serif', 54, tcm + 0.2), ('unmistakably expensive.', 'script', 88, Wd('G3', 'unmistakably') - 0.3)], name='refined_red'))
    g1, g2, g3 = S('G4') + 0.1, Wd('G4', 'keep') - 0.2, Wd('G4', 'clutch') - 0.3
    sc.append(Scene(S('G4') - 0.1, S('G5') - 0.1, 'caramel',
                    P([[('beigeburg29', 6.0), ('burgbag4', 14.0)], [('beigeburg29', 4.5, 0.7), ('burgbag3', 0.3)], [('burgbag3', 4.5), ('burgbag4', 12.0), ('beigeburg29', 9.6)]], S('G4') - 0.1, S('G5'), [g1, g2, g3], PANEL3) +
                    swatch_row([(CRAN, 'CRANBERRY'), (TAUPE, 'WARM TAUPE')], g1 + 0.4, S('G5')), name='lookbook_7'))
    sc.append(CF(('allblack26', 0.3, 0.6), S('G5') - 0.1, E('G5') + 0.45, name='love_black'))

    # ---------- 8. CHARCOAL, SOFT BLACK & PEARLS ----------
    sc.append(card(8, 'Charcoal, Black & Pearls', E('G5') + 0.45, E('I1') + 0.45))
    sc.append(RS([('allblack26', 2.6, 0.7), ('pearlstuds49', 17.0, 0.8), ('charcoalblack14', 0.3)], E('I1') + 0.45, S('I3') - 0.1, [('All black', 'serif', 56, E('I1') + 0.6), ('can absorb the light.', 'script', 96, Wd('I2', 'absorbs') - 0.3)], name='absorbs'))
    h1, h2, h3 = S('I3') + 0.1, Wd('I3', 'knit') - 0.3, Wd('I3', 'pearl') - 0.3
    sc.append(Scene(S('I3') - 0.1, S('I4') - 0.1, 'caramel',
                    P([[('charcoalblack14', 2.0, 0.8), ('allblack26', 0.3, 0.7)], [('charcoalblack30', 2.0, 0.8), ('charcoalblack14', 6.0)], ('pearlstuds49', 7.8)], S('I3') - 0.1, S('I4'), [h1, h2, h3], PANEL3) +
                    swatch_row([(CHAR, 'CHARCOAL'), (BLACK, 'SOFT BLACK'), (PEARL, 'PEARL')], h1 + 0.4, S('I4')), name='lookbook_8'))
    sc.append(RS(('pearlstuds49', 13.0, 0.7), S('I4') - 0.1, E('I4') + 0.45, [('Pearls reflect the light', 'serif', 54, S('I4') + 0.3), ('back onto your skin.', 'script', 96, Wd('I4', 'pearls') - 0.3)], name='pearls_light'))

    # ---------- ENDING ----------
    tz = Wd('Z2', 'what') - 0.3
    sc.append(Scene(E('I4') + 0.45, tz, 'caramel',
                    P([[('ivorycamel20', 4.4), ('camelblack24', 15.0)], ('plumgreyb0', 26.0), ('emeraldcoat41', 4.0, 0.8)], E('I4') + 0.45, tz + 0.1,
                      [E('I4') + 0.5, Wd('Z1', 'coats') - 0.5, Wd('Z1', 'intention') - 0.4], PANEL3), name='intention'))
    z = [Wd('Z2', 'black') - 0.2, Wd('Z2', 'camel') - 0.2, Wd('Z2', 'navy') - 0.2, Wd('Z2', 'gray') - 0.2]
    sc.append(Scene(tz, S('Z3') - 0.1, 'caramel',
                    P([[('allblack26', 0.3, 0.8), ('allblack26', 3.0, 0.8)], ('tortoise23', 18.0), ('navycream39', 0.4), ('over50winter42', 1.0)], tz, S('Z3'), z, P4) +
                    labels(['BLACK', 'CAMEL', 'NAVY', 'GRAY'], z, P4, S('Z3')), name='your_coat'))
    sc.append(CF([('hookwalk36', 8.4), ('cafe39', 3.0, 0.9), ('cafe39', 7.4, 0.5)], S('Z3') - 0.1, E('Z3') + 0.5, name='goodbye'))
    sc.append(Scene(E('Z3') + 0.5, DUR, 'black', [UserLogo(E('Z3') + 0.5, DUR, width=470, fin=0.8, fout=0.8)], logo=False, trans='dissolve', tdur=0.8, name='outro'))
    for a, b in zip(sc, sc[1:]):
        assert b.t0 > a.t0, (a.name, b.name, a.t0, b.t0)
        a.t1 = b.t0
    # safety net: a clip never runs past its end (slow it, at most to 0.5x, then hold with a slow push-in)
    for s_ in sc:
        for L in s_.layers:
            if isinstance(L, Clip) and not L.hold:
                k = L.key[2:]; vis = min(L.t1, s_.t1) + 0.45 - max(L.t0, s_.t0); avail = win_end(k, L.tin) - L.tin
                if vis * L.speed > avail:
                    L.speed = max(0.5, avail / vis)
                    if vis * L.speed > avail: L.hold = avail; L.zoom = L.zoom or 0.04
    return sc
