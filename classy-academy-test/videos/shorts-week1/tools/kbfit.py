# kbfit.py src out dur zoom_end  -> native-aspect slow zoom, width 1080
import sys,subprocess
from PIL import Image
src,out,dur,z=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
im=Image.open(src).convert('RGB'); W,H=im.size
ow=1080; oh=int(round(1080*H/W/2))*2
n=int(round(dur*30))
p=subprocess.Popen(f"ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgb24 -s {ow}x{oh} -r 30 -i - -c:v libx264 -crf 15 -pix_fmt yuv420p {out}",shell=True,stdin=subprocess.PIPE)
for i in range(n):
    t=i/max(1,n-1); s=1+(z-1)*t; w=W/s; h=H/s; x=(W-w)/2; y=(H-h)*0.35
    p.stdin.write(im.resize((ow,oh),Image.LANCZOS,box=(x,y,x+w,y+h)).tobytes())
p.stdin.close(); p.wait()
