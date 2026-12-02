"""Energy-based pause measurement (same method for the reference stems and our voice): silent runs > 80 ms between speech."""
import sys, numpy as np, librosa
for p in sys.argv[1:]:
    y, sr = librosa.load(p, sr=16000, duration=150)
    e = np.convolve(np.abs(y), np.ones(160) / 160, 'same'); thr = max(0.004, np.percentile(e, 95) * 0.06); sil = e < thr
    nz = np.where(~sil)[0]; i, b = nz[0], nz[-1]; runs = []
    while i < b:
        if sil[i]:
            j = i
            while j < b and sil[j]: j += 1
            if j - i > 0.08 * sr: runs.append((j - i) / sr)
            i = j
        else: i += 1
    r = np.array(runs); sh = r[r < 0.6]; lo = r[(r >= 0.6) & (r < 1.6)]
    print(f'{p.split("/")[-2] if "vocals" in p else p.split("/")[-1]:18} short pauses n {len(sh)} med {np.median(sh):.2f} | long pauses n {len(lo)} med {np.median(lo):.2f} mean {lo.mean():.2f} | pause share {r.sum() / ((b - nz[0]) / sr) * 100:.0f}%')
