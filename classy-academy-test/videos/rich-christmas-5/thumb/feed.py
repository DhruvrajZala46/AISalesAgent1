# feed test: our 3 among the real top results for the topic, at home-feed (320x180) and sidebar (168x94) size
import json,sys
from PIL import Image,ImageDraw,ImageFont
S=json.load(open('search.json'))
qs={'rich people christmas','old money christmas','how rich people celebrate christmas','old money christmas traditions','elegant christmas'}
comp=[v for v in S.values() if set(v.get('q',[]))&qs and not any(b in v['title'].lower() for b in ['playlist','music','haul','dollar tree','diy'])]
comp.sort(key=lambda v:-v['views']); comp=comp[:9]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13); f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
TI='5 Secret Ways Rich People Do Christmas'
ours=[(f'out/{k}.jpg',TI,'The Classy Elegance') for k in (sys.argv[1:] or ['T1','T2','T3'])]
tiles=[(f"th/{v['id']}.jpg",v['title'],v['channel']) for v in comp]
grid=tiles[:3]+[ours[0]]+tiles[3:6]+[ours[1]]+tiles[6:9]+[ours[2]]
grid=[grid[i] for i in (0,1,3,2, 4,7,5,6, 11,8,9,10)]  # ours not always in the same column
def load(p):
    im=Image.open(p).convert('RGB'); w,h=im.size
    if abs(w/h-16/9)>0.05: ch=int(w*9/16); im=im.crop((0,(h-ch)//2,w,(h-ch)//2+ch))
    return im
def tw(t,n=40):
    l=['']
    for x in t.split():
        if len(l[-1])+len(x)+1>n: l.append(x)
        else: l[-1]=(l[-1]+' '+x).strip()
    return l[:2]
W,H=320,180; cols=4
out=Image.new('RGB',(cols*(W+16)+16,3*(H+70)+16),(255,255,255)); d=ImageDraw.Draw(out)
for i,(p,t,c) in enumerate(grid):
    x=16+(i%cols)*(W+16); y=16+(i//cols)*(H+70)
    out.paste(load(p).resize((W,H),Image.LANCZOS),(x,y))
    for j,l in enumerate(tw(t)): d.text((x,y+H+6+j*16),l,fill=(15,15,15),font=f)
    d.text((x,y+H+40),c[:40],fill=(96,96,96),font=f2)
out.save('out/feed_desktop.jpg',quality=90)
out2=Image.new('RGB',(4*178+10,3*104+10),'white')
for i,(p,t,c) in enumerate(grid): out2.paste(load(p).resize((168,94),Image.LANCZOS),(10+(i%4)*178,10+(i//4)*104))
out2.save('out/feed_small.jpg',quality=90)
