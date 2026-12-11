#!/usr/bin/env python3
"""Diana on Camilla (BBC Panorama, 20 Nov 1995): "I knew it" and "There were three of us in this marriage".

Our own cut from the full interview (Dailymotion x9mukpk), not another page's reel. Two exchanges, each uncut and in
the interview's own order, about 70 s apart. One pause inside the first (her smile after "yes") is shortened from
3.3 s to 0.8 s.

  0.00- 6.56  x9mukpk 1289.40-1295.96  Bashir: "And with a husband who was having a relationship with somebody else?"
                                        Diana: "With a husband who loved someone else, yes."
  6.56-10.52  x9mukpk 1298.48-1302.44  Bashir: "You really thought that?"  Diana: "I didn't think that, I knew it."
 10.52-21.00  x9mukpk 1362.40-1372.88  Bashir: "Do you think Mrs Parker-Bowles was a factor in the breakdown of your
                                        marriage?"  Diana: "Well, there were three of us in this marriage, so it was a
                                        bit crowded."  (Then she smiles.)
Words as in the BBC transcript published by PBS Frontline. The layout is the 19M reel's: white subtitles, the red
label "When Princess Diana / spoke about Camilla" (0.57-4.23 s, the 19M reel's timing) and the watermark. The CTA label
"Read her own words / link in comments ↓" (Facebook) or "... / tap our name ↓" (YouTube) runs from her famous line to
the end (15.88-21.00 s). There is no music and no voice-over, just as in the 19M reel.

Usage: python3 build.py <x9d.mkv (x9mukpk from 1280 s, 115 s)> <fonts dir> <out dir>
Writes final_fb.mp4 and final_yt.mp4. Media stays outside the repo.
"""
import json, os, re, subprocess, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

SRC, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 25
CW = 405                                                # 720 * 9 / 16: the vertical window in source pixels
# x9d.mkv times, whole frames. Cut 2 starts at 18.48, not 18.36: the tape has a rolling bar across her neck at 18.32-18.44.
SEGS = [(9.40, 15.96), (18.48, 22.44), (82.40, 92.88)]
STARTS = np.cumsum([0] + [b - a for a, b in SEGS])[:-1]
TOTAL = round(sum(b - a for a, b in SEGS), 2)           # 21.00 s = 525 frames
# crop centre in source pixels: face tracking (OpenCV haarcascade) every 0.25 s, checked by eye on crop sheets
KF = [[(9.40, 536), (10.40, 522), (14.30, 522), (15.00, 566), (15.96, 550)],
      [(18.48, 510), (19.90, 504), (21.40, 530), (22.44, 532)],
      [(82.40, 580), (86.90, 580), (87.40, 589), (88.20, 570), (89.40, 576), (90.60, 553), (91.40, 570),
       (92.88, 570)]]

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

# (start, end, lines) on the timeline; times from the sound itself (speech energy every 20 ms, voice pitch) and word-level
# transcripts of the finished reel
SUBS = [
    (0.40, 2.00, ["and with a husband", "who was having"]),
    (2.00, 3.30, ["a relationship", "with somebody else?"]),
    (3.30, 6.40, ["with a husband who loved", "someone else yes"]),     # her "With" at 3.30 (her pitch ~220 Hz, his ~118 Hz)
    (6.88, 7.98, ["you really thought that?"]),
    (8.93, 9.78, ["I didn't think that"]),
    (9.78, 10.52, ["I knew it"]),
    (10.78, 12.18, ["do you think", "Mrs Parker-Bowles"]),
    (12.18, 13.63, ["was a factor"]),
    (13.63, 14.98, ["in the breakdown", "of your marriage?"]),
    (15.78, 18.28, ["well there were three of us", "in this marriage"]),
    (18.28, 19.88, ["so it was a bit crowded"]),
]
HOOK = ("When Princess Diana", "spoke about Camilla")
HOOK_IN, HOOK_OUT, FADE = 0.57, 4.233, 0.13
CTA = {"fb": ("Read her own words", "link in comments ↓"),
       "yt": ("Read her own words", "tap our name ↓")}
CTA_IN = 15.88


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
    """the three cuts, each framed vertically on her face, upscaled to 1080x1920 (no grade: the broadcast's own look)."""
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "8", "-preset", "fast",
                           "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    total = 0
    for (a, b), kf in zip(SEGS, KF):
        n = int(round((b - a) * FPS))
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-i", SRC, "-frames:v", str(n),
                               "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        ts, xs = zip(*kf)
        for i in range(n):
            buf = rd.stdout.read(1280 * 720 * 3)
            assert len(buf) == 1280 * 720 * 3, f"short read in cut {a}-{b} at frame {i}"
            f = np.frombuffer(buf, np.uint8).reshape(720, 1280, 3)
            cx = float(np.interp(a + i / FPS, ts, xs))
            win = cv2.getRectSubPix(f, (CW, 720), (cx, 359.5))
            wr.stdin.write(cv2.resize(win, (W, H), interpolation=cv2.INTER_LANCZOS4).tobytes())
        rd.stdout.close()
        rd.wait()
        total += n
    wr.stdin.close()
    wr.wait()
    assert total == int(round(TOTAL * FPS)), total


def speech_db(ss, dur):
    """RMS of the speech in a stretch of the source (25 ms frames within 25 dB of the loudest)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", SRC, "-ac", "1",
                        "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, np.float32)
    fr = a[:len(a) // 400 * 400].reshape(-1, 400)
    e = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    act = fr[e > e.max() - 25]
    return 20 * np.log10(np.sqrt((act ** 2).mean()) + 1e-9)


def render(cta, out, gain_a):
    ov = [f"{OUT}/wm.png", f"{OUT}/hook.png", f"{OUT}/cta_{cta}.png"] + \
         [f"{OUT}/sub{i}.png" for i in range(len(SUBS))]
    inputs = ["-i", f"{OUT}/picture.mkv"]                                       # 0
    for a, b in SEGS:                                                           # 1-3 the sound of each cut
        inputs += ["-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", SRC]
    for p in ov:                                                                # 4 ...
        inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]
    fc = ["[0:v]unsharp=5:5:0.45:5:5:0,setsar=1,format=yuv420p[v0]",
          f"[5:v]format=rgba,fade=t=in:st={HOOK_IN}:d={FADE}:alpha=1[hook]",
          f"[6:v]format=rgba,fade=t=in:st={CTA_IN}:d={FADE}:alpha=1[cta]",
          "[v0][4:v]overlay=0:0[v1]",
          f"[v1][hook]overlay=0:0:enable='lt(t,{HOOK_OUT})'[v2]",
          f"[v2][cta]overlay=0:0:enable='gte(t,{CTA_IN})'[v3]"]
    last = "v3"
    for i, (a, b, _) in enumerate(SUBS):
        fc.append(f"[{last}][{7 + i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    af = "aresample=48000,aformat=channel_layouts=stereo"
    d = [b - a for a, b in SEGS]
    fc += [f"[1:a]{af},volume={gain_a:.2f}dB,afade=t=in:d=0.05,afade=t=out:st={d[0] - 0.04}:d=0.04[a0]",
           f"[2:a]{af},volume={gain_a:.2f}dB,afade=t=in:d=0.04,afade=t=out:st={d[1] - 0.04}:d=0.04[a1]",
           f"[3:a]{af},afade=t=in:d=0.04,afade=t=out:st={d[2] - 0.60}:d=0.60[a2]",
           "[a0][a1][a2]concat=n=3:v=0:a=1[aout]"]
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
    watermark_png(f"{OUT}/wm.png")
    label_png(*HOOK, f"{OUT}/hook.png")
    for name, lines in CTA.items():
        label_png(*lines, f"{OUT}/cta_{name}.png")
    for i, (a, b, lines) in enumerate(SUBS):
        on_label = b > CTA_IN or (a < HOOK_OUT and b > HOOK_IN)
        subtitle_png(lines, f"{OUT}/sub{i}.png", over_label=on_label)
    # her first answers sit about 70 s before the last one; match them to it if the room level drifted
    a_db = (speech_db(13.40, 2.20) + speech_db(20.80, 1.40)) / 2     # "With a husband..." / "I didn't think that..."
    b_db = speech_db(87.60, 3.60)                                      # "Well, there were three of us..."
    gain_a = b_db - a_db if abs(b_db - a_db) > 1.0 else 0.0
    print(f"her speech: first cuts {a_db:.2f} dB, last cut {b_db:.2f} dB -> first cuts {gain_a:+.2f} dB")
    if not os.path.exists(f"{OUT}/picture.mkv"):                     # the slow part; delete it to redo
        picture(f"{OUT}/picture.mkv")
    for name in CTA:
        render(name, f"{OUT}/raw_{name}.mp4", gain_a)
        loudness(f"{OUT}/raw_{name}.mp4", f"{OUT}/final_{name}.mp4")
        print("ok", f"{OUT}/final_{name}.mp4")


if __name__ == "__main__":
    main()
