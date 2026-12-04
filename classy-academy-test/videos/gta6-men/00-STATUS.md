# Elegant Women Don't Date Men Who Play GTA 6: status (4 Dec 2026)

**Stage:** v1 of the full video and three title + thumbnail pairs are built and waiting for the user's review ("ship it, or change it?").

## What was built
- **Script:** `03-SCRIPT.md` v3, the version the user chose as final.
- **Voice:** Kokoro af_heart at speed 0.86, with the channel's measured pauses (`01-EDIT-DNA.md`).
  - Length 5:40, inside the user's 5 to 6 minute ask.
- **Music:** "Our Open Sky", crossfading at the Number five card into "First Flowers in the Sun". Both are by Ignacio
  Tapia Carmagnani, under CC BY 4.0.
  - Why: the user did not like the last video's music. These were the two closest matches to the channel's own café-jazz
    bed among 214 openly licensed jazz and lounge tracks, as `01-EDIT-DNA.md` explains.
  - Mix: 19.2 dB under the voice, with no ducking.
- **No sound effects.** The user said the last video had too many. A check of all 8 reference videos at every cut found
  none.
- **Footage:** 83 clips from 83 posts by 82 creators, all from Pinterest. 11 link to an Instagram post; the other 72
  were uploaded to Pinterest by the creator.
  - None comes from a free stock site.
  - **Every clip is used once**, which the edit asserts.
  - **No two clips are the same footage.** A perceptual-hash check of every used window found no near-duplicates.
  - **Each clip was chosen for its own script line.** `02-VISUAL-BRIEF.md` lists every line with what is on screen.
    For example:
    - "his mother": a son holding his mother's hands;
    - "even the waitress": a waitress setting tables;
    - "Not by judging, but by listening": a woman listening across a café table;
    - "How he sleeps": a man waking and stretching at sunrise;
    - "builds": a man building shelves;
    - "Comment the number": a hand writing in a notebook.
  - Where no clean clip fit, the line is shown as a caramel quote card in the channel's style. That applies to "Is there
    respect in his voice, or a little joke at their expense?" and to "What you watch shapes you just as much". Every
    "woman watching TV" clip found had a streaming logo on the screen or was AI-made.
- **Layouts and motion:** the channel's own:
  - single, pair and thirds panels on the moving caramel;
  - rounded inset + quote;
  - white split quotes;
  - caramel quote cards;
  - the white script number cards;
  - a title over a clip.
- **Ending:** a calm woman-by-the-window shot, then a white card with the user's logo as a round badge. The logo is
  only resized, never recoloured or redrawn. 7 of the 8 reference videos end on a white card.

## Checks
- **Sourcing:**
  - 113 Pinterest searches; 2,695 video pins pre-checked from their playlists.
  - 314 clips downloaded. 19 of those failed the automatic checks: 24 fps, AI watermark, AI-like length, width, or a
    brand account.
- **Eye check:** every candidate's frames were viewed (`eye2_verdicts.txt` in the work folder).
  - In this pass alone, more than 80 clips were rejected.
  - Reasons included: captions, AI looks (a Veo watermark), streaming and tourism ads, a horror short, wine, kisses,
    a mini dress, a crop top, and an Apple logo on a laptop.
- **Used windows:** every one of the 83 windows was checked frame by frame. It was also OCR-scanned at 1.33 frames
  per second, as each panel crops it. Fixes from that check:
  - A photographer's credit and a sports-bag logo were cropped out of the frame (couplelook7, gymman43).
  - Two windows were cut short to end before a kiss or a transition (flowersman28, manpurpose41).
  - Clips with a creator watermark (hug26) or a shop name on a shirt (woodwork43) were replaced.
- **What OCR still reads:** only text that is part of the scene. That means book spines, a game on a TV, door numbers,
  a café sign and handwriting.
- **Render QC** (`gta6_v1.mp4`, 1920x1080, 30 fps, 185 MB):
  - Length 5:39.8.
  - Loudness -14.1 LUFS, true peak -1.4 dB.
  - No black frames, no freezes over 4 s, no silences over 1.5 s.
  - A contact sheet of the final file (a frame every 6 s) matches the preview.

## Open
- **Creator permission:** none granted yet (every row of `ASSET-REGISTER.csv`). See `PACKAGE.md`.
- **Title + thumbnail:** three pairs built for Test & compare, waiting for the user's review (`THUMBNAIL.md`, `PACKAGE.md`).
  - "Elegant Women Don't Date Men Who Play GTA 6" / GTA 6 Men; "7 Things Elegant Women Notice In A Man" / His Habits;
    "7 Signs He's Worth Your Time" / His Mother.
  - The three photos are new creators, not in the video: rows T01-T03 of `ASSET-REGISTER.csv`, added to the description's credits.
