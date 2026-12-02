"""Thumbnail frame finder.
usage: python3 tools/framefind.py OUT.jpg key[@t0-t1] ...
For each clip: sample every 0.25 s, keep frames with ONE frontal face >= 70 px, two detected eyes inside it (eyes open,
facing camera) and a sharp face (Laplacian variance). Shows the best 6 per clip, already cropped the way the thumbnail
panel will crop it (face ~110 px tall, eyes at ~21% from the top of a 427x720 panel)."""
import subprocess, sys, os, cv2, numpy as np
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
EC = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye_tree_eyeglasses.xml')
PW, PH, FH, FY = 427, 720, 92, 196

def src_of(k):
    for d in ('wcc', 'le27'):
        p = f'{ROOT}/../{d}/src/m_{k}.mp4'
        if os.path.exists(p): return p

def frames(path, t0, t1, step=0.25):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path],
                                   capture_output=True, text=True).stdout.split(','))
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-t', str(t1 - t0), '-i', path, '-vf', f'fps={1/step}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                       capture_output=True).stdout
    n = len(b) // (w * h * 3)
    for i in range(n): yield t0 + i * step, np.frombuffer(b[i * w * h * 3:(i + 1) * w * h * 3], np.uint8).reshape(h, w, 3)

def score(a):
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    f = FC.detectMultiScale(g, 1.1, 6, minSize=(55, 55))
    f = [z for z in f if 60 <= z[2] <= 165]
    if len(f) != 1: return None
    x, y, w, h = f[0]
    roi = g[y:y + int(h * 0.6), x:x + w]
    eyes = EC.detectMultiScale(roi, 1.1, 5, minSize=(int(w * 0.12), int(w * 0.12)))
    if len(eyes) < 2: return None
    sharp = cv2.Laplacian(g[y:y + h, x:x + w], cv2.CV_64F).var()
    return (x, y, w, h), sharp

def crop(a, box):
    x, y, w, h = box; H0, W0 = a.shape[:2]
    sc = max(PH / H0, PW / W0, FH / h)
    im = Image.fromarray(a).resize((round(W0 * sc), round(H0 * sc)), Image.LANCZOS)
    fx, fyc = (x + w / 2) * sc, (y + h / 2) * sc
    L = int(min(max(0, fx - PW / 2), im.width - PW)); T = int(min(max(0, fyc - FY), im.height - PH))
    return im.crop((L, T, L + PW, T + PH)), sc

if __name__ == '__main__':
    out, specs = sys.argv[1], sys.argv[2:]
    rows = []
    for sp in specs:
        k, rng = (sp.split('@') + [None])[:2]; p = src_of(k)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
        t0, t1 = (map(float, rng.split('-')) if rng else (0.0, dur))
        cand = []
        for t, a in frames(p, t0, min(t1, dur)):
            r = score(a)
            if r: cand.append((r[1], t, r[0], a))
        cand.sort(key=lambda c: -c[0]); pick = []
        for c in cand:
            if all(abs(c[1] - q[1]) > 0.6 for q in pick): pick.append(c)
            if len(pick) == 6: break
        rows.append((k, sorted(pick, key=lambda c: c[1])))
    tw, th = 171, 288
    s = Image.new('RGB', (6 * tw + 120, len(rows) * (th + 16)), 'black'); d = ImageDraw.Draw(s)
    for r, (k, pick) in enumerate(rows):
        y = r * (th + 16); d.text((2, y + 120), k, fill='yellow')
        for i, (sh, t, box, a) in enumerate(pick):
            im, sc = crop(a, box)
            s.paste(im.resize((tw, th)), (120 + i * tw, y + 16))
            d.text((120 + i * tw + 2, y + 2), f'{t:.2f} up{sc:.2f} s{sh:.0f}', fill='white' if sc <= 1.6 else 'red')
    s.save(out, quality=88); print('saved', out, [(k, len(p)) for k, p in rows])
