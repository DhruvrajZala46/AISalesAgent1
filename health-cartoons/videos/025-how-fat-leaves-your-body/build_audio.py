# 025: lines anchored to the reference's line start times (a line starts at its reference time, or right after the previous
# line if that one runs long); story events (EV) are the reference's cut and gag times, shifted where our audio drifted.
# SFX follow the reference's sound map (demucs split + AudioSet labels, LEARNINGS row 34); music = pizzicato/double-bass bed
# about 27 dB under the voice, like the reference.
import numpy as np, subprocess, json, re, difflib
SR=44100; FPS=30; END=148.5
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
W=json.load(open('words.json'))
L=[l.rstrip('\n').split('\t') for l in open('lines.tsv') if l.strip()]
clean=lambda t: re.sub(r'\[[^\]]*\]\s*','',t)
A={}; START={}; lines=[]
for n,who,r0,r1,txt in L:
    k=f'{n}_{who}'; a=load(f'proc/{k}.wav')
    act=a[np.abs(a)>0.01]; db=20*np.log10(np.sqrt((act**2).mean())+1e-9); A[k]=a*10**(float(np.clip((-19-db)*.8,-6,10))/20)
end=0
for n,who,r0,r1,txt in L:
    k=f'{n}_{who}'; gap=-0.4 if k=='35x_ex' else 0.08
    s=max(float(r0),end+gap); START[k]=round(s,3); end=s+len(A[k])/SR
N=int(END*SR); voice=np.zeros(N,np.float32)
norm=lambda w: re.sub(r"[^a-z0-9']","",w.lower())
for n,who,r0,r1,txt in L:
    k=f'{n}_{who}'; a=A[k]; t0=START[k]; i=int(t0*SR); voice[i:i+len(a)]+=a[:max(0,N-i)]
    hop=SR//FPS; env=[float(np.sqrt((a[j:j+hop]**2).mean())) for j in range(0,len(a),hop)]
    mx=max(env) or 1; env=[round(min(1,e/mx*1.35),3) for e in env]
    sw=clean(txt).split(); ww=W[k]; sm=difflib.SequenceMatcher(a=[norm(x) for x in sw],b=[norm(x[2]) for x in ww],autojunk=False)
    times=[None]*len(sw)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag in('equal','replace'):
            for q in range(i2-i1):
                if j2>j1: j=j1+min(q*(j2-j1)//max(1,i2-i1),j2-j1-1); times[i1+q]=(ww[j][0],ww[j][1])
    for q in range(len(sw)):
        if times[q] is None:
            prev=next((times[p] for p in range(q-1,-1,-1) if times[p]),None); nxt=next((times[p] for p in range(q+1,len(sw)) if times[p]),None)
            s=prev[1] if prev else (nxt[0]-.3 if nxt else 0); e=nxt[0] if nxt else s+.3; times[q]=(s,max(e,s+.12))
    words=[[round(t0+s,3),round(t0+e,3),re.sub(r"[^A-Za-z0-9'\-]","",w).upper()] for w,(s,e) in zip(sw,times)]
    lines.append({'id':k,'who':who,'t0':t0,'dur':round(len(a)/SR,3),'env':env,'words':[w for w in words if w[2]]})
ST=START; d=lambda k: ST[k]-float(next(l[2] for l in L if f'{l[0]}_{l[1]}'==k))   # drift of a line vs the reference
EV=dict(
 info=2.67, glow=2.75, arrow=3.3, cloud=4.0, drop=4.5, what=ST['02_grp']-.06, wide1=6.38, zoom=8.0, cave=9.0,
 cWide=9.6, cBlood=13.75, cFat=15.08, flex=19.3, orb=19.95, cBlood2=20.67, cFat2=24.67, tilt=27.3, sparkle=28.4, cMed=30.04,
 walk=33.2, kneel=33.95, kiss=ST['09_blood'], cFat3=35.79, strain=ST['10_fat']+2.45, cNavel=38.0, pop=38.55, cFA=39.58, land=39.88, form=40.13,
 cShake=42.38, cWide2=44.29, cBlood3=47.04, cDoor=48.71, doorOpen=48.95, exit=49.35, slam=50.5, room2=50.75, room2b=52.45,
 mDoor=53.33, faIn=53.62, bloodIn=53.92, mWide=57.4, mCU=59.08, faCU=63.67, mWide2=64.96, squash=65.2, jump=65.75, gulp=66.35,
 mChew=67.0, mSpace=68.4, lab1=68.6, lab2=69.2, lab3=69.8, mCU2=71.88, pop2=72.42, mHype=73.17, b4=73.5, b7=74.0, b54=74.5,
 h1=74.62, h2=75.38, h3=76.08, mGroup=77.0, lblCO2=78.1, h2oCU=79.62+d('21_h2o'), lblH2O=80.0+d('21_h2o'), shake2=82.42+d('22_co2'),
 mWide3=83.83+d('23_blood'), toVan=84.6+d('23_blood'), drive=86.83+d('23_blood'),
 road=90.29, arrive=91.7, winCU=94.88, hopOut=97.58, hop=98.0, walk2=98.6, h2oCU2=100.75, drvCU=102.21, fingers=ST['28_blood']+1.6,
 h2oCU3=106.42, roadWide=109.33, leave=111.2, sign=113.33, office=114.29, escort=115.3, suction=116.67, onPlat=118.0,
 count=ST['33_co2'], button=ST['33y_co2']-.18, suck=ST['33y_co2']-.05, peek=ST['33y_co2']+.35, laughCam=ST['34_lw']-.1,
 exCU=125.12, exhale=ST['35x_ex']+2.05, co2CU=ST['36_co2']-.14, exCU2=ST['37_ex']+.14, skin=ST['38_h2o']-.63,
 fall=ST['39_h2o']+.94, floor=ST['39_h2o']+1.94, splash=ST['39_h2o']+2.6, cta=ST['39_h2o']+3.4)
EV={k:round(float(v),3) for k,v in EV.items()}
# ---------------- sound effects ----------------
sfx=np.zeros(N,np.float32)
def S(f,t,g,dur=None,start=0.0,rate=1.0):
    a=load(f if '/' in f else '../../assets/sfx/'+f); a=a[int(start*SR):]
    if rate!=1.0: a=np.interp(np.arange(0,len(a),rate),np.arange(len(a)),a).astype(np.float32)
    if dur: a=a[:int(dur*SR)].copy(); fl=min(len(a),int(.12*SR)); a[-fl:]*=np.linspace(1,0,fl)
    pk=np.abs(a).max() or 1; a=a/pk*g
    i=max(0,int(t*SR)); n=min(len(a),N-i); sfx[i:i+n]+=a[:n]
def put(a,t):
    i=max(0,int(t*SR)); n=min(len(a),N-i); sfx[i:i+n]+=a[:n].astype(np.float32)
x_=lambda d: np.arange(int(d*SR))/SR
def tick(t,g,f0=900): x=x_(.07); put((np.sin(2*np.pi*f0*x)*np.exp(-x*70)+.5*np.sin(2*np.pi*f0*2.4*x)*np.exp(-x*110))*g,t)
def thud(t,g): x=x_(.16); put((np.sin(2*np.pi*(120*x-200*x*x))*np.exp(-x*26)+.2*np.random.RandomState(int(t*1000)).randn(len(x))*np.exp(-x*160))*g,t)
def boom(t,g,d=1.2): x=x_(d); put((np.sin(2*np.pi*(55*x-8*x*x))*np.exp(-x*3.2)+.3*np.sin(2*np.pi*110*x)*np.exp(-x*6))*g,t)
def beep(t,f,g,d=.16): x=x_(d); a=np.sign(np.sin(2*np.pi*f*x))*.35+np.sin(2*np.pi*f*x)*.65; a*=np.minimum(1,np.minimum(x/.01,(d-x)/.02)); put(a*g,t)
def chime_up(t,g,notes=(523,659,784,1047,1319),step=.09):
    for i,f in enumerate(notes): x=x_(.5); put((np.sin(2*np.pi*f*x)+.3*np.sin(2*np.pi*2*f*x))*np.exp(-x*7)*g,t+i*step)
def sweep(t,f0,f1,g,d):   # cartoon slide whistle / zip
    x=x_(d); f=np.exp(np.linspace(np.log(f0),np.log(f1),len(x))); ph=2*np.pi*np.cumsum(f)/SR; a=np.sin(ph)*np.minimum(1,np.minimum(x/.02,(d-x)/.05)); put(a*g,t)
def noise_band(t0,t1,g,lo,hi,am=0,amf=0,rise=False,seed=1):
    n=int((t1-t0)*SR); r=np.random.RandomState(seed).randn(n).astype(np.float32); F=np.fft.rfft(r); fr=np.fft.rfftfreq(n,1/SR); F[(fr<lo)|(fr>hi)]=0; a=np.fft.irfft(F,n); a/=np.abs(a).max()+1e-9
    x=np.arange(n)/SR; env=np.minimum(1,np.minimum(x/.15,(t1-t0-x)/.2)); env=np.clip(env,0,1)
    if am: env*=1-am+am*(.5+.5*np.sin(2*np.pi*amf*x))
    if rise: env*=np.linspace(.2,1,n)
    put(a*env*g,t0)
def engine(t0,t1,g):
    x=np.arange(int((t1-t0)*SR))/SR; f=58+6*np.sin(2*np.pi*.7*x); ph=2*np.pi*np.cumsum(f)/SR; a=(np.sign(np.sin(ph))*.3+np.sin(ph)*.7+.4*np.sin(2*ph))*(.8+.2*np.sin(2*np.pi*9*x))
    env=np.minimum(1,np.minimum(x/.3,(t1-t0-x)/.4)); put(a*env*g,t0)
E=EV
# hook: bike whirr, glow pop, arrow whistle, cloud and drop pops, the WHAT impact, the dive into the belly
for a,b in [(0,2.67),(6.38,8.0)]: noise_band(a,b,.05,300,1800,am=.7,amf=1.6,seed=3)
S('2364.mp3',E['glow'],.35); S('616.mp3',E['arrow'],.35,.9); S('2358.mp3',E['cloud'],.35); S('2357.mp3',E['drop'],.35)
S('772.mp3',E['what']-.02,.55,.8); S('2894.mp3',E['what']+.05,.35,.6)
S('1492.mp3',E['zoom'],.45,1.0); boom(E['cave']-.05,.55)
# the fat cave
thud(9.3,.35); S('1884.mp3',16.3,.25,.6); S('1886.mp3',18.6,.22,.6); S('1464.mp3',E['flex'],.3,.5); S('2358.mp3',E['orb'],.3); chime_up(E['orb']+.05,.12)
boom(24.6,.35,.9); S('2256.mp3',E['sparkle'],.3); S('2357.mp3',29.4,.25)
for i in range(4): tick(E['walk']+i*.2,.18,700)
S('2364.mp3',E['kiss']+.05,.3); S('2256.mp3',E['kiss']+.45,.25)
S('2890.mp3',E['pop'],.45,.6); S('2920.mp3',E['land'],.4,.5); S('1884.mp3',E['form'],.3,.6)
S('2894.mp3',42.45,.3,.5); S('2182.mp3',E['slam'],.5,.6)
noise_band(E['room2'],E['mDoor'],.05,300,1800,am=.7,amf=1.6,seed=4)
# the muscle
S('2182.mp3',E['faIn'],.45,.5); thud(E['faIn']+.8,.35); [tick(E['bloodIn']+.25+i*.3,.12,600) for i in range(4)]
for i in range(4): beep(59.4+i*1.1,880,.12); beep(59.55+i*1.1,660,.1)
S('2894.mp3',E['jump'],.6,.7); S('2828.mp3',E['gulp'],.4,.6)
for i in range(5): S('2945.mp3',E['mChew']+i*.26,.22,.25)
S('732.mp3',E['mSpace'],.25,3.4); S('1321.mp3',E['mSpace']+.3,.25,3.0)
for k in ('lab1','lab2','lab3'): S('2357.mp3',E[k],.3)
S('2359.mp3',E['pop2'],.35,.8); S('772.mp3',E['mHype'],.4,.6); chime_up(E['b4'],.16,(392,523,659,784,1047,1319,1568),.1); S('2256.mp3',E['b54'],.3)
S('616.mp3',E['lblCO2'],.3,.8); S('616.mp3',E['lblH2O'],.3,.8); S('2894.mp3',E['shake2']+.1,.3,.5)
for i in range(6): tick(E['toVan']+i*.28,.15,650)
S('2182.mp3',E['drive']-.15,.4,.5)
# the bloodstream ride and the lungs stop
engine(E['drive'],E['road']+1.6,.10); S('1321.mp3',E['drive']+.4,.25,3.0); noise_band(E['drive'],E['road'],.05,80,600,seed=5)
S('1464.mp3',E['road']+.1,.35,.6); noise_band(E['arrive']-.4,E['arrive']+.45,.18,1800,5200,seed=6); S('1321.mp3',E['arrive']-.2,.25,1.0)
S('2358.mp3',E['hop'],.35)
for i in range(8): tick(E['walk2']+i*.25,.2,520+60*(i%2))
S('2256.mp3',107.2,.25); S('2894.mp3',108.7,.25,.5)
engine(E['leave']-.6,E['sign'],.12); S('1492.mp3',E['leave']+.4,.35,.9); S('1321.mp3',E['leave']+1.0,.25,1.2)
S('772.mp3',E['sign'],.25,.5)
# the lungs: escort, platform, the button, the vacuum
S('1884.mp3',E['escort'],.25,.5)
for i in range(6): tick(E['suction']+.2+i*.24,.16,560)
S('2894.mp3',117.6,.3,.4); S('2894.mp3',E['onPlat'],.3,.4)
S('2364.mp3',120.25,.25); S('2364.mp3',E['button'],.45)
noise_band(E['suck'],E['suck']+.9,.45,200,4000,rise=True,seed=7); S('3024.mp3',E['suck'],.35,1.0)
# back in the room: exhale, CO2 floats, the sweat drop slides, splash, outro
noise_band(E['exCU'],E['exCU']+1.5,.04,300,1800,am=.7,amf=1.6,seed=8)
S('616.mp3',E['exhale'],.3,.9); chime_up(E['co2CU']+.2,.1,(523,659,784,1047))
S('2357.mp3',E['skin']+.25,.3); S('2894.mp3',E['skin']+.7,.25,.4); sweep(E['skin']+1.0,1400,500,.16,1.4); S('2890.mp3',E['fall']-.85,.3,.5)
sweep(E['fall'],900,350,.12,.9); S('2890.mp3',E['splash'],.5,.7); S('2920.mp3',E['splash']+.05,.35,.4)
S('2359.mp3',E['cta'],.35,.9); chime_up(E['cta']+.1,.14,(523,659,784,1047,1319))
# ---------------- music: double bass / cello / pizzicato bed, quiet like the reference ----------------
mus=np.tile(load('../../assets/music/mixkit-508.mp3'),6)[:N]; mus*=10**(-24/20); fl=int(1.5*SR); mus[-fl:]*=np.linspace(1,0,fl); fi=int(.4*SR); mus[:fi]*=np.linspace(0,1,fi)
act=np.convolve((np.abs(voice)>0.02).astype(np.float32),np.ones(int(.25*SR),np.float32)/int(.25*SR),'same'); mus*=10**(-4*np.clip(act*4,0,1)/20)
for name,b in [('voice',voice),('sfx',sfx),('music',mus)]:
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',f'{name}.wav'],input=np.clip(b,-1,1).tobytes())
data={'end':END,'lines':lines,'ev':EV,'start':START}
open('data.js','w').write('window.DATA='+json.dumps(data)+';'); json.dump(data,open('data.json','w'))
print('lines',len(lines),'speech end',round(max(l['t0']+l['dur'] for l in lines),2))
