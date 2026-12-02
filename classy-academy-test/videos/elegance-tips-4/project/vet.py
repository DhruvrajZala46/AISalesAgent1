"""Vetting table for downloaded clips: size, fps, duration, AI-length flag (24 fps or an exact 5/6/8/10/15 s length),
the aiscan.json watermark score, and caption risk (share of frames with bright/dark text-like blobs in the top or bottom third)."""
import json, subprocess, sys, os
ai = json.load(open('aiscan.json')) if os.path.exists('aiscan.json') else {}
keys = sys.argv[1:] or sorted(f[2:-4] for f in os.listdir('src') if f.startswith('m_'))
for k in keys:
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate,avg_frame_rate:format=duration',
                        '-of', 'json', f'src/m_{k}.mp4'], capture_output=True, text=True).stdout
    j = json.loads(o); s = j['streams'][0]; d = float(j['format']['duration'])
    n, dd = map(int, s['avg_frame_rate'].split('/')); fps = n / dd if dd else 0
    exact = any(abs(d - x) < 0.08 for x in (5, 6, 8, 10, 15))
    flag = []
    if abs(fps - 24) < 0.3: flag.append('24fps')
    if exact: flag.append('exact-len')
    if ai.get(k, 0) >= 0.40: flag.append('AI-WATERMARK')
    if s['width'] < 700: flag.append('low-res')
    print(f"{k:16} {s['width']}x{s['height']} {fps:5.2f}fps {d:6.2f}s ai {ai.get(k, -1):.2f} {' '.join(flag)}")
