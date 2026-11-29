# build4.py - DLD Part 2, v4: real footage only, reference-reel pacing (~3 s shots), natural-speed voice.
# Every shot starts on a spoken word (vo/words_natural.json). Output: index.html + assets/mix.wav
import os, re, json, subprocess, hashlib, sys
import numpy as np, soundfile as sf

P = os.path.dirname(os.path.abspath(__file__)); os.chdir(P)
A = 'assets'; os.makedirs(f'{A}/c4', exist_ok=True)
W, H, FPS = 1080, 1920, 30
WORDS = json.load(open('vo/words_natural.json'))
VO = 'vo/vo_natural.wav'
def sh(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
VO_DUR = dur(VO); T_END = None
LABELS = json.load(open('mapvid/labels.json'))

def T(pat, after=0.0):
    for w, s, e in WORDS:
        if s + 1e-3 >= after and re.search(pat, w): return round(s, 3)
    raise SystemExit(f'anchor not found: {pat} after {after}')

# ---------------- sources (all real footage, see SOURCES.md) ----------------
Y = 'yt/'
SRC = dict(OLDG=Y + 'ytW--3a97rg.mp4', AC=Y + 'qSNSTLMOE5w.mp4', CI=Y + '8FWn1OFJLOg.mp4', JW=Y + '3I-9fde7IQ4.mp4', JW2=Y + 'JSElqRuyWJ8.mp4',
           NIA=Y + 'YfxSvZNFwsM.mp4', NOI=Y + 'qh7X2ZVq15Y.mp4', GN=Y + '6-u8wr8Tyjg.mp4', SZ=Y + '45X0Q1d6Jwk.mp4', PALM=Y + 'xbrldbmwhwA.mp4',
           AD=Y + 'GZTvw6qu3Mc.mp4', WD=Y + 'VgDd1-0js1c.mp4', XO=Y + 'xoff.mp4', DM=Y + 'ZaPl70iZ6e8.mp4', RN=Y + 'GHUwwnsnEmk.mp4',
           DA=Y + 'dzlNxGW53dw.mp4', DA2=Y + 'cTSLFvG2MzI.mp4', DG=Y + '_3WrcAarrZA.mp4', ISK=Y + 'I7DIGZsZJMY.mp4')
PRE = {'AD': 'delogo=x=712:y=878:w=124:h=30,'}   # faint channel watermark on the Apna Dholera video
BAND = {'DA': (0.0, 0.885), 'DA2': (0.0, 0.885), 'DM': (0.09, 0.91), 'JW': (0.085, 0.84)}   # crop off the bottom ticker bar of these two channels
_info = {}
def info(f):
    if f not in _info:
        o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(',')
        _info[f] = (int(o[0]), int(o[1]), dur(f))
    return _info[f]

GRADE = {'nat': 'eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.45',
         'old': 'hue=s=0,colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131,eq=contrast=1.12:brightness=-0.02,noise=alls=14:allf=t,vignette=PI/4.5',
         'fade': 'eq=contrast=0.97:saturation=0.55:brightness=0.02,colorbalance=rs=.04:bs=-.04,unsharp=5:5:0.3',
         'dim': 'eq=contrast=1.02:saturation=0.85:brightness=-0.06,unsharp=5:5:0.4'}

def prep(key, ss, d, cx=0.5, cy=0.5, zoom=1.0, look='nat', speed=1.0):
    src = SRC[key]; w, h, sd = info(src); b0, b1 = BAND.get(key, (0.0, 1.0))
    ss = max(0.0, min(ss, sd - d * speed - 0.1))
    hb = (b1 - b0) * h; ch = hb / zoom; cw = ch * 9 / 16
    if cw > w: cw = w; ch = cw * 16 / 9
    x = min(max(0, cx * w - cw / 2), w - cw); y = b0 * h + min(max(0, (hb - ch) * cy), hb - ch)
    tag = hashlib.md5(f'{src}{ss:.2f}{d:.2f}{cx}{cy}{zoom}{look}{speed}{b0}{b1}{PRE.get(key, "")}'.encode()).hexdigest()[:10]; out = f'{A}/c4/{key}_{tag}.mp4'
    if not os.path.exists(out):
        sp = f',setpts=PTS/{speed}' if speed != 1.0 else ''
        sh(f'ffmpeg -v error -y -ss {ss:.3f} -t {d * speed + 0.5:.3f} -i "{src}" -vf "{PRE.get(key, "")}crop={int(cw)}:{int(ch)}:{int(x)}:{int(y)},scale={W}:{H}:flags=lanczos,setsar=1{sp},fps={FPS},{GRADE[look]}" '
           f'-t {d + 0.3:.3f} -an -c:v libx264 -preset fast -crf 18 -g 15 -pix_fmt yuv420p "{out}"')
    return out

# ---------------- composition DSL ----------------
EL, TW, SFX, USED = [], [], [], []
def ca(t0, t1, tr): return f'data-start="{t0:.3f}" data-duration="{max(0.05, t1 - t0):.3f}" data-track-index="{tr}"'
_n = [0]
def nid(p='e'): _n[0] += 1; return f'{p}{_n[0]}'
_kb = [0]

_sc = {}
def scenes(key):
    if key not in _sc:
        p = SRC[key][:-4] + '.scenes.txt'
        if os.path.exists(p):
            v = [float(x) for x in open(p).read().split()]; _sc[key] = [0.0] + v[1:] + [v[0]]
        else: _sc[key] = [0.0, info(SRC[key])[2]]
    return _sc[key]
WARN = []
def fit(key, ss, d, speed):
    """keep [ss, ss+d*speed] inside one detected scene; slow down (>=0.7x) if the scene is too short"""
    c = scenes(key); a = max(x for x in c if x <= ss + 1e-6); b = min(x for x in c if x > ss + 1e-6)
    need = d * speed
    if ss + need <= b - 0.05: return ss, speed
    if b - a - 0.12 >= need: return max(a + 0.06, b - need - 0.06), speed
    L = b - a - 0.12
    if L >= 0.7 * d: return a + 0.06, L / d
    WARN.append(f'{key}@{ss}: scene {a:.1f}-{b:.1f} too short for {d:.1f}s'); return ss, speed
def shot(t0, t1, key, ss, speed=1.0, **kw):
    """real footage, full frame, very slow push (in/out alternating) - no punch, no blur"""
    ss, speed = fit(key, ss, t1 - t0 + 0.1, speed)
    f = prep(key, ss, t1 - t0 + 0.1, speed=speed, **kw); i = nid('s'); USED.append((round(t0, 2), round(t1, 2), key, round(ss, 2), f))
    EL.append(f'<video id="{i}" class="clip m" src="{f}" muted playsinline {ca(t0, t1 + 0.04, 1)} style="z-index:1"></video>')
    _kb[0] += 1; s0, s1 = (1.0, 1.06) if _kb[0] % 2 else (1.06, 1.0)
    TW.append(f'tl.fromTo("#{i}",{{scale:{s0}}},{{scale:{s1},duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});')
    return i

def mapshot(t0, t1, f, credit=True):
    i = nid('s'); USED.append((round(t0, 2), round(t1, 2), 'MAP', 0, f))
    EL.append(f'<video id="{i}" class="clip m" src="{f}" muted playsinline {ca(t0, t1 + 0.04, 1)} style="z-index:1"></video>')
    if credit: EL.append(f'<div id="{nid("cr")}" class="clip credit" {ca(t0, t1, 30)}>Imagery: Sentinel-2 cloudless by EOX (CC BY 4.0)</div>')
    SFX.append((t0 - 0.1, 'whoosh', 0.35)); return i

def flash(t, col='#fff4e6', d=0.30, peak=0.75):
    i = nid('f'); EL.append(f'<div id="{i}" class="clip flash" {ca(t, t + d, 40)} style="background:{col}"></div>')
    TW.append(f'tl.fromTo("#{i}",{{opacity:{peak}}},{{opacity:0,duration:{d:.2f},ease:"power2.out"}},{t:.3f});')
    SFX.append((t - 0.15, 'whoosh', 0.3))

def L3(word, sub='', fs=None):
    n = len(re.sub('&[a-z#0-9]+;', 'x', word)); fs = fs or min(124, int(1500 / max(1, n)))
    return f'<span class="l3" style="font-size:{fs}px">{word}</span>' + (f'<span class="l3s">{sub}</span>' if sub else '')
def WT(word, sub='', fs=None):   # reference "DUBAI": heavy white word
    n = len(word); fs = fs or min(170, int(1700 / max(1, n)))
    return f'<span class="wt" style="font-size:{fs}px">{word}</span>' + (f'<span class="l3s">{sub}</span>' if sub else '')

def label(t0, t1, html, y=760, x=None, z=20, sfx=True, out=True):
    i = nid('t'); pos = f'left:0;right:0;top:{y}px;text-align:center;' if x is None else f'left:{x - 540}px;width:1080px;top:{y}px;text-align:center;'
    EL.append(f'<div id="{i}" class="clip ov" {ca(t0, t1, z)} style="{pos}z-index:{z}"><div class="w3">{html}</div></div>')
    TW.append(f'tl.fromTo("#{i}",{{scale:0.72,opacity:0}},{{scale:1,opacity:1,duration:0.45,ease:"back.out(1.7)"}},{t0:.3f});')
    if out and t1 - t0 > 0.9: TW.append(f'tl.to("#{i}",{{opacity:0,duration:0.18}},{t1 - 0.18:.3f});')
    if sfx: SFX.append((t0 - 0.02, 'pop', 0.22))
    return i

# ================= TIMELINE =================
# P1 hook ----------------------------------------------------------
p_gur = T('गुड'); p_aaj = T('^और', 3.0); p_20 = T('^20', 4.5); p_18 = T('2018'); p_noi = T('नॉ|नो', 9.5); p_aur2 = T('^और', 12.0)
p_dbl = T('डबल'); p_ab = T('^अब', 14.5); p_guj = T('गुजरात'); p_dho = T('धोलेरा', 18.0); p_jo = T('^जो', 20.0); p_shen = T('शें|शे', 21.0)
p_aur3 = T('^और', 22.8); p_ind = T('इंडिया', 23.0)
shot(0.0, p_gur, 'OLDG', 150.5, look='old', cx=0.5)
shot(p_gur, p_aaj, 'OLDG', 166.0, look='old', cx=0.5)
label(p_gur + 0.05, p_aaj, L3('GURGAON', 'YEAR 2000'), y=760)
shot(p_aaj, p_20, 'AC', 9.4)
shot(p_20, p_18, 'AC', 11.4)
label(p_20, p_18, L3('₹20,000 – 45,000', 'PER SQ FT TODAY'), y=760)
flash(p_18)
shot(p_18, p_noi, 'JW', 330.0, look='fade', cx=0.56)
label(p_18 + 0.05, p_noi, L3('2018'), y=760)
shot(p_noi, p_aur2, 'JW', 157.4, look='fade', cx=0.56)
label(p_noi + 0.05, p_aur2, L3('NOIDA • JEWAR', 'IGNORED'), y=760)
shot(p_aur2, p_ab, 'NIA', 47.5)
label(p_dbl, p_ab, L3('PRICES 2X', 'NOIDA AIRPORT IS LIVE'), y=700)
flash(p_ab)
mt = p_ab; mapshot(mt, p_jo, 'mapvid/map_igd_slow.mp4')
li, lg = LABELS['s_india']['xy'], LABELS['s_gujarat']['xy']
label(mt + 0.25, mt + 2.1, L3('INDIA'), y=li[1] - 230)
label(max(mt + 2.2, p_guj - 0.1), p_dho + 0.3, L3('GUJARAT'), y=lg[1] - 330)
label(p_dho + 0.35, p_jo, L3('DHOLERA SIR', "INDIA'S FIRST GREENFIELD SMART CITY"), y=620)
shot(p_jo, p_aur3, 'SZ', 39.0)
label(p_shen - 0.05, p_aur3, WT('SHENZHEN', "CHINA'S TECH CITY"), y=720)
mapshot(p_aur3, T('नॉइडा|नोएडा', 25.0), 'mapvid/map_india_hub.mp4')
label(p_ind, T('नॉइडा|नोएडा', 25.0), L3('INDIA', 'NEW ECONOMIC HUB'), y=760)

# P2 comparison ------------------------------------------------------
q_noi = T('नॉइडा|नोएडा', 25.0); q_jump = T('जम्प|जंप'); q_lek = T('लेकिन', 30.5); q_dho = T('धोलेरा', 31.0); q_jaha = T('जहां|जहाँ', 33.5)
q_ye = T('^ये', 35.5); q_920 = T('920'); q_just = T('जिस्ट|जस्ट'); q_sing = T('सिंग'); q_aur = T('^और', 43.0); q_dub = T('दुबई'); q_palm = T('पाम')
q_hal = T('हैलक्रो|हालक्रो|हेलक्रो'); q_lekin3 = T('लेकिन', 50.3)
shot(q_noi, q_jump - 0.2, 'GN', 105.0)
shot(q_jump - 0.2, q_lek, 'AC', 43.0)
flash(q_lek)
shot(q_lek, q_jaha, 'AD', 25.0)
label(q_dho, q_jaha, L3('DHOLERA', 'STILL EARLY STAGE'), y=760)
shot(q_jaha, q_ye, 'AD', 211.3)
mapshot(q_ye, q_just, 'mapvid/map_dholera_area.mp4')
label(q_920 - 0.05, q_just, L3('920 SQ KM', 'DHOLERA SIR'), y=700)
shot(q_just, q_aur, 'AD', 136.0)
label(q_sing - 0.1, q_aur, L3('BIGGER THAN', 'SINGAPORE • MUMBAI • AHMEDABAD'), y=720)
shot(q_aur, q_palm, 'PALM', 61.0)
label(q_dub - 0.05, q_palm, WT('DUBAI'), y=760)
shot(q_palm, q_hal, 'PALM', 129.0)
label(q_palm + 0.02, q_hal, L3('PALM JUMEIRAH'), y=760)
shot(q_hal, q_lekin3, 'DM', 432.0)
label(q_hal, q_lekin3, '<span class="hal">Halcrow</span><span class="l3s">NOW DESIGNING DHOLERA</span>', y=740)

# P3 2026 reality ----------------------------------------------------
r_lek = q_lekin3; r_paper = T('पेपर'); r_to = T('^तो', 54.5); r_2026 = T('2026'); r_109 = T('^109'); r_air = T('एइपोर्ट|एयरपोर्ट'); r_atc = T('ATC')
r_100 = T('^100'); r_aur = T('^और', 65.0); r_20 = T('^20', 65.5); r_yani = T('यानि|यानी'); r_road = T('road'); r_air2 = T('^air'); r_rail = T('^rail', 71.9)
r_end = T('^और', 73.5)
flash(r_lek)
shot(r_lek, r_to, 'AD', 150.0, look='fade')
label(r_paper - 0.05, r_to, WT('ONLY ON PAPER?', fs=118), y=760)
shot(r_to, r_109, 'AD', 97.0)
label(r_2026, r_109, L3('2026', 'GROUND REALITY', fs=200), y=700)
shot(r_109, r_air, 'XO', 74.35)
label(r_109 + 0.05, r_air, L3('109 KM', 'AHMEDABAD–DHOLERA EXPRESSWAY'), y=720)
shot(r_air, r_atc, 'DA', 218.0)
shot(r_atc, r_aur, 'DA', 232.0)
label(r_100 - 0.1, r_aur, L3('100% READY', 'RUNWAY • ATC TOWER'), y=720)
shot(r_aur, r_yani - 2.5, 'RN', 178.0)
label(r_20 - 0.05, r_yani - 2.5, L3('₹20,667 CR', 'SEMI HIGH-SPEED RAIL APPROVED'), y=720)
shot(r_yani - 2.5, r_yani, 'DM', 317.0)
shot(r_yani, r_end, 'RN', 388.0)
for k, (tt, wd) in enumerate([(r_road, 'ROAD'), (r_air2, 'AIR'), (r_rail, 'RAIL')]):
    label(tt - 0.05, r_end, L3(wd, fs=120), y=560 + k * 190)

# P4 why China worries ---------------------------------------------------
s_aur = r_end; s_chi = T('चाइना'); s_yaha = T('यहां|यहाँ', 79.0); s_tata = T('टाटा'); s_ind = T('इंडिया', 82.0); s_fuji = T('Fuji|फ्यूजी')
s_asml = T('ASML'); s_renew = T('Renew|ReNew|रिन्यू'); s_crys = T('Crystal|क्रिस्टल'); s_aur2 = T('^और', 88.0); s_adani = T('Adani|अदानी')
s_lt = T('^L', 89.5); s_mah = T('Mahindra|महिंद्रा'); s_ved = T('Vedanta|वेदांता'); s_ess = T('Acer|Essar|एस्सार|ऐस्सार'); s_comp = T('कंपनी|companies')
p5 = T('पाँच|पांच|^5', 95.0)
flash(s_aur)
shot(s_aur, s_chi - 0.1, 'WD', 74.0)
mapshot(s_chi - 0.1, s_yaha, 'mapvid/map_china.mp4')
label(s_chi, s_yaha, WT('CHINA', 'BIGGEST CHALLENGE'), y=1180)
shot(s_yaha, s_ind - 0.2, 'WD', 25.6)
label(s_tata, s_ind - 0.2, L3('TATA', '₹91,000 CR'), y=720)
shot(s_ind - 0.2, s_fuji, 'DA', 47.0)
label(s_ind, s_fuji, L3("INDIA'S 1ST", 'SEMICONDUCTOR FAB'), y=720)
shot(s_fuji, s_aur2, 'DA', 141.5)
for k, (tt, nm) in enumerate([(s_fuji, 'FUJIFILM'), (s_asml, 'ASML'), (s_renew, 'RENEW'), (s_crys, 'CRYSTAL MATRIX')]):
    label(tt - 0.05, s_aur2, f'<span class="nm">{nm}</span>', y=520 + k * 150, sfx=True)
shot(s_aur2, s_comp, 'AD', 104.0)
for k, (tt, nm) in enumerate([(s_adani, 'ADANI'), (s_lt, 'L&amp;T'), (s_mah, 'MAHINDRA'), (s_ved, 'VEDANTA'), (s_ess, 'ESSAR')]):
    label(tt - 0.05, s_comp, f'<span class="nm">{nm}</span>', y=440 + k * 150, sfx=True)
shot(s_comp, p5, 'WD', 86.0)

# P5 what is being built -----------------------------------------------
u_sol = p5; u_ind = T('इंडिया', 97.8); u_asia = T('एशिया'); u_smart = T('स्मार्ट', 102.0); u_indus = T('इंडस्ट्री'); u_sch = T('स्कूल')
u_mod = T('modern|मॉडर्न'); u_ek = T('^एक', 110.0); p6 = T('^अगर', 112.8)
flash(u_sol)
shot(u_sol, u_ind, 'DA2', 80.0)
label(u_sol + 0.1, u_ind, L3('5000 MW', 'SOLAR PARK'), y=720)
shot(u_ind, u_asia, 'WD', 92.0)
label(u_ind + 0.3, u_asia, L3('ARTIFICIAL RIVER', "INDIA'S FIRST"), y=720)
shot(u_asia, u_smart, 'DA2', 196.5)
label(u_asia + 0.05, u_smart, L3("ASIA'S BIGGEST", 'CYCLE TRACK'), y=720)
shot(u_smart, u_indus, 'AD', 221.0)
label(u_smart + 0.05, u_indus, L3('SMART WI-FI', 'STREET LIGHTS'), y=720)
shot(u_indus, u_sch, 'DA', 96.5)
shot(u_sch, u_mod, 'DA', 156.0)
label(u_sch, u_mod, L3('SCHOOLS • HOSPITALS'), y=720)
shot(u_mod, u_ek, 'AD', 14.0)
shot(u_ek, p6, 'AD', 73.0)
label(T('self', 110.0) - 0.05, p6, L3('SELF-SUSTAINABLE', 'FUTURISTIC CITY'), y=720)

# P6 CTA -------------------------------------------------------------------
v_noi = T('नौइडा|नॉइडा|नोएडा', 114.5); v_to = T('^तो', 117.0); v_das = T('^दस'); v_ver = T('वेरिफ|verified'); v_conn = T('कनेक्ट|connect')
v_abhi = T('अभी', 129.5); v_last = T('धोलेरा', 131.0)
TOTAL = round(VO_DUR + 2.8, 2)
flash(p6)
shot(p6, v_noi, 'AC', 26.0)
shot(v_noi, v_to, 'NOI', 52.0)
shot(v_to, v_das, 'DM', 352.0)
shot(v_das, v_ver, 'AD', 165.0)
label(v_das, v_ver, L3('10X', 'PRICE RISE IN 5 YEARS', fs=210), y=660)
shot(v_ver, v_conn, 'AD', 203.0)
label(v_ver, v_conn, L3('VERIFIED PLOTS', 'CLEAR TITLE'), y=720)
# white end card (DLD logo) + comment box
EL.append(f'<div id="endbg" class="clip endbg" {ca(v_conn, TOTAL, 50)}></div>')
TW.append(f'tl.fromTo("#endbg",{{opacity:0}},{{opacity:1,duration:0.3}},{v_conn:.3f});')
EL.append(f'<div id="endlogo" class="clip endlogo" {ca(v_conn, TOTAL, 52)}><img src="assets/dld_logo.png"></div>')
TW.append(f'tl.fromTo("#endlogo",{{scale:0.8,opacity:0}},{{scale:1,opacity:1,duration:0.6,ease:"back.out(1.5)"}},{v_conn + 0.05:.3f});'); SFX.append((v_conn, 'logo', 0.6))
EL.append(f'<div id="cbox" class="clip cbox" {ca(v_abhi, TOTAL, 53)}><div class="cav">DLD</div><div class="cin"><span id="ctype">DHOLERA</span><span class="caret"></span></div><div class="csend">➤</div></div>')
TW.append(f'tl.fromTo("#cbox",{{y:120,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{v_abhi:.3f});')
TW.append(f'tl.fromTo("#ctype",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.6,ease:"steps(7)"}},{v_last - 0.3:.3f});')
i = label(v_abhi + 0.1, TOTAL, 'COMMENT "DHOLERA"', y=1180, z=54, out=False); EL[-1] = EL[-1].replace('class="w3"', 'class="pill big2 navy"')
SFX.append((v_last, 'tick', 0.45))
EL.append(f'<div id="wm" class="clip wmw" {ca(0, v_conn, 45)}><img class="wm" src="assets/dld_logo.png"></div>')

# ---------------- audio: natural voice + soft bed + light sfx ----------------
SR = 44100
def lw(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
N = int(TOTAL * SR); mix = np.zeros((N, 2), np.float32)
vo = lw(VO); vo *= 0.95 / max(1e-6, np.abs(vo).max()); mix[:len(vo)] += vo[:N]
mono = np.abs(vo.mean(1)); win = int(0.08 * SR); envv = np.convolve(mono, np.ones(win) / win, 'same'); act = np.clip(envv / (envv.max() * 0.12), 0, 1)
act = np.convolve(act, np.ones(int(0.3 * SR)) / int(0.3 * SR), 'same'); duck = np.ones(N, np.float32); duck[:len(act)] = 1 - 0.7 * np.clip(act, 0, 1)
MUS = np.zeros((N, 2), np.float32)
MUSIC_MODE = os.environ.get('MUSIC', 'soft')
if MUSIC_MODE == 'soft':
    y = lw('music/184.mp3'); seg = np.concatenate([y] * (N // len(y) + 2))[:N].copy(); fi, fo = int(0.4 * SR), int(1.5 * SR)
    seg[:fi] *= np.linspace(0, 1, fi)[:, None]; seg[-fo:] *= np.linspace(1, 0, fo)[:, None]; seg *= 0.024 / (np.sqrt((seg ** 2).mean()) + 1e-9)
    MUS += seg * duck[:, None]
    spk = np.zeros(N, bool); spk[:len(act)] = act > 0.5
    print(f'voice-to-music under speech: {20 * np.log10(np.sqrt((mix[spk] ** 2).mean()) / (np.sqrt((MUS[spk] ** 2).mean()) + 1e-9)):.1f} dB')
mix += MUS
SFXF = {'whoosh': ['sfx/1492.mp3', 'sfx/1490.mp3', 'sfx/166.mp3'], 'pop': ['sfx/2364.mp3', 'sfx/3005.mp3'], 'tick': ['sfx/2870.mp3'], 'logo': ['sfx/2900.mp3']}
cache, cnt = {}, {}
for t, kind, g in sorted(SFX):
    fs = SFXF[kind]; c = cnt.get(kind, 0); cnt[kind] = c + 1; f = fs[c % len(fs)]
    if f not in cache: yy = lw(f); yy /= (np.abs(yy).max() + 1e-9); cache[f] = yy
    yy = cache[f][:int(2.0 * SR)] * g * 0.3; a = max(0, int(t * SR)); b = min(N, a + len(yy)); mix[a:b] += yy[:b - a]
mix = np.tanh(mix * 1.05) / np.tanh(1.05); sf.write(f'{A}/mix4_raw.wav', mix, SR)
sh(f'ffmpeg -v error -y -i {A}/mix4_raw.wav -af "equalizer=f=3200:t=q:w=1.2:g=2,loudnorm=I=-14:TP=-1.2:LRA=9" -ar 48000 {A}/mix4_{MUSIC_MODE}.wav'); sh(f'cp {A}/mix4_{MUSIC_MODE}.wav {A}/mix.wav')

# ---------------- page ----------------
css = open('style.css').read()
html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
<title>DLD Part 2 v4</title><script src="gsap.min.js"></script><style>{css}</style></head>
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
json.dump(USED, open('shots_v4.json', 'w'), indent=0)
lens = [b - a for a, b, *_ in USED]
print('\n'.join(WARN)); print('TOTAL', TOTAL, 'shots', len(USED), 'mean', round(sum(lens) / len(lens), 2), 'min', round(min(lens), 2), 'elements', len(EL))
