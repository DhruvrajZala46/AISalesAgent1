"""Fast face mining over many clips: sequential decode, every 6th frame, YuNet on a 360-wide copy.
Keeps per clip the frames with the biggest sharp face, skipping OCR-text times. usage: python3 thumb/mine2.py OUT.json keys..."""
import cv2, json, sys, numpy as np
from multiprocessing import Pool
ocr = json.load(open('ocr.json'))
def run(k):
    det = cv2.FaceDetectorYN_create('thumb/yunet.onnx', '', (320, 320), 0.7)
    cap = cv2.VideoCapture(f'src/m_{k}.mp4'); fps = cap.get(cv2.CAP_PROP_FPS) or 30
    bad = [t for t, _ in ocr.get(k, [])]; rows = []; i = -1
    while True:
        ok = cap.grab(); i += 1
        if not ok: break
        if i % 6: continue
        ok, f = cap.retrieve()
        if not ok: break
        t = i / fps
        if any(abs(t - b) < 0.6 for b in bad): continue
        H, W = f.shape[:2]; s = 360 / W; sm = cv2.resize(f, (360, int(H * s)))
        det.setInputSize((sm.shape[1], sm.shape[0])); _, fa = det.detect(sm)
        if fa is None: continue
        r = max(fa, key=lambda r: r[2] * r[3]); x, y, w, h = [int(v / s) for v in r[:4]]
        if w < 0.12 * W: continue
        x, y = max(0, x), max(0, y); g = cv2.cvtColor(f[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY)
        fs = float(cv2.Laplacian(cv2.resize(g, (200, int(200 * h / max(w, 1)))), cv2.CV_64F).var())
        # yunet landmarks: eyes, nose, mouth corners -> yaw proxy (nose offset from eye midpoint, in eye-distance units)
        lm = r[4:14].reshape(5, 2); ex = (lm[0][0] + lm[1][0]) / 2; ed = abs(lm[1][0] - lm[0][0]) + 1e-3
        yaw = float((lm[2][0] - ex) / ed)
        rows.append(dict(t=round(t, 2), face=[x, y, w, h], fw=round(w / W, 3), fs=round(fs, 1), lum=round(float(g.mean()), 1), yaw=round(yaw, 2), sc=round(float(r[14]), 2)))
    rows.sort(key=lambda r: -r['fs'] * r['fw'] ** 0.5)
    return k, rows[:10], len(rows)
if __name__ == '__main__':
    out, keys = sys.argv[1], sys.argv[2:]
    with Pool(8) as p: res = p.map(run, keys, chunksize=2)
    json.dump({k: r for k, r, n in res if r}, open(out, 'w'))
    print(sum(1 for k, r, n in res if r), 'clips with faces of', len(keys))
