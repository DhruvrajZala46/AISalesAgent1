"""Music-bed fingerprint: where the energy sits, how busy it is, how steady it is.
usage: python3 feat.py file [file ...]   (prints one JSON line per file)"""
import sys, json, numpy as np, librosa
def feat(p, off=20, dur=100):
    y, sr = librosa.load(p, sr=22050, mono=True, offset=off, duration=dur)
    S = np.abs(librosa.stft(y, n_fft=4096, hop_length=1024)) ** 2
    f = librosa.fft_frequencies(sr=sr, n_fft=4096)
    tot = S.sum()
    bands = {}
    for a, b in ((20, 150), (150, 400), (400, 1000), (1000, 3000), (3000, 8000)):
        bands[f'{a}-{b}'] = round(float(100 * S[(f >= a) & (f < b)].sum() / tot), 1)
    cen = float(np.median(librosa.feature.spectral_centroid(S=np.sqrt(S), sr=sr)))
    on = librosa.onset.onset_detect(y=y, sr=sr, units='time', backtrack=False)
    env = librosa.onset.onset_strength(y=y, sr=sr)
    tempo = float(np.atleast_1d(librosa.feature.tempo(onset_envelope=env, sr=sr, start_bpm=60))[0])
    rms = librosa.feature.rms(y=y, frame_length=44100, hop_length=11025)[0]
    db = 20 * np.log10(rms + 1e-9)
    H, P = librosa.decompose.hpss(np.sqrt(S))
    harm = float((H ** 2).sum() / ((H ** 2).sum() + (P ** 2).sum()))
    flat = float(np.median(librosa.feature.spectral_flatness(S=np.sqrt(S))))
    return dict(file=p.split('/')[-1][:28], bands=bands, centroid=round(cen), onsets_per_s=round(len(on) / dur, 2),
                tempo=round(tempo, 1), loud_sd_db=round(float(np.std(db)), 2), harmonic=round(harm, 3), flat=round(flat, 4))
if __name__ == '__main__':
    for p in sys.argv[1:]:
        off = 0 if 'no_vocals' in p else 20
        print(json.dumps(feat(p, off=off, dur=100 if 'no_vocals' not in p else 145)), flush=True)
