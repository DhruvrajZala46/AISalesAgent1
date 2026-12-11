#!/usr/bin/env python3
"""story_short.py <spec.json> <clips dir> <fonts dir> <out dir>

A text-story Short in the format winning in Dec 2026 (real footage or real photos, one short line at a time,
classical music, no voice): 1080x1920, 30 fps, AAC at -14 LUFS.

Writes three files:
  <name>_yt.mp4   ends on the red label "Read her own words / tap our name ↓" (the Camilla reel's design)
  <name>_fb.mp4   the same label with "link in comments ↓" (for the owner's Facebook Page)
  <name>_pin.mp4  no label at all (Pinterest: the pin itself carries the link)
plus <name>_sheet.jpg, a contact sheet at the spec's "check" times (YouTube version).

spec keys
  name, total (optional check), music {file, start, gain}, check [times]
  segs  [{clip, start, dur, slow?, zoom?, cx?, cy?, photo?, kb?: [x0, y0, w0, x1, y1, w1]}]
        video: fill 9:16, optional static zoom around (cx, cy) in 0-1 frame units; slow 1.5 = 1.5x longer (real
        frames, no invented ones). photo: a still with a Ken Burns move between two 9:16 windows (source px).
  beats [{a, b, y, lines: [[text, size, colour, weight?], ...]}]   y = centre of the text block
  label_in  time the label fades in (held to the end)
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

S = json.load(open(sys.argv[1]))
CLIPS, FONTS, OUT = sys.argv[2:5]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30
NAME = S["name"]
TMP = os.path.join(OUT, NAME + "_tmp")
os.makedirs(TMP, exist_ok=True)
COL = {"white": (255, 255, 255, 255), "gold": (255, 201, 60, 255), "soft": (235, 235, 235, 255)}
RED = (210, 25, 32, 255)
MAXW, CX = 820, 515   # text block: x 105-925, clear of the Shorts buttons (x > ~940)
KB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb.py")   # Ken Burns for photos


def run(c):
    subprocess.run(c, shell=True, check=True)


def font(size, wght=800, italic=False):
    f = ImageFont.truetype(os.path.join(FONTS, "Montserrat-Italic[wght].ttf" if italic else "Montserrat[wght].ttf"), size)
    f.set_variation_by_axes([wght])
    return f


def canvas():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


# ---------- picture ----------
parts = []
for k, g in enumerate(S["segs"]):
    p = os.path.join(TMP, f"seg{k}.mp4")
    if g.get("photo"):
        x0, y0, w0, x1, y1, w1 = g["kb"]
        run(f"python3 {KB} {CLIPS}/{g['clip']} {p} {g['dur']} {x0} {y0} {w0} {x1} {y1} {w1}")
    else:
        sl = g.get("slow", 1)
        z = g.get("zoom", 1.0)
        cx, cy = g.get("cx", 0.5), g.get("cy", 0.5)
        zw, zh = int(round(W * z / 2) * 2), int(round(H * z / 2) * 2)
        vf = (f"setpts={sl}*PTS," if sl != 1 else "") + \
             f"scale={zw}:{zh}:force_original_aspect_ratio=increase:flags=lanczos," \
             f"crop={W}:{H}:'min(max(0,iw*{cx}-{W}/2),iw-{W})':'min(max(0,ih*{cy}-{H}/2),ih-{H})',setsar=1,fps={FPS}"
        run(f"ffmpeg -nostdin -v error -y -ss {g['start']} -t {round(g['dur'] / sl, 3)} -i {CLIPS}/{g['clip']} -an "
            f"-vf \"{vf}\" -frames:v {int(round(g['dur'] * FPS))} -c:v libx264 -crf 14 -preset medium -pix_fmt yuv420p {p}")
    parts.append(p)
with open(os.path.join(TMP, "list.txt"), "w") as f:
    for p in parts:
        f.write(f"file '{os.path.abspath(p)}'\n")
BODY = os.path.join(TMP, "body.mp4")
run(f"ffmpeg -nostdin -v error -y -f concat -safe 0 -i {TMP}/list.txt -c copy {BODY}")
TOTAL = round(sum(g["dur"] for g in S["segs"]), 3)
print("picture", TOTAL, "s")


# ---------- text ----------
def beat_png(beat, path):
    im = canvas()
    d = ImageDraw.Draw(im)
    rows = []
    for ln in beat["lines"]:
        text, size, colour = ln[0], ln[1], ln[2]
        wght = ln[3] if len(ln) > 3 else 800
        while True:                                   # shrink until the line clears YouTube's right-hand buttons
            f = font(size, wght)
            l, t, r, b = f.getbbox(text, anchor="ls")
            if r - l <= MAXW:
                break
            size -= 2
        rows.append((text, f, colour, l, r, size))
    gap = lambda s: int(s * 1.22)
    heights = [gap(r[5]) for r in rows]
    y = beat["y"] - sum(heights) / 2
    for (text, f, colour, l, r, size), h in zip(rows, heights):
        base = y + h * 0.80
        x = CX - (l + r) / 2
        sw = max(4, size // 13)
        d.text((x + 3, base + 5), text, font=f, anchor="ls", fill=(0, 0, 0, 150), stroke_width=sw, stroke_fill=(0, 0, 0, 150))
        d.text((x, base), text, font=f, anchor="ls", fill=COL[colour], stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        y += h
    im.save(path)


LAB = font(63, 800)


def lw(s):
    if s.endswith(" ↓"):
        b = LAB.getbbox(s[:-2], anchor="ls")
        return b[2] - b[0] + 22 + 38
    b = LAB.getbbox(s, anchor="ls")
    return b[2] - b[0]


def label_png(l1, l2, path):
    """the Camilla reel's red two-line label, lower left (same place and size)."""
    im = canvas()
    d = ImageDraw.Draw(im)
    x0, tx = 93, 111
    lb1 = 1393.5 - LAB.getbbox("When Princess Diana", anchor="ls")[1]
    lb2 = 1471.5 - LAB.getbbox("admitted it", anchor="ls")[1]
    r1, r2 = tx + lw(l1) + 18, tx + lw(l2) + 18
    d.rounded_rectangle([x0, 1369, r1, 1476], radius=9, fill=RED)
    d.rounded_rectangle([x0, 1464, r2, 1549], radius=9, fill=RED)
    d.rectangle([x0, 1464, x0 + 12, 1476], fill=RED)
    if r2 > r1:
        d.rectangle([r1 - 12, 1464, r1, 1476], fill=RED)
    for text, base in ((l1, lb1), (l2, lb2)):
        arrow = text.endswith(" ↓")
        text = text[:-2] if arrow else text
        b = LAB.getbbox(text, anchor="ls")
        d.text((tx - b[0], base), text, font=LAB, anchor="ls", fill=(255, 255, 255, 255))
        if arrow:
            x = tx + (b[2] - b[0]) + 22
            d.rectangle([x + 13, base - 46, x + 25, base - 21], fill=(255, 255, 255, 255))
            d.polygon([(x, base - 24), (x + 38, base - 24), (x + 19, base)], fill=(255, 255, 255, 255))
    assert max(r1, r2) <= 93 + 842, f"label too wide: {l1} / {l2}"
    im.save(path)


def watermark_png(path):
    im = canvas()
    d = ImageDraw.Draw(im)
    f = font(40, 900)
    text = "The Classy Elegance"
    l, t, r, b = f.getbbox(text, anchor="ls")
    d.text((W / 2 - (l + r) / 2, 150 - t), text, font=f, anchor="ls", fill=(255, 255, 255, 165),
           stroke_width=2, stroke_fill=(0, 0, 0, 90))
    im.save(path)


for i, bt in enumerate(S["beats"]):
    beat_png(bt, os.path.join(TMP, f"b{i}.png"))
watermark_png(os.path.join(TMP, "wm.png"))
LABELS = {"yt": ("Read her own words", "tap our name ↓"), "fb": ("Read her own words", "link in comments ↓")}
for k, (l1, l2) in LABELS.items():
    label_png(l1, l2, os.path.join(TMP, f"label_{k}.png"))


# ---------- assemble ----------
def assemble(version, out):
    ins = [f"-i {BODY}", f"-loop 1 -t {TOTAL} -i {TMP}/wm.png"]
    fc, cur, n = [], "[0:v]", 2
    fc.append(f"[1:v]format=rgba[wm];{cur}[wm]overlay=0:0[w0]")
    cur = "[w0]"
    for i, bt in enumerate(S["beats"]):
        a, b = bt["a"], min(bt["b"], TOTAL)
        ins.append(f"-loop 1 -t {TOTAL} -i {TMP}/b{i}.png")
        fi = "" if a == 0 else f",fade=t=in:st={a}:d=0.18:alpha=1"
        fo = "" if b >= TOTAL - 0.01 else f",fade=t=out:st={b - 0.18}:d=0.18:alpha=1"
        fc.append(f"[{n}:v]format=rgba{fi}{fo}[t{i}];{cur}[t{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i}]")
        cur, n = f"[v{i}]", n + 1
    if version in LABELS and S.get("label_in") is not None:
        li = S["label_in"]
        ins.append(f"-loop 1 -t {TOTAL} -i {TMP}/label_{version}.png")
        fc.append(f"[{n}:v]format=rgba,fade=t=in:st={li}:d=0.13:alpha=1[lb];{cur}[lb]overlay=0:0:enable='gte(t,{li})'[vl]")
        cur, n = "[vl]", n + 1
    m = S["music"]
    ins.append(f"-ss {m['start']} -t {TOTAL + 0.5} -i {CLIPS}/../assets/{m['file']}.mp3")
    fc.append(f"[{n}:a]atrim=duration={TOTAL},asetpts=PTS-STARTPTS,afade=t=in:st=0:d={m.get('fadein', 0.25)},"
              f"afade=t=out:st={TOTAL - m.get('fadeout', 1.4)}:d={m.get('fadeout', 1.4)},aresample=48000[a]")
    fc.append(f"{cur}format=yuv420p[v]")
    raw = os.path.join(TMP, f"{version}_raw.mp4")
    run(f"ffmpeg -nostdin -v error -y {' '.join(ins)} -filter_complex \"{';'.join(fc)}\" -map \"[v]\" -map \"[a]\" "
        f"-c:v libx264 -crf 17 -preset slow -r {FPS} -c:a pcm_s16le -t {TOTAL} {raw}")
    # two-pass loudness to -14 LUFS, true peak -1.5
    meas = subprocess.run(f"ffmpeg -nostdin -hide_banner -i {raw} -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -",
                          shell=True, capture_output=True, text=True).stderr
    j = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    run(f"ffmpeg -nostdin -v error -y -i {raw} -c:v copy -af \"{af},aresample=48000\" -c:a aac -b:a 192k -ar 48000 "
        f"-movflags +faststart {out}")


for v in ("yt", "fb", "pin"):
    assemble(v, os.path.join(OUT, f"{NAME}_{v}.mp4"))

# ---------- contact sheet (YouTube version) ----------
ims = []
for ts in S.get("check", []):
    p = os.path.join(TMP, f"chk_{ts}.jpg")
    run(f"ffmpeg -nostdin -v error -y -ss {ts} -i {OUT}/{NAME}_yt.mp4 -frames:v 1 -vf scale=270:-2 {p}")
    ims.append((ts, Image.open(p)))
if ims:
    cols = 6
    rows = (len(ims) + cols - 1) // cols
    w, h = ims[0][1].size
    sh = Image.new("RGB", (cols * (w + 4), rows * (h + 22)), "white")
    for i, (ts, im) in enumerate(ims):
        x, y = (i % cols) * (w + 4), (i // cols) * (h + 22)
        sh.paste(im, (x, y + 20))
        ImageDraw.Draw(sh).text((x + 3, y + 3), f"{ts}s", fill="black")
    sh.save(os.path.join(OUT, f"{NAME}_sheet.jpg"), quality=85)
print("built", NAME, TOTAL)
