"""usage: python3 tools/dense.py OUT.jpg key ...  -> a frame every 0.5 s for each clip (to find clean windows)"""
import subprocess,sys
from PIL import Image,ImageDraw
out,keys=sys.argv[1],sys.argv[2:]; tw,th,per=64,114,36
rows=[]
for k in keys:
    src=f'src/m_{k}.mp4'
    b=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf',f'fps=2,scale={tw}:{th}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=len(b)//(tw*th*3); fr=[Image.frombytes('RGB',(tw,th),b[i*tw*th*3:(i+1)*tw*th*3]) for i in range(n)]
    for j in range(0,n,per): rows.append((k,j,fr[j:j+per]))
s=Image.new('RGB',(per*tw+90,len(rows)*(th+12)),'black'); d=ImageDraw.Draw(s)
for r,(k,j,fr) in enumerate(rows):
    y=r*(th+12); d.text((2,y+40),k[:13],fill='yellow')
    for i,im in enumerate(fr):
        s.paste(im,(90+i*tw,y+12)); 
        if (j+i)%2==0: d.text((90+i*tw+2,y),f'{(j+i)/2:.0f}',fill='white')
s.save(out,quality=85)
