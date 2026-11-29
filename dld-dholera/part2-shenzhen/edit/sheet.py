# sheet.py VIDEO OUT.jpg [cols rows] - contact sheet of the 9:16 centre crop, sampled evenly, each tile stamped with its time
import sys, subprocess, os, tempfile
from PIL import Image, ImageDraw
v, out = sys.argv[1], sys.argv[2]; C = int(sys.argv[3]) if len(sys.argv) > 3 else 12; R = int(sys.argv[4]) if len(sys.argv) > 4 else 4
d = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
n = C*R; ts = [d*(i+0.5)/n for i in range(n)]; tw, th = 108, 192
sheet = Image.new('RGB', (C*tw, R*th), 'black'); dr = ImageDraw.Draw(sheet)
tmp = tempfile.mkdtemp()
for i, t in enumerate(ts):
    f = f'{tmp}/{i}.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',v,'-frames:v','1','-vf',f'crop=ih*9/16:ih,scale={tw}:{th}',f], check=False)
    if os.path.exists(f): sheet.paste(Image.open(f), ((i%C)*tw, (i//C)*th))
    x, y = (i%C)*tw, (i//C)*th; dr.rectangle([x, y, x+40, y+14], fill='black'); dr.text((x+2, y+1), f'{t:.0f}', fill='yellow')
sheet.save(out, quality=82); print(out, round(d,1))
