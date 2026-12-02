"""Articulation rate (words per minute of actual speaking, pauses over 0.3 s removed) and pause stats; saves word timings."""
import sys, json, numpy as np, librosa
from faster_whisper import WhisperModel
m = WhisperModel('small.en', device='cpu', compute_type='int8')
for p in sys.argv[1:]:
    a, _ = librosa.load(p, sr=16000)
    segs, _ = m.transcribe(a, word_timestamps=True, beam_size=5)
    W = [dict(w=w.word.strip(), s=round(w.start, 3), e=round(w.end, 3)) for s in segs for w in s.words]
    if 'el_part' in p: json.dump(W, open(p.replace('.mp3', '_words.json'), 'w'))
    g = np.array([W[i + 1]['s'] - W[i]['e'] for i in range(len(W) - 1)])
    talk = (W[-1]['e'] - W[0]['s']) - g[g > 0.3].sum()
    end = [W[i]['w'][-1] in '.?!' for i in range(len(W) - 1)]
    sp = g[np.array(end)]; cp = g[np.array([W[i]['w'][-1] == ',' for i in range(len(W) - 1)])]
    print(f'{p.split("/")[-2] if "vocals" in p else p.split("/")[-1]:18} artic {len(W) / talk * 60:.0f} wpm | sentence pause mean {sp.mean():.2f} med {np.median(sp):.2f} | comma mean {cp.mean():.2f} med {np.median(cp):.2f} | n {len(W)}')
