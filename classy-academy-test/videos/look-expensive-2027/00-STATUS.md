# Status: How to Actually Look Expensive in 2027 (1 Dec 2026)

## Done
- **Script:** `03-SCRIPT.md`, 1,313 words, trimmed from the user's 2,543-word script (option a, ~10 min).
  - Says "Welcome to The Classy Elegance".
  - No guide plug.
  - Unsourced "what stylists call" claims removed.
  - What was checked in the pasted plan: `00-REFERENCE-CHECK.md`.
- **Voice:** Kokoro af_heart at speed 0.86. A Whisper check matched the script word for word (98.2%).
- **Music:** Chopin Nocturnes Op. 55 No. 2 and Op. 72 No. 1 (Musopen, CC0), 12.5 dB under the voice. No sound
  effects.
- **Edit:** `project/edit_body.py`, 9:21.9.
- **Render v5:** 1920x1080, 30 fps, -14 LUFS. Every clip segment was checked for captions, logos, talking and resolution.
- **Thumbnails v2:** 3 options, see `PACKAGE.md`. T1 "Quietly Expensive / 2027 RULES" is the one recommended.
- **Asset register:** `ASSET-REGISTER.csv`, 107 clip uses from 79 creator posts, plus 1 post used only in the
  thumbnail. It is rebuilt from the edit by `project/register.py`.

## v4: what changed after the user's review (1 Dec 2026)
The review was pasted by the user. Every point was checked on the frames before anything was changed.

### Opening and logo
- **Opening:** the 2-second black logo intro was removed. The video now opens straight on the street walk; the
  voice starts at 0:00.3.
- **Corner logo:** the user's logo now sits without its black square. Only the black background was keyed out;
  the mark's shape and colour are untouched (`assets/user_logo_keyed.png`), with a faint soft shadow so it reads
  on bright footage. The outro card still uses the original file.

### AI clips found and removed (never use AI)
- **With the ✦ AI-video watermark:**
  - blazerbutton12: the "HORN" panel and the "CUFFS" panel.
  - goldhoops7: the "mini earrings" shot at 5:09.
- **No watermark, but AI** (24 fps, exact 10 or 15 s lengths, product-ad polish, a face that changes mid-clip):
  - ivorycamel48: 0:08.
  - ivorycamel0: the title, 3:36, 4:49, and the old T1 thumbnail.
  - crocbag38: 0:44 and the "LEATHER" panel.
  - brooch12: the vintage brooch shot.
  - watchwrist15: the "WATCH" panel.
- **The check:** every remaining clip passed `aiscan.py` (all ≤ 0.06), the fps/length check, and a face-consistency
  sheet.

### Talking-to-camera clips replaced
- over50walk33: the title and "coat you own".
- over50walk3: the 7:04 shot, and the 4:06 shot now ends before she talks.
- redjeans26: the "cherry & indigo" and "deep sweater" panels.

### Picture now matches the words
| Line | Now shown |
|---|---|
| "plum with charcoal" | plumgrey0: a burgundy sweater with grey trousers |
| "horn" | tortoise0: a trench with horn buttons |
| "have a tailor do it" | tailor45: a real tailor fitting |
| "cuffs" | tailor45: the tailor pinning a sleeve |
| "natural skin" | glowskin2 |
| "brushed brows" | browgel46: spoolie brushing, branded tube never shown |
| "mini earrings" | earring29 |
| "healthy, rested" | freshface24 |

### Off-brand moments removed
| Removed | Replaced with |
|---|---|
| The Loewe-logo basket bag (0:33) | the montage now stops before it |
| Wine at a bar (8:11) | cafe27: a calm pause at a café door |
| The mini skirt (8:31) | hookwalk36 |
| A grey mini skirt (8:43) | the long-coat part of the same clip (hookwalk33 from 12.9 s) |
| A dinner with glasses on the table, 10 fps (the goodbye, 9:06) | cafe39: calm, at a café in an ivory coat |

The same woman, hookwalk36, now opens and closes the video.

## v5 (1 Dec 2026, later): problems found while making the winter video
A frame-by-frame check of every clip segment found four more problems in v4. All are fixed.

| Time | Problem in v4 | Fix in v5 |
|---|---|---|
| 0:08 | the last fraction of a second showed the creator's split-screen effect | the shot now ends before it |
| 0:44 | 360p clip (over50walk36), soft when enlarged | tortoise3 coat close-up, 720p |
| 2:27 | 360p clip (tortoise36) | navycream39: a navy coat, 720p |
| 5:46 | 360p brooch clip (brooch6) | scarf23: a printed silk scarf being tied, 720p |
| 8:31 | a YSL-logo bag close-up and a split-screen effect | only the clean long-coat seconds (8.4-12.6 s) |
| T1 thumbnail | the left photo was from the 360p clip | tortoise3, 720p |

## Waiting on: creator permission (nothing has been granted yet)
- **The status:** every row in `ASSET-REGISTER.csv` says "NOT GRANTED - request pending". The video stays a private
  draft until each creator agrees.
- **The message to send:** `../old-fashioned-habits/07-PERMISSION-REQUESTS.md`. Change the video name to "How to
  Actually Look Expensive in 2027".
- **What to collect:** keep each "yes" as a screenshot and ask for the original file. Our copies are Pinterest's
  720x1280 versions.
- **Without permission:** a clip without permission is swapped before publishing.
- **On upload:** tick "Altered or synthetic content" (AI narration).
