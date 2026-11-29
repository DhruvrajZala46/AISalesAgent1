# our frame (top) over the reference frame at the same time (bottom), 8 per row
import sys
from PIL import Image, ImageDraw
REF='/tmp/claude-0/-home-user-AISalesAgent1/8b1a9160-87c6-53bb-91bc-b868cec25e40/scratchpad/ref025/f/f_%04d.png'
ts=sys.argv[2:]; out=sys.argv[1]; W,H=400,225; cols=8; rows=(len(ts)+cols-1)//cols
S=Image.new('RGB',(cols*W,rows*(2*H+18)),'white'); d=ImageDraw.Draw(S)
for i,t in enumerate(ts):
    x,y=(i%cols)*W,(i//cols)*(2*H+18)
    S.paste(Image.open(f'snaps/snap_{t}.png').convert('RGB').resize((W,H)),(x,y))
    try: S.paste(Image.open(REF%(int(round(float(t)*2))+1)).convert('RGB').resize((W,H)),(x,y+H))
    except Exception: pass
    d.text((x+4,y+2*H+3),t+'s',fill='black')
S.save(out)
