# maps.py - satellite map scenes in the reference reel's style (Sentinel-2 cloudless 2016 by EOX, CC BY 4.0)
import os, math, json, subprocess, urllib.request, concurrent.futures as cf, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
D = os.path.dirname(os.path.abspath(__file__))
TD = os.path.join(D, 'tiles'); OUT = os.path.join(D, 'mapvid'); os.makedirs(TD, exist_ok=True); os.makedirs(OUT, exist_ok=True)
SH = json.load(open(os.path.join(D, 'geo', 'shapes.json')))
URL = 'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'
UA = {'User-Agent': 'Mozilla/5.0 (video map renderer)'}

def wx(lon): return (lon + 180) / 360
def wy(lat):
    s = math.sin(math.radians(lat)); return 0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)

def tile(z, x, y):
    n = 2 ** z; x %= n
    if y < 0 or y >= n: return Image.new('RGB', (256, 256), (8, 20, 40))
    p = os.path.join(TD, f'{z}_{x}_{y}.jpg')
    if not os.path.exists(p):
        for _ in range(3):
            try:
                open(p, 'wb').write(urllib.request.urlopen(urllib.request.Request(URL.format(z=z, x=x, y=y), headers=UA), timeout=30).read()); break
            except Exception: pass
    try: return Image.open(p).convert('RGB')
    except Exception: return Image.new('RGB', (256, 256), (8, 20, 40))

def prefetch(z, x0, y0, x1, y1):
    js = [(z, x, y) for x in range(int(x0), int(x1) + 1) for y in range(int(y0), int(y1) + 1)]
    with cf.ThreadPoolExecutor(16) as ex: list(ex.map(lambda a: tile(*a), js))

def view(cx, cy, zf):
    """cx, cy in world units (0..1); zf fractional zoom. Returns the 1080x1920 frame."""
    z = min(13, max(2, math.ceil(zf)))
    scale = 2 ** (zf - z)                       # screen px per tile px
    span_w, span_h = W / scale, H / scale       # in tile-pixels at zoom z
    px, py = cx * 256 * 2 ** z, cy * 256 * 2 ** z
    x0, y0 = px - span_w / 2, py - span_h / 2
    tx0, ty0, tx1, ty1 = int(x0 // 256), int(y0 // 256), int((x0 + span_w) // 256), int((y0 + span_h) // 256)
    prefetch(z, tx0, ty0, tx1, ty1)
    mos = Image.new('RGB', ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1): mos.paste(tile(z, tx, ty), ((tx - tx0) * 256, (ty - ty0) * 256))
    ox, oy = x0 - tx0 * 256, y0 - ty0 * 256
    return mos.resize((W, H), Image.LANCZOS, box=(ox, oy, ox + span_w, oy + span_h))

def to_screen(lon, lat, cx, cy, zf):
    s = 256 * 2 ** zf
    return ((wx(lon) - cx) * s + W / 2, (wy(lat) - cy) * s + H / 2)

def polys(key):
    g = SH[key]; cs = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    return [p[0] for p in cs]

def grade(im, sat=1.1, con=1.08, bri=0.92, warm=True):
    im = ImageEnhance.Color(im).enhance(sat); im = ImageEnhance.Contrast(im).enhance(con); im = ImageEnhance.Brightness(im).enhance(bri)
    if warm:
        a = np.asarray(im).astype(np.float32); a[..., 0] *= 1.04; a[..., 2] *= 0.95; im = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
    return im

def overlay_region(im, key, cx, cy, zf, fill=(255, 90, 30), alpha=0.42, edge=(255, 215, 120), glow=(255, 120, 40), dim=0.0, width=5):
    """Highlight a region: optional dim outside, translucent fill, glowing edge (reference style)."""
    mask = Image.new('L', (W, H), 0); md = ImageDraw.Draw(mask)
    lines = []
    for ring in polys(key):
        pts = [to_screen(lo, la, cx, cy, zf) for lo, la in ring]
        if len(pts) < 3: continue
        md.polygon(pts, fill=255); lines.append(pts)
    base = im.convert('RGBA')
    if dim > 0:
        dark = Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dim)))
        inv = Image.eval(mask, lambda v: 255 - v); base = Image.composite(Image.alpha_composite(base, dark), base, inv)
    col = Image.new('RGBA', (W, H), fill + (int(255 * alpha),)); base = Image.composite(Image.alpha_composite(base, col), base, mask)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    for pts in lines: gd.line(pts + [pts[0]], fill=glow + (255,), width=width * 4, joint='curve')
    gl = gl.filter(ImageFilter.GaussianBlur(14)); base = Image.alpha_composite(base, gl)
    ln = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(ln)
    for pts in lines: ld.line(pts + [pts[0]], fill=edge + (255,), width=width, joint='curve')
    return Image.alpha_composite(base, ln).convert('RGB')

def pin(im, lon, lat, cx, cy, zf, r=18, t=0.0):
    x, y = to_screen(lon, lat, cx, cy, zf); im = im.convert('RGBA')
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gl)
    rr = r * (2.2 + 1.2 * ((t * 1.5) % 1.0)); a = int(200 * (1 - (t * 1.5) % 1.0))
    d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=(255, 90, 30, a), width=6)
    d.ellipse([x - r * 1.6, y - r * 1.6, x + r * 1.6, y + r * 1.6], fill=(255, 90, 30, 110))
    gl = gl.filter(ImageFilter.GaussianBlur(3)); im = Image.alpha_composite(im, gl); d = ImageDraw.Draw(im)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 255)); d.ellipse([x - r * .55, y - r * .55, x + r * .55, y + r * .55], fill=(255, 80, 20, 255))
    return im.convert('RGB')

def ease(u): return u * u * (3 - 2 * u)

def writer(name):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-g', '10', '-pix_fmt', 'yuv420p', os.path.join(OUT, name)], stdin=subprocess.PIPE)

def camera(keys, t):
    """keys: [(time, lon, lat, zf)] - eased interpolation (zoom in log space = linear zf)."""
    for (t0, lo0, la0, z0), (t1, lo1, la1, z1) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease(min(1, max(0, (t - t0) / max(t1 - t0, 1e-6))))
            # move the centre in screen-consistent way: interpolate world coords weighted by zoom
            cx = wx(lo0) + (wx(lo1) - wx(lo0)) * u; cy = wy(la0) + (wy(la1) - wy(la0)) * u
            return cx, cy, z0 + (z1 - z0) * u
    _, lo, la, z = keys[-1]; return wx(lo), wy(la), z

DHOLERA = (72.19, 22.25)
LABELS = {}

def scene_india_gujarat_dholera():
    keys = [(0.0, 79.5, 22.5, 5.45), (0.7, 79.5, 22.5, 5.6), (1.7, 71.4, 22.6, 7.55), (2.5, 71.4, 22.6, 7.7), (3.6, DHOLERA[0], DHOLERA[1], 11.1), (4.6, DHOLERA[0], DHOLERA[1], 11.4)]
    w = writer('map_india_gujarat_dholera.mp4'); n = int(4.6 * FPS)
    for i in range(n):
        t = i / FPS; cx, cy, zf = camera(keys, t)
        im = grade(view(cx, cy, zf))
        if t < 1.9: im = overlay_region(im, 'IND', cx, cy, zf, fill=(40, 200, 90), alpha=0.18 * (1 - max(0, t - 1.2) / 0.7), edge=(160, 255, 170), glow=(40, 220, 90), width=4)
        if 0.9 < t < 3.5:
            ov = overlay_region(im, 'GUJ', cx, cy, zf, fill=(255, 90, 30), alpha=0.45, edge=(255, 220, 120), glow=(255, 110, 30), width=5)
            a = min(1, (t - 0.9) / 0.4) * (1 - min(1, max(0, t - 2.9) / 0.6))
            im = Image.blend(im, ov, a)
        if t > 2.9: im = pin(im, DHOLERA[0], DHOLERA[1], cx, cy, zf, r=20, t=t)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait()
    # label anchors on screen at the holds
    def at(t, lon, lat): cx, cy, zf = camera(keys, t); return [round(v) for v in to_screen(lon, lat, cx, cy, zf)]
    LABELS['india'] = dict(t=0.15, xy=at(0.6, 79.0, 21.5)); LABELS['gujarat'] = dict(t=1.75, xy=at(2.4, 71.6, 22.9))
    LABELS['dholera'] = dict(t=3.55, xy=at(4.4, *DHOLERA))

def scene_china():
    keys = [(0.0, 103.5, 35.5, 4.55), (3.0, 103.5, 35.0, 4.8)]
    w = writer('map_china.mp4')
    for i in range(int(3.0 * FPS)):
        t = i / FPS; cx, cy, zf = camera(keys, t)
        im = view(cx, cy, zf); im = ImageEnhance.Color(im).enhance(0.15); im = ImageEnhance.Brightness(im).enhance(0.45)
        a = np.asarray(im).astype(np.float32); a[..., 0] = a[..., 0] * 1.35 + 18; a[..., 1] *= 0.55; a[..., 2] *= 0.55
        im = Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
        im = overlay_region(im, 'CHN', cx, cy, zf, fill=(225, 25, 30), alpha=0.85 * min(1, t / 0.4), edge=(255, 120, 110), glow=(255, 30, 30), width=4)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait()
    cx, cy, zf = camera(keys, 2.0); LABELS['china'] = dict(t=0.3, xy=[round(v) for v in to_screen(103.5, 35.0, cx, cy, zf)])

def scene_gujarat_red():
    keys = [(0.0, 71.6, 22.7, 7.55), (3.5, 72.0, 22.5, 7.9)]
    w = writer('map_gujarat_red.mp4')
    for i in range(int(3.5 * FPS)):
        t = i / FPS; cx, cy, zf = camera(keys, t)
        im = view(cx, cy, zf); im = ImageEnhance.Color(im).enhance(0.0); im = ImageEnhance.Brightness(im).enhance(0.55)
        im = overlay_region(im, 'GUJ', cx, cy, zf, fill=(220, 20, 30), alpha=0.8, edge=(255, 230, 80), glow=(255, 40, 30), width=5)
        im = pin(im, DHOLERA[0], DHOLERA[1], cx, cy, zf, r=18, t=t)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait()
    cx, cy, zf = camera(keys, 2.0); LABELS['gujred_dholera'] = dict(t=0, xy=[round(v) for v in to_screen(*DHOLERA, cx, cy, zf)])

def scene_dholera_area():
    keys = [(0.0, DHOLERA[0], DHOLERA[1], 9.6), (5.0, DHOLERA[0], DHOLERA[1], 10.1)]
    w = writer('map_dholera_area.mp4')
    for i in range(int(5.0 * FPS)):
        t = i / FPS; cx, cy, zf = camera(keys, t)
        im = grade(view(cx, cy, zf), bri=0.7)
        im = pin(im, DHOLERA[0], DHOLERA[1], cx, cy, zf, r=16, t=t)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait()

def scene_igd_slow():
    """same move as scene_india_gujarat_dholera, 1.2x slower (organic pacing)"""
    k = 1.2
    keys = [(0.0, 79.5, 22.5, 5.45), (0.7*k, 79.5, 22.5, 5.6), (1.7*k, 71.4, 22.6, 7.55), (2.5*k, 71.4, 22.6, 7.7), (3.6*k, DHOLERA[0], DHOLERA[1], 11.1), (4.6*k + 0.4, DHOLERA[0], DHOLERA[1], 11.45)]
    w = writer('map_igd_slow.mp4'); T = keys[-1][0]; n = int(T * FPS)
    for i in range(n):
        t = i / FPS; cx, cy, zf = camera(keys, t); u = t / k
        im = grade(view(cx, cy, zf))
        if u < 1.9: im = overlay_region(im, 'IND', cx, cy, zf, fill=(40, 200, 90), alpha=0.18 * (1 - max(0, u - 1.2) / 0.7), edge=(160, 255, 170), glow=(40, 220, 90), width=4)
        if 0.9 < u < 3.5:
            ov = overlay_region(im, 'GUJ', cx, cy, zf, fill=(255, 90, 30), alpha=0.45, edge=(255, 220, 120), glow=(255, 110, 30), width=5)
            a = min(1, (u - 0.9) / 0.4) * (1 - min(1, max(0, u - 2.9) / 0.6))
            im = Image.blend(im, ov, a)
        if u > 2.9: im = pin(im, DHOLERA[0], DHOLERA[1], cx, cy, zf, r=20, t=t)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait()
    def at(t, lon, lat): cx, cy, zf = camera(keys, t); return [round(v) for v in to_screen(lon, lat, cx, cy, zf)]
    LABELS['s_india'] = dict(t=0.2, xy=at(0.7, 79.0, 21.5)); LABELS['s_gujarat'] = dict(t=1.7*k, xy=at(2.5*k, 71.6, 22.9)); LABELS['s_dholera'] = dict(t=3.6*k, xy=at(5.0, *DHOLERA))

def scene_india_hub():
    keys = [(0.0, 80.5, 22.0, 5.3), (3.5, 80.0, 22.0, 5.5)]
    w = writer('map_india_hub.mp4')
    for i in range(int(3.5 * FPS)):
        t = i / FPS; cx, cy, zf = camera(keys, t)
        im = grade(view(cx, cy, zf), bri=0.85)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait()

if __name__ == '__main__':
    which = sys.argv[1:] or ['igd', 'china', 'gujred', 'area']
    if 'igd' in which: scene_india_gujarat_dholera()
    if 'china' in which: scene_china()
    if 'gujred' in which: scene_gujarat_red()
    if 'area' in which: scene_dholera_area()
    if 'igds' in which: scene_igd_slow()
    if 'hub' in which: scene_india_hub()
    old = json.load(open(os.path.join(OUT, 'labels.json'))) if os.path.exists(os.path.join(OUT, 'labels.json')) else {}
    old.update(LABELS); json.dump(old, open(os.path.join(OUT, 'labels.json'), 'w'), indent=1); print(old)
