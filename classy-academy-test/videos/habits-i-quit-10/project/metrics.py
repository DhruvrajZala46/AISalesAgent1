import re, statistics, sys
t=open(sys.argv[1]).read().strip()
S=[x for x in re.split(r'(?<=[.?!])\s+',t) if x.strip()]   # same splitter used on the channel's 30 scripts
L=[len(s.split()) for s in S]
print(f"words {len(t.split())} sentences {len(S)} avg {sum(L)/len(S):.1f} median {statistics.median(L)} short<=6 {sum(l<=6 for l in L)/len(S):.2f} long25+ {sum(l>=25 for l in L)/len(S):.2f}")
if len(sys.argv)>2:
    for i,s in enumerate(S): print(i,len(s.split()),s)
