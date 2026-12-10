#!/usr/bin/env python3
"""The 19M copy (build.py) plus a CTA ending made only of real voices and real footage.

  0.00-14.68  wedotv's 19M reel, shot for shot (same numbers as build.py).
 14.68-21.00  BBC Panorama 1995. Bashir: "Did you ever meet Andrew Morton or personally help him with the
              book?" Diana: "I never... I never met him, no." Dailymotion x9mukpk 1472.74-1479.06, graded to
              the documentary's look with x9-grade.json.
 21.00-23.44  The documentary's own shot of "Diana: Her True Story" piled in a shop, with the opening's
              narrator: "She had her secret weapon already primed." (doc 1453.60-1456.04)
              Red label: "The book was built / on her secret tapes".
 23.44-25.36  The documentary's close-up of the book cover. Red label: "Read her own words /
              link in comments ↓" (Facebook) or "... / tap our name ↓" (YouTube).

Usage: python3 build_cta.py <docseg.mkv (doc from 1236 s)> <x9mor.mkv (x9mukpk from 1455 s)>
                            <docnar.mkv (doc from 1440 s)> <fonts dir> <out dir>
Writes final_fb.mp4 and final_yt.mp4. Media stays outside the repo.
"""
import json, os, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DOCSEG, X9, DOCNAR, FONTS, OUT = sys.argv[1:6]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
SEG_START, IN, P1 = 1236.0, 1292.103125, 14.68       # part 1 = the 19M reel (367 frames)
A_IN, A_DUR = 17.74, 6.32                              # x9mor.mkv: Bashir's question + her answer (158 frames)
B_IN, B_DUR = 16.60, 2.44                              # docnar.mkv: book pile shot (61 frames)
N_IN = 13.60                                           # docnar.mkv: narrator "She had her secret weapon..."
C_IN, C_DUR = 20.40, 1.92                              # docnar.mkv: book cover close-up (48 frames)
TA, TB, TC = P1, P1 + A_DUR, P1 + A_DUR + B_DUR        # 14.68, 21.00, 23.44
TOTAL = TC + C_DUR                                     # 25.36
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

# (start, end, lines) - same look and places as the 19M reel's subtitles
SUBS = [
    (0.13, 2.43, ["Diana admitted her affair", "with Hewitt"]),
    (2.43, 6.03, ["did your relationship go", "beyond a close friendship?"]),
    (6.57, 8.70, ["yes it did yes"]),
    (9.00, 10.63, ["were you unfaithful?"]),
    (11.40, 12.63, ["yes I adored him"]),
    (12.63, 14.03, ["yes I was in love with him"]),
    (14.80, 16.88, ["did you ever meet", "Andrew Morton"]),
    (16.88, 19.28, ["or personally help him", "with the book?"]),
    (19.28, TB, ["I never I never met him no"]),
    (TB + 0.04, TC, ["she had her secret", "weapon already primed"]),
]
LABEL_IN, LABEL_FADE, LABEL_OUT = 0.57, 0.13, 4.233
REVEAL = ("The book was built", "on her secret tapes")
CTA = {"fb": ("Read her own words", "link in comments ↓"),
       "yt": ("Read her own words", "tap our name ↓")}
PAN = [(0, 586.0), (2.62, 586.0), (2.9, 617.5), (3.0, 629.2), (3.2, 654.4), (3.3, 661.4),
       (3.5, 671.9), (4.0, 700.0), (4.3, 718.1), (99, 718.5)]
CX_A, CX_B, CX_C = 505.0, 560.0, 717.0                # her face; the book pile; her face on the cover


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
    e = str(PAN[-1][1])
    for (t0, c0), (t1, c1) in reversed(list(zip(PAN[:-1], PAN[1:]))):
        e = f"if(lt(t,{t1}),({c0}+({c1}-{c0})*(t-{t0})/({t1}-{t0})),{e})"
    return f"if(lt(t,{TA}),{e},if(lt(t,{TB}),{CX_A},if(lt(t,{TC}),{CX_B},{CX_C})))"


def grade_tail_a(path):
    """Bashir's question + her answer from x9mukpk, moved into the documentary's frame and colour."""
    M = np.array(G["affine_x9_to_doc"], np.float64)
    lut = [np.array(c, np.uint8) for c in G["lut_bgr"]]
    k = G["lab_tweak"]
    n = int(round(A_DUR * 25))
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{A_IN}", "-i", X9, "-frames:v", str(n),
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
    assert got == n, f"tail A: {got} frames, wanted {n}"


def render(cta, out):
    ov = [f"{OUT}/wm.png", f"{OUT}/label.png", f"{OUT}/reveal.png", f"{OUT}/cta_{cta}.png"] + \
         [f"{OUT}/sub{i}.png" for i in range(len(SUBS))]
    inputs = ["-ss", f"{IN - SEG_START:.6f}", "-t", f"{P1}", "-i", DOCSEG,        # 0
              "-i", f"{OUT}/tailA.mkv",                                          # 1
              "-ss", f"{A_IN}", "-t", f"{A_DUR}", "-i", X9,                      # 2 (audio)
              "-ss", f"{B_IN}", "-t", f"{B_DUR}", "-i", DOCNAR,                  # 3 (video)
              "-ss", f"{N_IN}", "-t", f"{B_DUR}", "-i", DOCNAR,                  # 4 (audio)
              "-ss", f"{C_IN}", "-t", f"{C_DUR}", "-i", DOCNAR]                  # 5 (video)
    for p in ov:
        inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]                       # 6 ...
    k = H / 720.0
    sw = int(round(1280 * k / 2) * 2)
    norm = "fps=25,setsar=1,format=yuv420p"
    fc = [f"[0:v]{norm}[p0]", f"[1:v]{norm}[p1]", f"[3:v]{norm}[p2]", f"[5:v]{norm}[p3]",
          "[p0][p1][p2][p3]concat=n=4:v=1:a=0[cat]",
          f"[cat]scale={sw}:{H}:flags=lanczos,crop={W}:{H}:x='({cx_expr()}-202.5)*{k:.6f}':y=0:exact=1,"
          f"unsharp=5:5:0.45:5:5:0,setsar=1,format=yuv420p[v0]",
          f"[7:v]format=rgba,fade=t=in:st={LABEL_IN}:d={LABEL_FADE}:alpha=1[lab]",
          f"[8:v]format=rgba,fade=t=in:st={TB + 0.04}:d={LABEL_FADE}:alpha=1[rev]",
          f"[9:v]format=rgba,fade=t=in:st={TC}:d={LABEL_FADE}:alpha=1[cta]",
          "[v0][6:v]overlay=0:0[v1]",
          f"[v1][lab]overlay=0:0:enable='lt(t,{LABEL_OUT})'[v2]",
          f"[v2][rev]overlay=0:0:enable='between(t,{TB + 0.04},{TC - 0.001})'[v3]",
          f"[v3][cta]overlay=0:0:enable='gte(t,{TC})'[v4]"]
    last = "v4"
    for i, (a, b, _) in enumerate(SUBS):
        fc.append(f"[{last}][{10 + i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    af = "aresample=48000,aformat=channel_layouts=stereo"
    gx, gn = G["audio_gain_db"]["x9_dialogue"], G["audio_gain_db"]["doc_narrator_line2"]
    fc += [f"[0:a]{af},afade=t=out:st={P1 - 0.03}:d=0.03[a0]",
           f"[2:a]{af},volume={gx}dB,afade=t=in:d=0.02,afade=t=out:st={A_DUR - 0.05}:d=0.05[a1]",
           f"[4:a]{af},volume={gn}dB,afade=t=in:d=0.02,afade=t=out:st={B_DUR - 0.06}:d=0.06[a2]",
           f"anullsrc=r=48000:cl=stereo,atrim=0:{C_DUR}[a3]",
           "[a0][a1][a2][a3]concat=n=4:v=0:a=1[aout]"]
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", "25",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-t", f"{TOTAL}", out]
    subprocess.run(cmd, check=True)


def loudness(src, dst):
    """second loudnorm pass, linear, to -14 LUFS / -1 dBTP."""
    import re
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af",
                        "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))
    af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)


def main():
    watermark_png(f"{OUT}/wm.png")
    label_png("When Princess Diana", "admitted it", f"{OUT}/label.png")
    label_png(*REVEAL, f"{OUT}/reveal.png")
    for name, lines in CTA.items():
        label_png(*lines, f"{OUT}/cta_{name}.png")
    for i, (_, _, lines) in enumerate(SUBS):
        subtitle_png(lines, f"{OUT}/sub{i}.png")
    grade_tail_a(f"{OUT}/tailA.mkv")
    for name in CTA:
        render(name, f"{OUT}/raw_{name}.mp4")
        loudness(f"{OUT}/raw_{name}.mp4", f"{OUT}/final_{name}.mp4")
        print("ok", f"{OUT}/final_{name}.mp4")


if __name__ == "__main__":
    main()
