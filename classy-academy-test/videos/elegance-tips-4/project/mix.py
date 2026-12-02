# Music bed matched to the channel's own videos (et4/music): one soft piano track from 0:00 (Scott Buckley "Midvinter",
# CC BY 4.0; closest of 41 tracks to the channel bed by CLAP similarity, same note density 1.8/s, steady level),
# then "A Kind Of Hope" (same composer, CC BY 4.0) from the Number three card. Darker EQ like the reference bed
# (its energy sits mostly under 150 Hz), no ducking, no sound effects (none found on 4 reference videos),
# level set by the same meter used on the reference stems: music 19.2 dB under the voice (mean of A 15.0, B 18.6, C 21.7, D 21.3).
import subprocess, json, numpy as np, soundfile as sf
B = json.load(open('beats.json')); DUR = B['duration']; SR = 48000
bt = {b['k']: b for b in B['beats']}
EQ = 'bass=g=3:f=110:w=0.7,treble=g=-4:f=3000'
def load(f, ss=0.0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f, '-af', EQ, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
N = int(DUR * SR)
v = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'voice.wav', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
v = np.frombuffer(v, np.float32).reshape(-1, 2).copy(); v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N]
m1 = load('music/sb/Midvinter.mp3'); m2 = load('music/sb/AKindOfHope.mp3')
X = bt['s49']['s'] - 2.4            # crossfade centred on the dissolve into the "Number three" card
xf = int(3.0 * SR); a = int(X * SR) - xf // 2
mus = np.zeros((N, 2), np.float32)
L1 = min(len(m1), a + xf); mus[:L1] = m1[:L1]
ramp = np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
mus[a:a + xf] = mus[a:a + xf] * np.cos(np.linspace(0, np.pi / 2, xf))[:, None]
L2 = min(len(m2), N - a); seg = m2[:L2].copy(); seg[:xf] *= ramp; mus[a:a + L2] += seg
# slow RMS leveller so the bed stays steady (the reference bed varies ~3 dB)
w = SR * 2; rms = np.sqrt(np.convolve((mus ** 2).mean(1), np.ones(w) / w, mode='same')) + 1e-6
gain = np.clip(np.median(rms) / rms, 0.6, 1.8); gain = np.convolve(gain, np.ones(SR) / SR, mode='same'); mus *= gain[:, None]
fin = int(0.6 * SR); mus[:fin] *= np.linspace(0, 1, fin)[:, None]
fo = int((DUR - 5.0) * SR); mus[fo:] *= np.linspace(1, 0, N - fo)[:, None] ** 1.5
# the reference meter: mean of 50 ms frame levels (dB) over speech frames
hop = int(SR * 0.05)
def fr_db(x): n = len(x) // hop; return 20 * np.log10(np.sqrt((x[:n * hop].mean(1).reshape(n, hop) ** 2).mean(1) + 1e-12))
dv, dm = fr_db(v), fr_db(mus); sp = dv > dv.max() - 25
mus *= 10 ** ((dv[sp].mean() - 19.2 - dm[sp].mean()) / 20)   # A 15.0, B 18.6, C 21.7, D 21.3 dB under the voice -> mean 19.2
dm = fr_db(mus)
mix = v + mus; pk = np.abs(mix).max(); mix *= min(1.0, 0.89 / pk)
sf.write('mix.wav', mix, SR)
print(f'crossfade at {X:.1f}s; voice {dv[sp].mean():.1f} dB, music under speech {dm[sp].mean():.1f} dB, in pauses {dm[~sp & (np.arange(len(dm)) < len(dm) - 200)].mean():.1f} dB -> gap {dv[sp].mean() - dm[sp].mean():.1f} dB')
