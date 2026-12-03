# 10 Habits I Quit That Made Me More Elegant: status (3 Dec 2026)

**Stage:** v1 of the full video is built and waiting for the user's review ("ship it, or change it?").

## What was built
- **Script:** `03-SCRIPT.md` v1, the version the user chose as final.
- **Voice:** Kokoro af_heart at speed 0.86. The user asked for Kokoro, never ElevenLabs.
  - Length 9:17, inside the 8 to 10 minute target.
- **Music:** "Echoes Of Home" by Scott Buckley (CC BY 4.0).
  - Why this track: the user did not like the last video's bed. This is the closest openly licensed match to the
    channel's own piano/pad bed, out of 201 Scott Buckley and 17 Kevin MacLeod tracks. The comparison: CLAP similarity
    to the channel stem, then energy bands, note density and tempo. Track 70 bpm vs channel 68; 2.0 notes/s vs 2.1.
  - It plays twice, with a 3 s crossfade at 4:41 back into its own opening bars.
  - EQ: a darker tone, toward the channel's bed.
  - Level: 19.2 dB under the voice, no ducking (`project/mix.py`).
- **No sound effects.** The user said the last video had too many. The reference videos have none.
- **Footage:** 111 clips from 111 Instagram posts, all found through Pinterest pins whose source is an Instagram or TikTok post.
  - No free stock sites.
  - **Every clip is used once** (the edit asserts it).
  - **No two clips come from the same post** (`dedupe.py`, run on the final clip list).
  - Each clip was chosen for its own script line. For example:
    - "to dress": a woman slowly buttoning her coat;
    - "it stays": a woman in her fifties checking her outfit in the mirror;
    - "Bye, my loves": a woman closing her front door and walking away down a Paris street.
- **Layouts and motion:** the channel's own, as before:
  - caramel single, pair, thirds and five-panel layouts;
  - quote splits and quote cards;
  - white script number cards;
  - a title over a clip;
  - the logo in the corner;
  - a black logo outro, and no black intro.

## Checks
- **Sourcing:**
  - 166 searches; 588 clips downloaded and vetted.
  - 213 clips failed at least one automatic check. A clip can fail more than one, so the counts overlap:
    - 118 at 24 fps;
    - 108 at exact AI-like lengths (5, 6, 8, 10 or 15 s);
    - 16 with an AI watermark;
    - 24 from AI or prompt accounts;
    - 23 short brand reels;
    - 35 too narrow.
- **Text:** OCR of 328 clips, then of every used window, so no caption, logo or brand name stays on screen. The only text
  left is background signs (a café sign, a street number).
- **Final look:** every used window was checked again at a readable size before the render. Four windows were changed:
  - **"to dress":** a biker-rally slogan tee with bike shorts, replaced by the coat-buttoning clip;
  - **"it stays":** a try-on with a hand-held mic, replaced by the mirror clip;
  - **"Bye, my loves":** the last clip was a 6.6 s reel from an atelier account (the same post as a clip rejected for
    that reason), replaced by the Paris goodbye;
  - **"from within":** the skincare clip starts 0.4 s later, so the bottle's brand label is never seen.
- **Render QC** (`project/qc.py` and frame sheets of the final file):
  - 1920x1080, 30 fps, 9:16.8;
  - -14.1 LUFS, true peak -1.3 dB;
  - no silent gaps;
  - the only black or still frames are the logo outro.

## Files
- `03-SCRIPT.md`: the script (v1 final).
- `PACKAGE.md`: the title, the description with chapters and the full credit list, tags and the pinned comment.
- `ASSET-REGISTER.csv`: one row per clip use, with its original Instagram post. Every row is "NOT GRANTED - request pending".
- `project/`:
  - the edit (`edit.py`), renderer (`engine.py`, `scenes.py`, `lib.py`) and mix;
  - the checking tools;
  - every search list.
- Media (clips, audio, renders) stay in the work folder and are never committed.

## Thumbnails (3 Dec 2026)
- Three options, waiting for the user's review: T1 (recommended), T2, T3. `THUMBNAIL.md` gives the reasoning for every choice.
- **Structure:** Classy Academy's triptych and fonts (Cinzel, Poppins Bold), in the TikTok cover's warm low light.
- **Words:** T1 and T2 use the niche's strongest pattern ("Elegant Ladies Never...": 17.4% of such videos passed 1M,
  against 2.2% of all others). T3 uses the video's own first line ("Do Less").
- **Photos:** four frames from clips already in the video. All 375 vetted clips were searched for faces first.
- **Checks:**
  - OCR: clean;
  - logos: none;
  - every face: above the text;
  - brightness: 96-109;
  - feed test: done at 320x180 and 168x94.

## Open
- The user's review of v1 and of the thumbnails.
- **windowthink11 (0:31-0:37) looks AI-generated on a close view.**
  - What it shows: flawless golden-hour light, airbrushed skin, a back view that cuts to a close-up inside one 10.9 s post.
  - It passed every automatic check.
  - Replace it in v2.
- Creator permissions, before publishing. Include the 4 thumbnail creators.
