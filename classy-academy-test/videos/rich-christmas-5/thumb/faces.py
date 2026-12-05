import cv2,os,sys,json,glob
from concurrent.futures import ProcessPoolExecutor
RAW=sys.argv[1]; OUT=sys.argv[2]; M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'models/yunet.onnx')
def one(f):
    cap=cv2.VideoCapture(f); fps=cap.get(cv2.CAP_PROP_FPS) or 30; n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); best=[0,0,None,0]
    det=None; step=max(1,int(fps*0.7))
    for i in range(0,n,step):
        cap.set(cv2.CAP_PROP_POS_FRAMES,i); ok,fr=cap.read()
        if not ok: break
        h,w=fr.shape[:2]
        if det is None: det=cv2.FaceDetectorYN.create(M,'',(w,h),0.8)
        det.setInputSize((w,h)); _,fs=det.detect(fr)
        if fs is None: continue
        for r in fs:
            s=r[2]/w
            if s>best[0]: best=[float(s),i/fps,[int(v) for v in r[:4]],float(r[14])]
    return os.path.basename(f)[:-4],best
fs=sorted(glob.glob(RAW+'/*.mp4'))
with ProcessPoolExecutor(4) as ex: res=dict(ex.map(one,fs))
json.dump(res,open(OUT,'w'))
print(sum(1 for v in res.values() if v[0]>0),'clips with a face of',len(res))
