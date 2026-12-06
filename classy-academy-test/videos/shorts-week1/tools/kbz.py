# kbz.py src out dur z0 z1 cx0 cy0 cx1 cy1 [crop=l,t,r,b fractions] -> 1080x1920 slow zoom on a 9:16 window (centre as fractions)
import sys,subprocess
from PIL import Image
src,out,dur=sys.argv[1],sys.argv[2],float(sys.argv[3]); z0,z1,cx0,cy0,cx1,cy1=map(float,sys.argv[4:10])
im=Image.open(src).convert('RGB')
if len(sys.argv)>10:
    l,t,r,b=map(float,sys.argv[10].split(',')); W,H=im.size; im=im.crop((int(l*W),int(t*H),int(r*W),int(b*H)))
W,H=im.size; wmax=min(W,H*9/16)
n=int(round(dur*30))
p=subprocess.Popen(f"ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p {out}",shell=True,stdin=subprocess.PIPE)
for i in range(n):
    t=i/max(1,n-1); t=t*t*(3-2*t)*0.5+t*0.5
    z=z0+(z1-z0)*t; cx=cx0+(cx1-cx0)*t; cy=cy0+(cy1-cy0)*t
    w=wmax/z; h=w*16/9; x=max(0,min(W-w,cx*W-w/2)); y=max(0,min(H-h,cy*H-h/2))
    p.stdin.write(im.resize((1080,1920),Image.LANCZOS,box=(x,y,x+w,y+h)).tobytes())
p.stdin.close(); p.wait()
