# split.py out dur top.jpg cx,cy bot.jpg cx,cy "Top label" "Bottom label" [zoom] -> 1080x1920 then/now split:
#  top panel 0-870, dark band 870-1050 (caption goes here), bottom panel 1050-1920; slow opposite zooms; small-caps labels
import sys,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
out,dur=sys.argv[1],float(sys.argv[2]); ti,tc,bi,bc,tl,bl=sys.argv[3:9]; Z=float(sys.argv[9]) if len(sys.argv)>9 else 1.08
PW,PH=1080,870; B0,B1=870,1050
def load(p):
    im=Image.open(p).convert('RGB'); return im
T=load(ti); Bm=load(bi); tcx,tcy=map(float,tc.split(',')); bcx,bcy=map(float,bc.split(','))
FS=ImageFont.truetype('fonts/CormorantSC-Regular.ttf',44)
ov=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(ov)
d.rectangle((0,B0,1080,B1),fill=(14,12,10,255)); d.rectangle((0,B0,1080,B0+3),fill=(214,184,120,255)); d.rectangle((0,B1-3,1080,B1),fill=(214,184,120,255))
def pill(x,y,s):
    w=FS.getlength(s); sh=Image.new('RGBA',(1080,1920),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    sd.rounded_rectangle((x-18,y-8,x+w+18,y+52),26,fill=(0,0,0,150)); ov.alpha_composite(sh)
    ImageDraw.Draw(ov).text((x,y),s,font=FS,fill=(255,255,255,255))
pill(36,B0-80,tl); pill(36,B1+26,bl)
def win(im,cx,cy,z):
    W,H=im.size; asp=PW/PH
    w=min(W,H*asp)/z; h=w/asp; x=max(0,min(W-w,cx*W-w/2)); y=max(0,min(H-h,cy*H-h/2))
    return im.resize((PW,PH),Image.LANCZOS,box=(x,y,x+w,y+h))
n=int(round(dur*30))
p=subprocess.Popen(f"ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p {out}",shell=True,stdin=subprocess.PIPE)
for i in range(n):
    t=i/max(1,n-1); t=t*t*(3-2*t)*0.5+t*0.5
    fr=Image.new('RGBA',(1080,1920),(0,0,0,255))
    fr.paste(win(T,tcx,tcy,1+(Z-1)*t),(0,0)); fr.paste(win(Bm,bcx,bcy,Z-(Z-1)*t),(0,B1))
    fr.alpha_composite(ov); p.stdin.write(fr.convert('RGB').tobytes())
p.stdin.close(); p.wait()
