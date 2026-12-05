# hand-coded by eye from topic_all.jpg + topic_low.jpg (lane videos from the 17 direct-topic queries;
# kids, crafts/DIY, music, food, makeup, men's fashion, drama and reaction videos left out)
# fields: idx mult face(0 none,1 small/several,2 one big face) woman emo(joy/wonder) famous words strip place warm ai haul device
import json,statistics as st
R="""1 726.0 2 1 1 1 3 0 1 1 0 0 0
2 623.7 1 0 0 0 2 1 1 1 0 0 0
4 269.6 2 1 1 0 3 1 1 1 0 0 0
5 133.4 2 0 0 0 3 0 0 1 1 0 0
7 93.4 0 0 0 0 5 0 0 1 1 0 0
8 84.5 0 0 0 0 2 0 1 0 0 1 0
9 75.6 2 0 1 0 4 0 1 0 1 0 0
10 69.0 0 0 0 0 1 0 1 1 0 0 0
11 56.8 0 0 0 0 3 0 0 1 1 0 0
12 56.2 2 0 0 0 2 0 1 1 1 0 1
13 51.7 2 1 1 0 2 0 0 1 0 0 0
14 40.6 2 1 1 0 5 1 0 1 1 0 0
15 40.6 2 1 1 1 3 1 1 1 0 0 0
17 27.8 2 1 0 0 6 0 0 0 0 0 1
18 26.9 1 1 0 1 2 0 1 1 0 0 0
19 24.7 1 0 0 1 2 1 0 0 0 0 0
21 21.9 2 1 1 1 0 0 1 1 0 0 0
25 17.0 2 1 1 0 2 0 0 0 0 0 0
26 15.3 2 1 1 1 3 0 1 1 0 0 0
27 13.1 1 0 0 0 3 1 1 1 1 0 0
28 12.3 2 1 0 0 4 0 0 0 0 0 0
29 11.9 1 1 1 0 2 1 0 1 1 0 1
30 11.0 2 1 1 0 5 0 0 0 0 0 0
31 10.9 2 1 1 1 3 0 0 1 0 0 0
32 9.6 1 1 0 0 0 0 1 0 0 0 0
34 7.6 1 1 0 0 0 0 0 0 0 1 0
36 7.45 2 0 1 0 0 0 1 0 1 0 0
37 7.16 2 0 1 0 3 0 0 1 0 0 0
39 6.5 2 1 0 0 0 0 0 0 0 1 0
40 6.4 2 1 0 0 5 0 0 1 1 0 0
41 6.2 2 1 1 0 4 0 0 0 0 0 0
43 5.4 2 1 1 0 1 0 0 0 0 0 0
44 5.3 2 1 0 0 5 0 0 0 0 0 0
47 4.55 2 1 1 0 3 0 0 1 0 0 0
49 4.49 1 1 0 0 3 0 0 1 0 0 0
50 4.1 2 1 1 0 5 0 0 1 1 0 0
51 3.96 1 0 0 0 0 0 0 1 0 0 0
52 3.82 1 0 0 1 3 1 0 1 0 0 0
53 3.72 0 0 0 0 0 0 0 1 1 0 0
54 3.61 1 1 0 0 1 0 0 0 0 0 0
55 3.6 2 1 0 0 0 0 0 0 0 1 0
56 3.55 2 1 1 0 5 0 0 1 0 0 0
57 3.49 2 1 1 0 4 1 0 1 0 0 0
58 3.25 0 0 0 0 6 0 0 0 1 0 0
59 3.18 1 1 0 0 3 0 0 0 1 0 1
62 2.61 1 1 0 0 3 0 0 0 0 0 0
63 2.58 0 0 0 0 3 0 1 0 0 0 0
65 2.45 2 1 1 0 0 0 0 1 0 0 0
66 2.38 0 0 0 0 3 0 1 0 0 0 0
69 2.13 1 1 0 0 3 0 0 0 0 0 0
70 2.10 1 1 0 0 4 0 0 0 0 1 0
72 2.01 2 1 1 0 3 1 0 1 0 0 0
74 1.97 2 1 0 0 6 0 0 1 0 0 0
75 1.93 1 1 0 0 5 0 0 0 0 0 0
76 1.89 2 1 0 0 0 0 0 0 0 0 0
77 1.80 0 0 0 0 4 0 1 1 0 0 0
78 1.80 2 0 0 0 6 1 0 0 0 0 0
80 1.74 2 1 1 0 4 0 0 1 0 0 0
81 1.73 2 1 1 0 3 0 0 1 0 1 0
82 1.71 1 1 0 0 5 0 0 0 0 1 0
85 1.59 1 0 0 1 3 1 0 1 0 0 0
88 1.54 1 1 0 0 3 0 0 0 0 1 0
90 1.51 2 1 0 0 2 0 0 0 0 1 0
91 1.51 2 1 1 0 4 1 1 1 0 0 0
92 1.47 1 1 0 0 0 0 0 0 0 1 0
93 1.47 1 1 0 0 4 0 0 0 0 0 0
95 1.33 2 1 1 1 3 1 1 0 0 0 0
96 1.30 2 1 0 0 2 1 0 0 0 0 0
97 1.29 0 0 0 0 4 1 1 0 0 0 0
98 1.28 1 1 0 0 0 0 0 0 0 1 0
100 1.11 0 0 0 0 2 0 0 0 0 0 0
103 1.03 2 1 0 0 5 0 0 0 0 1 0
104 1.00 2 1 0 0 7 1 0 0 0 0 0
105 0.99 1 1 1 0 0 0 1 1 0 0 0
106 0.96 2 1 1 0 0 0 0 1 0 0 0
108 0.94 1 1 1 0 2 1 0 0 0 0 0
110 0.86 2 1 0 0 0 0 0 0 0 1 0
111 0.86 2 0 0 0 0 0 0 0 0 0 0
112 0.85 2 0 0 0 4 1 0 0 0 1 0
113 0.75 2 1 0 0 0 0 0 0 0 0 1
114 0.73 2 1 0 0 5 0 0 0 0 0 0
115 0.72 2 0 1 0 0 0 0 1 0 0 0
116 0.58 2 1 0 0 2 0 0 0 0 1 0
117 0.56 2 1 0 0 0 0 0 0 0 0 1
118 0.52 2 1 0 0 0 0 0 0 0 1 0
119 0.51 2 1 0 0 3 0 0 0 0 1 0
120 0.35 0 0 0 0 3 0 0 0 1 0 0
121 0.33 1 1 1 0 2 1 0 1 1 0 1
123 0.23 2 1 0 0 4 0 0 0 0 0 0"""
F='face woman emo famous words strip place warm ai haul device'.split()
rows=[]
for l in R.splitlines():
    a=l.split(); r=dict(idx=int(a[0]),mult=float(a[1])); r.update({k:int(v) for k,v in zip(F,a[2:])}); rows.append(r)
def show(name,f):
    y=[r['mult'] for r in rows if f(r)]; n=[r['mult'] for r in rows if not f(r)]
    s=lambda v:(st.median(v) if v else 0)
    hit=lambda v:sum(1 for x in v if x>=10)/len(v)*100 if v else 0
    print(f"{name:44s} with: n={len(y):3d} median {s(y):6.2f}x  >=10x {hit(y):4.0f}% | without: n={len(n):3d} median {s(n):6.2f}x  >=10x {hit(n):4.0f}%")
print('all',len(rows),'median',st.median(r['mult'] for r in rows))
show('one big face',lambda r:r['face']==2)
show('one big WOMAN face',lambda r:r['face']==2 and r['woman'])
show('joy / wonder on a face',lambda r:r['emo']==1)
show('famous person',lambda r:r['famous']==1)
show('grand / insider place',lambda r:r['place']==1)
show('warm gold-red Christmas light',lambda r:r['warm']==1)
show('warm light AND grand place',lambda r:r['warm'] and r['place'])
show('warm light AND joyful face',lambda r:r['warm'] and r['emo'])
show('text 1-3 words',lambda r:1<=r['words']<=3)
show('text 4+ words',lambda r:r['words']>=4)
show('no text',lambda r:r['words']==0)
show('text in a solid strip / box',lambda r:r['strip']==1)
show('haul / shopping',lambda r:r['haul']==1)
show('X-tick / before-after / arrow device',lambda r:r['device']==1)
show('AI image',lambda r:r['ai']==1)
show('AI-free only: warm + (grand place or joyful face)',lambda r:not r['ai'] and r['warm'] and (r['place'] or r['emo']))
json.dump(rows,open('coded.json','w'))
