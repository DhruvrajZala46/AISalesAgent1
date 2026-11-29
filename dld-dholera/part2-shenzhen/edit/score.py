# score.py - objective realism/accuracy check for ElevenLabs takes (Hindi)
# usage: python3 score.py ref.txt file1.mp3 file2.mp3 ...
import sys, re, subprocess, numpy as np, difflib, json
from faster_whisper import WhisperModel
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8',
                 download_root='/tmp/claude-0/-home-user-AISalesAgent1/5e151a5b-765c-56a2-9aa3-c4619b521787/scratchpad/models')
NUMW = set('दो हज़ार हजार बीस पैंतालीस अठारह छब्बीस सौ नौ अस्सी छह सड़सठ इक्यानवे पाँच पांच दस करोड़'.split())
def norm(s):
    s = re.sub(r'[A-Za-z0-9,.\-!?—…"\'।:;()%₹]+', ' ', s)
    s = s.replace('़', '').replace('ँ', 'ं').replace('ड़', 'ड').replace('ढ़', 'ढ')
    for a, b in [('ी', 'ि'), ('ू', 'ु'), ('ई', 'इ'), ('ऊ', 'उ'), ('ॉ', 'ा'), ('ै', 'े'), ('ौ', 'ो'), ('्', '')]: s = s.replace(a, b)
    toks = [t for t in s.split() if t and t not in {norm_w for norm_w in []}]
    return toks
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)
def yin(fr, sr, fmin=70, fmax=450, th=0.15):
    a, b = int(sr/fmax)-2, int(sr/fmin)+1; W = len(fr)//2
    d = np.array([np.sum((fr[:W]-fr[t:t+W])**2) for t in range(a, b)])
    cm = d*np.arange(1, len(d)+1)/np.maximum(np.cumsum(d), 1e-9); idx = np.where(cm < th)[0]
    if len(idx) == 0: return None
    i = idx[0]
    while i+1 < len(cm) and cm[i+1] < cm[i]: i += 1
    return sr/(a+i)
ref_raw = open(sys.argv[1]).read()
ref = [t for t in norm(ref_raw) if t not in {x.replace('़','').replace('ँ','ं') for x in NUMW}]
out = []
for f in sys.argv[2:]:
    y = load(f); sr = 16000; dur = len(y)/sr
    segs, _ = M.transcribe(y, language="hi", word_timestamps=True, condition_on_previous_text=False, vad_filter=True)
    words = [w for s in segs for w in s.words]; hyp_raw = ' '.join(w.word for w in words)
    hyp = [t for t in norm(hyp_raw) if t not in {x.replace('़','').replace('ँ','ं') for x in NUMW}]
    sm = difflib.SequenceMatcher(None, ''.join(ref), ''.join(hyp), autojunk=False)
    cer = 1 - sm.ratio()
    # speaking rate: words per second of speech (exclude pauses > 0.25s)
    gaps = [words[i+1].start - words[i].end for i in range(len(words)-1)]
    pause = sum(g for g in gaps if g > 0.25)
    yy = y/(np.abs(y).max()+1e-9); p = []
    for i in range(0, len(yy)-1400, 600):
        fr = yy[i:i+1400]
        if np.sqrt((fr**2).mean()) < 0.05: continue
        q = yin(fr, sr)
        if q: p.append(q)
    p = np.array(p); rng = 12*np.log2(np.percentile(p, 90)/np.percentile(p, 10))
    dh = 'धोलेरा' in hyp_raw or 'दोलेरा' in hyp_raw; rh = 'ढोलेरा' in hyp_raw or 'डोलेरा' in hyp_raw
    r = dict(f=f.split('/')[-1], dur=round(dur, 1), cer=round(cer, 3), wps=round(len(words)/max(dur-pause, 1), 2), pause=round(pause, 1),
             f0=round(float(np.median(p))), semis=round(float(rng), 1), dholera=('dental' if dh else '') + ('RETROFLEX' if rh else ''), hyp=hyp_raw)
    out.append(r); print(json.dumps({k: v for k, v in r.items() if k != 'hyp'}, ensure_ascii=False), '\n   ', hyp_raw[:300], flush=True)
json.dump(out, open('/tmp/score_out.json', 'w'), ensure_ascii=False, indent=1)
