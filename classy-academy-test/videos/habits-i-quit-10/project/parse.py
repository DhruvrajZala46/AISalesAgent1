import re, json, statistics, sys
t=open('/root/.claude/uploads/0a7f1772-69b5-51de-8eba-81f1bf68cefb/5c029500-MY_CHANNEL_SCRIPT.txt',encoding='utf-8',errors='ignore').read()
blocks=re.split(r'\n\s*VIDEO\s*\d+\s*:?\s*\n',t)
vids=[]
for b in blocks:
    lines=[l.strip() for l in b.split('\n') if l.strip()]
    if not lines: continue
    title=''; views=''; body=[]
    i=0
    while i<len(lines):
        l=lines[i]
        if l.upper().startswith('TITLE'):
            rest=l.split(':',1)[1].strip() if ':' in l else ''
            if rest: title=rest
            elif i+1<len(lines) and not re.search(r'VIEWS|^\d', lines[i+1]) and not title: title=lines[i+1]; i+=1
        elif re.search(r'\bVIEWS\b|^\d+(\.\d+)?[KM]\s*$', l, re.I) and len(l)<20: views=l
        elif l.upper().startswith('SCRIPT'):
            r=l.split(':',1)[1].strip() if ':' in l else ''
            if r: body.append(r)
        else: body.append(l)
        i+=1
    s=' '.join(body)
    s=re.sub(r'\[music\]|>>|\[applause\]|\[laughter\]','',s,flags=re.I); s=re.sub(r'\s+',' ',s).strip()
    if len(s.split())<300: continue
    vids.append(dict(title=title,views=views,text=s))
def num(v):
    m=re.search(r'([\d.]+)\s*([KM])',v or '',re.I)
    return float(m.group(1))*(1e6 if m.group(2).upper()=='M' else 1e3) if m else 0
for v in vids:
    S=[x for x in re.split(r'(?<=[.?!])\s+',v['text']) if x.strip()]
    L=[len(x.split()) for x in S]
    v.update(words=len(v['text'].split()),sents=len(S),avg=sum(L)/len(S),med=statistics.median(L),short=sum(l<=6 for l in L)/len(S),v=num(v['views']))
    n=len(re.findall(r'\bnumber (one|two|three|four|five|six|seven|eight|nine|ten)\b',v['text'],re.I))
    v['numbered']=n
json.dump(vids,open('vids.json','w'),indent=0)
for i,v in enumerate(vids): print(f"{i:2} {v['v']/1e3:6.0f}K w={v['words']:5} s={v['sents']:3} avg={v['avg']:4.1f} med={v['med']:4.1f} short={v['short']:.2f} num={v['numbered']:2} | {v['title'][:70]}")
