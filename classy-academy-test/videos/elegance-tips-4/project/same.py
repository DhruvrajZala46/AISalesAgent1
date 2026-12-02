"""Is it the same music track? Slide a 20 s chroma window of track X over track Y and report the best match."""
import sys, numpy as np, librosa
def chroma(p):
    y, sr = librosa.load(p, sr=22050, mono=True)
    c = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=2048); c = c / (np.linalg.norm(c, axis=0, keepdims=True) + 1e-9); return c, sr / 2048
A, fa = chroma(sys.argv[1]); B, fb = chroma(sys.argv[2])
L = int(20 * fa); best = (0, 0, 0)
for s in range(0, A.shape[1] - L, int(10 * fa)):
    w = A[:, s:s + L]
    for t in range(0, B.shape[1] - L, 2):
        sc = float((w * B[:, t:t + L]).sum() / L)
        if sc > best[0]: best = (sc, s / fa, t / fb)
print(f'best 20 s chroma match {best[0]:.3f} (X at {best[1]:.0f}s, Y at {best[2]:.0f}s); >0.9 = same recording, ~0.6 = same style')
