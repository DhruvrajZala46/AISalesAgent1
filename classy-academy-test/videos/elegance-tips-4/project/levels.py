"""Voice vs music level, and whether cuts carry a sound effect (transient in the music stem at the cut).
usage: python3 levels.py <stem dir> <cuts file> <offset s>"""
import sys, re, numpy as np, soundfile as sf
d, cutsf, off = sys.argv[1], sys.argv[2], float(sys.argv[3])
v, sr = sf.read(f'{d}/vocals.wav'); m, _ = sf.read(f'{d}/no_vocals.wav')
v = v.mean(1); m = m.mean(1); hop = int(sr * 0.05)
def rms(x): n = len(x) // hop; return np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
rv, rm = rms(v), rms(m); dv, dm = 20 * np.log10(rv), 20 * np.log10(rm)
speech = dv > dv.max() - 25
print(f'voice {dv[speech].mean():.1f} dB | music under speech {dm[speech].mean():.1f} | music in pauses {dm[~speech].mean():.1f} | gap {dv[speech].mean() - dm[speech].mean():.1f} dB')
# transient strength of the music stem: frame-to-frame rise in dB (50 ms)
rise = np.diff(dm, prepend=dm[0]); thr = np.percentile(rise, 99)
cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', open(cutsf).read())] or [float(l.split()[0]) for l in open(cutsf) if l.strip()]
cuts = [c - off for c in cuts if off < c < off + len(v) / sr - 1]
hits = 0
for c in cuts:
    i = int(c / 0.05); w = rise[max(0, i - 3):i + 4]
    if len(w) and w.max() >= thr: hits += 1
print(f'cuts in window {len(cuts)}, cuts with a top-1% music transient {hits}, expected by chance {len(cuts) * 7 * 0.01:.1f}')
