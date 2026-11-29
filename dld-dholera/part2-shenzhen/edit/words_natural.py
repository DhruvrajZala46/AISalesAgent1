import json, numpy as np
from faster_whisper import WhisperModel
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', download_root='/tmp/claude-0/-home-user-AISalesAgent1/5e151a5b-765c-56a2-9aa3-c4619b521787/scratchpad/models')
import soundfile as sf
y, sr = sf.read('vo_natural.wav'); meta = json.load(open('vo_natural_meta.json'))
st = meta['starts'] + [meta['dur']]
import subprocess
W = []
for k in range(6):
    sf.write('_p.wav', y[int(st[k]*sr):int(st[k+1]*sr)], sr); seg = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','_p.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout, np.float32)
    ref = open(f'ref{k+1}.txt').read().strip() if k > 0 else None
    segs, _ = M.transcribe(seg, language='hi', word_timestamps=True, condition_on_previous_text=False, vad_filter=False, initial_prompt=None)
    ws = [[w.word.strip(), round(w.start + st[k], 3), round(w.end + st[k], 3)] for s in segs for w in s.words]
    print(k+1, len(ws), ' '.join(f"{w[0]}@{w[1]:.1f}" for w in ws)); W += ws
json.dump(W, open('words_natural.json','w'), ensure_ascii=False)
