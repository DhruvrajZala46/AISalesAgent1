import json, subprocess, sys
sys.path.insert(0, "/home/user/AISalesAgent1/classy-academy-test/workflow/reel-style")
from reelkit import *
SP="/tmp/claude-0/s/298871562551/scratchpad"; D=f"{SP}/combo3"
CL=[(1,0.3,3.6),(2,0.4,3.45),(3,0.3,3.05),(4,1.2,4.4),(5,0.4,3.0),(6,0.5,3.5),(7,1.0,3.45),(8,0.2,3.3),(9,0.25,8.0)]
HOLD=1.2; ZOOM=0.035
tr=json.load(open(f"{D}/tr.json"))
def lufs(u):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",f"{D}/u{u}.mp4","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])
inp=[];fc="";cat="";off=[];T=0
for k,(u,s,e) in enumerate(CL):
    last=k==len(CL)-1; d=e-s+(HOLD if last else 0); off.append(T); T+=d; N=round(d*24)
    inp+=["-i",f"{D}/u{u}.mp4"]
    fc+=(f"[{k}:v]trim={s}:{e},setpts=PTS-STARTPTS,fps=24,"+(f"tpad=stop_mode=clone:stop_duration={HOLD}," if last else "")+
         f"scale=2160:3840:flags=lanczos,zoompan=z='1+{ZOOM}*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=24,format=yuv420p,setsar=1[v{k}];")
    fc+=(f"[{k}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={-20-lufs(u):.1f}dB,"
         f"afade=t=in:d=0.02,afade=t=out:st={e-s-0.04:.3f}:d=0.04"+(f",apad=pad_dur={HOLD}" if last else "")+f"[a{k}];")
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
CAP=[(0,[(0,"Recuerda: el negro","con blanco"),(5,"se ve","clásico.")]),
     (1,[(0,"pero el negro","con arena"),(5,"se ve","old money.")]),
     (2,[(0,"El azul marino","con gris"),(5,"se ve","formal.")]),
     (3,[(0,"pero el azul marino","con caramelo"),(6,"se ve","lujoso.")]),
     (4,[(0,"El verde oliva","con negro"),(5,"se ve","básico.")]),
     (5,[(0,"pero el verde oliva","con crema"),(6,"se ve","elegante.")]),
     (6,[(0,"El borgoña","con negro"),(4,"se ve","serio.")]),
     (7,[(0,"pero el borgoña","con beige"),(5,"se ve","poderoso.")]),
     (8,[(0,"Y si quieres que Remembr","arme combinaciones así"),(7,"con tu propia ropa","cada mañana,")])]
LAST=8; REM,CTA1,CTA2=4,13,20
CY=1150; ev=[]; srt=[]
for k,chs in CAP:
    for j,(i,a1,a2) in enumerate(chs):
        a=off[k] if j==0 else at(k,i); b=at(k,chs[j+1][0]) if j+1<len(chs) else (at(LAST,CTA1) if k==LAST else END(k))
        ev.append(K.caption(a1,a2).at(a,b,cy=CY)); srt.append((a,b,f"{a1} {a2}"))
LOOKS=[(1,5,1,"Negro + arena"),(3,6,2,"Azul marino + caramelo"),(5,6,3,"Verde oliva + crema"),(7,5,4,"Borgoña + beige")]
look_win=[(at(k,i),END(k)) for k,i,_,_ in LOOKS]
for (k,i,n,lab),(a,b) in zip(LOOKS,look_win): ev.append(K.look(n,lab).at(a,b,cy=1400))
# Remembr signature on talking shots: after the hook, never under a Look pill or the CTA
sig=K.signature(); t=2.0; stops=look_win+[(at(LAST,REM),T)]
for a,b in stops:
    if a-t>0.6: ev.append(Ev(sig.img).at(t,a,cy=1410,pop=False))
    t=b
S1,S2=at(LAST,CTA1),at(LAST,CTA2)
ev.append(K.badge().at(at(LAST,REM),S1,cy=1410))
ev+= [K.step(1,"Toca Comentarios",chat=True).at(S1,S2,cy=1160),
      K.arrow((0,0),(230,120),(170,-20)).at(S1+0.15,S2,cx=820,cy=1300),
      K.badge().at(S1+0.1,S2,cx=390,cy=1370),
      K.badge().at(S2,T,cy=800),
      K.step(2,"Toca el enlace azul","de tu celular").at(S2+0.08,T,cy=975),
      K.comment_card().at(S2+0.2,T,cy=1320)]
srt.append((S1,S2,"1 Toca Comentarios")); srt.append((S2,T,"2 Toca el enlace azul de tu celular"))
K.render(f"{D}/clean2.mp4",ev,f"{D}/combinaciones-lujo-remembr-style.mp4")
fmt=lambda v:f"{int(v//3600):02d}:{int(v%3600//60):02d}:{int(v%60):02d},{int(round(v%1*1000))%1000:03d}"
with open(f"{D}/combinaciones-lujo-remembr-style-es.srt","w") as f:
    for n,(a,b,x) in enumerate(srt,1): f.write(f"{n}\n{fmt(a)} --> {fmt(b)}\n{x}\n\n")
print("total",round(T,2),"S1",round(S1,2),"S2",round(S2,2))
