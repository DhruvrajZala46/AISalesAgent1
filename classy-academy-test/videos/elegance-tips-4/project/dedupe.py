"""Print download keys with cross-search duplicates removed (same original post or same video file = one clip).
usage: python3 tools/dedupe.py tag:idx ...   -> prints unique tag:idx, reports dropped duplicates to stderr"""
import json, sys, re
seen = {}; out = []
for a in sys.argv[1:]:
    t, i = a.split(':'); p = json.load(open(f'pin/{t}.json'))[int(i)]
    if not p['videos']: print(f'novideo {a}', file=sys.stderr); continue
    ids = [p['videos'][0].split('/')[-1].split('.')[0]] + ([re.sub(r'[?#].*', '', p['src_link']).rstrip('/')] if p['src_link'] else [])
    dup = next((seen[x] for x in ids if x in seen), None)
    if dup: print(f'dup {a} == {dup}', file=sys.stderr); continue
    for x in ids: seen[x] = a
    out.append(a)
print(' '.join(out))
