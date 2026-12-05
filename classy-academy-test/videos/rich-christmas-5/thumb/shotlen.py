import subprocess,re,json,sys,csv
from concurrent.futures import ThreadPoolExecutor
X='/tmp/claude-0/-home-user-AISalesAgent1/0a7f1772-69b5-51de-8eba-81f1bf68cefb/scratchpad/xmas'
R='/home/user/AISalesAgent1/classy-academy-test/videos/rich-christmas-5/ASSET-REGISTER.csv'
clips=sorted({r['clip'] for r in csv.DictReader(open(R))})
def one(k):
    f=f'{X}/raw/{k}.mp4'
    p=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate:format=duration','-of','json',f],capture_output=True,text=True).stdout
    j=json.loads(p); a,b=j['streams'][0]['r_frame_rate'].split('/'); fps=float(a)/float(b); dur=float(j['format']['duration'])
    e=subprocess.run(['ffmpeg','-v','info','-i',f,'-vf',"select='gt(scene,0.3)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
    cuts=[float(x) for x in re.findall(r'pts_time:([\d.]+)',e) if float(x)>0.3]
    b=[0]+cuts+[dur]; shots=[round(b[i+1]-b[i],2) for i in range(len(b)-1)]
    exact=[s for s in shots if any(abs(s-L)<0.12 for L in (5,6,8,10,15))]
    flag=(abs(fps-24)<0.1 or abs(fps-23.976)<0.1) and (len(exact)>=1) or len(exact)>=2 or any(abs(dur-L)<0.1 for L in (5,6,8,10,15))
    return k,round(fps,2),round(dur,2),shots,flag
with ThreadPoolExecutor(4) as ex: res=list(ex.map(one,clips))
for k,fps,dur,shots,flag in res:
    if flag: print('LOOK',k,fps,dur,shots)
print(len(res),'clips checked;',sum(1 for r in res if r[4]),'to look at')
json.dump(res,open(T+'/shotlen.json' if False else '/tmp/claude-0/-home-user-AISalesAgent1/0a7f1772-69b5-51de-8eba-81f1bf68cefb/scratchpad/xthumb/shotlen.json','w'))
