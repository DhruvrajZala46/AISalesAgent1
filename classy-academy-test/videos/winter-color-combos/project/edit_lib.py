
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
