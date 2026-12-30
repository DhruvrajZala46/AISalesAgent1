# "Smooth" format: no captions, soft dissolves between colour families, a slide reveal for each upgrade,
# wordless colour swatches, Remembr badge + first-comment card at the end.
import subprocess, sys
SP="/tmp/claude-0/s/298871562551/scratchpad"; D=f"{SP}/lav"
sys.path.insert(0,"/home/user/AISalesAgent1/classy-academy-test/workflow/reel-style")
from reelkit import *
from PIL import Image, ImageDraw, ImageFilter
# (clip, start, end, swatch colours, upgraded?)  order: plain pair -> "but" upgrade
LAV,WHT,GRY,BUR,BLK,BEI,YEL,CHO=(196,178,226),(246,244,238),(146,148,150),(112,26,38),(24,24,26),(214,194,163),(246,226,138),(82,52,36)
CL=[(3,0.85,3.45,[LAV,WHT],0),(1,0.75,4.0,[LAV,GRY],1),
    (4,0.6,3.55,[BUR,BLK],0),(5,1.05,4.0,[BUR,BEI],1),
    (7,0.8,3.4,[YEL,WHT],0),(6,0.85,4.6,[YEL,CHO],1),
    (2,0.85,8.04,None,0)]
X=0.4  # transition length
TR=["smoothleft","fade","smoothleft","fade","smoothleft","fade"]  # into clip k+1
inp=[];fc=[]
for k,(u,a,b,_,_) in enumerate(CL):
    inp+=["-i",f"{D}/u{u}.mp4"]
    fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=24,format=yuv420p,setsar=1[v{k}]")
    fc.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,loudnorm=I=-18:TP=-2:LRA=11,aresample=48000[a{k}]")
dur=[b-a for _,a,b,_,_ in CL]; off=[0.0]
vl,al="v0","a0"; t=dur[0]
for k in range(1,len(CL)):
    o=t-X; off.append(o)
    fc.append(f"[{vl}][v{k}]xfade=transition={TR[k-1]}:duration={X}:offset={o:.3f}[vx{k}]")
    fc.append(f"[{al}][a{k}]acrossfade=d={X}:c1=tri:c2=tri[ax{k}]")
    vl,al=f"vx{k}",f"ax{k}"; t=o+dur[k]
T=t
fc.append(f"[{al}]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(fc),"-map",f"[{vl}]","-map","[a]",
  "-c:v","libx264","-preset","slow","-crf","16","-c:a","aac","-b:a","192k","-ar","48000",f"{D}/clean.mp4"],check=True)

def swatch(cols, up):
    r=58; gap=34; w=len(cols)*2*r+(len(cols)-1)*gap+80; h=2*r+80
    im=Image.new("RGBA",(w,h),(0,0,0,0)); sh=Image.new("RGBA",(w,h),(0,0,0,0)); ds=ImageDraw.Draw(sh)
    xs=[40+r+i*(2*r+gap) for i in range(len(cols))]; cy=h//2
    for x in xs: ds.ellipse((x-r,cy-r+6,x+r,cy+r+6),fill=(0,0,0,90))
    im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(9))); d=ImageDraw.Draw(im)
    ring=GOLD if up else (255,255,255)
    for x,c in zip(xs,cols):
        d.ellipse((x-r,cy-r,x+r,cy+r),fill=ring+(255,)); d.ellipse((x-r+7,cy-r+7,x+r-7,cy+r-7),fill=c+(255,))
    if up:  # small gold sparkle above the pair
        sx,sy=w-30,22
        d.polygon([(sx,sy-16),(sx+4,sy-4),(sx+16,sy),(sx+4,sy+4),(sx,sy+16),(sx-4,sy+4),(sx-16,sy),(sx-4,sy-4)],fill=GOLD+(255,))
    return im
K=Kit(f"{SP}/kitcache",icon=f"{SP}/ref/icon_a.jpg")
ev=[]
for k,(u,a,b,cols,up) in enumerate(CL):
    if cols:
        t0=off[k]+(0.15 if k==0 else X); t1=off[k]+dur[k]-(X if k<len(CL)-1 else 0)
        ev.append(Ev(swatch(cols,up)).at(t0,t1,cy=250))
c=off[-1]; L=c+(4.86-0.85)  # "I left the link…"
ev.append(K.badge(sub="iPhone & Android").at(c+X,L,cy=1560))
ev.append(K.badge(sub="iPhone & Android").at(L,T,cy=1020))
ev.append(K.comment_card(title="First comment",page="Remembr Style",
          links=[("iPhone (App Store):",LINKS[0][1]),("Android (Google Play):",LINKS[1][1])]).at(L+0.15,T,cy=1340))
K.render(f"{D}/clean.mp4",ev,f"{D}/color-upgrades-smooth.mp4")
print("total",round(T,2),"offs",[round(x,2) for x in off])
