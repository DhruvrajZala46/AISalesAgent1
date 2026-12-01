"""usage: python3 tools/sheet.py OUT.jpg key1 key2 ...  -> 7 frames per clip, readable size"""
import subprocess,sys
from PIL import Image,ImageDraw
out,keys=sys.argv[1],sys.argv[2:]; n=7; tw,th=126,224
s=Image.new('RGB',(n*tw,len(keys)*(th+14)),'black'); d=ImageDraw.Draw(s)
for r,k in enumerate(keys):
    src=f'src/m_{k}.mp4'
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
    for i in range(n):
        t=dur*(i+0.5)/n
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',src,'-frames:v','1','-vf',f'scale={tw}:{th}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if len(b)==tw*th*3: s.paste(Image.frombytes('RGB',(tw,th),b),(i*tw,r*(th+14)+14))
        d.text((i*tw+2,r*(th+14)+1),f'{k} {t:.1f}',fill='yellow')
s.save(out,quality=88)
