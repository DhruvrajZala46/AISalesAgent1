"""OCR every clip use as it is shown (frame every 0.75 s of the used window, cropped like its panel): finds captions,
handles and logos, even small ones. usage: python3 tools/ocrscan.py [key ...]"""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from multiprocessing import Pool
def uses():
    import edit
    from scenes import Clip
    out = []
    for s in edit.build():
        for L in s.layers:
            if isinstance(L, Clip):
                shown = min(L.t1, s.t1) - max(L.t0, s.t0)
                out.append((s.name, L.key[2:], L.tin, L.tin + shown * L.speed, L.box[2], L.box[3], L.crop))
    return out
def scan(u):
    from rapidocr_onnxruntime import RapidOCR
    eng = RapidOCR()
    name, k, a, b, w, h, crop = u
    cr = f'crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]},' if crop else ''
    sh = 900; sw = int(sh * w / h)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.2f}', '-t', f'{max(0.4, b - a):.2f}', '-i', f'src/m_{k}.mp4', '-vf',
                          f'{cr}fps=1.33,scale={sw}:{sh}:force_original_aspect_ratio=increase,crop={sw}:{sh}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(raw) // (sw * sh * 3); hits = []
    for i in range(n):
        f = np.frombuffer(raw[i * sw * sh * 3:(i + 1) * sw * sh * 3], np.uint8).reshape(sh, sw, 3)
        r, _ = eng(f)
        for box, txt, conf in (r or []):
            if float(conf) > 0.6 and len(txt.strip()) >= 2: hits.append(f'{a + i * 0.75:.1f}s "{txt}" ({float(conf):.2f})')
    return name, k, a, b, hits
if __name__ == '__main__':
    U = uses()
    if sys.argv[1:]: U = [u for u in U if u[1] in sys.argv[1:]]
    with Pool(4) as p:
        for name, k, a, b, hits in p.imap(scan, U):
            if hits: print(f'{name:22} {k:16} {a:.1f}-{b:.1f}: ' + '; '.join(hits[:6]), flush=True)
    print('scanned', len(U), 'uses')
