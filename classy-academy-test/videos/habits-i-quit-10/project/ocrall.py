"""OCR every frame (2 per second) of the given clips -> ocr.json {key: [[t, "text"], ...]} (text with conf > 0.6)."""
import sys, json, subprocess, numpy as np, os
from multiprocessing import Pool
def run(k):
    from rapidocr_onnxruntime import RapidOCR
    eng = RapidOCR(); W, H = 540, 960
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', '40', '-i', f'src/m_{k}.mp4', '-vf', f'fps=2,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    n = len(raw) // (W * H * 3); hits = []
    for i in range(n):
        r, _ = eng(np.frombuffer(raw[i * W * H * 3:(i + 1) * W * H * 3], np.uint8).reshape(H, W, 3))
        t = [x[1] for x in (r or []) if float(x[2]) > 0.6 and len(x[1].strip()) >= 2]
        if t: hits.append([i * 0.5, '/'.join(t)[:60]])
    return k, hits
if __name__ == '__main__':
    keys = open(sys.argv[1]).read().split()
    res = json.load(open('ocr.json')) if os.path.exists('ocr.json') else {}
    keys = [k for k in keys if k not in res]
    with Pool(4) as p:
        for k, h in p.imap_unordered(run, keys):
            res[k] = h; json.dump(res, open('ocr.json', 'w'))
            print(k, len(h), flush=True)
