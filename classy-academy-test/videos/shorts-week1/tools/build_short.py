# build_short.py spec.json -> silent Short in the Classy Elegance look (serif text, CE monogram, piano bed)
import json, subprocess, sys, os, numpy as np
S=json.load(open(sys.argv[1])); name=S["name"]; F="fonts/PlayfairDisplay.ttf"; FS="fonts/CormorantSC-Regular.ttf"
def run(c): subprocess.run(c,shell=True,check=True)
os.makedirs(f"seg/{name}",exist_ok=True); D=f"seg/{name}"
lst=open(f"{D}/list.txt","w")
for k,g in enumerate(S["segs"]):
    c,s,d,mode=g["clip"],g["start"],g["dur"],g.get("mode","fill"); pre=(g["crop"]+",") if g.get("crop") else ""
    sl=g.get("slow",1); pre=(f"setpts={sl}*PTS," if sl!=1 else "")+pre   # "slow": 2 plays the real clip at half speed (no frames invented)
    if mode=="fill":
        fc=f"[0:v]{pre}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30"
    else:
        fc=(f"[0:v]{pre}split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.12[bg];"
            f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2-60,setsar=1,fps=30")
    run(f"ffmpeg -nostdin -v error -y -ss {s} -t {round(d/sl,3)} -i raw/{c}.mp4 -an -filter_complex \"{fc}\" -c:v libx264 -crf 16 -pix_fmt yuv420p {D}/s{k}.mp4")
    lst.write(f"file 's{k}.mp4'\n")
lst.close()
run(f"ffmpeg -nostdin -v error -y -f concat -safe 0 -i {D}/list.txt -c copy {D}/body.mp4")
TOTAL=round(sum(g["dur"] for g in S["segs"]),3)
dt=[]
for i,t in enumerate(S["texts"]):
    a,b=t["a"],min(t["b"],TOTAL); y=t["y"]; size=t.get("size",78); font=t.get("font") or (FS if t.get("small") else F)
    open(f"{D}/t{i}.txt","w").write(t["text"])
    alpha=(f"'if(gt(t,{b}-0.2),({b}-t)/0.2,1)'" if a==0 else f"'if(lt(t,{a}+0.25),(t-{a})/0.25,if(gt(t,{b}-0.2),({b}-t)/0.2,1))'")
    dt.append(f"drawtext=fontfile={font}:textfile={D}/t{i}.txt:fontsize={size}:fontcolor={t.get('color','white')}:shadowcolor=black@{t.get('sa',0.75)}:shadowx=0:shadowy=4:"
              f"borderw={t.get('bw',2)}:bordercolor=black@{t.get('ba',0.25)}:"+(f"box=1:boxcolor={t.get('boxcolor','black')}@{t['box']}:boxborderw={t.get('bb',22)}:" if t.get('box') else "")+f"x=(w-text_w)/2:y={y}:enable='between(t,{a},{b})':alpha={alpha}")
m=S["music"]; V=S.get("voice")
SH=S.get("shade"); ish=(4 if V else 3)
base=(f"[0:v][{ish}:v]overlay=0:0[sh];" if SH else "")   # optional soft shade (assets/shade.png) for bright footage
cur="[sh]" if SH else "[0:v]"; LY=S.get("layers",[]); li=ish+(1 if SH else 0)
for k,l in enumerate(LY):   # full-frame transparent PNG layers (CTA cards), faded in at a, shown until b
    base+=f"[{li+k}:v]format=rgba,fade=t=in:st={l['a']}:d=0.3:alpha=1[ly{k}];{cur}[ly{k}]overlay=0:0:enable='between(t,{l['a']},{l.get('b',TOTAL)})'[lo{k}];"; cur=f"[lo{k}]"
fc=f"[1:v]scale=120:-1,format=rgba,colorchannelmixer=aa={S.get('logo_a',0.85)}[lg];{base}{cur}{','.join(dt) if dt else 'null'}[v0];[v0][lg]overlay=(W-w)/2:{S.get('logo_y',95)}[v]"
af=f"[2:a]atrim=start={m['start']}:duration={TOTAL},asetpts=PTS-STARTPTS,afade=t=in:st=0:d={m.get('fadein',0.4)},afade=t=out:st={TOTAL-m.get('fadeout',1.6)}:d={m.get('fadeout',1.6)},volume={m.get('gain',4)}dB[a]"
if V:
    af=(f"[2:a]atrim=start={m['start']}:duration={TOTAL},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.4,afade=t=out:st={TOTAL-1.6}:d=1.6,volume={m.get('gain',-15)}dB[mu];"
        f"[3:a]aresample=48000,apad,atrim=duration={TOTAL},volume={V.get('gain',2)}dB[vo];[mu]aresample=48000[mu2];[vo][mu2]amix=inputs=2:duration=first:normalize=0[a]")
os.makedirs("out",exist_ok=True)
vin=f"-i {V['file']}" if V else ""
if SH: vin+=" -loop 1 -i assets/shade.png"
for l in S.get("layers",[]): vin+=f" -loop 1 -i {l['file']}"
run(f"ffmpeg -nostdin -v error -y -i {D}/body.mp4 -i assets/logo_ce.png -i assets/{m['file']}.mp3 {vin} -filter_complex \"{fc};{af}\" -map \"[v]\" -map \"[a]\" "
    f"-c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart -t {TOTAL} out/{name}.mp4")
for ts in S.get("check",[]):
    run(f"ffmpeg -nostdin -v error -y -ss {ts} -i out/{name}.mp4 -frames:v 1 -vf scale=360:-2 chk/{name}_{ts}.jpg")
from PIL import Image, ImageDraw
ims=[Image.open(f"chk/{name}_{ts}.jpg") for ts in S.get("check",[])]
if ims:
    sh=Image.new('RGB',(sum(i.width+4 for i in ims),ims[0].height+20),'white'); x=0
    for ts,i in zip(S["check"],ims): sh.paste(i,(x,20)); ImageDraw.Draw(sh).text((x+3,3),f"{ts}s",fill='black'); x+=i.width+4
    sh.save(f"chk/{name}_sheet.jpg",quality=85)
print("built", name, TOTAL)
