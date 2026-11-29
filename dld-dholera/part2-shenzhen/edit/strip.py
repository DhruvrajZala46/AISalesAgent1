# strip.py OUT.jpg SRC:t1,t2,... [SRC:...] - rows of centre-crop frames at given times
import subprocess, sys
from PIL import Image, ImageDraw
def strip(src, ts):
    tw, th = 90, 160; im = Image.new('RGB', (tw*len(ts), th+14)); d = ImageDraw.Draw(im)
    for i, t in enumerate(ts):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','-vf',f'crop=ih*9/16:ih,scale={tw}:{th}','/tmp/_f.jpg'])
        im.paste(Image.open('/tmp/_f.jpg'), (i*tw, 14)); d.text((i*tw+2, 1), f'{t}', fill='yellow')
    return im
rows = [strip(a.split(':')[0], [float(x) for x in a.split(':')[1].split(',')]) for a in sys.argv[2:]]
S = Image.new('RGB', (max(r.width for r in rows), sum(r.height for r in rows))); y = 0
for r in rows: S.paste(r, (0, y)); y += r.height
S.save(sys.argv[1], quality=85)
