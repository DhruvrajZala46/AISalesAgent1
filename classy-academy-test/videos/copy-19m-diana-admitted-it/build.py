#!/usr/bin/env python3
"""Rebuild wedotv UK's 19M-view reel "When Princess Diana admitted it" shot for shot.

Source: the documentary "The Private Life of Princess Diana" (Dailymotion x7okk8a), 720p.
The 19M reel is the documentary's uncut 14.7 s from 21:32.103 to 21:46.80 (audio match 0.98).
Every number below was measured on the 19M reel (720x1280) and scaled x1.5 to 1080x1920.

Usage: python3 build.py <docseg.mkv (doc from 1236 s)> <fonts dir> <out dir>
Media stays outside the repo.
"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

SRC, FONTS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
SEG_START = 1236.0              # docseg.mkv starts at doc 1236 s
IN = 1292.103125                # 19M reel in-point (doc time)
DUR = 14.68                     # 19M reel length 14.675 s
FI = os.path.join(FONTS, "Montserrat-Italic[wght].ttf")
FR = os.path.join(FONTS, "Montserrat[wght].ttf")


def font(path, size, wght):
    f = ImageFont.truetype(path, size)
    f.set_variation_by_axes([wght])
    return f


SUB = font(FI, 58.5, 800)       # 39.0 px @720, ExtraBold Italic, black outline
LAB = font(FR, 63.0, 800)       # 42.75 px @720 measured; ExtraBold looks closest
WMK = font(FR, 54.0, 900)

# (start, end, lines, top-of-letters y for each line) - times from the 19M reel, 1/30 s accuracy
SUBS = [
    (0.13, 2.43, ["Diana admitted her affair", "with Hewitt"], [1228.5, 1290.0]),
    (2.43, 6.03, ["did your relationship go", "beyond a close friendship?"], [1228.5, 1291.5]),
    (6.57, 8.70, ["yes it did yes"], [1341.0]),
    (9.00, 10.63, ["were you unfaithful?"], [1341.0]),
    (11.40, 12.63, ["yes I adored him"], [1341.0]),
    (12.63, 14.03, ["yes I was in love with him"], [1341.0]),
]
LABEL_IN, LABEL_FADE, LABEL_OUT = 0.57, 0.13, 4.233
RED = (210, 25, 32, 255)

# crop centre (doc px, 1280-wide frame) over time, measured on the 19M reel; 405x720 window
PAN = [(0, 586.0), (2.62, 586.0), (2.9, 617.5), (3.0, 629.2), (3.2, 654.4), (3.3, 661.4),
       (3.5, 671.9), (4.0, 700.0), (4.3, 718.1), (99, 718.5)]


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def subtitle_png(lines, tops, path):
    im = canvas()
    d = ImageDraw.Draw(im)
    for text, top in zip(lines, tops):
        l, t, r, b = SUB.getbbox(text, anchor="ls")
        x = 538 - (l + r) / 2
        y = top - t
        d.text((x, y), text, font=SUB, anchor="ls", fill=(255, 255, 255, 255),
               stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im.save(path)


def label_png(path):
    im = canvas()
    d = ImageDraw.Draw(im)
    l1, l2 = "When Princess Diana", "admitted it"
    # boxes measured @720: line1 x62-565 y913-980, line2 x62-345 y980-1033
    w1 = LAB.getbbox(l1, anchor="ls")
    w2 = LAB.getbbox(l2, anchor="ls")
    x0 = 93
    r1 = max(847, x0 + 18 + (w1[2] - w1[0]) + 22)
    r2 = max(517, x0 + 18 + (w2[2] - w2[0]) + 25)
    d.rounded_rectangle([x0, 1369, r1, 1476], radius=9, fill=RED)
    d.rounded_rectangle([x0, 1464, r2, 1549], radius=9, fill=RED)
    d.rectangle([x0, 1464, x0 + 12, 1476], fill=RED)        # square inner-left join
    tx = x0 + 18
    d.text((tx - w1[0], 1393.5 - w1[1]), l1, font=LAB, anchor="ls", fill=(255, 255, 255, 255))
    d.text((tx - w2[0], 1471.5 - w2[1]), l2, font=LAB, anchor="ls", fill=(255, 255, 255, 255))
    im.save(path)


def watermark_png(path):
    im = canvas()
    d = ImageDraw.Draw(im)
    text = "The Classy Elegance"
    l, t, r, b = WMK.getbbox(text, anchor="ls")
    d.text((93 - l, 370 - t), text, font=WMK, anchor="ls", fill=(255, 255, 255, 190))
    im.save(path)


def pan_expr():
    """piecewise-linear crop centre as an ffmpeg expression of t (seconds)."""
    e = str(PAN[-1][1])
    for (t0, c0), (t1, c1) in reversed(list(zip(PAN[:-1], PAN[1:]))):
        seg = f"({c0}+({c1}-{c0})*(t-{t0})/({t1}-{t0}))"
        e = f"if(lt(t,{t1}),{seg},{e})"
    return e


def main():
    watermark_png(f"{OUT}/wm.png")
    label_png(f"{OUT}/label.png")
    for i, (a, b, lines, tops) in enumerate(SUBS):
        subtitle_png(lines, tops, f"{OUT}/sub{i}.png")

    k = H / 720.0                                   # 2.6667: source px -> output px
    sw = int(round(1280 * k / 2) * 2)               # 3414
    cx = pan_expr()
    inputs = ["-ss", f"{IN - SEG_START:.6f}", "-t", f"{DUR}", "-i", SRC,
              "-loop", "1", "-t", f"{DUR}", "-i", f"{OUT}/wm.png",
              "-loop", "1", "-t", f"{DUR}", "-i", f"{OUT}/label.png"]
    for i in range(len(SUBS)):
        inputs += ["-loop", "1", "-t", f"{DUR}", "-i", f"{OUT}/sub{i}.png"]
    fc = [f"[0:v]scale={sw}:{H}:flags=lanczos,crop={W}:{H}:x='({cx}-202.5)*{k:.6f}':y=0:exact=1,"
          f"unsharp=5:5:0.45:5:5:0,setsar=1,format=yuv420p[v0]",
          f"[2:v]format=rgba,fade=t=in:st={LABEL_IN}:d={LABEL_FADE}:alpha=1[lab]",
          "[v0][1:v]overlay=0:0[v1]",
          f"[v1][lab]overlay=0:0:enable='lt(t,{LABEL_OUT})'[v2]"]
    last = "v2"
    for i, (a, b, _, _) in enumerate(SUBS):
        fc.append(f"[{last}][{3 + i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    fc.append("[0:a]loudnorm=I=-14:TP=-1.0:LRA=11,aresample=48000[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", "25",
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-t", f"{DUR}", f"{OUT}/when-princess-diana-admitted-it.mp4"]
    subprocess.run(cmd, check=True)
    loudness(f"{OUT}/when-princess-diana-admitted-it.mp4", f"{OUT}/final.mp4")
    print("ok", f"{OUT}/final.mp4")


def loudness(src, dst):
    """second loudnorm pass, linear, to -14 LUFS / -1 dBTP (single pass lands near -16)."""
    import json, re
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af",
                        "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))
    af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)


if __name__ == "__main__":
    main()
