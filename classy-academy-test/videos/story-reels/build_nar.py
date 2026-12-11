#!/usr/bin/env python3
"""A narrated royal-story reel in the format of the 10M+ AI-narrated Diana Shorts, from a spec file.

Format (measured from the winners: 23.4M "Princess Diana's most colourful acts", 21.2M "top secret rules nobody was
supposed to know", 10.65M "Diana nearly drove Charles crazy with a single photo"):
- 1080x1920, 30 fps; one archive shot every ~2.5-3.5 s, each with a slow push-in; hard cuts.
- A deep documentary narrator from the first frame; a film-score bed about 16 dB under the voice.
- The hook sentence on screen at once as a big static block; then 1-4-word captions that pop on with the voice
  (white heavy sans, black outline, soft shadow), centred in the lower middle, never wider than 78%.
- The channel watermark at the top; from the payoff line to the end, our red two-line CTA label
  "Read her own words / link in comments" (Facebook) or "... / tap our name" (YouTube).

Usage: python3 build_nar.py spec.json   -> <out>/final_fb.mp4, <out>/final_yt.mp4
"""
import json, math, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
S = json.load(open(sys.argv[1]))
OUT = S["out"]; os.makedirs(OUT, exist_ok=True)
FONTS = S["fonts"]
TOTAL = S["total"]
NFR = int(round(TOTAL * FPS))
CAP_BASE = S.get("cap_base", 1288)          # caption baseline (px from top)
MAXW = 842                                   # 78% of the width

def vfont(path, size, wght):
    f = ImageFont.truetype(path, size); f.set_variation_by_axes([wght]); return f

FR = os.path.join(FONTS, "Montserrat[wght].ttf")
YEL = (255, 214, 10, 255); WHITE = (255, 255, 255, 255)

# ---------- text pieces ----------
def parse_marked(s):
    """'a *b c* d' -> [(word, highlighted)]"""
    out, hl = [], False
    for tok in s.split(" "):
        st = tok.startswith("*"); en = tok.endswith("*")
        w = tok.strip("*")
        if st: hl = True
        out.append((w, hl))
        if en: hl = False
    return out

def text_png(lines, size, wght=900, stroke=7, gap=1.12, maxw=MAXW, shadow=True):
    """RGBA image of centred lines (with *highlight* marks); returns (img, baseline of first line inside img)."""
    while True:
        f = vfont(FR, size, wght)
        widths = []
        for ln in lines:
            words = parse_marked(ln)
            widths.append(f.getlength(" ".join(w for w, _ in words)))
        if max(widths) <= maxw - 2 * stroke or size <= 40: break
        size -= 2
    asc, desc = f.getmetrics()
    lh = int(size * gap)
    pad = stroke + 24
    wimg = int(max(widths)) + 2 * pad
    himg = lh * (len(lines) - 1) + asc + desc + 2 * pad
    im = Image.new("RGBA", (wimg, himg), (0, 0, 0, 0))
    sh = Image.new("RGBA", (wimg, himg), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); ds = ImageDraw.Draw(sh)
    for i, ln in enumerate(lines):
        words = parse_marked(ln)
        x = pad + (max(widths) - widths[i]) / 2
        y = pad + asc + i * lh
        for j, (w, hl) in enumerate(words):
            t = w + (" " if j < len(words) - 1 else "")
            ds.text((x, y + 6), w, font=f, anchor="ls", fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
            d.text((x, y), w, font=f, anchor="ls", fill=YEL if hl else WHITE, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t)
    if shadow:
        sh = sh.filter(ImageFilter.GaussianBlur(7))
        sh.alpha_composite(im); im = sh
    return im, pad + asc, size

def to_np(im):
    a = np.asarray(im.convert("RGBA")).astype(np.float32) / 255.0
    return np.ascontiguousarray(a[..., [2, 1, 0]]), np.ascontiguousarray(a[..., 3:4])   # BGR, alpha

def blend(frame, ov, x, y, alpha=1.0):
    rgb, a = ov
    h, w = a.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    sub = frame[y0:y1, x0:x1].astype(np.float32) / 255.0
    aa = a[y0 - y:y1 - y, x0 - x:x1 - x] * alpha
    sub = sub * (1 - aa) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * aa
    frame[y0:y1, x0:x1] = (sub * 255 + 0.5).astype(np.uint8)

# ---------- CTA label (same look as the Panorama reels) ----------
SUBF, LAB = vfont(os.path.join(FONTS, "Montserrat-Italic[wght].ttf"), 58.5, 800), vfont(FR, 63.0, 800)
RED = (210, 25, 32, 255)
def _top(f, s): return f.getbbox(s, anchor="ls")[1]
def _wid(f, s):
    b = f.getbbox(s, anchor="ls"); return b[2] - b[0]
LB1 = 1393.5 - _top(LAB, "When Princess Diana"); LB2 = 1471.5 - _top(LAB, "admitted it")
PAD1 = 847 - (93 + 18 + _wid(LAB, "When Princess Diana")); PAD2 = 517 - (93 + 18 + _wid(LAB, "admitted it"))
def _lw(s): return _wid(LAB, s[:-2]) + 22 + 38 if s.endswith(" ↓") else _wid(LAB, s)
def label_png(l1, l2):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, tx = 93, 111
    r1 = tx + _lw(l1) + PAD1; r2 = tx + _lw(l2) + PAD2
    d.rounded_rectangle([x0, 1369, r1, 1476], radius=9, fill=RED)
    d.rounded_rectangle([x0, 1464, r2, 1549], radius=9, fill=RED)
    d.rectangle([x0, 1464, x0 + 12, 1476], fill=RED)
    if r2 > r1: d.rectangle([r1 - 12, 1464, r1, 1476], fill=RED)
    for text, base in ((l1, LB1), (l2, LB2)):
        arrow = text.endswith(" ↓"); text = text[:-2] if arrow else text
        b = LAB.getbbox(text, anchor="ls")
        d.text((tx - b[0], base), text, font=LAB, anchor="ls", fill=WHITE)
        if arrow:
            x = tx + _wid(LAB, text) + 22
            d.rectangle([x + 13, base - 46, x + 25, base - 21], fill=WHITE)
            d.polygon([(x, base - 24), (x + 38, base - 24), (x + 19, base)], fill=WHITE)
    assert max(r1, r2) <= 93 + 842
    return im
CTA = {"fb": ("Read her own words", "link in comments ↓"), "yt": ("Read her own words", "tap our name ↓")}

def watermark():
    f = vfont(FR, 40, 800); t = "The Classy Elegance"
    im = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((W / 2, 70), t, font=f, anchor="ms", fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(4))
    d.text((W / 2, 68), t, font=f, anchor="ms", fill=(255, 255, 255, 185))
    sh.alpha_composite(im); return sh

# ---------- picture ----------
def ease(u): return 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, u)))

def probe(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(",")
    return int(r[0]), int(r[1])

def frames_of(seg, n):
    src = seg["src"]; crop = seg.get("crop")
    if src.lower().endswith((".jpg", ".jpeg", ".png")) or seg.get("still") is not None:
        if src.lower().endswith((".jpg", ".jpeg", ".png")):
            img = cv2.imread(src, cv2.IMREAD_COLOR)
        else:     # one frame of a video, used as a still (a photo inside a clip)
            w, h = probe(src)
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(seg["still"]), "-i", src, "-frames:v", "1",
                                  "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
            img = np.frombuffer(raw, np.uint8).reshape(h, w, 3)
        if crop: x, y, w, h = crop; img = img[y:y + h, x:x + w]
        img = np.ascontiguousarray(img)
        for _ in range(n): yield img
        return
    w, h = probe(src)
    vf = []
    if crop: vf.append("crop=%d:%d:%d:%d" % (crop[2], crop[3], crop[0], crop[1])); w, h = crop[2], crop[3]
    sl = seg.get("slow", 1)
    if sl != 1: vf.append(f"setpts={sl}*PTS")
    vf.append(f"fps={FPS}")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(seg["ss"]), "-i", src, "-an", "-vf", ",".join(vf),
                          "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    last = None; got = 0
    for _ in range(n):
        buf = p.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        last = np.frombuffer(buf, np.uint8).reshape(h, w, 3); got += 1
        yield last
    p.stdout.close(); p.wait()
    if got < n:
        assert got > 0, f"no frames from {src} @{seg['ss']} (vf={','.join(vf)})"
        print(f"  ! {os.path.basename(src)} @{seg['ss']}: only {got}/{n} frames, holding the last", file=sys.stderr)
        for _ in range(n - got): yield last

def window(sw, sh, z, fx, fy, aspect):
    if sw / sh > aspect: bh = sh; bw = sh * aspect
    else: bw = sw; bh = sw / aspect
    ww, wh = bw / z, bh / z
    cx = min(max(fx * sw, ww / 2), sw - ww / 2); cy = min(max(fy * sh, wh / 2), sh - wh / 2)
    return cx, cy, ww, wh

def warp(img, cx, cy, ww, wh, ow, oh):
    s = ow / ww
    if s < 0.85:                     # shrink first (area filter) so the warp never aliases
        f = s / 0.95
        img = cv2.resize(img, (max(1, int(img.shape[1] * f)), max(1, int(img.shape[0] * f))), interpolation=cv2.INTER_AREA)
        cx, cy, ww, wh = cx * f, cy * f, ww * f, wh * f; s = ow / ww
    M = np.float32([[s, 0, -s * (cx - ww / 2)], [0, s, -s * (cy - wh / 2)]])
    return cv2.warpAffine(img, M, (ow, oh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def sharpen(img, amt):
    if amt <= 0: return img
    b = cv2.GaussianBlur(img, (0, 0), 1.6)
    return cv2.addWeighted(img, 1 + amt, b, -amt, 0)

def render_seg(seg, n):
    z0, z1 = seg.get("z", [1.0, 1.07])
    f0 = seg.get("f", [0.5, 0.5]); f1 = seg.get("f1", f0)
    mode = seg.get("mode", "fill")
    for i, img in enumerate(frames_of(seg, n)):
        u = ease(i / max(1, n - 1)) if seg.get("ease", True) else i / max(1, n - 1)
        z = z0 + (z1 - z0) * u
        fx = f0[0] + (f1[0] - f0[0]) * u; fy = f0[1] + (f1[1] - f0[1]) * u
        sh_, sw_ = img.shape[:2]
        if mode == "fill":
            cx, cy, ww, wh = window(sw_, sh_, z, fx, fy, W / H)
            out = warp(img, cx, cy, ww, wh, W, H)
            out = sharpen(out, seg.get("sharp", 0.35 if W / ww > 1.4 else 0.15))
        else:   # fit: whole picture across the width over a blurred, darkened copy of itself
            cx, cy, ww, wh = window(sw_, sh_, 1.0, 0.5, 0.5, W / H)
            bg = warp(img, cx, cy, ww, wh, W // 4, H // 4)
            bg = cv2.GaussianBlur(bg, (0, 0), 9)
            bg = cv2.resize(bg, (W, H), interpolation=cv2.INTER_LINEAR)
            out = (bg.astype(np.float32) * seg.get("bgdim", 0.5)).astype(np.uint8)
            fw = W * seg.get("fitw", 1.0)
            # zoom inside the foreground: crop a centred window of 1/z of the picture
            cw, chh = sw_ / z, sh_ / z
            ccx = min(max(fx * sw_, cw / 2), sw_ - cw / 2); ccy = min(max(fy * sh_, chh / 2), sh_ - chh / 2)
            fh = int(round(fw * chh / cw))
            fg = warp(img, ccx, ccy, cw, chh, int(fw), fh)
            fg = sharpen(fg, seg.get("sharp", 0.3))
            x = int((W - fw) / 2); y = int(H / 2 - fh / 2 + seg.get("dy", -150))
            y0, y1 = max(0, y), min(H, y + fh)
            out[y0:y1, x:x + int(fw)] = fg[y0 - y:y1 - y]
        yield out

def card(seg, n):
    """typographic card (no photo is shown as something it is not): lines of serif text over a blurred background."""
    bgseg = dict(seg["bg"]); bgseg.setdefault("z", [1.0, 1.05])
    pf = os.path.join(S["fonts2"], seg.get("font", "PlayfairDisplay.ttf"))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for (txt, y, size, col) in seg["lines"]:
        f = ImageFont.truetype(pf, size)
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((W / 2, y + 5), txt, font=f, anchor="ms", fill=(0, 0, 0, 200))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
        ImageDraw.Draw(im).text((W / 2, y), txt, font=f, anchor="ms", fill=tuple(col))
    ov = to_np(im)
    for i, fr in enumerate(render_seg(bgseg, n)):
        fr = cv2.GaussianBlur(fr, (0, 0), seg.get("blur", 14))
        fr = (fr.astype(np.float32) * seg.get("dim", 0.42)).astype(np.uint8)
        a = min(1.0, (i + 1) / (0.25 * FPS))
        blend(fr, ov, 0, 0, a)
        yield fr

def picture(path, overlays_at):
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-crf", "11", "-preset", "fast", "-pix_fmt", "yuv420p", path],
                          stdin=subprocess.PIPE)
    k = 0
    for seg in S["segs"]:
        a, b = seg["t"]
        n = int(round(b * FPS)) - int(round(a * FPS))
        print(f"  seg {a:6.2f}-{b:6.2f} {os.path.basename(seg.get('src','card'))} n={n}", flush=True)
        gen = card(seg, n) if seg.get("lines") else render_seg(seg, n)
        for fr in gen:
            fr = np.ascontiguousarray(fr)
            for ov, x, y, al in overlays_at(k / FPS):
                blend(fr, ov, x, y, al)
            wr.stdin.write(fr.tobytes()); k += 1
    assert k == NFR, (k, NFR)
    wr.stdin.close(); wr.wait()

# ---------- overlays over time ----------
def build_overlays():
    wm = to_np(watermark())
    hook = S["hook"]
    him, hbase, hsize = text_png(hook["lines"], hook.get("size", 96), stroke=8, gap=1.13, maxw=hook.get("maxw", 940))
    hook_ov = to_np(him); hx = (W - him.width) // 2; hy = hook.get("y", 1300) - him.height + hbase - (len(hook["lines"]) - 1) * int(hsize * 1.13)
    # hy chosen so the LAST line's baseline sits at hook["y"]
    hy = hook.get("y", 1300) - hbase - (len(hook["lines"]) - 1) * int(hsize * 1.13)
    caps = []
    for a, b, txt in S["caps"]:
        im, base, size = text_png([txt], S.get("cap_size", 84))
        rgb, al = to_np(im)
        caps.append((a, b, (rgb, al), im.width, im.height, base))
    def at(t):
        res = [(wm, 0, S.get("wm_y", 150), 1.0)]
        if hook["a"] <= t < hook["b"]:
            res.append((hook_ov, hx, hy, min(1.0, (t - hook["a"] + 1 / FPS) / 0.12) if hook["a"] > 0 else 1.0))
        for a, b, ov, w, h, base in caps:
            if a <= t < b:
                u = (t - a) / 0.13
                if u < 1:   # pop: grow from 82% to 100% while fading in
                    sc = 0.82 + 0.18 * (1 - (1 - u) ** 3)
                    rgb, al = ov
                    nw, nh = max(2, int(w * sc)), max(2, int(h * sc))
                    rgb2 = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_AREA)
                    al2 = cv2.resize(al, (nw, nh), interpolation=cv2.INTER_AREA)[..., None]
                    res.append(((rgb2, al2), (W - nw) // 2, int(CAP_BASE - base * sc), min(1.0, u * 2.2)))
                else:
                    res.append((ov, (W - w) // 2, CAP_BASE - base, 1.0))
        return res
    return at

# ---------- sound ----------
def lufs(path, ss=None, t=None):
    cmd = ["ffmpeg", "-hide_banner"] + (["-ss", str(ss)] if ss is not None else []) + (["-t", str(t)] if t else []) + \
          ["-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return float(json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))["input_i"])

def sound(path):
    v = S["voice"]; m = S["music"]
    lv = lufs(v["file"]); lm = lufs(m["file"], m["start"], TOTAL)
    g = (lv - m.get("under", 16)) - lm
    print(f"voice {lv:.1f} LUFS, music {lm:.1f} LUFS -> music gain {g:+.1f} dB")
    fo = m.get("fadeout", 1.8)
    fc = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(v.get('at', 0) * 1000)}|{int(v.get('at', 0) * 1000)},"
          f"apad,atrim=duration={TOTAL}[vo];"
          f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={m['start']}:duration={TOTAL},asetpts=PTS-STARTPTS,"
          f"volume={g:.2f}dB,afade=t=in:d=0.4,afade=t=out:st={TOTAL - fo:.2f}:d={fo}[mu];"
          f"[vo][mu]amix=inputs=2:duration=first:normalize=0[mix]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v["file"], "-i", m["file"], "-filter_complex", fc, "-map", "[mix]",
                    "-c:a", "pcm_s16le", path], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    mm = json.loads(re.search(r"\{[^{}]*\}", r.stderr, re.S).group(0))
    return (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={mm['input_i']}:measured_TP={mm['input_tp']}:"
            f"measured_LRA={mm['input_lra']}:measured_thresh={mm['input_thresh']}:offset={mm['target_offset']}:linear=true,"
            f"aresample=48000")

def main():
    t = 0.0
    for s in S["segs"]:
        assert abs(s["t"][0] - t) < 1e-6, f"gap/overlap at {t} vs {s['t']}"; t = s["t"][1]
    assert abs(t - TOTAL) < 1e-6, (t, TOTAL)
    for a, b, txt in S["caps"]: assert 0 <= a < b <= TOTAL + 1e-6, (a, b, txt)
    pic = f"{OUT}/picture.mkv"
    if not os.path.exists(pic) or "-f" in sys.argv:
        picture(pic + ".tmp.mkv", build_overlays()); os.replace(pic + ".tmp.mkv", pic)
    af = sound(f"{OUT}/mix.wav")
    for name, (l1, l2) in CTA.items():
        label_png(l1, l2).save(f"{OUT}/cta_{name}.png")
        ci = S["cta_in"]
        fc = (f"[2:v]format=rgba,fade=t=in:st={ci}:d=0.25:alpha=1[c];[0:v][c]overlay=0:0:enable='gte(t,{ci})',format=yuv420p[v];"
              f"[1:a]{af}[a]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", f"{OUT}/mix.wav", "-loop", "1", "-t", str(TOTAL),
                        "-i", f"{OUT}/cta_{name}.png", "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-r", str(FPS),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(TOTAL), f"{OUT}/final_{name}.mp4"],
                       check=True)
        print("ok", f"{OUT}/final_{name}.mp4")

if __name__ == "__main__":
    main()
