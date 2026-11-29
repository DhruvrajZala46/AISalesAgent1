# shotqa.py shots.json outprefix - 3 frames (10/50/90%) of every prepared shot, 4 shots per row, 6 rows per sheet
import sys, json, subprocess, os, tempfile
from PIL import Image, ImageDraw
S = json.load(open(sys.argv[1])); pre = sys.argv[2]; tw, th = 120, 213; per = 24
tmp = tempfile.mkdtemp()
for page in range(0, len(S), per):
    sub = S[page:page + per]; rows = (len(sub) + 3) // 4
    sheet = Image.new('RGB', (4 * 3 * tw + 3 * 8, rows * (th + 16)), 'black'); dr = ImageDraw.Draw(sheet)
    for j, (t0, t1, key, ss, f) in enumerate(sub):
        d = t1 - t0; X = (j % 4) * (3 * tw + 8); Yy = (j // 4) * (th + 16)
        dr.text((X + 2, Yy + 2), f'#{page + j + 1} {t0:.1f}-{t1:.1f} {key}@{ss}', fill='yellow')
        for k, fr in enumerate([0.08, 0.5, 0.92]):
            o = f'{tmp}/{page + j}_{k}.jpg'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{d * fr:.2f}', '-i', f, '-frames:v', '1', '-vf', f'scale={tw}:{th}', o])
            if os.path.exists(o): sheet.paste(Image.open(o), (X + k * tw, Yy + 16))
    out = f'{pre}_{page // per + 1}.jpg'; sheet.save(out, quality=85); print(out)
