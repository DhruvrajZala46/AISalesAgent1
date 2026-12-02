import sys, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
eng = RapidOCR()
for k in sys.argv[1:]:
    raw = subprocess.run(['ffmpeg','-v','error','-i',f'src/m_{k}.mp4','-vf','fps=2,scale=540:960','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n = len(raw)//(540*960*3); hits = []
    for i in range(n):
        r,_ = eng(np.frombuffer(raw[i*540*960*3:(i+1)*540*960*3],np.uint8).reshape(960,540,3))
        t = [x[1] for x in (r or []) if float(x[2])>0.6 and len(x[1].strip())>=2]
        if t: hits.append(f'{i*0.5:.1f}:{"/".join(t)[:40]}')
    print(k, 'TEXT AT', ' | '.join(hits[:14]) if hits else 'none', flush=True)
