"""Find the sharpest frames with a clear face in each candidate clip (0.2 s steps), skipping OCR-text times.
usage: python3 thumb/mine.py OUT.json key key ..."""
import cv2, json, sys, numpy as np
out, keys = sys.argv[1], sys.argv[2:]
ocr = json.load(open('ocr.json')); det = cv2.FaceDetectorYN_create('thumb/yunet.onnx', '', (320, 320), 0.75)
res = {}
for k in keys:
    cap = cv2.VideoCapture(f'src/m_{k}.mp4'); fps = cap.get(cv2.CAP_PROP_FPS) or 30; n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    bad = [t for t, _ in ocr.get(k, [])]; rows = []
    step = max(1, int(round(fps * 0.2)))
    for i in range(0, n, step):
        cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read()
        if not ok: break
        t = i / fps
        if any(abs(t - b) < 0.6 for b in bad): continue
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        det.setInputSize((f.shape[1], f.shape[0])); _, fa = det.detect(f)
        faces = [tuple(int(v) for v in r[:4]) for r in (fa if fa is not None else []) if r[2] >= 60]
        sharp_all = cv2.Laplacian(g, cv2.CV_64F).var()
        if faces:
            x, y, w, h = max(faces, key=lambda r: r[2] * r[3]); x, y = max(0, x), max(0, y); roi = g[y:y + h, x:x + w]
            fs = cv2.Laplacian(roi, cv2.CV_64F).var(); rows.append(dict(t=round(t, 2), face=[int(x), int(y), int(w), int(h)], fs=round(fs, 1), sharp=round(sharp_all, 1), lum=round(float(roi.mean()), 1)))
    rows.sort(key=lambda r: -r['fs'] * (r['face'][2] / 200) ** 0.5)
    res[k] = rows[:12]; print(k, len(rows), rows[:2])
json.dump(res, open(out, 'w'), indent=0)
