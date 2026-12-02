"""Every clip use in the edit, exactly as used: a frame every 0.5 s of its source window (tin .. tin + shown*speed),
cropped the way the panel shows it. Flags windows that run past the end of the source (frozen last frame).
usage: python3 tools/segsheet.py OUTPREFIX [per_sheet]"""
import sys, os, subprocess, io
sys.path.insert(0, os.path.dirname(__file__))
import edit
from scenes import Clip
from PIL import Image, ImageDraw
pre = sys.argv[1]; per = int(sys.argv[2]) if len(sys.argv) > 2 else 14
rows = []; warn = []
for s in edit.build():
    for L in s.layers:
        if not isinstance(L, Clip): continue
        k = L.key[2:]; p = f'src/m_{k}.mp4'
        if os.environ.get('ONLY') and k not in os.environ['ONLY'].split(','): continue
        d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
        shown = min(L.t1, s.t1) - max(L.t0, s.t0); a = L.tin; b = L.tin + shown * L.speed
        if b > d - 0.05: warn.append(f'{k}: window {a:.1f}-{b:.1f} runs past the end ({d:.1f}s)')
        x, y, w, h = L.box; tw = 60; th = int(tw * h / w)
        cr = f'crop={L.crop[2]}:{L.crop[3]}:{L.crop[0]}:{L.crop[1]},' if L.crop else ''
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{a:.2f}', '-t', f'{max(0.5, b - a):.2f}', '-i', p, '-vf',
                              f'{cr}fps=2,scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        n = len(raw) // (tw * th * 3)
        fr = [Image.frombytes('RGB', (tw, th), raw[i * tw * th * 3:(i + 1) * tw * th * 3]) for i in range(n)]
        rows.append((f'{s.name[:14]} {k} {a:.1f}-{b:.1f}', fr, th))
for j in range(0, len(rows), per):
    R = rows[j:j + per]; W0 = 1900; Hs = sum(max(r[2], 60) + 14 for r in R)
    im = Image.new('RGB', (W0, Hs), 'black'); dr = ImageDraw.Draw(im); y = 0
    for lab, fr, th in R:
        dr.text((2, y), lab, fill='yellow')
        for i, f in enumerate(fr[:29]): im.paste(f, (240 + i * 57 if False else 240 + i * 57, y + 12)) if False else im.paste(f.resize((55, int(55 * th / 60))), (240 + i * 57, y + 12))
        y += max(th, 60) + 14
    im.save(f'{pre}_{j // per + 1}.jpg', quality=85)
print(len(rows), 'uses ->', (len(rows) + per - 1) // per, 'sheets'); print('\n'.join(warn) or 'no window runs past its source')
