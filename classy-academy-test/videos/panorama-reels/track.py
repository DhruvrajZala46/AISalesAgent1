#!/usr/bin/env python3
"""Suggest crop keyframes for a cut: where Diana's face is, every 0.25 s (OpenCV Haar cascade, the same method as
../diana-three-of-us/build.py), smoothed and reduced to a few keyframes. Always check the result on a crop sheet.

Usage: python3 track.py <source.mkv> <start> <end> [lo hi]   (lo/hi: the crop centre's limits in source px;
       default 410-877 keeps a 405 px window inside the picture, which spans x 207-1080 in x9mukpk)
Prints a JSON list of [time, x] keyframes.
"""
import json, subprocess, sys
import numpy as np
import cv2

src, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
lo, hi = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (410.0, 877.0)
casc = [cv2.CascadeClassifier(cv2.data.haarcascades + n) for n in
        ("haarcascade_frontalface_default.xml", "haarcascade_frontalface_alt2.xml", "haarcascade_profileface.xml")]
ts, xs = [], []
for t in np.arange(a, b + 1e-6, 0.25):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "gray", "-"], capture_output=True)
    if len(r.stdout) != 1280 * 720:
        continue
    g = cv2.equalizeHist(np.frombuffer(r.stdout, np.uint8).reshape(720, 1280))
    best = None
    for c in casc:
        for (x, y, w, h) in c.detectMultiScale(g, 1.1, 5, minSize=(110, 110)):
            if best is None or w * h > best[2] * best[3]:
                best = (x, y, w, h)
    if best is not None:
        ts.append(round(float(t), 2))
        xs.append(best[0] + best[2] / 2)
if not xs:
    sys.exit("no face found")
xs = np.array(xs)
k = 5                                                  # running median over 1.25 s
sm = np.array([np.median(xs[max(0, i - k // 2): i + k // 2 + 1]) for i in range(len(xs))])
sm = np.array([sm[max(0, i - k // 2): i + k // 2 + 1].mean() for i in range(len(sm))])   # then a 1.25 s mean: a calm pan
sm = np.clip(sm, lo, hi)


def rdp(pts, eps):
    """Ramer-Douglas-Peucker: the fewest keyframes that stay within eps px of the smoothed path."""
    if len(pts) < 3:
        return pts
    (t0, x0), (t1, x1) = pts[0], pts[-1]
    d = [abs(x - (x0 + (x1 - x0) * (t - t0) / (t1 - t0 or 1))) for t, x in pts[1:-1]]
    i = int(np.argmax(d)) + 1
    if d[i - 1] > eps:
        return rdp(pts[:i + 1], eps)[:-1] + rdp(pts[i:], eps)
    return [pts[0], pts[-1]]


kf = rdp(list(zip(ts, [float(round(v)) for v in sm])), 10)
kf[0] = (round(a, 2), kf[0][1])
kf[-1] = (round(b, 2), kf[-1][1])
print(json.dumps([[t, int(x)] for t, x in kf]))
print(f"# {len(xs)} faces in {len(np.arange(a, b + 1e-6, 0.25))} samples; raw x {xs.min():.0f}-{xs.max():.0f}",
      file=sys.stderr)
