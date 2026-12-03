import json, re, collections, sys
v=json.load(open('vids.json')); seen=set(); V=[]
for x in v:
    k=x['text'][:200]
    if k not in seen: seen.add(k); V.append(x)
plug=re.compile(r'guide|description|email|access|stylist|link|academy',re.I)
def toks(t): return re.findall(r"[a-z']+", t.lower())
def ng(ws,n): return set(' '.join(ws[i:i+n]) for i in range(len(ws)-n+1))
df=collections.Counter()
for x in V: df.update(ng(toks(x['text']),3))
common={g for g,c in df.items() if c>=3 and not plug.search(g)}
t=open(sys.argv[1]).read(); m=ng(toks(t),3); W=len(t.split())
S=[s for s in re.split(r'(?<=[.?!])\s+',t) if s.strip()]
q=sum(s.rstrip('"').endswith('?') for s in S)/W*1000
you=len(re.findall(r"\byou(r|'re|'ll|'ve)?\b",t,re.I))/W*1000
me=len(re.findall(r"\b(i|i'm|i've|my|me)\b",t,re.I))/W*1000
print(f"channel 3-gram share {len(m&common)/len(m)*100:.1f}% (channel 5.5-10.0) | questions/1k {q:.1f} (1.3-2.9) | you/1k {you:.1f} (32-71) | I/me/1k {me:.1f} (5-21)")
