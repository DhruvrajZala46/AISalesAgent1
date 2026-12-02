import subprocess, sys, io
from PIL import Image, ImageDraw
out, keys = sys.argv[1], sys.argv[2:]; w = 300
rows = []
for k in keys:
    p = f'src/m_{k}.mp4'
    d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
    fr = []
    for f in (0.1, 0.4, 0.7, 0.95):
        b = subprocess.run(['ffmpeg','-v','error','-ss',f'{d*f:.2f}','-i',p,'-frames:v','1','-vf',f'scale={w}:-2','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
        fr.append(Image.open(io.BytesIO(b)).convert('RGB'))
    rows.append((k, fr))
hh = max(f.height for _, F in rows for f in F)
s = Image.new('RGB', (2 * (4 * w + 10), ((len(rows) + 1) // 2) * (hh + 20)), 'white'); dr = ImageDraw.Draw(s)
for i, (k, F) in enumerate(rows):
    x0, y0 = (i % 2) * (4 * w + 10), (i // 2) * (hh + 20); dr.text((x0 + 3, y0 + 3), k, fill='red')
    for j, f in enumerate(F): s.paste(f, (x0 + j * w, y0 + 18))
s.save(out, quality=88); print(out)
