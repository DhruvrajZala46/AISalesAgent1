import json,re
R=json.load(open('ranked.json'))
def mins(l):
    if not l: return 0
    p=[int(x) for x in l.split(':')]; return p[0]*60+p[1] if len(p)==3 else p[0]
def years(a):
    m=re.search(r'(\d+)\s*(y|mo|w|d|h|min)',a or '')
    if not m: return 9
    return int(m.group(1)) if m.group(2)=='y' else 0
BAD=r'(?i)playlist|music|jazz|song|carol|ambien|piano|lyric|official|album|instrumental|asmr|kids|cartoon|#shorts|nursery|baby shark|screensaver|tv art|fireplace|relax|lofi|sleep|movie|film\b|trailer|advert|grinch|disney|minecraft|roblox|sims|fortnite|recipe|cookie|prank|murder|tsunami|riddim|blink|emcee|host entrance'
L=[v for v in R if not re.search(BAD,v['title']) and 4<=mins(v.get('length'))<=60 and years(v.get('age'))<=3 and v['med']>=500]
L.sort(key=lambda v:-v['mult'])
json.dump(L,open('lane.json','w'),indent=0)
print(len(L))
for v in L[:90]:
    print(f"{v['mult']:6.1f}x {v['views']:>9,} {str(v.get('age'))[:8]:8} {str(v.get('length')):>6} {v['channel'][:20]:20} {v['title'][:72]} {v['id']}")
