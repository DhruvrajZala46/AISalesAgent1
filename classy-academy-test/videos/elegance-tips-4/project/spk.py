"""Which voice sounds most like the channel narrator? ECAPA speaker embeddings (speechbrain/spkrec-ecapa-voxceleb)
+ median pitch. Reference = the vocals stems of the reference videos (A, B, ...)."""
import sys, glob, numpy as np, librosa, torch
from speechbrain.inference.speaker import EncoderClassifier
enc = EncoderClassifier.from_hparams(source='speechbrain/spkrec-ecapa-voxceleb', savedir='voices/ecapa', run_opts={'device': 'cpu'})
def load(p, off=0, dur=None):
    y, sr = librosa.load(p, sr=16000, mono=True, offset=off, duration=dur)
    iv = librosa.effects.split(y, top_db=30); y = np.concatenate([y[a:b] for a, b in iv]) if len(iv) else y   # speech only
    return y
def emb(y):
    segs = [y[i:i + 16000 * 6] for i in range(0, max(1, len(y) - 16000 * 6), 16000 * 6)] or [y]
    e = [enc.encode_batch(torch.tensor(s)[None]).squeeze().numpy() for s in segs if len(s) > 16000 * 2]
    e = np.mean(e, 0); return e / np.linalg.norm(e)
def f0(y):
    f, v, _ = librosa.pyin(y[:16000 * 40], fmin=80, fmax=400, sr=16000); f = f[v]; return float(np.median(f)) if len(f) else 0
refs = sorted(glob.glob('sep/out/htdemucs/*/vocals.wav'))
R = {r.split('/')[-2]: load(r) for r in refs}
RE = {k: emb(y) for k, y in R.items()}
for k in RE: print('ref', k, 'f0', round(f0(R[k])), ' A-sim', round(float(RE[k] @ list(RE.values())[0]), 3))
c = np.mean(list(RE.values()), 0); c /= np.linalg.norm(c)
for p in sorted((sys.argv[1:] or glob.glob('voices/*.mp3') + glob.glob('voices/*.wav'))):
    y = load(p); e = emb(y); print(f'{p.split("/")[-1]:22} sim {float(e @ c):.3f}  f0 {f0(y):.0f}')
