import json, numpy as np, subprocess
from faster_whisper import WhisperModel
M = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', download_root='/tmp/claude-0/-home-user-AISalesAgent1/5e151a5b-765c-56a2-9aa3-c4619b521787/scratchpad/models')
raw = subprocess.run(['ffmpeg','-v','error','-i','vo_final.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
y = np.frombuffer(raw, np.float32)
segs, _ = M.transcribe(y, language='hi', word_timestamps=True, condition_on_previous_text=False, vad_filter=True)
W = [[w.word.strip(), round(w.start,3), round(w.end,3)] for s in segs for w in s.words]
json.dump(W, open('words.json','w'), ensure_ascii=False)
for i in range(0, len(W), 12): print(' '.join(f"{w[0]}@{w[1]:.1f}" for w in W[i:i+12]))
