import json, subprocess, sys
sys.path.insert(0, "/home/user/AISalesAgent1/classy-academy-test/workflow/reel-style")
from reelkit import *
SP="/tmp/claude-0/s/298871562551/scratchpad"; D=f"{SP}/black40"
CL=[(1,0.05,15.0)]
HOLD=1.8; ZOOM=0.035
tr=json.load(open(f"{D}/tr.json"))
def lufs(u):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",f"{D}/u{u}.mp4","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
inp=[];fc="";cat="";off=[];T=0
for k,(u,s,e) in enumerate(CL):
    last=k==len(CL)-1; d=e-s+(HOLD if last else 0); off.append(T); T+=d; N=round(d*24)
    inp+=["-i",f"{D}/u{u}.mp4"]
    fc+=(f"[{k}:v]trim={s}:{e},setpts=PTS-STARTPTS,fps=24,"+(f"tpad=stop_mode=clone:stop_duration={HOLD}," if last and HOLD>0 else "")+
         f"scale=2160:3840:flags=lanczos,zoompan=z='1+{ZOOM}*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24,format=yuv420p,setsar=1[v{k}];")
    fc+=(f"[{k}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={-20-lufs(u):.1f}dB,"
         f"afade=t=in:d=0.02,afade=t=out:st={e-s-0.04:.3f}:d=0.04"+(f",apad=pad_dur={HOLD}" if last and HOLD>0 else "")+f"[a{k}];")
    cat+=f"[v{k}][a{k}]"
fc+=f"{cat}concat=n={len(CL)}:v=1:a=1[v][ax];[ax]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
if not __import__("os").path.exists(f"{D}/clean2.mp4"): subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-preset","slow","-crf","16",
                "-c:a","aac","-b:a","192k","-ar","48000",f"{D}/clean2.mp4"],check=True)
def on(u): return next(i for i,x in enumerate(tr[str(u)]["rms"]) if x>-30)/10
def at(k,i):
    u,s,e=CL[k]; x=on(u) if i==0 else tr[str(u)]["words"][i][1]
    return off[k]+max(0,x-s-0.05)
END=lambda k: off[k]+(T-off[k] if k==len(CL)-1 else CL[k][2]-CL[k][1])
K=Kit(f"{SP}/kitcache", icon=f"{SP}/ref/icon_a.jpg")
CAP=[(0,[(0,"Notice how this","dark neckline"),(5,"can feel","a bit heavy,"),(10,"but with","a simple change,"),
          (15,"this warm ivory","silk blouse"),(20,"instantly brightens","her face."),(24,"It's elegant, fluid","and perfectly timeless."),(30,None,"What a transformation.")])]
LAST=0; S1=13.95; S2=S1+1.3; CHG=6.08-0.05
CY=1150; ev=[]; srt=[]
for k,chs in CAP:
    for j,(i,a1,a2) in enumerate(chs):
        a=off[k] if j==0 else at(k,i); b=at(k,chs[j+1][0]) if j+1<len(chs) else S1
        ev.append(K.caption(a1,a2).at(a,b,cy=CY)); srt.append((a,b," ".join(x for x in (a1,a2) if x)))
ev.append(K.look("","Skip black near your face",tag="Over 40?").at(0.0,3.2,cy=1400))
ev.append(K.look("","All black near the face",tag="Before").at(3.3,CHG,cy=1400))
ev.append(K.look("","Ivory near the face",tag="After").at(CHG+0.1,at(0,30),cy=1400))
ev.append(K.badge(sub="iPhone & Android").at(at(0,30),S1,cy=1410))
ev+= [K.step(1,"Tap Comments",chat=True).at(S1,S2,cy=1160),
      K.arrow((0,0),(230,120),(170,-20)).at(S1+0.15,S2,cx=820,cy=1300),
      K.badge(sub="iPhone & Android").at(S1+0.1,S2,cx=390,cy=1370),
      K.badge(sub="iPhone & Android").at(S2,T,cy=800),
      K.step(2,"Tap the blue link","on your phone").at(S2+0.08,T,cy=975),
      K.comment_card(title="First comment",page="Remembr Style",
          links=[("iPhone (App Store):",LINKS[0][1]),("Android (Google Play):",LINKS[1][1])]).at(S2+0.2,T,cy=1320)]
srt.append((S1,S2,"1 Tap Comments")); srt.append((S2,T,"2 Tap the blue link on your phone"))
K.render(f"{D}/clean2.mp4",ev,f"{D}/black-near-face-remembr-style.mp4")
fmt=lambda v:f"{int(v//3600):02d}:{int(v%3600//60):02d}:{int(v%60):02d},{int(round(v%1*1000))%1000:03d}"
with open(f"{D}/black-near-face-remembr-style-en.srt","w") as f:
    for n,(a,b,x) in enumerate(srt,1): f.write(f"{n}\n{fmt(a)} --> {fmt(b)}\n{x}\n\n")
print("total",round(T,2))
