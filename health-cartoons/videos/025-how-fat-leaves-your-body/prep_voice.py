# 025: pick the best take per line (whisper, then pitch range), pitch per character, trim silence, and fit each line
# into the reference's slot for that line (its start time to the next line's start), so every beat lands where the reference's does.
import json, subprocess, numpy as np, parselmouth
S=json.load(open('takes/scores.json'))
L=[l.rstrip('\n').split('\t') for l in open('lines.tsv') if l.strip()]
# v2 cast (29 Nov): narrator/exerciser Pedro, Blood Ivan +2.5 st, H2O Denisse, lung workers Luis Carlos +0.5 st
SHIFT={'nar':0,'grp':0,'blood':2.5,'fat':-1.5,'fa':2.5,'mus':0,'co2':0,'h2o':0,'lw':0.5,'ex':0}
FORCE={'33_co2':'b','02_grp':'a','35x_ex':'a','39_h2o':'a'}   # 39 b sounds like "Please subscribe"
PRE={'35x_ex':'atrim=start=5.0','09_blood':'atrim=end=0.9'}   # keep the last two pants + the exhale; one kiss only
POST={'34_lw':'atrim=start=0.55'}   # drop the lead-in breath
def f0(path):
    p=parselmouth.Sound(path).to_pitch(pitch_floor=60,pitch_ceiling=900).selected_array['frequency']; p=p[p>0]
    return float(np.median(p)) if len(p) else 0
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
subprocess.run(['mkdir','-p','proc']); rec={}
starts=[float(l[2]) for l in L]
for i,(n,role,r0,r1,txt) in enumerate(L):
    k=f'{n}_{role}'; a,b=S[f'takes/{k}a.mp3'],S[f'takes/{k}b.mp3']
    t=FORCE.get(k) or ('a' if (a['wer'],-a['range'])<=(b['wer'],-b['range']) else 'b')
    src=f'takes/{k}{t}.mp3'; st=SHIFT[role]; r=2**(st/12)
    trim="silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.02,areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse"
    pre=f"asetrate=44100*{r:.4f},aresample=44100,atempo={1/r:.4f},{trim}"
    if k in PRE: pre=f"{PRE[k]},asetpts=PTS-STARTPTS,"+pre
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',pre,'-ac','1','-ar','44100','proc/_tmp.wav'])
    d0=dur('proc/_tmp.wav')
    nxt=next((s for s in starts[i+1:] if s>float(r0)+.05),148.5)
    slot=max(0.6,nxt-float(r0)-0.12)
    tp=min(1.25,max(1.0,d0/slot))
    post=f',{POST[k]},asetpts=PTS-STARTPTS' if k in POST else ''
    subprocess.run(['ffmpeg','-v','error','-y','-i','proc/_tmp.wav','-af',f'atempo={tp:.4f}{post}','-ac','1','-ar','44100',f'proc/{k}.wav'])
    d=dur(f'proc/{k}.wav')
    rec[k]={'take':t,'f0':round(f0(src)*r),'shift_st':st,'tempo':round(tp,3),'dur':round(d,2),'ref_start':float(r0),'slot':round(slot,2)}
    print(f"{k:9s} {t} f0 {rec[k]['f0']:4d}  dur {d0:5.2f}->{d:5.2f}  slot {slot:5.2f} tempo {tp:.2f}{'  OVER' if d>slot+.05 else ''}")
subprocess.run(['rm','-f','proc/_tmp.wav'])
json.dump(rec,open('voice_proc.json','w'),indent=1)
