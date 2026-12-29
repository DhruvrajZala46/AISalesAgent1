import json, subprocess, sys
sys.path.insert(0, "/home/user/AISalesAgent1/classy-academy-test/workflow/reel-style")
from reelkit import *
SP="/tmp/claude-0/s/298871562551/scratchpad"; D=f"{SP}/squad"
CL=[(1,0.3,4.0),(2,1.0,3.75),(6,1.2,3.45),(3,0.7,4.4),(4,1.4,3.85),(5,0.8,4.1),(7,1.0,3.6),(8,1.0,4.15),(9,1.0,7.65)]
HOLD=1.3; ZOOM=0.035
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
CAP=[(0,[(0,"Remember,","plum and navy"),(4,"look incredible","together.")]),
     (1,[(0,"But adding mustard","makes them stand out.")]),
     (2,[(0,"Orange and brown","feel warm.")]),
     (3,[(0,"But adding turquoise","makes the combination"),(6,None,"gorgeous.")]),
     (4,[(0,"Pink and burgundy","feel romantic.")]),
     (5,[(0,"But adding lime green","makes the outfit pop.")]),
     (6,[(0,"Olive green and gray","look fine.")]),
     (7,[(0,"But adding burgundy","makes it feel next level.")]),
     (8,[(0,"Want Remembr to build","pairings like this"),(7,"from your","own closet?")])]
LAST=8; S1=at(8,11); S2=at(8,18)
CY=1150; ev=[]; srt=[]
for k,chs in CAP:
    for j,(i,a1,a2) in enumerate(chs):
        a=off[k] if j==0 else at(k,i); b=at(k,chs[j+1][0]) if j+1<len(chs) else (S1 if k==LAST else END(k))
        ev.append(K.caption(a1,a2).at(a,b,cy=CY)); srt.append((a,b," ".join(x for x in (a1,a2) if x)))
LOOKS=[(1,2,1,"Plum + navy + mustard"),(3,2,2,"Orange + brown + turquoise"),(5,2,3,"Pink + burgundy + lime"),(7,2,4,"Olive + gray + burgundy")]
look_win=[(at(k,i),END(k)) for k,i,_,_ in LOOKS]
for (k,i,n,lab),(a,b) in zip(LOOKS,look_win): ev.append(K.look(n,lab,tag="Look").at(a,b,cy=1400))
# Remembr signature on talking shots: after the hook, never under a Look pill or the CTA
sig=K.signature(); t=2.0; stops=look_win+[(at(8,1),T)]
for a,b in stops:
    if a-t>0.6: ev.append(Ev(sig.img).at(t,a,cy=1410,pop=False))
    t=b
ev.append(K.badge(sub="iPhone & Android").at(at(8,1),S1,cy=1410))
ev+= [K.step(1,"Tap Comments",chat=True).at(S1,S2,cy=1160),
      K.arrow((0,0),(230,120),(170,-20)).at(S1+0.15,S2,cx=820,cy=1300),
      K.badge(sub="iPhone & Android").at(S1+0.1,S2,cx=390,cy=1370),
      K.badge(sub="iPhone & Android").at(S2,T,cy=800),
      K.step(2,"Tap the blue link","on your phone").at(S2+0.08,T,cy=975),
      K.comment_card(title="First comment",page="Remembr Style",links=[("iPhone (App Store):",LINKS[0][1]),("Android (Google Play):",LINKS[1][1])]).at(S2+0.2,T,cy=1320)]
srt.append((S1,S2,"1 Tap Comments")); srt.append((S2,T,"2 Tap the blue link on your phone"))
K.render(f"{D}/clean2.mp4",ev,f"{D}/plus-one-color-remembr-style.mp4")
fmt=lambda v:f"{int(v//3600):02d}:{int(v%3600//60):02d}:{int(v%60):02d},{int(round(v%1*1000))%1000:03d}"
with open(f"{D}/plus-one-color-remembr-style-en.srt","w") as f:
    for n,(a,b,x) in enumerate(srt,1): f.write(f"{n}\n{fmt(a)} --> {fmt(b)}\n{x}\n\n")
print("total",round(T,2),"S1",round(S1,2),"S2",round(S2,2))
