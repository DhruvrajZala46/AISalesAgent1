#!/usr/bin/env python3
"""Our version of the 74M Instagram reel "The difference between Camilla and Princess Diana" (@FBOY watermark).

Kept from the original: a "difference" title that stays on screen, a short contrast at the start, then Diana with the
people she met on her charity visits (Angola 1997, the AIDS ward, Bosnia), no voice, one song, about 20 s.
Changed, so it is our own cut and kind: the contrast is royal tradition (hats and gloves), not a person; the Camilla clip
is left out (a shortened press clip that reporters called misleading, see README); other film of the same kind of
moments, our layout (4:3 picture on black at y 440), our words, music and payoff (her own words) with the red label.
No channel logo (the owner, 12 Dec 2026).

- every shot is real film or press photos from two documentaries on archive.org: PBS "In Their Own Words: Princess Diana"
  (1920x1080) and "Diana, Our Mother: Her Life and Legacy" (1280x720, scaled to 1920x1080 when cut); one take each,
  never AI, no grade; cropped to 4:3 and scaled to 1080x810 at y 440;
- music: Mixkit track 22, "Piano Reflections" by Ahjay Stelino (Mixkit Stock Music Free License); -14 LUFS, -2 dBTP.

Usage: python3 build.py <spec.json> <segments dir> <music file> <fonts dir> <out dir>
Writes final_fb.mp4 and final_yt.mp4. Media stays outside the repo.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SPEC, SEGS, MUSIC, FONTS, OUT = sys.argv[1:6]
os.makedirs(OUT, exist_ok=True)
spec = json.load(open(SPEC))
W, H, FPS = 1080, 1920, 25
PY, PH = 440, 810                       # the picture on the canvas
CY = PY + PH // 2                       # the text sits in the middle of the picture
SHOTS = spec["shots"]
NF = [int(round((s["b"] - s["a"]) * FPS)) for s in SHOTS]
TOTAL = sum(NF) / FPS
CTA = {"fb": ("Read her own words", "link in comments ↓"),
       "yt": ("Read her own words", "tap our name ↓")}
FR = os.path.join(FONTS, "Montserrat[wght].ttf")
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
RED = (210, 25, 32, 255)


def font(path, size, wght):
    f = ImageFont.truetype(path, size)
    f.set_variation_by_axes([wght])
    return f


LAB, WMK = font(FR, 63.0, 800), font(FR, 54.0, 900)


def top(f, s):
    return f.getbbox(s, anchor="ls")[1]


def width(f, s):
    b = f.getbbox(s, anchor="ls")
    return b[2] - b[0]


# the red label: the same measured places as ../panorama-reels/build_reel.py and ../day-2026-12-13/build_lb.py
LB1 = 1393.5 - top(LAB, "When Princess Diana")
LB2 = 1471.5 - top(LAB, "admitted it")
PAD1 = 847 - (93 + 18 + width(LAB, "When Princess Diana"))
PAD2 = 517 - (93 + 18 + width(LAB, "admitted it"))


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def label_width(s):
    return width(LAB, s[:-2]) + 22 + 38 if s.endswith(" ↓") else width(LAB, s)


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
    assert max(r1, r2) <= 93 + 842, f"label wider than 78%: {l1} / {l2}"
    assert PY + PH < 1369 - 100, "picture runs into the label"
    im.save(path)


def watermark_png(path):
    im = canvas()
    if not spec.get("watermark", True):                  # the owner, 12 Dec 2026: no channel logo on reels
        im.save(path)
        return
    d = ImageDraw.Draw(im)
    text, wy = "The Classy Elegance", PY - 70
    l, t, r, b = WMK.getbbox(text, anchor="ls")
    assert wy + (b - t) < PY, "watermark would touch the picture"
    d.text((93 - l, wy - t), text, font=WMK, anchor="ls", fill=(255, 255, 255, 190))
    im.save(path)


def emoji_img(ch, height):
    f = ImageFont.truetype(EMOJI, 109)                   # Noto Color Emoji only draws at 109 px
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * height / im.height), height), Image.LANCZOS)


def text_png(block, path):
    """Centred lines in the middle of the picture: white, soft black shadow (the original's TikTok-style text)."""
    f = font(FR, block["size"], block.get("wght", 600))
    lh = round(block["size"] * 1.30)
    lines = block["lines"]
    credit = block.get("credit")
    fc = font(FR, round(block["size"] * 0.62), 500) if credit else None
    hgt = lh * len(lines) + (round(block["size"] * 1.25) if credit else 0)
    cy = block.get("cy", CY)                               # the block's centre; under the faces when given
    y = cy - hgt / 2 + block["size"] * 0.95
    txt, sh = canvas(), canvas()
    dt, ds = ImageDraw.Draw(txt), ImageDraw.Draw(sh)
    for line in lines:
        emo = [c for c in line if ord(c) > 0x1F000]
        words = "".join(c for c in line if ord(c) <= 0x1F000)
        e = emoji_img(emo[0], round(block["size"] * 1.05)) if emo else None
        tw = width(f, words) + ((12 + e.width) if e else 0)
        assert tw <= 900, f"text line too wide: {line} ({tw})"
        x = 540 - tw / 2 - f.getbbox(words, anchor="ls")[0]
        stroke = block.get("stroke", 0)                  # a thin dark outline, for text over the white dress
        ds.text((x, y + 3), words, font=f, anchor="ls", fill=(0, 0, 0, 230), stroke_width=stroke + 2,
                stroke_fill=(0, 0, 0, 230))
        dt.text((x, y), words, font=f, anchor="ls", fill=(255, 255, 255, 255), stroke_width=stroke,
                stroke_fill=(0, 0, 0, 200))
        if e:
            ex = round(540 - tw / 2 + width(f, words) + 12)
            ey = round(y - e.height * 0.86)
            halo = Image.new("RGBA", e.size, (0, 0, 0, 0))
            halo.putalpha(e.getchannel("A").point(lambda v: min(255, v * 2)))
            sh.alpha_composite(halo, (ex, ey + 3))                # a dark halo, so a white emoji reads on white
            txt.alpha_composite(e, (ex, ey))
        y += lh
    if credit:
        y += round(block["size"] * 0.25)
        x = 540 - width(fc, credit) / 2 - fc.getbbox(credit, anchor="ls")[0]
        cs = 1 if block.get("stroke", 0) else 0
        ds.text((x, y + 2), credit, font=fc, anchor="ls", fill=(0, 0, 0, 230), stroke_width=cs + 2,
                stroke_fill=(0, 0, 0, 230))
        dt.text((x, y), credit, font=fc, anchor="ls", fill=(255, 255, 255, 235), stroke_width=cs,
                stroke_fill=(0, 0, 0, 200))
    if block.get("above"):                                 # a title in the black band above the picture
        assert cy - hgt / 2 > 200 and cy + hgt / 2 < PY - 10, "title leaves the band above the picture"
    else:
        assert cy - hgt / 2 > PY + 20 and cy + hgt / 2 < PY + PH - 20, "text block leaves the picture"
    out = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), txt)
    out.save(path)


def dim_png(alpha, path):
    im = canvas()
    ImageDraw.Draw(im).rectangle([0, PY, W, PY + PH - 1], fill=(0, 0, 0, round(255 * alpha)))
    im.save(path)


def render(cta, out):
    texts = spec["texts"]
    ovs = [f"{OUT}/wm.png", f"{OUT}/cta_{cta}.png"] + [f"{OUT}/t{i}.png" for i in range(len(texts))]
    dims = [(i, t) for i, t in enumerate(texts) if t.get("dim")]
    ovs += [f"{OUT}/dim{i}.png" for i, _ in dims]
    inputs, fc, names = [], [], []
    for s, n in zip(SHOTS, NF):
        seg = os.path.join(SEGS, s["seg"])
        inputs += ["-ss", f"{s['a'] - s['seg_start']:.3f}", "-t", f"{n / FPS + 0.3:.3f}", "-i", seg]
    k = len(SHOTS)
    for p in ovs:
        inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]
    inputs += ["-ss", f"{spec['music_start']:.3f}", "-t", f"{TOTAL + 0.5:.3f}", "-i", MUSIC]
    for j, (s, n) in enumerate(zip(SHOTS, NF)):
        fc.append(f"[{j}:v]fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS,crop=1440:1080:{s['x']}:0,"
                  f"scale={W}:{PH}:flags=lanczos,setsar=1[p{j}]")
        names.append(f"[p{j}]")
    fc.append(f"{''.join(names)}concat=n={k}:v=1:a=0[pic]")
    fc.append(f"[pic]pad={W}:{H}:0:{PY}:black,format=yuv420p[v0]")
    iw, ic = k, k + 1
    fc.append(f"[v0][{iw}:v]overlay=0:0[v1]")
    last = "v1"
    for n_, (i, t) in enumerate(dims):                                 # darken the picture under the quote
        idx = k + 2 + len(texts) + n_
        fc.append(f"[{idx}:v]format=rgba,fade=t=in:st={t['in']}:d=0.35:alpha=1[dm{i}]")
        fc.append(f"[{last}][dm{i}]overlay=0:0:enable='between(t,{t['in']},{t['out']})'[d{i}]")
        last = f"d{i}"
    for i, t in enumerate(texts):
        fade = t.get("fade", 0.0)
        src = f"[{k + 2 + i}:v]"
        if fade:
            fc.append(f"{src}format=rgba,fade=t=in:st={t['in']}:d={fade}:alpha=1[tx{i}]")
            src = f"[tx{i}]"
        fc.append(f"[{last}]{src}overlay=0:0:enable='between(t,{t['in']},{t['out'] - 0.001})'[s{i}]")
        last = f"s{i}"
    fc.append(f"[{ic}:v]format=rgba,fade=t=in:st={spec['cta_in']}:d=0.13:alpha=1[cta]")
    fc.append(f"[{last}][cta]overlay=0:0:enable='gte(t,{spec['cta_in']})'[vc]")
    fc.append("[vc]format=yuv420p[vout]")
    fo, mi = spec["fade_out"], k + len(ovs)                            # mi: the music input
    fc.append(f"[{mi}:a]atrim=end={TOTAL:.3f},asetpts=PTS-STARTPTS,"
              f"aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.2,"
              f"afade=t=out:st={TOTAL - fo:.3f}:d={fo}[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", str(FPS),
           "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-t", f"{TOTAL}", out]
    subprocess.run(cmd, check=True)


def loudness(src, dst):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af",
                        "loudnorm=I=-14:TP=-2:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))
    af = (f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
          f"offset={m['target_offset']}:linear=true,aresample=48000")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)


def main():
    print(f"{len(SHOTS)} shots, {sum(NF)} frames = {TOTAL:.2f} s")
    t0 = 0.0
    for s, n in zip(SHOTS, NF):
        assert 0 <= s["x"] <= 480, f"crop outside the frame: {s}"
        print(f"  {t0:5.2f}-{t0 + n / FPS:5.2f}  {s['seg'][:3].upper()} {s['a']:.2f}-{s['b']:.2f}  {s['what']}")
        t0 += n / FPS
    for t in spec["texts"]:
        assert 0 <= t["in"] < t["out"] <= TOTAL + 0.01, f"text outside the reel: {t['lines'][0]}"
    watermark_png(f"{OUT}/wm.png")
    for name, lines in CTA.items():
        label_png(*lines, f"{OUT}/cta_{name}.png")
    for i, t in enumerate(spec["texts"]):
        text_png(t, f"{OUT}/t{i}.png")
        if t.get("dim"):
            dim_png(t["dim"], f"{OUT}/dim{i}.png")
    for name in CTA:
        render(name, f"{OUT}/raw_{name}.mp4")
        loudness(f"{OUT}/raw_{name}.mp4", f"{OUT}/final_{name}.mp4")
        print("ok", f"{OUT}/final_{name}.mp4")


if __name__ == "__main__":
    main()
