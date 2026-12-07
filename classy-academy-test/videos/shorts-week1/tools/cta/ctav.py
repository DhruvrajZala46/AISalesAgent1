# ctav.py NAME NUM VARIANT -> NAME_cta.json + layers/: five CTA designs to test (B card, C steps, D banner+steps, E question+pill)
import sys, json, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
n,num,V=sys.argv[1],sys.argv[2],sys.argv[3]
PLAY='fonts/PlayfairDisplay.ttf'; INTER='/usr/share/fonts/opentype/inter/Inter-Regular.otf'; EMO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'; DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1080,1920; gold=(236,205,140,255)
BOYS=("What she said about her boys","is on her secret tapes…"); GEN=("Diana secretly recorded tapes","about her real life…")
COPY={"53":("What she said about that night","is on her secret tapes…"),"49":("What she said about Camilla","is on her secret tapes…"),
"65":("She secretly recorded tapes","about her marriage…"),"66":("What was she really thinking?","She said it on her secret tapes…"),
"55":("She said much more","on her secret tapes…"),"56":GEN,"57":GEN,"61":GEN,"59":("What she felt that night","is on her secret tapes…"),
"67":("What she felt in that marriage","is on her secret tapes…"),"60":("Before this, she secretly","recorded tapes about it all…"),
"62":BOYS,"63":BOYS,"64":BOYS,"68":BOYS}
def pf(size,var='Medium'):
    f=ImageFont.truetype(PLAY,size)
    try: f.set_variation_by_name(var)
    except Exception: pass
    return f
def emoji(ch,h):
    im=Image.new('RGBA',(160,160),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=ImageFont.truetype(EMO,109),embedded_color=True)
    im=im.crop(im.getbbox()); r=h/im.height; return im.resize((int(im.width*r),int(h)),Image.LANCZOS)
def text_c(im,xy,s,f,fill='white',anchor='mm'):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+2,xy[1]+4),s,font=f,fill=(0,0,0,230),anchor=anchor,stroke_width=3,stroke_fill=(0,0,0,230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); ImageDraw.Draw(im).text(xy,s,font=f,fill=fill,anchor=anchor)
def numc(im,k,x,y,r=38):
    d=ImageDraw.Draw(im); d.ellipse((x-r,y-r,x+r,y+r),fill=gold); d.text((x,y+2),str(k),font=pf(int(r*1.35),'Bold'),fill=(30,25,20),anchor='mm')
def arrow(im,x0,y0,xm,ym,x1,y1,w=12):
    ad=ImageDraw.Draw(im); pts=[((1-t)**2*x0+2*(1-t)*t*xm+t**2*x1,(1-t)**2*y0+2*(1-t)*t*ym+t**2*y1) for t in [i/40 for i in range(41)]]
    ad.line(pts,fill=gold,width=w,joint='curve'); ang=math.atan2(pts[-1][1]-pts[-4][1],pts[-1][0]-pts[-4][0]); tip=pts[-1]; L=52
    ad.polygon([tip,(tip[0]-L*math.cos(ang-0.5),tip[1]-L*math.sin(ang-0.5)),(tip[0]-L*math.cos(ang+0.5),tip[1]-L*math.sin(ang+0.5))],fill=gold)
def fit(lines,size,maxw=940,var='Medium'):
    while max(pf(size,var).getlength(l) for l in lines)>maxw: size-=2
    return size
def headline_box(im,lines,yc,size=70):
    size=fit(lines,size,900); lh=size*1.3; d=ImageDraw.Draw(im); y0=yc-lh*(len(lines)-1)/2
    wmax=max(pf(size).getlength(l) for l in lines)
    d.rounded_rectangle((W/2-wmax/2-40,y0-lh/2-18,W/2+wmax/2+40,y0+lh*(len(lines)-1)+lh/2+18),28,fill=(0,0,0,165))
    for i,l in enumerate(lines): text_c(im,(W/2,y0+i*lh),l,pf(size))
def steps_panel(im,y0):
    d=ImageDraw.Draw(im); d.rounded_rectangle((70,y0,1010,y0+205),30,fill=(0,0,0,175))
    f=pf(58,'SemiBold'); numc(im,1,140,y0+55); text_c(im,(195,y0+55),'Tap our name below',f,anchor='lm')
    numc(im,2,140,y0+150); text_c(im,(195,y0+150),'Then tap the first link',f,anchor='lm')
    arrow(im,110,y0+215,70,y0+290,150,y0+340)
def card(im,cy0):
    cx0,cx1,cy1=90,860,cy0+360; cd=ImageDraw.Draw(im); cd.rounded_rectangle((cx0,cy0,cx1,cy1),30,fill=(246,240,228,245))
    cd.ellipse((cx0+40,cy0+45,cx0+160,cy0+165),fill=(12,12,12)); cd.text((cx0+100,cy0+105),'CE',font=pf(50),fill='white',anchor='mm')
    cd.text((cx0+190,cy0+75),'TheClassyElegance',font=pf(44,'Bold'),fill=(25,22,20),anchor='lm')
    cd.text((cx0+190,cy0+135),'Stories of grace, royal history...',font=ImageFont.truetype(INTER,28),fill=(95,90,85),anchor='lm')
    lf=ImageFont.truetype(INTER,40); lx,ly=cx0+60,cy0+245; cd.text((lx+10,ly),'lnk.bio/TheClassyElegance',font=lf,fill=(30,95,210),anchor='lm')
    tw=lf.getlength('lnk.bio/TheClassyElegance'); cd.rounded_rectangle((lx-20,ly-45,lx+tw+35,ly+45),40,outline=(214,40,40),width=7)
    im.alpha_composite(emoji('\U0001F446',110),(int(lx+tw-40),ly+40))
def new(): return Image.new('RGBA',(W,H),(0,0,0,0))
S=json.load(open(n+".json")); tot=round(sum(g["dur"] for g in S["segs"]),3)
DUR={"B":4.5,"C":4.0,"D":3.8,"E":3.8}[V]
end=[t for t in S["texts"] if min(t["b"],tot)>=tot-0.3]
blk=max([t["a"] for t in end] or [0]); a=max(round(tot-DUR,2),blk)
if tot-a<DUR-0.05:   # give the CTA its reading time: let the last real clip run a little longer
    ext=round(DUR-(tot-a),2); g=S["segs"][-1]; src=float(subprocess.run(f"ffprobe -v error -show_entries format=duration -of csv=p=0 raw/{g['clip']}.mp4",shell=True,capture_output=True,text=True).stdout)
    room=(src-g["start"])*g.get("slow",1)-g["dur"]
    if room<ext: g["slow"]=round(g.get("slow",1)*(g["dur"]+ext)/max(g["dur"]+room,0.1),2)
    g["dur"]=round(g["dur"]+ext,2); new_tot=round(sum(x["dur"] for x in S["segs"]),3)
    for t in S["texts"]:
        if t["b"]>=tot-0.3 and t["b"]<90: t["b"]=new_tot
    tot=new_tot
P=f"layers/{num}{V}"; L=[]; l1,l2=COPY[num]
if V=="B":
    a1=new(); ImageDraw.Draw(a1).rectangle((0,0,W,H),fill=(0,0,0,140)); size=fit([l1,l2],72)
    for i,l in enumerate([l1,l2]): text_c(a1,(W/2,330+i*size*1.3),l,pf(size))
    a2=new(); numc(a2,1,150,1420); text_c(a2,(200,1420),'Tap our name',pf(64,'SemiBold'),fill=gold,anchor='lm'); arrow(a2,120,1470,60,1540,150,1610)
    a3=new(); numc(a3,2,150,610); text_c(a3,(200,610),'Then tap the link',pf(64,'SemiBold'),fill=gold,anchor='lm'); card(a3,670)
    L=[(a1,a),(a2,a+0.6),(a3,a+1.2)]
elif V in ("C","D"):
    c1=new(); headline_box(c1,[l1,l2],330); c2=new(); steps_panel(c2,1405); L=[(c1,a),(c2,a+0.5)]
    if V=="D":
        d0=new(); f=pf(48,'SemiBold'); txt='Her secret tapes: tap our name'; tw=f.getlength(txt)+50; x0=(W-tw-90)/2
        ImageDraw.Draw(d0).rounded_rectangle((x0-20,215,x0+tw+110,305),45,fill=(0,0,0,170)); d0.alpha_composite(emoji('\U0001F92B',58),(int(x0+5),231))
        text_c(d0,(x0+85,260),txt,f,anchor='lm'); text_c(d0,(x0+85+tw-30,262),'↓',ImageFont.truetype(DJ,52),anchor='mm'); L=[(d0,round(tot*0.4,2),a)]+L
elif V=="E":
    top=any(1000<=t["y"]<=1520 for t in end); Y0=300 if top else 1090
    e1=new(); g=Image.new('L',(1,H))
    for yy in range(H): g.putpixel((0,yy),int(max(0,min(175,(yy-850)/400*175))) if not top else int(max(0,min(175,(760-yy)/300*175))))
    e1.putalpha(g.resize((W,H))); f=pf(fit([l1],72,960,'SemiBold'),'SemiBold'); text_c(e1,(W/2,Y0),l1,f); text_c(e1,(W/2,Y0+90),l2,pf(fit([l2],54,960),),fill=gold)
    e2=new(); d=ImageDraw.Draw(e2); bf=pf(62,'Bold'); bt='TAP OUR NAME'; bw=bf.getlength(bt)+70; YB=Y0+175
    d.rounded_rectangle((W/2-bw/2-50,YB,W/2+bw/2+50,YB+110),55,fill=gold); d.text((W/2-35,YB+55),bt,font=bf,fill=(25,20,15),anchor='mm'); d.text((W/2+bw/2-25,YB+57),'↓',font=ImageFont.truetype(DJ,64),fill=(25,20,15),anchor='mm')
    text_c(e2,(W/2,YB+175),'then tap the first link',pf(50)); L=[(e1,a),(e2,a+0.6)]
S["layers"]=[]
for k,(im,ta,*tb) in enumerate(L):
    im.save(f"{P}_{k}.png"); S["layers"].append({"file":f"{P}_{k}.png","a":ta,"b":(tb[0] if tb else tot)})
S["name"]=n.replace("_v2","")+"_cta"; S["check"]=[round(tot-0.4,2)]+([round(tot*0.55,2)] if V=="D" else [])
json.dump(S,open(S["name"]+".json","w"),ensure_ascii=False,indent=1); print(S["name"],V,"total",tot,"cta from",a)
