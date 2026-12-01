"""usage: python3 tools/faces.py OUT.jpg key ...   -> 6 face crops per clip (face-consistency / AI check)"""
import subprocess,sys,cv2,numpy as np
from PIL import Image,ImageDraw
out,keys=sys.argv[1],sys.argv[2:]
cc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
rows=[]
for k in keys:
    src=f'src/m_{k}.mp4'
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src],capture_output=True,text=True).stdout.split(','))
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
    cr=[]
    for j in range(10):
        t=d*(j+0.5)/10
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',src,'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if len(b)!=w*h*3: continue
        im=Image.frombytes('RGB',(w,h),b); f=cc.detectMultiScale(cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2GRAY),1.1,6,minSize=(int(w*0.07),int(w*0.07)))
        if len(f):
            x,y,fw,fh=max(f,key=lambda z:z[2]); m=int(fw*0.3); cr.append(im.crop((max(0,x-m),max(0,y-m),min(w,x+fw+m),min(h,y+fh+m))).resize((120,120)))
        if len(cr)>=6: break
    rows.append((k,cr))
s=Image.new('RGB',(2*(6*120+110),((len(rows)+1)//2)*122),'black'); dr=ImageDraw.Draw(s)
for n,(k,cr) in enumerate(rows):
    ox=(n%2)*(6*120+110); oy=(n//2)*122; dr.text((ox+2,oy+50),k,fill='yellow')
    for j,c in enumerate(cr): s.paste(c,(ox+110+j*120,oy))
s.save(out,quality=90)
