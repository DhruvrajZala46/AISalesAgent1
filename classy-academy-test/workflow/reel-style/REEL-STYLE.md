# Remembr reel style (the house style for every Flow-clip reel)

The user's standing rule (27 Dec 2026): every reel made from her Google Flow clips is edited in
this style, copied from her reference reel ("Tengo 58 años…", 20 s, 1080×1920). The code that
draws it is `reelkit.py` in this folder. Media (fonts, icon, clips) is never committed: the kit
downloads the fonts from fontsource and the app icon from the Remembr App Store listing
(id 6774731298) into a cache folder, or takes the icon file the user sends.

## The look

| Element | How it looks | When |
|---|---|---|
| Caption | DM Sans Bold ~82 px, no box, soft dark shadow. Line 1 = setup in **white**, line 2 = payoff in **gold #FBD87E** ("Tengo / **58 años**", "pero el blanco / **con camel**"). Centred, middle of the frame (y ≈ 1150 on talking shots; top, y ≈ 300, on flat-lay or app shots). | Every spoken phrase, 1–2 lines |
| Remembr signature | White handwritten "Remembr" (Mrs Saint Delafield) with a swoosh, under the caption (y ≈ 1410). | Talking shots after the first 2 s, never under a pill or the CTA |
| Look pill | Cream #F8F3EA pill, burgundy #792E27 tag "Look n" in white, look name in ink. Pops in. | When a look or winning combination is shown |
| App badge | Dark #231916 card, app icon, "Remembr" white, "iPhone y Android" gold. | When Remembr is named, and in the CTA |
| Step cards | Dark card, gold number circle: **1 Toca Comentarios** + gold chat icon + gold arrow towards the comments button; then **2 Toca el enlace azul / de tu celular**. | The last line (link in profile / first comment) |
| First-comment card | White sheet "Primer comentario · Remembr Estilo", the App Store and Google Play links boxed in gold. | With step 2, to the end |
| App screens | The user's real app screenshots only, on a blurred background with a gold title on top ("1 foto · 10 prendas", "3 looks con mi ropa"). Never drawn or invented. | Only when she sends screenshots |

Motion: each overlay pops in (90 % → 100 % scale and fade in over 0.18 s) and fades out in 0.1 s.
Every shot gets a slow 3.5 % push-in. The last shot holds about 0.8 s after the final word so the
comment card can be read.

## The edit (same as before)

Clips in script order, trimmed to speech (cut about 0.1 s before the first word, about 0.25 s after
the last), each clip levelled to -20 LUFS, then the whole reel to -14 LUFS (TP -1.5), 1080×1920 at
24 fps, H.264 + AAC 192 k, +faststart. Check every clip's tail for Veo ghosting. Re-transcribe the
final audio and check every script line is there. Flag a missing or misspoken line; never fake one.
No music unless the user sends a track.

## How to use

```python
from reelkit import Kit, Ev
K = Kit("/path/to/cache")                 # or Kit(cache, icon="icon.jpg")
ev = [K.caption("Tengo", "58 años").at(0.0, 2.4, cy=1150),
      K.look(1, "Mañana casual").at(12.0, 13.5, cy=1400),
      K.step(1, "Toca Comentarios", chat=True).at(15.5, 17.0, cy=1160),
      K.comment_card().at(17.2, 20.0, cy=1320)]
K.render("clean.mp4", ev, "out.mp4")      # K.still(ev, "frame.png", t, "preview.jpg") for a check
```

First use: the restyled "combinaciones" reel (`classy-academy-test/videos/combinaciones/`), approved by the user on 27 Dec 2026 ("Style is perfect").
