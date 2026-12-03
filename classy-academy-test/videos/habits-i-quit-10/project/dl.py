"""Download Pinterest video pins (best HLS variant, stream copy) into src/m_<tag><idx>.mp4.
usage: python3 tools/dl.py tag:idx tag:idx ...      (records every download in dl.txt)"""
import json, re, subprocess, sys, os, urllib.request
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30).read().decode()
for a in sys.argv[1:]:
    t, i = a.split(':'); i = int(i); out = f'src/m_{t}{i}.mp4'
    if os.path.exists(out): continue
    try:
        p = json.load(open(f'pin/{t}.json'))[i]; u = p['videos'][0]
        if u.endswith('.m3u8'):
            var = [l for l in get(u).splitlines() if l and not l.startswith('#')]
            best = max(var, key=lambda l: int((re.search(r'_(\d+)w\.m3u8', l) or re.search(r'(\d+)', l)).group(1)))
            vu = best if best.startswith('http') else u.rsplit('/', 1)[0] + '/' + best
        else: vu = u
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vu, '-c', 'copy', '-bsf:a', 'aac_adtstoasc', out], timeout=180)
        info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate:format=duration',
                               '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.split()
        open('dl.txt', 'a').write(f'{t}{i} {u} {" ".join(info)}\n'); print(t + str(i), info)
    except Exception as e:
        print(t + str(i), 'ERR', e)
