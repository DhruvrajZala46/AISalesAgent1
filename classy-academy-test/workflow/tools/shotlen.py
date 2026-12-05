"""AI-video tell: frame rate and shot lengths of every clip in a video's register.

AI video generators export 24 fps clips in fixed lengths (5, 6, 8, 10 or 15 s). A real phone reel is usually 30 fps and
cut by hand, so its shots have uneven lengths. A clip is flagged LOOK when:
  - it is 24 fps and at least one shot is a fixed length, or
  - at least two shots are fixed lengths, or
  - the whole file is a fixed length.
A LOOK is not proof. View the clip at full size (hands, faces, ribbons, text that changes shape) and check the account.
A clean result is not proof either: it is one check next to aiscan.py and the eye check.

usage: python3 shotlen.py REGISTER.csv RAW_DIR [clip ...]
REGISTER.csv is the video's ASSET-REGISTER.csv (column clip); RAW_DIR holds the clips as <clip>.mp4.
"""
import sys, re, csv, json, subprocess
from concurrent.futures import ThreadPoolExecutor

FIXED = (5, 6, 8, 10, 15)


def one(f):
    p = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=r_frame_rate:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout
    j = json.loads(p)
    a, b = j['streams'][0]['r_frame_rate'].split('/')
    fps, dur = float(a) / float(b), float(j['format']['duration'])
    e = subprocess.run(['ffmpeg', '-v', 'info', '-i', f, '-vf', "select='gt(scene,0.3)',showinfo", '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', e) if float(x) > 0.3]
    edges = [0] + cuts + [dur]
    shots = [round(edges[i + 1] - edges[i], 2) for i in range(len(edges) - 1)]
    exact = [s for s in shots if any(abs(s - L) < 0.12 for L in FIXED)]
    is24 = abs(fps - 24) < 0.1 or abs(fps - 23.976) < 0.1
    flag = (is24 and exact) or len(exact) >= 2 or any(abs(dur - L) < 0.1 for L in FIXED)
    return round(fps, 2), round(dur, 2), shots, bool(flag)


def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    register, raw = sys.argv[1], sys.argv[2]
    clips = sys.argv[3:] or sorted({r['clip'] for r in csv.DictReader(open(register)) if r['clip']})
    with ThreadPoolExecutor(4) as ex:
        res = dict(zip(clips, ex.map(lambda k: one(f'{raw}/{k}.mp4'), clips)))
    for k, (fps, dur, shots, flag) in res.items():
        if flag: print(f'LOOK {k:22s} {fps} fps  {dur} s  shots {shots}')
    print(f'{len(res)} clips checked; {sum(r[3] for r in res.values())} to look at')


if __name__ == '__main__':
    main()
