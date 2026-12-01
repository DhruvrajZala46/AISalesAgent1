# Status: 8 Winter Color Combos That Instantly Make You Look Expensive (1 Dec 2026)

## Done
- **Script:** `03-SCRIPT.md`, 1,526 words, trimmed from the user's 1,898-word script for a ~10-11 min video.
  - Says "Welcome to The Classy Elegance".
  - No stylist-guide plug, and no Kate Middleton line.
- **Voice:** Kokoro af_heart at speed 0.86. "Taupe" is respelled so it is said "tohp"; Whisper confirms all 5 uses.
- **Music:** Chopin Nocturnes Op. 55 No. 2, Op. 72 No. 1 and Op. 62 No. 2 (Musopen, CC0), 12.5 dB under the voice.
  No sound effects.
- **Edit:** `project/edit_body.py`, 72 scenes, 10:52.7.
  - It opens moving at 0:00, with no black card.
  - Every vertical clip sits in a rounded frame on the caramel backdrop, or in a full-bleed 3-panel grid. There are
    no blurred side bars.
  - Each combo has:
    - a white number card;
    - a "wrong vs right" colour-pair board (icy white vs creamy ivory, plum + black vs plum + charcoal, fire red +
      black vs cranberry + taupe) or a side-by-side comparison;
    - a 3-panel lookbook with a colour-dot recipe;
    - a quote screen.
  - Two more boards: the 60-30-10 rule, and warm vs cool undertones.
  - The user's logo sits in the corner with its black background removed, plus the outro card.
- **Thumbnails:** 3 options, see `PACKAGE.md`. Real frames only, faces above the text, no logo, no asterisks.
- **Package:** `PACKAGE.md` holds the title, description with chapters, 15 tags and the pinned comment.
- **Asset register:** `ASSET-REGISTER.csv`, built by `project/register.py`: 135 clip uses from 36 Instagram creator
  posts, all "NOT GRANTED - request pending".

## How the footage was checked (the user's rule: no AI clips or visuals)
1. **Sources:** only Pinterest video pins whose source is an Instagram reel. Queries in `project/searches*.txt`.
2. **Watermark scan:** `aiscan.py` on every downloaded clip. Three were flagged (ivoryscarf29, goldhoops1, hoops7);
   none is used.
3. **Frame rate and length:** clips at 24 fps or with an exact 5, 8, 10 or 15 s length were rejected (12 clips).
4. **Face sheets:** six face crops per clip (`project/faces.py`). A face that changes means AI.
5. **Brand accounts:** four full-size frames of every brand or store reel. Two were removed:
   - camelblackturtle19: an 8 s brand reel, empty street, a bag that changes shape;
   - goldhoops35: a 5 s jewelry-brand close-up, 576 px wide.
6. **Captions, logos and talking:** every used segment was checked at 0.5 s steps (`project/dense.py`). Clean
   windows are fixed in `WIN` in `edit_body.py`, and the edit refuses an in-point outside them. This removed:
   - three creator captions;
   - a YSL bag close-up and two split-screen effects;
   - an H&M haul with brand captions;
   - every talking-to-camera stretch.
7. **Resolution:** every clip used is 720x1280.

## Waiting on: creator permission (nothing has been granted yet)
- **The status:** every row in `ASSET-REGISTER.csv` says "NOT GRANTED - request pending". The video stays a private
  draft until each creator agrees.
- **The message to send:** `../old-fashioned-habits/07-PERMISSION-REQUESTS.md`. Change the video name.
- **What to collect:** keep each "yes" as a screenshot and ask for the original file (ours are Pinterest's 720p
  copies).
- **On upload:** tick "Altered or synthetic content" (AI narration).
