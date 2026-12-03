"""Rebuild ASSET-REGISTER.csv from the edit itself: one row per clip use, sourced from the Pinterest pin records.
usage: python3 tools/register.py OUT.csv"""
import sys, os, re, json, csv
sys.path.insert(0, os.path.dirname(__file__))
import edit
from scenes import Clip

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PINS = {}
OLD = {r['clip']: r for r in csv.DictReader(open(f'{ROOT}/ASSET-REGISTER.csv'))} if os.path.exists(f'{ROOT}/ASSET-REGISTER.csv') else {}   # clips reused from earlier projects

PIN_DIRS = [f'{ROOT}/pin', f'{ROOT}/../le27/pin', f'{ROOT}/../perm/pin']   # this video's searches, then the earlier permission-shortlist searches
def pin_file(g):
    for d in PIN_DIRS:
        if os.path.exists(f'{d}/{g}.json'): return f'{d}/{g}.json'
def pin(key):
    g, i = re.match(r'([A-Za-z0-9]*[A-Za-z])(\d+)$', key).groups()
    if g not in PINS: PINS[g] = json.load(open(pin_file(g)))
    return PINS[g][int(i)]

def mmss(t): return f'{int(t // 60)}:{t % 60:05.2f}'

OFF = getattr(edit, 'START', 0.0)
rows = []
for s in edit.build():
    for L in s.layers:
        if not isinstance(L, Clip): continue
        key = L.key[2:] if L.key.startswith('m_') else L.key
        a, b = max(L.t0, s.t0), min(L.t1, s.t1)
        if b <= a: continue
        src_out = L.tin + (b - a) * L.speed
        a, b = a - OFF, b - OFF   # times in the published video (the first OFF seconds of the timeline are cut)
        if L.hold: src_out = min(src_out, L.tin + L.hold)
        if key not in OLD and pin_file(re.match(r'([A-Za-z0-9]*[A-Za-z])(\d+)$', key).group(1)):
            p = pin(key); link = p['src_link']; who = f"{p['creator']} (@{p['creator_user']})"
            plat = 'Instagram' if 'instagram.com' in link else 'TikTok' if 'tiktok.com' in link else 'other'
        else:
            o = OLD[key]; link, plat, who = o['original_post'], o['platform'], o['pinterest_pinner']
        rows.append([f'X{len(rows) + 1:03d}', f'{mmss(a)}-{mmss(b)}', s.name, key, f'{L.tin:.1f}s', f'{src_out:.1f}s',
                     f'{L.speed:.2f}', link, plat, who,
                     '720x1280 (Pinterest copy; ask creator for original)', 'NOT GRANTED - request pending',
                     '@creator on screen + description once granted'])
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['asset_id', 'video_time', 'scene', 'clip', 'source_in', 'source_out', 'speed', 'original_post', 'platform',
                'pinterest_pinner', 'resolution_used', 'permission_status', 'attribution'])
    w.writerows(rows)
print(len(rows), 'uses,', len({r[3] for r in rows}), 'clips,', len({r[7] for r in rows}), 'posts')
