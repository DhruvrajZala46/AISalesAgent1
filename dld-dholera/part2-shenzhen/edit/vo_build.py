import numpy as np, soundfile as sf, subprocess, json
SR = 44100
def load(f):
    raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def env(y, win=441):
    n = len(y)//win; e = np.sqrt((y[:n*win].reshape(n,win)**2).mean(1)+1e-12); return 20*np.log10(e)
def tighten(y, thr=-42, maxgap=0.30, keep=0.20):
    win = 441; e = env(y, win); quiet = e < thr
    # trim edges
    idx = np.where(~quiet)[0]; a, b = max(0, idx[0]-3), min(len(e), idx[-1]+4); y = y[a*win:b*win]; e = e[a:b]; quiet = e < thr
    out = []; i = 0; n = len(e); last = 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if (j-i)*win/SR > maxgap:
                k = int(keep*SR/win/2)
                out.append(y[last*win:(i+k)*win]); last = j-k
            i = j
        else: i += 1
    out.append(y[last*win:]); 
    # tiny crossfades at joins
    res = out[0]
    for seg in out[1:]:
        f = 220; 
        if len(res) > f and len(seg) > f:
            r = np.linspace(1,0,f); res = np.concatenate([res[:-f], res[-f:]*r + seg[:f]*(1-r), seg[f:]])
        else: res = np.concatenate([res, seg])
    return res
files = ['P1a.mp3','P2a.mp3','P3b.mp3','P4a.mp3','P5a.mp3','P6b.mp3']
gap = np.zeros(int(0.28*SR), np.float32); parts=[]; starts=[]; t=0
for f in files:
    y = tighten(load(f)); starts.append(t); parts += [y, gap]; t += (len(y)+len(gap))/SR
    print(f, round(len(load(f))/SR,2), '->', round(len(y)/SR,2))
vo = np.concatenate(parts); sf.write('vo_tight.wav', vo, SR)
json.dump({'starts_tight': starts, 'dur_tight': len(vo)/SR}, open('vo_meta.json','w'))
print('tight total', round(len(vo)/SR,2))
