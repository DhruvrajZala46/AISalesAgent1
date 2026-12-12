#!/usr/bin/env python3
"""One real moment of Diana as a reel in the 19M format, with the whole archive frame kept (letterboxed).

Used when a moment needs the full frame: two people on screen (Diana's reply only lands if the viewer sees the room),
and the archive's own logo (AP, ITN) is part of the picture and stays visible, as the credit.

The rest is the 19M format of ../panorama-reels/build_reel.py, with the same measured sizes and colours:
- our own cut from a full-length source, one take where possible; no grade, no music, no voice-over, no AI;
- the picture fills the width (1080 px) on black; the watermark "The Classy Elegance" sits above it;
- white subtitles (Montserrat ExtraBold Italic, black outline) on the black under the picture, one line each,
  only words we are sure of; a speaker's name goes before the words when it is not Diana on screen;
- the red two-line hook label at 0.57-4.23 s, the red CTA label from the payoff line to the end:
  "Read her own words / link in comments ↓" (Facebook) or "Read her own words / tap our name ↓" (YouTube);
- -14 LUFS, true peak -1.5 dBTP; the sound fades out over the last 0.5 s.

Usage: python3 build_lb.py <spec.json> <source video> <fonts dir> <out dir>
spec: {"crop": [x, y, w, h]  the picture inside the source frame (source px; black bars and film edge left out)
       "pic_y": top of the picture on the 1080x1920 canvas
       "cuts": [{"a": s, "b": s}, ...]   source times
       "subs": [[start, end, "one line"], ...]   timeline times
       "hook": [l1, l2], "cta_in": s, "fade_out": s}
Writes final_fb.mp4 and final_yt.mp4 (and the parts they are built from). Media stays outside the repo.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

SPEC, SRC, FONTS, OUT = sys.argv[1:5]
os.makedirs(OUT, exist_ok=True)
spec = json.load(open(SPEC))
W, H, FPS = 1080, 1920, 25
CX, CY, CWD, CHT = spec["crop"]
PH = int(round(CHT * W / CWD / 2) * 2)                  # picture height on the canvas (even)
PY = spec["pic_y"]
CUTS = [(c["a"], c["b"]) for c in spec["cuts"]]
NF = [int(round((b - a) * FPS)) for a, b in CUTS]
TOTAL = sum(NF) / FPS
SUBS = spec["subs"]
HOOK = tuple(spec["hook"])
HOOK_IN, HOOK_OUT, FADE = 0.57, 4.233, 0.13
CTA = {"fb": ("Read her own words", "link in comments ↓"),
       "yt": ("Read her own words", "tap our name ↓")}
CTA_IN = spec["cta_in"]
FADE_OUT = spec.get("fade_out", 0.5)
WM_Y = spec.get("wm_y", PY - 70)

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


# the 19M reel's measured places (same numbers as ../panorama-reels/build_reel.py), except the subtitle line:
# here it sits on the black between the picture and the label (its top 20 px under the picture)
SB0 = PY + PH + 20 - top(SUB, "yes it did yes")
LB1 = 1393.5 - top(LAB, "When Princess Diana")
LB2 = 1471.5 - top(LAB, "admitted it")
PAD1 = 847 - (93 + 18 + width(LAB, "When Princess Diana"))
PAD2 = 517 - (93 + 18 + width(LAB, "admitted it"))


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def subtitle_png(text, path):
    im = canvas()
    d = ImageDraw.Draw(im)
    l, t, r, b = SUB.getbbox(text, anchor="ls")
    assert r - l <= 842, f"subtitle wider than 78%: {text} {r - l}"
    assert SB0 + t > PY + PH, f"subtitle would cover the picture: {text}"
    assert SB0 + b + 4 < 1369 - 4, f"subtitle would touch the red label: {text} (bottom {SB0 + b + 4:.0f})"
    d.text((538 - (l + r) / 2, SB0), text, font=SUB, anchor="ls", fill=(255, 255, 255, 255),
           stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im.save(path)


def label_width(s):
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
    if r2 > r1:
        d.rectangle([r1 - 12, 1464, r1, 1476], fill=RED)
    for text, base in ((l1, LB1), (l2, LB2)):
        arrow = text.endswith(" ↓")
        text = text[:-2] if arrow else text
        b = LAB.getbbox(text, anchor="ls")
        d.text((tx - b[0], base), text, font=LAB, anchor="ls", fill=(255, 255, 255, 255))
        if arrow:
            x = tx + width(LAB, text) + 22
            d.rectangle([x + 13, base - 46, x + 25, base - 21], fill=(255, 255, 255, 255))
            d.polygon([(x, base - 24), (x + 38, base - 24), (x + 19, base)], fill=(255, 255, 255, 255))
    assert max(r1, r2) <= 93 + 842, f"label wider than 78%: {l1} / {l2} ({max(r1, r2)})"
    im.save(path)


def watermark_png(path):
    im = canvas()
    d = ImageDraw.Draw(im)
    text = "The Classy Elegance"
    l, t, r, b = WMK.getbbox(text, anchor="ls")
    assert WM_Y + (b - t) < PY, "watermark would touch the picture"
    d.text((93 - l, WM_Y - t), text, font=WMK, anchor="ls", fill=(255, 255, 255, 190))
    im.save(path)


def render(cta, out):
    ov = [f"{OUT}/wm.png", f"{OUT}/hook.png", f"{OUT}/cta_{cta}.png"] + [f"{OUT}/sub{i}.png" for i in range(len(SUBS))]
    inputs, fc, names = [], [], []
    k = len(CUTS)
    for (a, b), n in zip(CUTS, NF):                                  # 0..k-1: each cut, picture and sound
        inputs += ["-ss", f"{a:.3f}", "-t", f"{n / FPS + 0.2:.3f}", "-i", SRC]
    for p in ov:                                                     # k...: the overlays
        inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]
    af = "aresample=48000,aformat=channel_layouts=stereo"
    for j, n in enumerate(NF):
        d = n / FPS
        fo = FADE_OUT if j == k - 1 else 0.04
        fc.append(f"[{j}:v]fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS,"
                  f"crop={CWD}:{CHT}:{CX}:{CY},scale={W}:{PH}:flags=lanczos,unsharp=5:5:0.35:5:5:0,setsar=1[p{j}]")
        fc.append(f"[{j}:a]atrim=end={d:.3f},asetpts=PTS-STARTPTS,{af},afade=t=in:d=0.04,"
                  f"afade=t=out:st={d - fo:.3f}:d={fo}[a{j}]")
        names.append(f"[p{j}][a{j}]")
    fc.append(f"{''.join(names)}concat=n={k}:v=1:a=1[pic][aout]")
    fc.append(f"[pic]pad={W}:{H}:0:{PY}:black,format=yuv420p[v0]")
    iw, ih, ic = k, k + 1, k + 2
    fc += [f"[{ih}:v]format=rgba,fade=t=in:st={HOOK_IN}:d={FADE}:alpha=1[hook]",
           f"[{ic}:v]format=rgba,fade=t=in:st={CTA_IN}:d={FADE}:alpha=1[cta]",
           f"[v0][{iw}:v]overlay=0:0[v1]",
           f"[v1][hook]overlay=0:0:enable='lt(t,{HOOK_OUT})'[v2]",
           f"[v2][cta]overlay=0:0:enable='gte(t,{CTA_IN})'[v3]"]
    last = "v3"
    for i, (a, b, _) in enumerate(SUBS):
        fc.append(f"[{last}][{k + 3 + i}:v]overlay=0:0:enable='between(t,{a},{b - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", str(FPS),
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-t", f"{TOTAL}", out]
    subprocess.run(cmd, check=True)


def loudness(src, dst):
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
    print(f"{len(CUTS)} cut(s), {sum(NF)} frames = {TOTAL:.2f} s; picture {W}x{PH} at y {PY}-{PY + PH}")
    for a, b, _ in SUBS:
        assert 0 <= a < b <= TOTAL + 0.01, f"subtitle outside the reel: {a}-{b}"
    assert PY + PH < 1369 - 100, "picture runs into the subtitle and label area"
    watermark_png(f"{OUT}/wm.png")
    label_png(*HOOK, f"{OUT}/hook.png")
    for name, lines in CTA.items():
        label_png(*lines, f"{OUT}/cta_{name}.png")
    for i, (a, b, text) in enumerate(SUBS):
        subtitle_png(text, f"{OUT}/sub{i}.png")
    for name in CTA:
        render(name, f"{OUT}/raw_{name}.mp4")
        loudness(f"{OUT}/raw_{name}.mp4", f"{OUT}/final_{name}.mp4")
        print("ok", f"{OUT}/final_{name}.mp4")


if __name__ == "__main__":
    main()
