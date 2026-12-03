# Music bed (01-EDIT-DNA.md): the channel plays ONE soft piano/pad track under every video (videos A, B, C and the new
# "7 Things Elegant Ladies Never Do in Public" share the same recording), steady, ~19 dB under the voice, no ducking,
# no sound effects. Closest openly licensed match out of 201 Scott Buckley tracks + 17 Kevin MacLeod tracks (CLAP
# similarity to the channel's own stem, then energy bands, note density and tempo): "Echoes Of Home" by Scott Buckley
# (CC BY 4.0): 64% of energy below 150 Hz (channel 86%), 2.0 notes/s (2.1), 70 bpm (68), centroid 822 Hz (868).
# The video is 9:17 and the track 4:52, so it plays twice: a 3 s crossfade at 4:41 (just before card six) into the
# track's own opening bars, the most similar point found (chroma 0.67, level within 1.8 dB). Darker EQ toward the
# channel bed. Level by the same meter used on the reference stems: 19.2 dB under the voice.
import subprocess, json, numpy as np, soundfile as sf
B = json.load(open('beats.json')); DUR = B['duration']; SR = 48000
EQ = 'bass=g=3:f=110:w=0.7,treble=g=-4:f=3000'
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', EQ, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
N = int(DUR * SR)
v = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'voice.wav', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
v = np.frombuffer(v, np.float32).reshape(-1, 2).copy(); v = np.pad(v, ((0, max(0, N - len(v))), (0, 0)))[:N]
m = load('music/full/EchoesOfHome.mp3')
X, Y, XF = 281.0, 3.75, 3.0                       # loop: track 281.0 s -> track 3.75 s, 3 s equal-power crossfade
a = int((X - XF / 2) * SR); xf = int(XF * SR); y0 = int((Y - XF / 2) * SR)
mus = np.zeros((N, 2), np.float32); mus[:a + xf] = m[:a + xf]
mus[a:a + xf] *= np.cos(np.linspace(0, np.pi / 2, xf))[:, None]
L2 = min(len(m) - y0, N - a); seg = m[y0:y0 + L2].copy(); seg[:xf] *= np.sin(np.linspace(0, np.pi / 2, xf))[:, None]
mus[a:a + L2] += seg
w = SR * 2; rms = np.sqrt(np.convolve((mus ** 2).mean(1), np.ones(w) / w, mode='same')) + 1e-6
gain = np.clip(np.median(rms) / rms, 0.6, 1.8); gain = np.convolve(gain, np.ones(SR) / SR, mode='same'); mus *= gain[:, None]
fin = int(0.6 * SR); mus[:fin] *= np.linspace(0, 1, fin)[:, None]
fo = int((DUR - 5.0) * SR); mus[fo:] *= np.linspace(1, 0, N - fo)[:, None] ** 1.5
hop = int(SR * 0.05)
def fr_db(x): n = len(x) // hop; return 20 * np.log10(np.sqrt((x[:n * hop].mean(1).reshape(n, hop) ** 2).mean(1) + 1e-12))
dv, dm = fr_db(v), fr_db(mus); sp = dv > dv.max() - 25
mus *= 10 ** ((dv[sp].mean() - 19.2 - dm[sp].mean()) / 20); dm = fr_db(mus)
mix = v + mus; mix *= min(1.0, 0.89 / np.abs(mix).max())
sf.write('mix.wav', mix, SR)
print(f'voice {dv[sp].mean():.1f} dB, music under speech {dm[sp].mean():.1f} dB, in pauses {dm[~sp][:-200].mean():.1f} dB -> {dv[sp].mean() - dm[sp].mean():.1f} dB under')
