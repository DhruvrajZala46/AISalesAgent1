# 4 Elegance Tips Every Classy Woman Should Know: status (2 Dec 2026)

**Stage:** v1 of the full video is built and waiting for the user's review ("ship it, or change it?").

## What was built
- **Script:** `03-SCRIPT.md` v2, approved by the user.
- **Voice:** Kokoro af_heart at speed 0.86 (the user asked for Kokoro, not ElevenLabs). Length 8:06.
  - Sentences are joined with the channel's measured pauses (see `01-EDIT-DNA.md`).
  - Whisper transcript vs. script: no wrong words, only spelling differences ("10" for ten, "to" for too/two, "buy" for bye).
- **Music:** Scott Buckley, "Midvinter" then "A Kind Of Hope", both CC BY 4.0.
  - They are the closest of 41 tracks to the channel's own bed.
  - 19.2 dB under the voice, no ducking.
  - **No sound effects:** none were found on the 4 reference videos.
- **Footage:** 102 clips from 102 Instagram posts, found through Pinterest. Each clip is used **once** (the edit asserts it).
  - Each clip was matched to its script line.
- **Checks on every clip:**
  - AI-watermark scan (4 AI clips rejected);
  - 24 fps / exact-length check (7 rejected);
  - width of at least 700 px (14 rejected);
  - a look sheet per clip;
  - a sheet of every used window at 0.5 s;
  - OCR of every used window.
  - OCR caught small text the eye missed: Dior, Prada, Jovoy, a book cover, Portuguese captions, a "Sora" mark. All of those windows were swapped or trimmed.
- **Layouts and motion:** the ones measured on the channel's own videos:
  - single, pair and thirds panels;
  - quote split and quote alone;
  - white script number cards;
  - a title over a clip;
  - the user's logo in the corner;
  - a black logo outro.
  - The video moves from 0:00 (no black intro).

## Files
- `01-EDIT-DNA.md`: the measurements (visuals, cuts, music, sound effects, voice).
- `PACKAGE.md`: title, description with chapters, tags, pinned comment.
- `ASSET-REGISTER.csv`: one row per clip use, with the original post. Every row is "NOT GRANTED - request pending".
- `project/`: the edit (`edit.py`, `lib.py`), mix, voice assembly, checking tools, the searches.
- Media (clips, audio, renders) stay in the work folder and are never committed.

## Open
- The user's review of v1.
- Thumbnails (not started).
- Creator permissions, before publishing.
