# 5 Secret Ways Rich People Do Christmas: status (5 Dec 2026)

**Stage:** v2 of the full video and the 3 thumbnails are built and waiting for the user's review ("ship it, or change
it?"). v2 is v1 with one clip replaced: onegift36 looked AI (see Render QC).

## What was built
- **Script:** `03-SCRIPT.md`, the version the user approved ("ship it... ae script mujhe pasand aaya").
- **Voice:** Kokoro af_heart at speed 0.90, with the channel's measured pauses (`01-EDIT-DNA.md`).
  - 148 words a minute, inside the channel's own 146-159 for its top videos.
  - The video runs 6:11, with speech ending at 6:02.
  - Hard words checked with Whisper: "aperitif", "canapés" and "twenty-sixth" are said right; "aperitivo" was set to the
    Italian "a-pe-ri-TEE-vo".
- **Music:** a new bed, because the user said the last one was not good.
  - "Shades of Spring" plays to the Number three card, then crossfades into "Bossa Antigua". Both are by Kevin MacLeod,
    under CC BY 4.0.
  - How they were chosen: they were the two closest matches to the channel's own café-jazz bed among 362 openly
    licensed jazz and lounge tracks. The top 20 were split into stems and measured against the channel's own music
    (`01-EDIT-DNA.md`).
  - Mix: 19.2 dB under the voice, with no ducking.
- **No sound effects.** The user said the last video had too many, and none of the 8 reference videos has any.
- **Footage:** 111 clips from 111 posts by 109 creators. All are real social video from Pinterest and Instagram;
  none comes from a free stock site.
  - 50 link to an Instagram post. 60 were uploaded to Pinterest by the creator. 1 was reposted on Pinterest with the
    creator named, and it is credited to that creator.
  - **Each clip is used once** in this video. The edit asserts it, and a frame match of every used window found no two
    clips showing the same footage.
  - **No clip from an earlier video.** Every used window was frame-matched against all 8,341 frames used in the last six
    videos (elegance tips, habits I quit, GTA 6 men, winter colors, look expensive 2027, never wear).
    - Seven clips matched footage from earlier videos and were replaced.
    - Three of the first replacements were rejected and replaced again: one was itself a repeat, one was AI-made
      (#AIStorytelling) and one was a brand ad.
  - **Each clip was chosen for its own script line.** `02-VISUAL-BRIEF.md` lists every line with what is on screen.
    For example:
    - "sparkling water with a sprig of rosemary": sparkling water with cranberries and a sprig of rosemary;
    - "cheese on crackers, a bowl of olives, a plate of clementines": each one in its own panel, appearing on its word;
    - "with a note written on the first page": a hand writing on the first blank page of an open book;
    - "a few pine branches in a vase by your bed": pine branches in a white vase;
    - "leave their phones in a basket by the door": a woman hanging a wicker basket by the door;
    - "You give so much at Christmas": hands finishing a ribboned gift by the tree, then holding it out.
- **Layouts and motion:** the channel's own:
  - full-screen and single clips;
  - pairs and thirds on the moving caramel;
  - rounded framed clips and four-panel rows on cream;
  - cream sentence cards;
  - caramel quotes;
  - the white script number cards.
- **Ending:** a calm window shot, then the white card with the user's logo as a round badge. The logo is only resized,
  never recoloured or redrawn.

## Checks
- **Sourcing:**
  - 164 Pinterest searches, which returned 8,057 pins (4,576 of them videos), plus Instagram searches.
  - 497 clips downloaded.
  - Every candidate's frames were viewed before use.
- **Uploaders:** every pin's uploader was checked for signs of a repost: a "By @..." credit, or a facts, tips or
  listings page.
  - Two reposted clips were replaced: a gift-wrap clip from an "interesting facts" page, and a gift-wrap clip from a
    tips page that showed another business's card.
  - One repost names its creator, so it is credited to that creator (@deckyourhomedecor).
  - The two new clips were confirmed on Instagram as the creators' own reels: the same length, and not a paid
    partnership.
- **Used windows:** all 111 were checked frame by frame and OCR-scanned as each panel crops them.
  - **What OCR still reads:** only text that is part of the scene. That means:
    - an advent calendar, a wall calendar, invitation cards and a gift tag ("Natale");
    - a book spine ("Carley Summers"), embroidered initials on a pajama collar ("BG"), a shop sign ("FLOWERS");
    - a London bus number, a phone clock and handwriting.
  - No captions, watermarks, brand logos, alcohol bottles, mini skirts or AI footage.
- **Render QC:** see below.

## Render QC
`5-Secret-Ways-Rich-People-Do-Christmas_v2.mp4`, 1920x1080, 30 fps, 269 MB, shared at https://gofile.io/d/IsIg3JO4
(v1, with the AI clip, was https://gofile.io/d/AvHaB9Pz; don't use it)
- Length 6:11.4.
- Loudness -14.2 LUFS, true peak -1.3 dB.
- No black frames, no freezes over 4 s, no silences over 1.5 s.
- **Eye check of the final file:**
  - a contact sheet with a frame every 6 s;
  - every swapped scene;
  - the joins between rendered pieces.
- **v2: the AI clip replaced.**
  - onegift36 (3:15.13-3:19.57, the middle panel for "It feels personal, intentional...") looked AI: 24 fps, shots of
    exactly 10.0 s, a ribbon that changes shape. It is now ribbontie43, a real reel by @mama_mila_au (`THUMBNAIL.md`,
    last section).
  - Only frames 5572-8358 (3:05.7-4:38.6) were rendered again; the rest of v1 was reused as it was.
  - v2 against v1, frame by frame: only 3:15.13-3:19.57 changed. Elsewhere in the new piece the difference is
    invisible (mean squared error under 3, from the encoder restarting at each piece).
  - The same length (11,142 frames, 6:11.4) and loudness (-14.2 LUFS, true peak -1.3 dB). The new scene and the joins
    were viewed by eye.
  - The repeat database now also holds ribbontie43; onegift36 stays in it, so the AI clip can't come back.
- **Fixed in this check:** the last dissolve, from the window shot into the white logo card, dipped to gray for about
  0.2 s, because the clip stopped being drawn before the 0.8 s dissolve ended. The last shot is now slowed to 0.85x
  (it stays inside one shot) and drawn through the whole dissolve.

## Open
- **Creator permission:** none granted yet (every row of `ASSET-REGISTER.csv`). See `PACKAGE.md`, which also lists
  the 10 shop and brand accounts whose clips are kept.
- **Thumbnails:** version 2, matched to the channel's niche (the user said version 1 didn't match the video or the
  niche): OLD MONEY TRADITIONS, QUIET LUXURY, HIGH-CLASS HOLIDAYS, all real photos of Robin LaMonte (@robinlamonte),
  waiting for the user (`THUMBNAIL.md`).
