"""One line per clip use: scene, key, window, duration, vet flags, uploader, OCR text inside the window (if OCR done)."""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import edit
from scenes import Clip
v = json.load(open('vet.json')); o = json.load(open('ocr.json')) if os.path.exists('ocr.json') else {}
for s in edit.build():
    for L in s.layers:
        if not isinstance(L, Clip): continue
        k = L.key[2:]; shown = min(L.t1, s.t1) - max(L.t0, s.t0); a = L.tin; b = a + shown * L.speed
        r = v.get(k, {}); d = r.get('dur', 0)
        txt = ''
        if k in o:
            hits = [t for (tt, t) in [(x[0], x[1]) for x in o[k]] if a - 0.3 <= tt <= b + 0.3] if isinstance(o[k], list) else []
            txt = ' | '.join(sorted(set(hits)))[:90]
        else: txt = '(no ocr)'
        flag = ('OVER ' if b > d - 0.05 else '') + ','.join(r.get('bad', []))
        print(f'{s.t0:6.1f} {s.name[:16]:16s} {k:18s} {a:5.1f}-{b:5.1f}/{d:5.1f} {flag:12s} {r.get("who","?")[:40]:40s} {txt}')
