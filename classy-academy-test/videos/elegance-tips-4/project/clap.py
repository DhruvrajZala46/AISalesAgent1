"""Perceptual 'sounds like' ranking: CLAP audio embeddings (laion/clap-htsat-unfused) of 10 s windows.
Reference = the channel's music stem (videos A and B, same track). Score = mean cosine similarity of each candidate's
windows to the reference centroid."""
import sys, glob, json, numpy as np, librosa, torch
from transformers import ClapModel, ClapProcessor
M = ClapModel.from_pretrained('laion/clap-htsat-unfused').eval(); P = ClapProcessor.from_pretrained('laion/clap-htsat-unfused')
def emb(p, off, dur, n):
    y, sr = librosa.load(p, sr=48000, mono=True, offset=off, duration=dur)
    wins = [y[i:i + 480000] for i in range(0, max(1, len(y) - 480000), max(1, (len(y) - 480000) // n))][:n]
    with torch.no_grad():
        e = M.get_audio_features(**P(audio=wins, sampling_rate=48000, return_tensors='pt'))
        if not torch.is_tensor(e):
            e = getattr(e, 'audio_embeds', None) if getattr(e, 'audio_embeds', None) is not None else e.pooler_output
            if e.shape[-1] != 512: e = M.audio_projection(e)
    e = torch.nn.functional.normalize(e, dim=-1).numpy(); return e
ref = np.concatenate([emb(f'sep/out/htdemucs/{v}/no_vocals.wav', 0, 115, 8) for v in ('A_neverwear', 'B_lookexpensive')])
c = ref.mean(0); c /= np.linalg.norm(c)
print('ref self-sim', round(float((ref @ c).mean()), 3))
out = []
for p in sorted(glob.glob('music/cand/*.mp3') + glob.glob('music/sb/*.mp3')):
    e = emb(p, 15, 120, 6); out.append((round(float((e @ c).mean()), 3), p.split('/')[-1]))
for s, n in sorted(out, reverse=True): print(s, n)
