#!/usr/bin/env python3
"""One BBC Panorama (20 Nov 1995) moment as a reel in the 19M format, from a spec file.

The same format as ../diana-three-of-us/build.py (measured from wedotv UK's 19M reel):
- Our own cut from the full interview (Dailymotion x9mukpk), never another page's reel.
- Diana framed 9:16 (crop centre keyframes per cut, from track.py and checked on a crop sheet), upscaled to
  1080x1920, no grade, no music, no voice-over.
- White subtitles (Montserrat ExtraBold Italic, black outline). Words as in the BBC transcript published by PBS
  Frontline; a false start or filler the speaker drops may be left out, and no word is ever added.
- The red two-line hook label at 0.57-4.23 s (the 19M reel's timing), the CTA label from the payoff line to the end:
  "Read her own words / link in comments ↓" (Facebook) or "Read her own words / tap our name ↓" (YouTube).
- The watermark "The Classy Elegance", top left. -14 LUFS, true peak -1.5 dBTP.

Usage: python3 build_reel.py <spec.json> <source.mkv> <fonts dir> <out dir>
spec: {"cuts": [{"a": s, "b": s, "kf": [[t, x], ...]}, ...]   source times; crop centre x in source px
       "subs": [[start, end, [line] or [line, line]], ...]   timeline times
       "hook": [l1, l2], "cta_in": s, "fade_out": s (end of the last cut, default 0.5)}
Writes final_fb.mp4 and final_yt.mp4 (and the parts it is built from). Media stays outside the repo.
"""
import json, os, re, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

SPEC, SRC, FONTS, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
spec = json.load(open(SPEC))
W, H, FPS = 1080, 1920, 25
CW = 405                                                # 720 * 9 / 16: the vertical window in source pixels
CUTS = [(c["a"], c["b"]) for c in spec["cuts"]]
KF = [c["kf"] for c in spec["cuts"]]
NF = [int(round((b - a) * FPS)) for a, b in CUTS]       # whole frames per cut
TOTAL = sum(NF) / FPS
SUBS = spec["subs"]
HOOK = tuple(spec["hook"])
HOOK_IN, HOOK_OUT, FADE = 0.57, 4.233, 0.13
CTA = {"fb": ("Read her own words", "link in comments ↓"),
       "yt": ("Read her own words", "tap our name ↓")}
CTA_IN = spec["cta_in"]
FADE_OUT = spec.get("fade_out", 0.5)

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


def width(f, s):
    b = f.getbbox(s, anchor="ls")
    return b[2] - b[0]


# the 19M reel's measured places (same numbers as ../copy-19m-diana-admitted-it/build.py)
SB1 = 1228.5 - top(SUB, "Diana admitted her affair")
SB2 = 1291.5 - top(SUB, "beyond a close friendship?")
SB0 = 1341.0 - top(SUB, "yes it did yes")
LB1 = 1393.5 - top(LAB, "When Princess Diana")
LB2 = 1471.5 - top(LAB, "admitted it")
PAD1 = 847 - (93 + 18 + width(LAB, "When Princess Diana"))
PAD2 = 517 - (93 + 18 + width(LAB, "admitted it"))


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def subtitle_png(lines, path, over_label=False):
    """one line sits low (SB0), as in the 19M reel; while a red label is on screen it moves up to SB2, clear of it."""
    im = canvas()
    d = ImageDraw.Draw(im)
    bases = [SB1, SB2] if len(lines) == 2 else [SB2] if over_label else [SB0]
    for text, base in zip(lines, bases):
        l, t, r, b = SUB.getbbox(text, anchor="ls")
        assert r - l <= 842, f"subtitle wider than 78%: {text} {r - l}"
        d.text((538 - (l + r) / 2, base), text, font=SUB, anchor="ls", fill=(255, 255, 255, 255),
               stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im.save(path)


def label_width(s):
    """label text width; a trailing " ↓" is drawn as a bold arrow, 38 px wide."""
    if s.endswith(" ↓"):
        return width(LAB, s[:-2]) + 22 + 38
    return width(LAB, s)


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
    assert max(r1, r2) <= 93 + 842, f"label wider than 78%: {l1} / {l2}"
    im.save(path)


def watermark_png(path):
    im = canvas()
    d = ImageDraw.Draw(im)
    text = "The Classy Elegance"
    l, t, r, b = WMK.getbbox(text, anchor="ls")
    d.text((93 - l, 370 - t), text, font=WMK, anchor="ls", fill=(255, 255, 255, 190))
    im.save(path)


def picture(path):
    """the cuts, each framed vertically on Diana, upscaled to 1080x1920 (no grade: the broadcast's own look)."""
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "8", "-preset", "fast",
                           "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for (a, b), kf, n in zip(CUTS, KF, NF):
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-i", SRC, "-frames:v", str(n),
                               "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        ts, xs = zip(*kf)
        for i in range(n):
            buf = rd.stdout.read(1280 * 720 * 3)
            assert len(buf) == 1280 * 720 * 3, f"short read in cut {a}-{b} at frame {i}"
            f = np.frombuffer(buf, np.uint8).reshape(720, 1280, 3)
            cx = float(np.interp(a + i / FPS, ts, xs))
            assert 409 <= cx <= 878, f"crop leaves the picture at {a + i / FPS:.2f}: {cx}"
            win = cv2.getRectSubPix(f, (CW, 720), (cx, 359.5))
            wr.stdin.write(cv2.resize(win, (W, H), interpolation=cv2.INTER_LANCZOS4).tobytes())
        rd.stdout.close()
        rd.wait()
    wr.stdin.close()
    wr.wait()


def render(cta, out):
    ov = [f"{OUT}/wm.png", f"{OUT}/hook.png", f"{OUT}/cta_{cta}.png"] + \
         [f"{OUT}/sub{i}.png" for i in range(len(SUBS))]
    inputs = ["-i", f"{OUT}/picture.mkv"]                                       # 0
    for (a, b), n in zip(CUTS, NF):                                             # 1..k the sound of each cut
        inputs += ["-ss", f"{a:.2f}", "-t", f"{n / FPS:.2f}", "-i", SRC]
    k = len(CUTS)
    for p in ov:                                                                # k+1 ...
        inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]
    iw, ih, ic = k + 1, k + 2, k + 3
    fc = ["[0:v]unsharp=5:5:0.45:5:5:0,setsar=1,format=yuv420p[v0]",
          f"[{ih}:v]format=rgba,fade=t=in:st={HOOK_IN}:d={FADE}:alpha=1[hook]",
          f"[{ic}:v]format=rgba,fade=t=in:st={CTA_IN}:d={FADE}:alpha=1[cta]",
          f"[v0][{iw}:v]overlay=0:0[v1]",
          f"[v1][hook]overlay=0:0:enable='lt(t,{HOOK_OUT})'[v2]",
          f"[v2][cta]overlay=0:0:enable='gte(t,{CTA_IN})'[v3]"]
    last = "v3"
    for i, (a, b, _) in enumerate(SUBS):
        fc.append(f"[{last}][{k + 4 + i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    af = "aresample=48000,aformat=channel_layouts=stereo"
    names = []
    for j, n in enumerate(NF):
        d = n / FPS
        fo = FADE_OUT if j == k - 1 else 0.04
        fc.append(f"[{1 + j}:a]{af},afade=t=in:d=0.04,afade=t=out:st={d - fo:.3f}:d={fo}[a{j}]")
        names.append(f"[a{j}]")
    fc.append(f"{''.join(names)}concat=n={k}:v=0:a=1[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", str(FPS),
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
    print(f"{len(CUTS)} cuts, {sum(NF)} frames = {TOTAL:.2f} s")
    for a, b, _ in SUBS:
        assert 0 <= a < b <= TOTAL + 0.01, f"subtitle outside the reel: {a}-{b}"
    watermark_png(f"{OUT}/wm.png")
    label_png(*HOOK, f"{OUT}/hook.png")
    for name, lines in CTA.items():
        label_png(*lines, f"{OUT}/cta_{name}.png")
    for i, (a, b, lines) in enumerate(SUBS):
        on_label = b > CTA_IN or (a < HOOK_OUT and b > HOOK_IN)
        subtitle_png(lines, f"{OUT}/sub{i}.png", over_label=on_label)
    if not os.path.exists(f"{OUT}/picture.mkv"):                     # the slow part; delete it to redo
        picture(f"{OUT}/picture.mkv")
    for name in CTA:
        render(name, f"{OUT}/raw_{name}.mp4")
        loudness(f"{OUT}/raw_{name}.mp4", f"{OUT}/final_{name}.mp4")
        print("ok", f"{OUT}/final_{name}.mp4")


if __name__ == "__main__":
    main()
