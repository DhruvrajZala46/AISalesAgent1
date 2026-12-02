import json, sys
from PIL import Image, ImageDraw
def sheet(rows, out, cols=6, tw=320, th=180):
    n=len(rows); R=(n+cols-1)//cols
    s=Image.new('RGB',(cols*tw,R*(th+30)),'white'); d=ImageDraw.Draw(s)
    for i,r in enumerate(rows):
        x,y=(i%cols)*tw,(i//cols)*(th+30)
        try: im=Image.open(f"th/{r['id']}.jpg").convert('RGB').crop((0,45,480,315)).resize((tw-4,th))
        except Exception: continue
        s.paste(im,(x+2,y+28))
        d.text((x+3,y+1),f"{r['m']:.1f}x {r['v']/1e6:.2f}M {r['ch'][:22]}",fill='red')
        d.text((x+3,y+14),r['t'][:52],fill='black')
    s.save(out,quality=86)
