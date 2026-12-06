# Ken Burns: kb.py src out dur  x0 y0 w0  x1 y1 w1   (9:16 windows in source px; linear ease)
import sys,subprocess
from PIL import Image
src,out,dur=sys.argv[1],sys.argv[2],float(sys.argv[3])
a=list(map(float,sys.argv[4:7])); b=list(map(float,sys.argv[7:10]))
im=Image.open(src).convert('RGB'); W,H=im.size
n=int(round(dur*30))
p=subprocess.Popen(f"ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p {out}",shell=True,stdin=subprocess.PIPE)
for i in range(n):
    t=i/max(1,n-1); t=t*t*(3-2*t)*0.5+t*0.5
    x,y,w=[a[k]+(b[k]-a[k])*t for k in range(3)]; w=min(w,W,H*9/16-0.01); h=w*16/9
    x=max(0,min(W-w,x)); y=max(0,min(H-h,y))
    p.stdin.write(im.resize((1080,1920),Image.LANCZOS,box=(x,y,x+w,y+h)).tobytes())
p.stdin.close(); p.wait()
