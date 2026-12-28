"""Remembr reel style kit: the look of the user's reference reel (Dec 2026).

Draws every overlay with Pillow (captions, Remembr signature, Look pills, CTA steps,
app badge, arrow, first-comment card) and burns them onto a finished clean edit:
    from reelkit import *
    K = Kit(cache_dir)                      # downloads fonts + App Store icon once
    ev = [K.caption("Tengo", "58 años").at(0, 2.5), ...]
    K.render("clean.mp4", ev, "out.mp4")
Media never goes in git: fonts and icon live in cache_dir.
"""
import math, os, subprocess, urllib.request, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
GOLD = (251, 216, 126); DARK = (35, 25, 22); CREAM = (248, 243, 232)
BURG = (121, 46, 39); WHITE = (255, 255, 255); INK = (28, 24, 22)
LINK = (40, 98, 180); GREY = (112, 106, 100)
FONTS = {"bold": "dm-sans@latest/latin-700-normal", "med": "dm-sans@latest/latin-500-normal",
         "script": "mrs-saint-delafield@latest/latin-400-normal"}
APP_ID = "6774731298"
LINKS = [("iPhone (App Store):", "https://apps.apple.com/in/app/remembr-ai-\nstylist-wardrobe/id6774731298"),
         ("Android (Google Play):", "https://play.google.com/store/apps/details?\nid=com.remembrstylist.app")]


def _fetch(url, path):
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "reelkit"})
        open(path, "wb").write(urllib.request.urlopen(req, timeout=30).read())
    return path


class Ev:
    """One overlay: image placed with its centre at (cx, cy) from t0 to t1, pops in."""
    def __init__(s, img, cx=W // 2, cy=H // 2):
        s.img, s.cx, s.cy, s.t0, s.t1, s.pop = img, cx, cy, 0, 0, True
    def at(s, t0, t1, cx=None, cy=None, pop=True):
        s.t0, s.t1, s.pop = t0, t1, pop
        if cx is not None: s.cx = cx
        if cy is not None: s.cy = cy
        return s


class Kit:
    def __init__(s, cache, icon=None):
        os.makedirs(cache, exist_ok=True)
        s.f = {k: _fetch(f"https://cdn.jsdelivr.net/fontsource/fonts/{v}.ttf", f"{cache}/{k}.ttf") for k, v in FONTS.items()}
        if icon is None:  # the app's own icon from its App Store listing
            r = json.load(urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={APP_ID}", timeout=30))
            icon = _fetch(r["results"][0]["artworkUrl512"], f"{cache}/icon.jpg")
        s.icon = Image.open(icon).convert("RGBA")

    def font(s, k, size): return ImageFont.truetype(s.f[k], size)

    # ---------- drawing helpers ----------
    @staticmethod
    def _shadow(img, blur=10, alpha=0.45, dy=6):
        a = img.split()[3].point(lambda v: int(v * alpha))
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(a)
        sh = sh.filter(ImageFilter.GaussianBlur(blur))
        out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, dy)); out.alpha_composite(img)
        return out

    @staticmethod
    def _canvas(w, h, pad=40):
        return Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)), pad

    def _tw(s, txt, f): return ImageDraw.Draw(Image.new("L", (1, 1))).textlength(txt, font=f)

    # ---------- elements ----------
    def caption(s, white, gold=None, size=82):
        """Talking-head caption: setup line in white, payoff line in gold, soft shadow, no box."""
        lines = ([(white, WHITE)] if white else []) + ([(gold, GOLD)] if gold else [])
        f = s.font("bold", size)
        while max(s._tw(t, f) for t, _ in lines) > 960: size -= 4; f = s.font("bold", size)
        lh = int(size * 1.14); w = int(max(s._tw(t, f) for t, _ in lines)); h = lh * len(lines)
        im, p = s._canvas(w, h); d = ImageDraw.Draw(im)
        for i, (t, c) in enumerate(lines):
            d.text((p + w / 2, p + i * lh + lh / 2), t, font=f, fill=c, anchor="mm")
        return Ev(s._shadow(im, blur=9, alpha=0.75, dy=4))

    def signature(s, size=150):
        """The white handwritten 'Remembr' signature under the captions."""
        f = s.font("script", size); w = int(s._tw("Remembr", f)) + 120; h = int(size * 1.1)
        im, p = s._canvas(w, h); d = ImageDraw.Draw(im)
        d.text((p + w / 2 - 30, p + h / 2), "Remembr", font=f, fill=(255, 255, 255, 235), anchor="mm")
        x0, y0 = p + 40, p + h * 0.80   # swoosh under the word, like the reference
        pts = [(x0 + (w - 60) * u, y0 + 22 * math.sin(math.pi * u) - 40 * u * u) for u in [i / 40 for i in range(41)]]
        d.line(pts, fill=(255, 255, 255, 220), width=4, joint="curve")
        return Ev(s._shadow(im, blur=6, alpha=0.5, dy=3))

    def look(s, n, label, tag="Look"):
        """Cream pill with a burgundy 'Look n' tag (or e.g. 'Truco n') and the name in ink."""
        ft, fl = s.font("bold", 40), s.font("bold", 52)
        tag = f"{tag} {n}".strip(); tw = s._tw(tag, ft) + 56; lw = s._tw(label, fl)
        w, h = int(10 + tw + 28 + lw + 46), 118
        im, p = s._canvas(w, h); d = ImageDraw.Draw(im)
        d.rounded_rectangle((p, p, p + w, p + h), radius=h // 2, fill=CREAM)
        d.rounded_rectangle((p + 10, p + 9, p + 10 + tw, p + h - 9), radius=(h - 18) // 2, fill=BURG)
        d.text((p + 10 + tw / 2, p + h / 2), tag, font=ft, fill=WHITE, anchor="mm")
        d.text((p + 10 + tw + 28, p + h / 2), label, font=fl, fill=INK, anchor="lm")
        return Ev(s._shadow(im, blur=12, alpha=0.35, dy=6))

    def _chat(s, d, cx, cy, r=38):
        d.ellipse((cx - r, cy - r, cx + r, cy + r * 0.86), outline=GOLD, width=7)
        d.polygon([(cx - r * 0.55, cy + r * 0.62), (cx - r * 0.9, cy + r * 1.25), (cx - r * 0.05, cy + r * 0.8)], fill=GOLD)
        for k in (-1, 0, 1): d.ellipse((cx + k * 17 - 5, cy - 5, cx + k * 17 + 5, cy + 5), fill=GOLD)

    def step(s, n, line1, line2=None, chat=False, w=818):
        """Dark step card: gold number circle, white instruction, optional gold second line."""
        f1, f2, fn = s.font("bold", 64), s.font("bold", 48), s.font("bold", 56)
        h = 158 if line2 else 157
        need = 158 + max(s._tw(line1, f1), s._tw(line2 or "", f2)) + (150 if chat else 56)
        w = int(max(w, need)); im, p = s._canvas(w, h); d = ImageDraw.Draw(im)
        d.rounded_rectangle((p, p, p + w, p + h), radius=30, fill=DARK + (232,))
        cx, cy = p + 78, p + h / 2
        d.ellipse((cx - 45, cy - 45, cx + 45, cy + 45), fill=GOLD)
        d.text((cx, cy + 2), str(n), font=fn, fill=DARK, anchor="mm")
        if line2:
            d.text((p + 158, cy - 30), line1, font=f1, fill=WHITE, anchor="lm")
            d.text((p + 158, cy + 36), line2, font=f2, fill=GOLD, anchor="lm")
        else:
            d.text((p + 150, cy), line1, font=f1, fill=WHITE, anchor="lm")
        if chat: s._chat(d, p + w - 84, cy - 4)
        return Ev(s._shadow(im, blur=14, alpha=0.4, dy=6))

    def badge(s, sub="iPhone y Android"):
        """App badge: icon, 'Remembr' in white, store line in gold."""
        fa, fb = s.font("bold", 64), s.font("bold", 36)
        w = int(150 + max(s._tw("Remembr", fa), s._tw(sub, fb)) + 50); h = 125
        im, p = s._canvas(w, h); d = ImageDraw.Draw(im)
        d.rounded_rectangle((p, p, p + w, p + h), radius=24, fill=DARK + (232,))
        ic = s.icon.copy(); side = min(ic.size); ic = ic.crop(((ic.width - side) // 2, (ic.height - side) // 2,
                                                               (ic.width + side) // 2, (ic.height + side) // 2)).resize((92, 92), Image.LANCZOS)
        m = Image.new("L", (92, 92), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 91, 91), radius=20, fill=255)
        im.paste(ic, (p + 22, p + 17), m)
        d.text((p + 138, p + 48), "Remembr", font=fa, fill=WHITE, anchor="lm")
        d.text((p + 140, p + 96), sub, font=fb, fill=GOLD, anchor="lm")
        return Ev(s._shadow(im, blur=12, alpha=0.4, dy=6))

    def arrow(s, a=(0, 0), b=(240, 130), bend=(150, -10)):
        """Gold hand-drawn arrow with a dark rim, from a to b (box-local coordinates)."""
        w, h = int(max(a[0], b[0], bend[0]) + 80), int(max(a[1], b[1]) + 80)
        im = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = 40
        q = lambda u: ((1 - u) ** 2 * a[0] + 2 * (1 - u) * u * bend[0] + u * u * b[0] + o,
                       (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * bend[1] + u * u * b[1] + o)
        pts = [q(i / 50) for i in range(51)]
        ang = math.atan2(pts[-1][1] - pts[-4][1], pts[-1][0] - pts[-4][0]); tip = pts[-1]
        head = [(tip[0] + 10 * math.cos(ang), tip[1] + 10 * math.sin(ang)),
                (tip[0] - 52 * math.cos(ang - 0.55), tip[1] - 52 * math.sin(ang - 0.55)),
                (tip[0] - 52 * math.cos(ang + 0.55), tip[1] - 52 * math.sin(ang + 0.55))]
        for col, wd in ((DARK, 22), (GOLD, 12)):
            d.line(pts, fill=col, width=wd, joint="curve")
            for hp in head[1:]: d.line([head[0], hp], fill=col, width=wd)
        return Ev(im)

    def comment_card(s, title="Primer comentario", page="Remembr Estilo", links=LINKS, w=762):
        """White first-comment sheet with both store links boxed in gold."""
        fb, fm, fl = s.font("bold", 38), s.font("med", 32), s.font("med", 33)
        h = 445; im, p = s._canvas(w, h); d = ImageDraw.Draw(im)
        d.rounded_rectangle((p, p, p + w, p + h), radius=34, fill=WHITE)
        d.rounded_rectangle((p + w / 2 - 35, p + 14, p + w / 2 + 35, p + 22), radius=4, fill=(190, 186, 182))
        d.text((p + 36, p + 66), title, font=fb, fill=INK, anchor="lm")
        d.text((p + w - 40, p + 66), page, font=fm, fill=GREY, anchor="rm")
        d.line((p + 32, p + 98, p + w - 32, p + 98), fill=(226, 222, 216), width=2)
        y = p + 136
        for lab, url in links:
            d.polygon([(p + 44, y - 12), (p + 64, y), (p + 44, y + 12)], fill=GOLD)
            d.text((p + 80, y), lab, font=fm, fill=INK, anchor="lm")
            d.rounded_rectangle((p + 8, y + 26, p + w - 12, y + 126), radius=16, outline=(222, 176, 52), width=4,
                                fill=(255, 251, 238))
            d.multiline_text((p + 36, y + 76), url, font=fl, fill=LINK, anchor="lm", spacing=8)
            y += 180
        return Ev(s._shadow(im, blur=16, alpha=0.35, dy=8))

    # ---------- burn ----------
    @staticmethod
    def _state(evs, t):
        st = []
        for e in evs:
            if not (e.t0 <= t < e.t1): continue
            u = min(1.0, (t - e.t0) / 0.18) if e.pop else 1.0
            k = 1 - (1 - u) ** 3
            st.append((e, round(0.9 + 0.1 * k, 3), round(min(k, min(1.0, (e.t1 - t) / 0.10)), 3)))
        return st

    @staticmethod
    def _frame(st):
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for e, sc, al in st:
            im = e.img
            if sc < 0.999: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BILINEAR)
            if al < 0.999: im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * al)))
            fr.alpha_composite(im, (int(e.cx - im.width / 2), int(e.cy - im.height / 2)))
        return fr

    def still(s, evs, bg, t, out):
        """Preview one moment over a background frame (PNG/JPG)."""
        b = Image.open(bg).convert("RGBA").resize((W, H)); b.alpha_composite(s._frame(s._state(evs, t))); b.convert("RGB").save(out)

    def render(s, clean, evs, out, fps=24, crf=18):
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clean],
                                   capture_output=True, text=True).stdout)
        n = int(round(dur * fps))
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-i", clean, "-f", "rawvideo", "-pix_fmt", "rgba",
                              "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-filter_complex",
                              "[0:v][1:v]overlay=0:0:format=auto:shortest=1,format=yuv420p[v]", "-map", "[v]", "-map", "0:a",
                              "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-profile:v", "high",
                              "-c:a", "copy", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        last_key, last = None, None
        for i in range(n):
            st = s._state(evs, i / fps); key = tuple((id(e), sc, al) for e, sc, al in st)
            if key != last_key: last, last_key = s._frame(st).tobytes(), key
            p.stdin.write(last)
        p.stdin.close(); assert p.wait() == 0
