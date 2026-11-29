# build.py - DLD Part 2 reel: word-timed edit in the Script-1 reel style -> index.html + assets/mix.wav
import os, re, json, subprocess, hashlib
import numpy as np, soundfile as sf
from PIL import Image, ImageEnhance, ImageOps

P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
A = 'assets'; os.makedirs(f'{A}/c', exist_ok=True)
W, H, FPS = 1080, 1920, 30
WORDS = json.load(open('vo/words.json'))
VO_DUR = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'vo/vo_final.wav'], capture_output=True, text=True).stdout)
PRE = 0.0; TAIL = 2.6; TOTAL = round(PRE + VO_DUR + TAIL, 2)
LABELS = json.load(open('mapvid/labels.json'))

def T(pat, after=0.0, end=False):
    """time (s) of the first spoken word matching regex pat at/after `after`"""
    for w, s, e in WORDS:
        if s + 1e-3 >= after and re.search(pat, w): return round(PRE + (e if end else s), 3)
    raise SystemExit(f'anchor not found: {pat} after {after}')

def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

# ---------------- media preparation ----------------
def prep_v(src, ss, d, look='warm'):
    key = hashlib.md5(f'{src}{ss}{d}{look}'.encode()).hexdigest()[:10]; out = f'{A}/c/v_{key}.mp4'
    if os.path.exists(out): return out
    sd = dur(src); loop = '-stream_loop -1' if ss + d > sd - 0.05 else ''
    if ss + d > sd: ss = max(0, sd - d) if sd > d else 0
    g = {'warm': 'eq=contrast=1.06:saturation=1.12:brightness=0.01,colorbalance=rs=.03:bs=-.03',
         'old': 'hue=s=0,colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131,eq=contrast=1.15:brightness=-0.03,noise=alls=18:allf=t',
         'dark': 'eq=contrast=1.05:saturation=0.9:brightness=-0.18',
         'none': 'null'}[look]
    sh(f'ffmpeg -v error -y {loop} -ss {ss} -t {d + 0.4} -i "{src}" -vf "scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},{g}" '
       f'-an -c:v libx264 -preset veryfast -crf 19 -g 15 -pix_fmt yuv420p "{out}"')
    return out

def prep_i(src, look='warm', ox=0.5, oy=0.5):
    key = hashlib.md5(f'{src}{look}{ox}{oy}'.encode()).hexdigest()[:10]; out = f'{A}/c/i_{key}.jpg'
    if os.path.exists(out): return out
    im = Image.open(src).convert('RGB'); tw, th = int(W * 1.12), int(H * 1.12)
    im = ImageOps.fit(im, (tw, th), Image.LANCZOS, centering=(ox, oy))
    if look == 'warm': im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.06)).enhance(1.1)
    if look == 'old':
        im = ImageOps.grayscale(im).convert('RGB'); a = np.asarray(im).astype(np.float32)
        a = a @ np.array([[.393, .349, .272], [.769, .686, .534], [.189, .168, .131]]); a += np.random.normal(0, 10, a.shape)
        im = ImageEnhance.Contrast(Image.fromarray(np.clip(a, 0, 255).astype('uint8'))).enhance(1.15)
    im.save(out, quality=90); return out

# ---------------- composition DSL ----------------
EL = []; TW = []; SFX = []; CRED = set()
def clip_attrs(t0, t1, track): return f'data-start="{t0:.3f}" data-duration="{max(0.05, t1 - t0):.3f}" data-track-index="{track}"'
_n = [0]
def nid(p='e'): _n[0] += 1; return f'{p}{_n[0]}'

def shot(t0, t1, src, kind='v', ss=0.0, look='warm', kb='in', punch=True, z=1, ox=0.5, oy=0.5, whoosh=True):
    """full-frame media shot with punch-in entrance + Ken Burns"""
    i = nid('s'); CRED.add(src)
    if kind == 'v':
        f = prep_v(src, ss, t1 - t0 + 0.2, look)
        EL.append(f'<video id="{i}" class="clip m" src="{f}" muted playsinline {clip_attrs(t0, t1 + 0.04, z)} style="z-index:{z}"></video>')
    else:
        f = prep_i(src, look, ox, oy)
        EL.append(f'<img id="{i}" class="clip m" src="{f}" {clip_attrs(t0, t1 + 0.04, z)} style="z-index:{z}">')
    d = t1 - t0
    s0, s1 = (1.0, 1.1) if kb == 'in' else (1.1, 1.0)
    if punch:
        TW.append(f'tl.fromTo("#{i}",{{scale:{s0 + 0.16:.3f},filter:"blur(10px)"}},{{scale:{s0:.3f},filter:"blur(0px)",duration:0.26,ease:"power3.out"}},{t0:.3f});')
        TW.append(f'tl.fromTo("#{i}",{{scale:{s0:.3f}}},{{scale:{s1:.3f},duration:{max(0.1, d - 0.26):.3f},ease:"none"}},{t0 + 0.26:.3f});')
    else:
        TW.append(f'tl.fromTo("#{i}",{{scale:{s0:.3f}}},{{scale:{s1:.3f},duration:{d:.3f},ease:"none"}},{t0:.3f});')
    if whoosh: SFX.append((t0 - 0.12, 'whoosh', 0.5))
    return i

def mapshot(t0, t1, f, z=1):
    i = nid('s'); EL.append(f'<video id="{i}" class="clip m" src="{f}" muted playsinline {clip_attrs(t0, t1 + 0.04, z)} style="z-index:{z}"></video>')
    EL.append(f'<div id="{nid("cr")}" class="clip credit" {clip_attrs(t0, t1, 30)}>Imagery: Sentinel-2 cloudless by EOX (CC BY 4.0)</div>')
    SFX.append((t0 - 0.1, 'zoom', 0.6)); return i

def flash(t, col='#fff6ea', d=0.32, peak=0.85, sfx=True):
    i = nid('f'); EL.append(f'<div id="{i}" class="clip flash" {clip_attrs(t, t + d, 40)} style="background:{col}"></div>')
    TW.append(f'tl.fromTo("#{i}",{{opacity:{peak}}},{{opacity:0,duration:{d:.2f},ease:"power2.out"}},{t:.3f});')
    if sfx: SFX.append((t - 0.02, 'shutter', 0.35))

def text(t0, t1, html, cls, x=None, y=None, pop='pop', z=20, sfx='pop', anchor='center'):
    """overlay text; x,y = centre point in px (default centred). pop: pop|slide|stamp|type|fade"""
    i = nid('t')
    pos = f'left:0;right:0;top:{y}px;text-align:center;' if x is None else f'left:{x}px;top:{y}px;'
    wrap = f'<div id="{i}" class="clip ov" {clip_attrs(t0, t1, z)} style="{pos}z-index:{z}"><div class="{cls}">{html}</div></div>'
    EL.append(wrap)
    if pop == 'pop': TW.append(f'tl.fromTo("#{i}",{{scale:0.2,opacity:0}},{{scale:1,opacity:1,duration:0.38,ease:"back.out(2.2)"}},{t0:.3f});')
    elif pop == 'stamp': TW.append(f'tl.fromTo("#{i}",{{scale:2.6,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"power4.in"}},{t0:.3f});')
    elif pop == 'slide': TW.append(f'tl.fromTo("#{i}",{{y:90,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{t0:.3f});')
    elif pop == 'fade': TW.append(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:0.3,ease:"none"}},{t0:.3f});')
    if sfx: SFX.append((t0 - 0.03, sfx, {'pop': 0.45, 'impact': 0.7, 'tick': 0.5, 'cash': 0.7, 'whoosh': 0.4, 'logo': 0.9}.get(sfx, 0.5)))
    return i

CHECK = '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="#1fbf5b"/><path d="M6.5 12.5l3.6 3.6 7.4-7.6" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = '<svg viewBox="0 0 24 24" class="ic"><circle cx="12" cy="12" r="11" fill="#ff2d2d"/><path d="M7.5 7.5l9 9M16.5 7.5l-9 9" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/></svg>'
def L3(word, sub=''):  # Script-1 style orange 3D label
    n = len(re.sub('&[a-z]+;', 'x', word)); fs = min(118, int(1480 / max(1, n)))
    return f'<span class="l3" style="font-size:{fs}px">{word}</span>' + (f'<span class="l3s">{sub}</span>' if sub else '')

R = 'raw/pv/'; I = 'raw/pi/'
# ---------------- money composite (map + keyed falling notes) ----------------
if not os.path.exists('mapvid/map_gujarat_money.mp4'):
    sh('ffmpeg -v error -y -i mapvid/map_gujarat_red.mp4 -stream_loop -1 -i raw/pv/w2_24.mp4 -filter_complex '
       '"[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,chromakey=0x00d000:0.22:0.08,format=yuva420p[m];[0:v][m]overlay=0:0:shortest=1,format=yuv420p" '
       '-t 3.5 -c:v libx264 -crf 18 -preset veryfast -g 15 mapvid/map_gujarat_money.mp4')

# ================= TIMELINE (every cut on a spoken word) =================
t_gur = T('गुडग'); t_aaj = T('^और', 3.0); t_20 = T('^20', 4.0); t_rate = T('रेट'); t_2018 = T('2018'); t_noida = T('नॉ|नौ|नो', 8.5)
t_jewar = T('जेवर'); t_ign = T('इग्न'); t_aaj2 = T('^और', 10.9); t_double = T('डबल'); t_ab = T('^अब'); t_guj = T('गुजरात')
t_dho = T('धोलेरा', 16.0); t_jo = T('^जो', 17.9); t_shen = T('शें|शे'); t_india = T('इंडिया', 20.5); t_hub = T('इकन|इको')
# P1 hook ------------------------------------------------------------
shot(0.0, t_aaj, I + 'o2_17.jpg', 'i', look='old', kb='in', punch=False, whoosh=False)
text(0.05, t_aaj, '2000', 'big yr', y=560, pop='stamp', sfx='impact')
text(t_gur, t_aaj, L3('GURGAON', 'SIRF JUNGLE?'), 'w3', y=980, sfx='pop')
flash(t_aaj)
shot(t_aaj, t_2018, R + 'g1_33.mp4', ss=0.5, kb='in')
text(t_aaj + 0.1, t_2018, L3('GURGAON', 'TODAY'), 'w3', y=420, sfx=None)
text(t_20, t_2018, '<span class="cnt" data-from="20000" data-to="45000">₹20,000 – ₹45,000</span><span class="unit">/ SQ FT</span>', 'pill big2', y=1230, sfx='cash')
flash(t_2018)
shot(t_2018, t_aaj2, I + 'o2_7.jpg', 'i', look='old', kb='in')
text(t_2018 + 0.05, t_aaj2, '2018', 'big yr', y=520, pop='stamp', sfx='impact')
text(t_noida, t_aaj2, L3('NOIDA • JEWAR'), 'w3', y=960, sfx='pop')
text(t_ign, t_aaj2, 'IGNORED', 'stamp', y=1250, pop='stamp', sfx='impact')
shot(t_aaj2, t_ab + 0.5, R + 'n1_13.mp4', ss=2.0)
text(t_double, t_ab + 0.5, '<span class="up">▲</span> PRICES 2X', 'pill big2', y=1230, sfx='cash')
mapshot(t_ab + 0.5, t_jo, 'mapvid/map_india_gujarat_dholera.mp4')
mt = t_ab + 0.5
text(mt + 0.15, mt + 1.6, L3('INDIA'), 'w3', x=LABELS['india']['xy'][0] - 300, y=LABELS['india']['xy'][1] - 140, sfx=None)
text(max(t_guj - 0.1, mt + 1.7), t_dho - 0.05, L3('GUJARAT'), 'w3', x=LABELS['gujarat']['xy'][0] - 300, y=LABELS['gujarat']['xy'][1] - 330, sfx='pop')
text(t_dho, t_jo, L3('DHOLERA SIR', "INDIA'S FIRST GREENFIELD SMART CITY"), 'w3', y=640, sfx='impact')
flash(t_jo)
shot(t_jo, t_india, R + 's2_0.mp4', ss=1.0)
text(t_shen - 0.05, t_india, '<span class="ttl">INDIA\'S SHENZHEN</span><span class="tsub">China\'s electronics hub — now in Gujarat</span>', 'tw', y=1180, sfx='impact')
shot(t_india, T('नॉइडा|नोएडा|नॉड', 22.5), I + 'd4_21.jpg', 'i', kb='out')
text(t_hub - 0.1, T('नॉइडा|नोएडा|नॉड', 22.5), '<span class="ttl">NEW ECONOMIC HUB</span>', 'tw', y=1250, sfx='pop')

# P2 comparison ------------------------------------------------------
p2 = T('नॉइडा|नोएडा|नॉड', 22.5); t_late = T('लेट'); t_lekin = T('लेकिन', 27.0); t_early = T('अर्ली'); t_wealth = T('वेल्थ')
t_ye = T('^ये', 31.5); t_920 = T('920'); t_sg = T('सिंग'); t_mum = T('मुंबई'); t_amd = T('एहम|अहम', 36.5); t_aur = T('^और', 38.2)
t_dubai = T('दुबई'); t_palm = T('पाम'); t_hal = T('^वही', 41.0); t_halw = T('हाल|हैल');
shot(p2, t_lekin, R + 'n1_0.mp4', ss=3.0, look='dark')
EL.append(f'<div class="clip ov" {clip_attrs(p2, t_ye, 15)} style="left:0;right:0;top:0;bottom:0;z-index:15"><svg id="graph" viewBox="0 0 1080 1920" width="1080" height="1920">'
          '<line x1="150" y1="1400" x2="960" y2="1400" stroke="rgba(255,255,255,.55)" stroke-width="4"/><line x1="150" y1="1400" x2="150" y2="520" stroke="rgba(255,255,255,.55)" stroke-width="4"/>'
          '<path id="gcurve" d="M150 1390 C 420 1385, 560 1330, 700 1120 S 880 640, 950 560" fill="none" stroke="#ffd23f" stroke-width="12" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>'
          '<text x="560" y="1470" fill="#fff" font-family="Poppins" font-weight="700" font-size="34" text-anchor="middle">TIME →</text></svg></div>')
TW.append(f'tl.fromTo("#gcurve",{{strokeDashoffset:1400}},{{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"}},{p2 + 0.1:.3f});')
EL.append(f'<div id="gdot1" class="clip ov" {clip_attrs(p2 + 1.5, t_ye, 16)} style="left:922px;top:532px;z-index:16"><div class="dot red"></div></div>')
TW.append(f'tl.fromTo("#gdot1",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{p2 + 1.5:.3f});')
text(p2 + 0.4, t_ye, L3('GURGAON • NOIDA', 'PRICES ALREADY PEAKED'), 'w3', y=300, sfx='pop')
text(t_late, t_ye, CROSS + ' LATE ENTRY', 'chip red', x=520, y=640, pop='slide', sfx='impact')
flash(t_lekin, sfx=False)
shot(t_lekin, t_ye, I + 'd1_23.jpg', 'i', look='dark', kb='in')
EL.append(f'<div id="gdot2" class="clip ov" {clip_attrs(t_early - 0.1, t_ye, 16)} style="left:150px;top:1360px;z-index:16"><div class="dot green"></div></div>')
TW.append(f'tl.fromTo("#gdot2",{{scale:0}},{{scale:1.3,duration:0.35,ease:"back.out(3)"}},{t_early - 0.1:.3f});')
text(t_early, t_ye, CHECK + ' DHOLERA = EARLY ENTRY', 'chip green', x=190, y=1220, pop='slide', sfx='tick')
text(t_wealth - 0.1, t_ye, '<span class="ttl">WEALTH ZONE</span>', 'tw', y=1520, sfx='pop')
mapshot(t_ye, t_dubai, 'mapvid/map_dholera_area.mp4')
text(t_920 - 0.05, t_dubai, '<span class="l3 xl">920 SQ KM</span><span class="l3s">DHOLERA SIR</span>', 'w3', y=330, sfx='impact')
bars = [('DHOLERA', 920, '#ff5a1f', t_920 + 0.3), ('SINGAPORE', 735, '#ffffff', t_sg), ('MUMBAI', 603, '#ffffff', t_mum), ('AHMEDABAD', 505, '#ffffff', t_amd)]
for k, (nm, v, col, tb) in enumerate(bars):
    bi = nid('b'); wpx = int(760 * v / 920)
    EL.append(f'<div class="clip ov" {clip_attrs(tb, t_dubai, 18)} style="left:120px;top:{760 + k * 190}px;z-index:18"><div class="barlbl">{nm} <b>{v} km²</b></div>'
              f'<div id="{bi}" class="bar" style="width:{wpx}px;background:{col}"></div></div>')
    TW.append(f'tl.fromTo("#{bi}",{{scaleX:0}},{{scaleX:1,duration:0.45,ease:"power3.out"}},{tb:.3f});'); SFX.append((tb, 'pop', 0.4))
text(t_aur, t_dubai, CHECK + ' BIGGER THAN ALL 3', 'chip green', y=1570, pop='slide', sfx='tick')
flash(t_dubai)
shot(t_dubai, t_palm, R + 'o4_19.mp4', ss=1.0)
text(t_dubai + 0.05, t_palm, '<span class="dubai">DUBAI</span>', 'plain', y=820, sfx='impact')
shot(t_palm, t_hal, R + 'o5_36.mp4', ss=0.5, punch=False)
text(t_palm + 0.1, t_hal, L3('PALM JUMEIRAH'), 'w3', y=1180, sfx='pop')
shot(t_hal, T('लेकिन', 44.0), I + 'd2_49.jpg', 'i', kb='in')
text(t_halw, T('लेकिन', 44.0), '<span class="halcrow">Halcrow</span><span class="tsub">SAME ENGINEERS • DESIGNING DHOLERA</span>', 'tw', y=860, sfx='impact')

# P3 2026 reality ------------------------------------------------------
t_ruk = T('लेकिन', 44.0); t_paper = T('पेपर'); t_2026 = T('2026'); t_109 = T('109'); t_exp = T('एक्सप्रेस'); t_air = T('airport|एयरपोर्ट|एपोर्ट')
t_run = T('runway|रनवे'); t_atc = T('ATC'); t_100 = T('^100'); t_rail_amt = T('^20', 57.5); t_semi = T('semi|सेमी'); t_appr = T('approval|अप्रूवल')
t_road = T('road|रोड'); t_airw = T('^air|एयर', t_road); t_railw = T('rail|रेल', t_airw); t_teeno = T('तीनों')
MUSIC_SWITCH = t_ruk
flash(t_ruk, col='#ffffff', d=0.45, peak=1.0)
shot(t_ruk, t_2026, I + 'd1_10.jpg', 'i', look='old', kb='out')
text(t_ruk + 0.1, t_2026, '<span class="ttl">RUKIYE!</span>', 'tw', y=420, pop='stamp', sfx='impact')
text(t_paper, t_2026, 'ONLY ON PAPER?', 'stamp', y=1180, pop='stamp', sfx='impact')
flash(t_2026)
shot(t_2026, t_109, R + 'dexp_44.mp4', ss=0.5)
text(t_2026, t_109, '<span class="big2026">2026</span><span class="l3s">GROUND REALITY</span>', 'w3', y=760, pop='stamp', sfx='impact')
shot(t_109, t_exp, I + 'd5_0.jpg', 'i', kb='in')
text(t_109, t_air, '<span class="l3 xl">109 KM</span>', 'w3', y=500, sfx='impact')
shot(t_exp, t_air, I + 'd5_17.jpg', 'i', kb='out', whoosh=False)
text(t_exp, t_air, '<span class="road3d">EXPRESSWAY</span>', 'plain', y=1180, sfx=None)
text(t_exp + 0.4, t_air, CHECK + ' OPEN 2026', 'chip green', y=1480, pop='slide', sfx='tick')
flash(t_air)
shot(t_air, t_atc, R + 'a1_15.mp4', ss=0.5)
text(t_run, t_atc + 0.2, CHECK + ' RUNWAY READY', 'chip green', y=1250, pop='slide', sfx='tick')
shot(t_atc, t_rail_amt, I + 'm9_10.jpg', 'i', kb='in', whoosh=False)
text(t_atc, t_rail_amt, CHECK + ' ATC TOWER READY', 'chip green', y=1250, pop='slide', sfx='tick')
text(t_100, t_rail_amt, '<span class="l3 xl">100%</span>', 'w3', y=430, sfx='impact')
flash(t_rail_amt)
shot(t_rail_amt, T('^और', t_teeno), I + 'm6_3.jpg', 'i', kb='in')
text(t_rail_amt + 0.05, t_road, '₹20,667 CR', 'pill big2', y=420, sfx='cash')
text(t_semi, t_road, '<span class="ttl">SEMI HIGH-SPEED RAIL</span>', 'tw', y=1180, sfx='pop')
text(t_appr, t_road, CHECK + ' CABINET APPROVED', 'chip green', y=1420, pop='slide', sfx='tick')
# triple split road / air / rail
for k, (tt, src, kind, nm) in enumerate([(t_road, I + 'd5_8.jpg', 'i', 'ROAD'), (t_airw, R + 'a1_15.mp4', 'v', 'AIR'), (t_railw, I + 'r1_4.jpg', 'i', 'RAIL')]):
    ci = nid('p'); CRED.add(src)
    f = prep_v(src, 3.0, 4.0) if kind == 'v' else prep_i(src)
    tend = T("^और", t_teeno)
    inner = (f'<video id="{ci}v" class="clip bandm" src="{f}" muted playsinline {clip_attrs(tt, tend, 5 + k)}></video>' if kind == 'v' else f'<img class="bandm" src="{f}">')
    EL.append(f'<div id="{ci}" class="band" style="top:{k * 640}px;z-index:{5 + k}">{inner}'
              f'<div class="bandlbl">{nm}</div></div>')
    TW.append(f'tl.set("#{ci}",{{autoAlpha:0}},0);tl.set("#{ci}",{{autoAlpha:1}},{tt:.3f});tl.set("#{ci}",{{autoAlpha:0}},{tend:.3f});')
    TW.append(f'tl.fromTo("#{ci}",{{xPercent:{-100 if k % 2 == 0 else 100}}},{{xPercent:0,duration:0.32,ease:"power3.out"}},{tt:.3f});'); SFX.append((tt - 0.1, 'whoosh', 0.45))
text(t_teeno, T('^और', t_teeno), 'ALL 3 TOGETHER', 'pill big2', y=880, pop='stamp', sfx='impact')

# P4 China + Tata ------------------------------------------------------
p4 = T('^और', t_teeno); t_china = T('चाइना'); t_chal = T('challenge|चैलेंज'); t_yahan = T('यहां|यहाँ', t_chal); t_tata = T('Tata|टाटा')
t_91 = T('^91'); t_pehla = T('पहला', t_91); t_fab = T('fab|फैब'); t_fuji = T('Fuji|फूजी'); t_asml = T('ASML'); t_renew = T('Renew|ReNew|रिन्यू')
t_crys = T('Crystal|क्रिस्टल'); t_adani = T('Adani|अडानी'); t_lt = T('^L'); t_mah = T('Mahindra|महिंद्रा'); t_ved = T('Vedanta|वेदांता')
t_ess = T('SR|Essar|एस्सार|Aesr', t_ved); t_inv = T('इन्वेस्ट|invest', t_ess)
shot(p4, t_yahan, 'mapvid/map_china.mp4', ss=0.0, look='none', punch=True)
EL.append(f'<div class="clip credit" {clip_attrs(p4, t_yahan, 30)}>Imagery: Sentinel-2 cloudless by EOX (CC BY 4.0)</div>')
text(t_china - 0.05, t_yahan, '<span class="china">CHINA</span>', 'plain', y=520, pop='stamp', sfx='impact')
text(t_chal - 0.05, t_yahan, '<span class="ttl">BIGGEST CHALLENGE</span>', 'tw', y=1380, sfx='pop')
flash(t_yahan, col='#ffffff')
shot(t_yahan, t_pehla, 'mapvid/map_gujarat_money.mp4', ss=0.0, look='none')
text(t_tata, t_pehla, '<span class="ttl">TATA ELECTRONICS</span>', 'tw', y=420, sfx='pop')
text(t_91, t_pehla, '₹91,000 Cr.', 'pill big3', y=1300, sfx='cash')
shot(t_pehla, t_fuji, R + 'm8_22.mp4', ss=1.0)
text(t_fab - 0.3, t_fuji, '<span class="ttl">INDIA\'S 1st</span><span class="ttl y2">SEMICONDUCTOR FAB</span>', 'tw', y=1150, sfx='impact')
shot(t_fuji, t_adani, I + 'd4_23.jpg', 'i', kb='in')
for k, (tt, nm) in enumerate([(t_fuji, 'FUJIFILM'), (t_asml, 'ASML'), (t_renew, 'ReNew'), (t_crys, 'CRYSTAL MATRIX')]):
    text(tt, t_adani, nm, 'chip', x=90 + (k % 2) * 470, y=560 + (k // 2) * 170, pop='pop', sfx='pop')
shot(t_adani, t_ved, R + 'm1_13.mp4', ss=2.0)
shot(t_ved, t_inv + 0.9, I + 'd4_0.jpg', 'i', kb='in')
for k, (tt, nm) in enumerate([(t_adani, 'ADANI'), (t_lt, 'L&amp;T'), (t_mah, 'MAHINDRA'), (t_ved, 'VEDANTA'), (t_ess, 'ESSAR')]):
    text(tt, t_inv + 0.9, nm, 'chip gold', x=90 + (k % 2) * 470, y=520 + (k // 2) * 170, pop='pop', sfx='pop')
text(t_inv, t_inv + 0.9, 'INVESTING IN DHOLERA', 'pill big2', y=1250, pop='stamp', sfx='impact')

# P5 futuristic city ------------------------------------------------------
p5 = T('^5|पांच|पाँच', t_inv); t_mw = T('MW|मेग', p5); t_river = T('आर्टि|artificial'); t_asia = T('एशिया'); t_cyc = T('साइकल|साइकिल'); t_wifi = T('स्मार्ट', t_cyc)
t_ind = T('इंडा|इंड|industr', t_wifi); t_job = T('जॉब'); t_sch = T('स्कूल'); t_hos = T('हॉस्प'); t_mod = T('मॉड'); t_sab = T('^सब', t_mod); t_fut = T('फ्यूच')
flash(p5)
shot(p5, T('इंडिया', p5), R + 'o8_6.mp4', ss=1.0)
text(t_mw - 0.2, T('इंडिया', p5), '<span class="l3 xl">5000 MW</span><span class="l3s">SOLAR PARK</span>', 'w3', y=1180, sfx='impact')
shot(T('इंडिया', p5), t_asia, I + 'd5_33.jpg', 'i', kb='in')
text(t_river - 0.1, t_asia, '<span class="ttl">INDIA\'S 1st</span><span class="ttl y2">ARTIFICIAL RIVER</span>', 'tw', y=1150, sfx='pop')
shot(t_asia, t_wifi, I + 'o11_1.jpg', 'i', kb='in')
text(t_asia + 0.1, t_wifi, '<span class="ttl">ASIA\'S BIGGEST</span><span class="ttl y2">CYCLE TRACK</span>', 'tw', y=1150, sfx='pop')
shot(t_wifi, t_ind, R + 'sl_42.mp4', ss=1.0)
EL.append(f'<div id="wifi" class="clip ov" {clip_attrs(t_wifi + 0.1, t_ind, 19)} style="left:390px;top:360px;z-index:19"><svg viewBox="0 0 100 80" width="300" height="240">'
          '<path id="w3" d="M10 32 Q50 -4 90 32" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/><path id="w2" d="M24 46 Q50 22 76 46" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
          '<path id="w1" d="M37 60 Q50 49 63 60" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="50" cy="71" r="6" fill="#ff5a1f"/></svg></div>')
for k, wv in enumerate(['w1', 'w2', 'w3']): TW.append(f'tl.fromTo("#{wv}",{{opacity:0}},{{opacity:1,duration:0.15}},{t_wifi + 0.15 + k * 0.18:.3f});')
text(t_wifi + 0.2, t_ind, '<span class="ttl">SMART WiFi STREET LIGHTS</span>', 'tw', y=1250, sfx='pop')
mont = [(t_ind, R + 'm1_9.mp4', 'v', 'INDUSTRIES'), (t_job, R + 'm2_11.mp4', 'v', 'JOBS'), (t_sch, I + 'm3_14.jpg', 'i', 'SCHOOLS'), (t_hos, I + 'm4_3.jpg', 'i', 'HOSPITALS'), (t_mod, R + 'm5_0.mp4', 'v', 'MODERN LIFESTYLE')]
for k, (tt, src, kind, nm) in enumerate(mont):
    nxt = mont[k + 1][0] if k + 1 < len(mont) else t_sab
    flash(tt, d=0.22, peak=0.7, sfx=(k == 0))
    shot(tt, nxt, src, kind, ss=1.0, punch=False, whoosh=False)
    text(tt, nxt, f'<span class="mword">{nm}</span>', 'plain', y=860, pop='stamp', sfx='impact')
shot(t_sab, T('अगर', t_fut), R + 'fc_25.mp4', ss=1.0)
text(t_fut - 0.2, T('अगर', t_fut), '<span class="ttl">SELF-SUSTAINABLE</span><span class="ttl y2">FUTURISTIC CITY</span>', 'tw', y=1150, sfx='impact')

# P6 CTA ------------------------------------------------------
p6 = T('अगर', t_fut); t_g = T('गुडग', p6); t_n = T('नॉ|नौ|नो', t_g); t_dub = T('दुबारा|दोबारा', p6); t_to = T('^तो', t_dub); t_10 = T('^10', t_to); t_5x = T('^5', t_10 + 0.5)
t_ver = T('verified|वेरिफ', t_5x); t_clear = T('clear|क्लियर'); t_conn = T('connect|कनेक्ट', t_clear); t_dl = T('dream|ड्रीम'); t_abhi = T('अभी', t_dl); t_last = T('धोलेरा', t_abhi)
for k, (src, nm, tt) in enumerate([(R + 'g1_3.mp4', 'GURGAON', t_g), (R + 'n1_13.mp4', 'NOIDA', t_n)]):
    ci = nid('p'); CRED.add(src); f = prep_v(src, 1.0, 5.0, 'old')
    EL.append(f'<div id="{ci}" class="band2" style="top:{k * 960}px;z-index:{5 + k}"><video id="{ci}v" class="clip bandm" src="{f}" muted playsinline {clip_attrs(p6, t_to, 5 + k)}></video>'
              f'<div class="bandlbl" style="top:40px;bottom:auto">{nm}</div></div>')
    TW.append(f'tl.fromTo("#{ci}",{{xPercent:{-100 if k == 0 else 100}}},{{xPercent:0,duration:0.32,ease:"power3.out"}},{p6 + k * 0.12:.3f});'); SFX.append((p6 + k * 0.12 - 0.1, 'whoosh', 0.45))
    TW.append(f'tl.set("#{ci}",{{autoAlpha:0}},0);tl.set("#{ci}",{{autoAlpha:1}},{p6:.3f});tl.set("#{ci}",{{autoAlpha:0}},{t_to:.3f});')
    text(tt, t_to, 'MISSED', 'stamp', y=300 + k * 960, pop='stamp', sfx='impact')
text(t_dub - 0.1, t_to, "DON'T MISS DHOLERA", 'pill big2 red', y=880, pop='stamp', sfx='impact')
flash(t_to)
shot(t_to, t_ver, I + 'd1_20.jpg', 'i', kb='in')
for k, h in enumerate([220, 300, 420, 560, 760]):
    bi = nid('r');
    EL.append(f'<div class="clip ov" {clip_attrs(t_10 - 0.4, t_ver, 18)} style="left:{150 + k * 160}px;top:{1450 - h}px;z-index:18"><div id="{bi}" class="roi" style="height:{h}px"></div></div>')
    TW.append(f'tl.fromTo("#{bi}",{{scaleY:0}},{{scaleY:1,duration:0.4,ease:"power3.out"}},{t_10 - 0.4 + k * 0.12:.3f});')
text(t_10, t_ver, '<span class="l3 xl">10X</span><span class="l3s">IN 5 YEARS</span>', 'w3', y=330, sfx='cash')
text(t_5x, t_ver, '5X GROWTH EXPECTED', 'pill big2', y=1520, pop='stamp', sfx='impact')
flash(t_ver)
shot(t_ver, t_conn, I + 'd1_23.jpg', 'i', kb='out')
text(t_ver, t_conn, CHECK + ' VERIFIED PLOTS', 'chip green', x=150, y=820, pop='slide', sfx='tick')
text(t_clear, t_conn, CHECK + ' CLEAR TITLE', 'chip green', x=150, y=990, pop='slide', sfx='tick')
# brand + end card (white, like the Script-1 reel)
EL.append(f'<div id="endbg" class="clip endbg" {clip_attrs(t_conn, TOTAL, 50)}></div>')
TW.append(f'tl.fromTo("#endbg",{{opacity:0}},{{opacity:1,duration:0.25}},{t_conn:.3f});')
EL.append(f'<div id="endlogo" class="clip endlogo" {clip_attrs(t_conn, TOTAL, 52)}><img src="assets/dld_logo.png"></div>')
TW.append(f'tl.fromTo("#endlogo",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.6,ease:"back.out(1.8)"}},{t_conn + 0.05:.3f});'); SFX.append((t_conn, 'logo', 0.9))
EL.append(f'<div id="cbox" class="clip cbox" {clip_attrs(t_abhi, TOTAL, 53)}><div class="cav">DLD</div><div class="cin"><span id="ctype">DHOLERA</span><span class="caret"></span></div><div class="csend">➤</div></div>')
TW.append(f'tl.fromTo("#cbox",{{y:120,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{t_abhi:.3f});')
TW.append(f'tl.fromTo("#ctype",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.6,ease:"steps(7)"}},{t_last - 0.3:.3f});')
text(t_abhi + 0.1, TOTAL, 'COMMENT "DHOLERA"', 'pill big2 navy', y=1180, pop='stamp', sfx='impact', z=54)
SFX.append((t_last, 'tick', 0.6))

# ---------------- persistent watermark ----------------
EL.append(f'<div id="wm" class="clip wmw" {clip_attrs(0, t_conn, 45)}><img class="wm" src="assets/dld_logo.png"></div>')

# ---------------- audio mix ----------------
SR = 44100
def lw(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
N = int(TOTAL * SR); mix = np.zeros((N, 2), np.float32)
vo = lw('vo/vo_final.wav'); vo *= 0.95 / max(1e-6, np.abs(vo).max()); o = int(PRE * SR); mix[o:o + len(vo)] += vo[:N - o]
# ducking envelope from the voice
mono = np.abs(vo.mean(1)); win = int(0.08 * SR); k = np.ones(win) / win
envv = np.convolve(mono, k, 'same'); act = np.clip(envv / (envv.max() * 0.12), 0, 1)
act = np.convolve(act, np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same'); duck = np.ones(N, np.float32); duck[o:o + len(act)] = 1 - 0.55 * np.clip(act, 0, 1)
def music(f, t0, t1, ss, gain):
    y = lw(f); a, b = int(t0 * SR), min(N, int(t1 * SR)); n = b - a; s = int(ss * SR)
    seg = np.concatenate([y[s:]] + [y] * 4)[:n].copy(); fi, fo = int(0.25 * SR), int(0.6 * SR)
    seg[:fi] *= np.linspace(0, 1, fi)[:, None]; seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
    rms = np.sqrt((seg ** 2).mean()) + 1e-9; seg *= gain / rms
    mix[a:b] += seg * duck[a:b, None]
music('music/140.mp3', 0.0, MUSIC_SWITCH + 0.25, 0.0, 0.085)
music('music/474.mp3', MUSIC_SWITCH, TOTAL, 2.0, 0.095)
SFXF = {'whoosh': ['sfx/1492.mp3', 'sfx/1490.mp3', 'sfx/166.mp3', 'sfx/3115.mp3'], 'impact': ['sfx/772.mp3', 'sfx/1143.mp3'], 'pop': ['sfx/2364.mp3', 'sfx/3005.mp3'],
        'tick': ['sfx/2870.mp3'], 'cash': ['sfx/1989.mp3', 'sfx/1993.mp3'], 'shutter': ['sfx/1133.mp3'], 'zoom': ['sfx/2608.mp3'], 'logo': ['sfx/2900.mp3']}
cache = {}; cnt = {}
for t, kind, g in sorted(SFX):
    fs = SFXF[kind]; c = cnt.get(kind, 0); cnt[kind] = c + 1; f = fs[c % len(fs)]
    if f not in cache:
        y = lw(f); y /= (np.abs(y).max() + 1e-9); cache[f] = y
    y = cache[f][:int(2.5 * SR)] * g * 0.42; a = max(0, int(t * SR)); b = min(N, a + len(y)); mix[a:b] += y[:b - a]
mix = np.tanh(mix * 1.1) / np.tanh(1.1); sf.write(f'{A}/mix_raw.wav', mix, SR)
sh(f'ffmpeg -v error -y -i {A}/mix_raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 {A}/mix.wav')

# ---------------- page ----------------
css = open('style.css').read()
html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
<title>DLD Part 2</title><script src="gsap.min.js"></script><style>{css}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-width="{W}" data-height="{H}" data-duration="{TOTAL}">
<div id="ground" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0"></div>
{chr(10).join(EL)}
<div id="vig" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="44"></div>
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{TOTAL}" data-track-index="99"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(TW)}
tl.to({{}}, {{duration: 0.01}}, {TOTAL - 0.02});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script></body></html>'''
open('index.html', 'w').write(html)
json.dump(sorted(CRED), open('credits_used.json', 'w'), indent=1)
print('TOTAL', TOTAL, 'elements', len(EL), 'tweens', len(TW), 'sfx', len(SFX), 'music switch', MUSIC_SWITCH)
