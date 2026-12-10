#!/usr/bin/env python3
"""The 19M copy (build.py) plus an ending that sells, made only of real voices and real footage.

Version 2 (10 Dec, after the owner rejected the 25.4 s ending as too short, too vague and ad-like).
The ending repeats the opening's own shape (narrator, then Bashir asks, then Diana answers) and closes on
the narrator from the opening saying "in her own words" over the book.

  0.00-14.68  wedotv's 19M reel, shot for shot (same numbers as build.py).
 14.68-20.08  The documentary's own shots of "Diana: Her True Story" (doc 1456.60-1462.00): stacks in a shop,
              a hand picking one up, the cover close-up. The opening's narrator, where the documentary itself
              puts the line: "A group of friends had told the hidden side of her marriage to the author Andrew
              Morton, whose book would be published that summer." (doc 1456.76-1463.18; the last words run on
              over Diana's face.)
 20.08-30.76  BBC Panorama 1995 (Dailymotion x9mukpk 1540.62-1551.30), graded to the documentary's look with
              x9-grade.json. Bashir: "What effect do you think the book had on your husband and the royal
              family?" Diana: "I think they were shocked and horrified and very disappointed."
 30.76-36.56  Back to the cover (doc 1462.00-1467.80: the zoom-out to the whole cover, then a bookshop display).
              The opening's narrator: "Diana has said in her own words that in her marriage, three was a crowd."
              (doc 1776.24-1780.54, laid over the book). Red label from 30.76 to the end (5.8 s):
              "Read her own words / link in comments ↓" (Facebook) or "... / tap our name ↓" (YouTube).

Usage: python3 build_cta.py <docseg.mkv (doc from 1236 s)> <x9b.mkv (x9mukpk from 1495 s)>
                            <docnar.mkv (doc from 1440 s)> <docown.wav (doc from 1770 s)> <fonts dir> <out dir>
Writes final_fb.mp4 and final_yt.mp4. Media stays outside the repo.
"""
import json, os, re, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DOCSEG, X9, DOCNAR, DOCOWN, FONTS, OUT = sys.argv[1:7]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
SEG_START, IN, P1 = 1236.0, 1292.103125, 14.68        # part 1 = the 19M reel (367 frames)
B_IN, B_V, B_A = 16.60, 5.40, 6.84                      # docnar.mkv: book shots (135 frames), narrator line 1
I_VIN, I_V = 45.62, 10.68                               # x9b.mkv: Diana in Panorama (267 frames)
I_AIN, I_A = 47.06, 9.24                                # x9b.mkv: Bashir's question and her answer
C_IN, C_V = 22.00, 5.80                                 # docnar.mkv: cover zoom-out + bookshop (145 frames)
N_IN, N_A = 5.74, 5.26                                  # docown.wav: narrator line 2 (doc 1775.74-1781.00)
TB, TI, TC = P1, P1 + B_V, P1 + B_V + I_V               # 14.68, 20.08, 30.76
TOTAL = TC + C_V                                        # 36.56 (914 frames)
assert abs(P1 + B_A + I_A - TC) < 1e-6
G = json.load(open(os.path.join(HERE, "x9-grade.json")))

FI = os.path.join(FONTS, "Montserrat-Italic[wght].ttf")
FR = os.path.join(FONTS, "Montserrat[wght].ttf")


def font(path, size, wght):
    f = ImageFont.truetype(path, size)
    f.set_variation_by_axes([wght])
    return f


SUB, LAB, WMK = font(FI, 58.5, 800), font(FR, 63.0, 800), font(FR, 54.0, 900)
RED = (210, 25, 32, 255)


def top(f, s):
    return f.getbbox(s, anchor="ls")[1]


# baselines taken from the 19M reel's own lines (build.py measured their letter tops)
SB1 = 1228.5 - top(SUB, "Diana admitted her affair")
SB2 = 1291.5 - top(SUB, "beyond a close friendship?")
SB0 = 1341.0 - top(SUB, "yes it did yes")
LB1 = 1393.5 - top(LAB, "When Princess Diana")
LB2 = 1471.5 - top(LAB, "admitted it")


def width(f, s):
    b = f.getbbox(s, anchor="ls")
    return b[2] - b[0]


def label_width(s):
    """label text width; a trailing " ↓" is drawn as a bold arrow, 38 px wide."""
    if s.endswith(" ↓"):
        return width(LAB, s[:-2]) + 22 + 38
    return width(LAB, s)


PAD1 = 847 - (93 + 18 + width(LAB, "When Princess Diana"))   # right padding of the 19M label boxes
PAD2 = 517 - (93 + 18 + width(LAB, "admitted it"))

# (start, end, lines) - same look and places as the 19M reel's subtitles; times from word-level transcripts
SUBS = [
    (0.13, 2.43, ["Diana admitted her affair", "with Hewitt"]),
    (2.43, 6.03, ["did your relationship go", "beyond a close friendship?"]),
    (6.57, 8.70, ["yes it did yes"]),
    (9.00, 10.63, ["were you unfaithful?"]),
    (11.40, 12.63, ["yes I adored him"]),
    (12.63, 14.03, ["yes I was in love with him"]),
    (14.84, 16.04, ["a group of friends had told"]),
    (16.04, 17.44, ["the hidden side", "of her marriage"]),
    (17.44, 19.10, ["to the author", "Andrew Morton"]),
    (19.24, 21.44, ["whose book would be", "published that summer"]),
    (21.74, 24.10, ["what effect do you think", "the book had"]),
    (24.10, 26.80, ["on your husband", "and the royal family?"]),
    (27.10, 29.18, ["I think they were shocked", "and horrified"]),
    (29.18, 30.60, ["and very disappointed"]),
    (31.14, 33.16, ["Diana has said", "in her own words"]),
    (33.16, 35.80, ["that in her marriage", "three was a crowd"]),
]
LABEL_IN, LABEL_FADE, LABEL_OUT = 0.57, 0.13, 4.233
CTA = {"fb": ("Read her own words", "link in comments ↓"),
       "yt": ("Read her own words", "tap our name ↓")}
PAN = [(0, 586.0), (2.62, 586.0), (2.9, 617.5), (3.0, 629.2), (3.2, 654.4), (3.3, 661.4),
       (3.5, 671.9), (4.0, 700.0), (4.3, 718.1), (TB - 0.02, 718.14)]
S = 0.02                                               # steps sit half a frame before each cut
KF = [(TB - S + 1e-4, 640.0), (TB + 3.24 - S, 640.0),  # stacks and the hand (doc 1456.60-1459.84)
      (TB + 3.24 - S + 1e-4, 645.0), (TI - S, 598.0),  # cover close-up; her face drifts left
      (TI - S + 1e-4, 470.0), (TC - S, 470.0),         # Diana in Panorama
      (TC - S + 1e-4, 598.0), (TC + 1.5, 580.0),       # the zoom-out to the whole cover
      (TC + 3.0, 540.0), (TC + 4.0 - S, 540.0),
      (TC + 4.0 - S + 1e-4, 600.0), (TOTAL + 1, 600.0)]  # bookshop display (doc 1466.00-1467.80)


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def subtitle_png(lines, path):
    im = canvas()
    d = ImageDraw.Draw(im)
    bases = [SB0] if len(lines) == 1 else [SB1, SB2]
    for text, base in zip(lines, bases):
        l, t, r, b = SUB.getbbox(text, anchor="ls")
        if r - l > 842:
            print("WARNING subtitle wider than 78%:", text, r - l)
        d.text((538 - (l + r) / 2, base), text, font=SUB, anchor="ls", fill=(255, 255, 255, 255),
               stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im.save(path)


def label_png(l1, l2, path):
    im = canvas()
    d = ImageDraw.Draw(im)
    x0, tx = 93, 111
    r1 = tx + label_width(l1) + PAD1
    r2 = tx + label_width(l2) + PAD2
    d.rounded_rectangle([x0, 1369, r1, 1476], radius=9, fill=RED)
    d.rounded_rectangle([x0, 1464, r2, 1549], radius=9, fill=RED)
    d.rectangle([x0, 1464, x0 + 12, 1476], fill=RED)
    if r2 > r1:                                        # square the join where line 2 is the wider one
        d.rectangle([r1 - 12, 1464, r1, 1476], fill=RED)
    for text, base in ((l1, LB1), (l2, LB2)):
        arrow = text.endswith(" ↓")
        text = text[:-2] if arrow else text
        b = LAB.getbbox(text, anchor="ls")
        d.text((tx - b[0], base), text, font=LAB, anchor="ls", fill=(255, 255, 255, 255))
        if arrow:                                      # stem as thick as the letters, cap-height tall
            x = tx + width(LAB, text) + 22
            d.rectangle([x + 13, base - 46, x + 25, base - 21], fill=(255, 255, 255, 255))
            d.polygon([(x, base - 24), (x + 38, base - 24), (x + 19, base)], fill=(255, 255, 255, 255))
    if max(r1, r2) > 93 + 842:
        print("WARNING label wider than 78%:", l1, l2, r1, r2)
    im.save(path)


def watermark_png(path):
    im = canvas()
    d = ImageDraw.Draw(im)
    text = "The Classy Elegance"
    l, t, r, b = WMK.getbbox(text, anchor="ls")
    d.text((93 - l, 370 - t), text, font=WMK, anchor="ls", fill=(255, 255, 255, 190))
    im.save(path)


def cx_expr():
    """crop centre (documentary pixels) over the whole timeline: straight lines between keyframes."""
    pts = PAN + KF
    e = f"{pts[-1][1]}"
    for (t0, c0), (t1, c1) in reversed(list(zip(pts[:-1], pts[1:]))):
        if t1 - t0 < 1e-6:
            continue
        e = f"if(lt(t,{t1:.4f}),{c0}+({c1}-{c0})*(t-{t0:.4f})/{t1 - t0:.4f},{e})"
    return e


def grade_panorama(path):
    """Diana in Panorama from x9mukpk, moved into the documentary's frame and colour."""
    M = np.array(G["affine_x9_to_doc"], np.float64)
    lut = [np.array(c, np.uint8) for c in G["lut_bgr"]]
    k = G["lab_tweak"]
    n = int(round(I_V * 25))
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{I_VIN}", "-i", X9, "-frames:v", str(n),
                           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                           "-s", "1280x720", "-r", "25", "-i", "-", "-c:v", "libx264", "-crf", "6",
                           "-preset", "fast", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    got = 0
    while True:
        buf = rd.stdout.read(1280 * 720 * 3)
        if len(buf) < 1280 * 720 * 3:
            break
        f = np.frombuffer(buf, np.uint8).reshape(720, 1280, 3)
        w = cv2.warpAffine(f, M, (1280, 720), flags=cv2.INTER_LANCZOS4)
        c = np.dstack([cv2.LUT(w[..., i], lut[i]) for i in range(3)])
        L = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32)
        s = np.clip((k["shadow_below_L"] - L[..., 0]) / k["shadow_below_L"], 0, 1)
        L[..., 0] = L[..., 0] * k["gain"] + k["lift"]
        L[..., 1] += k["da"] + s * k["shadow_a"]
        L[..., 2] += k["db"] + s * k["shadow_b"]
        wr.stdin.write(cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).tobytes())
        got += 1
    wr.stdin.close()
    wr.wait()
    rd.wait()
    assert got == n, f"Panorama part: {got} frames, wanted {n}"


def speech_db(path, ss, dur):
    """RMS of the speech in a stretch (25 ms frames within 25 dB of the loudest)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", path, "-ac", "1",
                        "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, np.float32)
    fr = a[:len(a) // 400 * 400].reshape(-1, 400)
    e = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    act = fr[e > e.max() - 25]
    return 20 * np.log10(np.sqrt((act ** 2).mean()) + 1e-9)


def render(cta, out, gain_b, gain_c):
    ov = [f"{OUT}/wm.png", f"{OUT}/label.png", f"{OUT}/cta_{cta}.png"] + \
         [f"{OUT}/sub{i}.png" for i in range(len(SUBS))]
    inputs = ["-ss", f"{IN - SEG_START:.6f}", "-t", f"{P1}", "-i", DOCSEG,        # 0 part 1
              "-ss", f"{B_IN}", "-t", f"{B_V}", "-i", DOCNAR,                    # 1 book shots
              "-ss", f"{B_IN}", "-t", f"{B_A}", "-i", DOCNAR,                    # 2 narrator line 1
              "-i", f"{OUT}/panorama.mkv",                                       # 3 Diana (graded)
              "-ss", f"{I_AIN}", "-t", f"{I_A}", "-i", X9,                       # 4 question + answer
              "-ss", f"{C_IN}", "-t", f"{C_V}", "-i", DOCNAR,                    # 5 cover + bookshop
              "-ss", f"{N_IN}", "-t", f"{N_A}", "-i", DOCOWN]                    # 6 narrator line 2
    for p in ov:
        inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]                       # 7 ...
    k = H / 720.0
    sw = int(round(1280 * k / 2) * 2)
    norm = "fps=25,setsar=1,format=yuv420p"
    fc = [f"[0:v]{norm}[p0]", f"[1:v]{norm}[p1]", f"[3:v]{norm}[p2]", f"[5:v]{norm}[p3]",
          "[p0][p1][p2][p3]concat=n=4:v=1:a=0[cat]",
          f"[cat]scale={sw}:{H}:flags=lanczos,crop={W}:{H}:x='({cx_expr()}-202.5)*{k:.6f}':y=0:exact=1,"
          f"unsharp=5:5:0.45:5:5:0,setsar=1,format=yuv420p[v0]",
          f"[8:v]format=rgba,fade=t=in:st={LABEL_IN}:d={LABEL_FADE}:alpha=1[lab]",
          f"[9:v]format=rgba,fade=t=in:st={TC}:d={LABEL_FADE}:alpha=1[cta]",
          "[v0][7:v]overlay=0:0[v1]",
          f"[v1][lab]overlay=0:0:enable='lt(t,{LABEL_OUT})'[v2]",
          f"[v2][cta]overlay=0:0:enable='gte(t,{TC - S})'[v3]"]
    last = "v3"
    for i, (a, b, _) in enumerate(SUBS):
        fc.append(f"[{last}][{10 + i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    af = "aresample=48000,aformat=channel_layouts=stereo"
    gx = G["audio_gain_db"]["x9_dialogue"]
    pad = TOTAL - (P1 + B_A + I_A + N_A)
    fc += [f"[0:a]{af},afade=t=out:st={P1 - 0.03}:d=0.03[a0]",
           f"[2:a]{af},volume={gain_b:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={B_A - 0.08}:d=0.08[a1]",
           f"[4:a]{af},volume={gx}dB,afade=t=in:d=0.03,afade=t=out:st={I_A - 0.25}:d=0.25[a2]",
           f"[6:a]{af},volume={gain_c:.2f}dB,afade=t=in:d=0.06,afade=t=out:st={N_A - 0.40}:d=0.40[a3]",
           f"anullsrc=r=48000:cl=stereo,atrim=0:{pad:.3f}[a4]",
           "[a0][a1][a2][a3][a4]concat=n=5:v=0:a=1[aout]"]
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", "25",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-t", f"{TOTAL}", out]
    subprocess.run(cmd, check=True)


def loudness(src, dst):
    """second loudnorm pass, linear, to -14 LUFS / -1.5 dBTP."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)


def main():
    watermark_png(f"{OUT}/wm.png")
    label_png("When Princess Diana", "admitted it", f"{OUT}/label.png")
    for name, lines in CTA.items():
        label_png(*lines, f"{OUT}/cta_{name}.png")
    for i, (_, _, lines) in enumerate(SUBS):
        subtitle_png(lines, f"{OUT}/sub{i}.png")
    # both narrator lines are set to the level of the opening's narrator line
    ref = speech_db(DOCSEG, IN - SEG_START + 0.13, 2.30)          # "Diana admitted her affair with Hewitt"
    gain_b = ref - speech_db(DOCNAR, 16.76, 6.42)                  # "A group of friends ... that summer"
    gain_c = ref - speech_db(DOCOWN, 6.12, 4.36)                   # "Diana has said ... three was a crowd"
    print(f"narrator gains: line 1 {gain_b:+.2f} dB, line 2 {gain_c:+.2f} dB")
    grade_panorama(f"{OUT}/panorama.mkv")
    for name in CTA:
        render(name, f"{OUT}/raw_{name}.mp4", gain_b, gain_c)
        loudness(f"{OUT}/raw_{name}.mp4", f"{OUT}/final_{name}.mp4")
        print("ok", f"{OUT}/final_{name}.mp4")


if __name__ == "__main__":
    main()
