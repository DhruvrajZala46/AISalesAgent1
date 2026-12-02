# assemble the Kokoro sentences with the pauses measured on the channel's own narration (et4/voices/artic.py):
# sentence pause ~0.80 s (A 0.84, B 0.78, D 0.79 median), a little longer after a question; before a "Number ..." title
# 1.3 s (2.0 s for the first, A 0:43 = 2.14 s) and ~1.0 s after it (A: 0.82-1.08 s). -> voice.wav + beats.json
import soundfile as sf, numpy as np, json
SR = 24000
L = [l.rstrip('\n').split('|', 1) for l in open('beats.txt') if l.strip()]
keys = [k for k, _ in L]; texts = dict(L)
TITLES = {'s9', 's27', 's49', 's63'}
def gap_before(i, k):
    if i == 0: return 0.35
    if k == 's9': return 2.0
    if k in TITLES or k == 's82': return 1.3
    prev = texts[keys[i - 1]]
    if keys[i - 1] in TITLES: return 0.92
    if prev.endswith('?') or prev.endswith('?"'): return 0.78
    return 0.72   # + ~0.08 s of clip edge = 0.80-0.82 s measured, as on the channel
out = []; beats = []; t = 0.0
for i, k in enumerate(keys):
    g = gap_before(i, k); out.append(np.zeros(int(g * SR), np.float32)); t += g
    a, sr = sf.read(f'tts/{k}.wav', dtype='float32'); assert sr == SR
    nz = np.where(np.abs(a) > 0.003)[0]; a = a[max(0, nz[0] - 240):min(len(a), nz[-1] + 1200)]
    beats.append({'k': k, 's': round(t, 3), 'e': round(t + len(a) / SR, 3), 'text': texts[k]}); out.append(a); t += len(a) / SR
END_CARD = 9.0
out.append(np.zeros(int((END_CARD + 0.5) * SR), np.float32)); t += END_CARD + 0.5
v = np.concatenate(out); sf.write('voice.wav', v, SR)
json.dump({'beats': beats, 'duration': round(t, 3)}, open('beats.json', 'w'), indent=1)
print(f'total {t:.2f}s = {int(t // 60)}:{t % 60:05.2f}; speech ends {beats[-1]["e"]:.1f}')
