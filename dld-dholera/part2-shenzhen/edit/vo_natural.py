import numpy as np, soundfile as sf, json, sys
sys.argv=['x']; exec(open('vo_build.py').read().split("files = ")[0])
files = ['P1a.mp3','P2a.mp3','P3b.mp3','P4a.mp3','P5a.mp3','P6b.mp3']
gap = np.zeros(int(0.55*SR), np.float32); parts=[]; starts=[]; t=0
for f in files:
    y = tighten(load(f), maxgap=0.55, keep=0.42); starts.append(t); parts += [y, gap]; t += (len(y)+len(gap))/SR
    print(f, round(len(y)/SR,2))
vo = np.concatenate(parts[:-1]); sf.write('vo_natural.wav', vo, SR)
json.dump({'starts': starts, 'dur': len(vo)/SR}, open('vo_natural_meta.json','w'))
print('natural total', round(len(vo)/SR,2))
