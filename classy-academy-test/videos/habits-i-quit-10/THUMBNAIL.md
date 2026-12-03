# 10 Habits I Quit That Made Me More Elegant: thumbnails

Built with the `yt-package` skill (title and thumbnail are one unit).

The user asked for:
- the psychology of the TikTok cover the idea came from, @shethrivesdiary's "10 habits I quit that made me more elegant";
- Classy Academy's proven fonts and structure;
- every choice reasoned, nothing random.

## The three

| | T1 (recommended) | T2 | T3 |
|---|---|---|---|
| File | `T1_tiktok-look.jpg` | `T2_every-age.jpg` | `T3_do-less.jpg` |
| Words | Elegant Ladies / **Never Do This** / let these go | the same as T1 | Elegant Women / **Do Less** / here's what to quit |
| Left | lipstick at a candle-lit vanity mirror | the same as T1 | black top, chunky gold earring, looking away |
| Centre | black top, chunky gold earring, looking away | hat, gloves, pearls, side glance | a woman in her fifties putting on her earring in the mirror |
| Right | hat, gloves, pearls, glancing toward the centre | a woman in her fifties putting on her earring in the mirror | hat, gloves, pearls |
| What it tests | the TikTok look with the niche's strongest words | the same words: are the photos better with an older woman? | the video's own first line instead of "Never" |
| `title.py` (big words) | 98/100 | 98/100 | 98/100 |
| Mean brightness (0-255) | 96 | 104 | 109 |

**Upload all three to YouTube Studio's Test & compare.** YouTube keeps the one with the most watch time.
- T1 vs T2 tests the photos, since the words are the same.
- T1 vs T3 tests the words.

Files are in the work folder `hq10/thumb/out/`:
- the three thumbnails;
- `compare_with_references.jpg`: the TikTok, T1, Classy Academy's 1.2M thumbnail, T2 and T3 side by side;
- `feed_test_desktop.jpg` and `feed_test_phone_dark.jpg`.

## 1. Why the TikTok cover stopped millions of women

Every signal in the cover, what it does to the viewer, and where it is in T1:

| Signal in the cover | What it does | In T1 |
|---|---|---|
| **Warm, low light.** Brown shadows; the face is lit and the rest falls into the dark. | In a bright, busy feed, a dark warm tile is a pattern break. It also reads as evening, private, intimate. | The grade lights each face and lets the background fall into warm brown shadow. |
| **Black dress + chunky gold earrings.** | The quickest code for "quiet luxury": no logo, nothing loud. | All three women wear black. Gold earrings, gold bangles, pearls. |
| **She looks away from the camera.** | She is not performing for you, which is exactly what the video teaches (habit 2, "I stopped needing validation"). The viewer is let into a private moment and wants to be her. | The centre and right women look away and toward each other. The left woman looks into her own mirror. |
| **Hand at her face + a compact mirror.** | A feminine ritual: self-care, poise, a moment just for herself. | A lipstick at the mirror; a gloved hand at a hat brim; fingers in the hair. Hand-to-face is also in all four Classy Academy thumbnails the user sent. |
| **Few words, a confession** ("habits I quit"). | Subtraction is a curiosity gap: what did she stop doing? | Big words "Never Do This": what do elegant ladies never do? |
| **One beautiful, put-together woman.** | Aspiration. | Three of them, as Classy Academy does: "this is what elegant women look like". |

**Not copied:**
- **The TikTok photo itself.** It belongs to someone else.
- **Its low neckline.** That is off-brand for "calm, kind, timeless elegance" (the channel rule: no revealing outfits).

## 2. Classy Academy's structure

**What was kept,** measured from their thumbnails at 1280x720:
- **Panels:** three portrait panels with a wider centre: 0-404, 404-866 and 866-1280.
- **Dividers:** 2 px warm-white lines with a soft glow.
- **Text, three lines, centered:**
  - **Top line:** Cinzel (their font). Cinzel sets lowercase as small capitals, as in their "ELEGANT LADIES".
  - **Big words:** Poppins Bold (their font), Title Case, white, about 98 px capital height.
  - **Small line:** Cinzel, about 26 px.
- **Shadow:** a soft dark shadow under the white text.

**What was changed, and why:**
- **No asterisks, no logo, no red underline.** The user rejected all three on the Look Expensive thumbnails: "looks AI/copy-paste, cluttered" (`workflow/LEARNINGS.md`).
- **A soft dark gradient behind the text.** It was approved on those thumbnails.
- **The text sits lower, at y 400-640** (Classy Academy's sits at about 200-525).
  - Our photos are frames from vertical phone videos, where faces sit about a third of the way down.
  - At Classy Academy's height, the text would cover the faces.
  - Lower, every face stays clear (our rule: every face above the text). It also puts the words across the chest, exactly where the TikTok put its text.

## 3. The words

**The pattern that wins in this niche.** Every title in the research set: 4,131 videos from 22 elegance channels (`thumbres/thumbstats.json`).
- **Multiple** = the video's views ÷ its channel's median.
- **Share passing 1M** = the share of videos with 1M+ views.

| Title pattern | Videos | Median multiple | Share passing 1M |
|---|---|---|---|
| "Elegant ladies / women / people never..." | 69 | 1.72x | **17.4%** |
| All other titles | 4,062 | 1.34x | 2.2% |
| "habits" | 143 | 1.76x | 2.1% |
| "stop" / "quit" | 141 | 1.92x | 0.0% |
| "less" | 17 | 1.98x | 0.0% |
| "explain" | 9 | 0.96x | 0.0% |

- **"Never" has the most million-view hits in the niche.**
  - "10 Things Elegant Ladies NEVER Wear!" (Anna Bey) 8.7M, 32x;
  - "10 Things Elegant Ladies NEVER Do!" 1.6M;
  - "...NEVER Do At Home" 1.5M;
  - Classy Academy's "8 Things Elegant Ladies Never Wear" 1.2M (10.6x, their #1) and "Never Do In Public" (5.3x).
- **It also fits the video.** The script's opening idea: elegance "has very little to do with what she's wearing and everything to do with what she knows not to do".
- **Why "Elegant Ladies":**
  - It is the exact wording of those winners.
  - It brings back "Elegant", which the mobile feed cuts from our title: "10 Habits I Quit That Made Me More...". `title.py` flags this as a repeat of the title. The repeat is on purpose.
- **Why "Never Do This" as the big words:**
  - three words, the skill's limit;
  - none of them is in the title;
  - it scores 98/100.
- **The small line, "let these go":** the script's own words ("once you let them go", "let it go this week"). It is the calm, kind voice of the channel, and it says "quit" without repeating it.
- **T3's "Do Less":**
  - It is the video's first line: "the most elegant women often aren't doing more than everyone else? They're doing less."
  - So the thumbnail, the title and the first five seconds make one promise.
  - It is also the biggest, clearest word at phone size.
  - The evidence behind it is thinner (17 titles), so it is the challenger, not the pick.
- **Dropped: "Elegant Women / Never Explain / never complain".** A clever nod to the old motto, but "explain" titles have the weakest record (0.96x, 9 videos).

## 4. The photos: how they were chosen

**Rule:** only frames from clips already in the video.
- The thumbnail then shows women the viewer will really see.
- Every creator is already in the credit list.
- No AI, no stock site.

**The search:**
1. **All 375 clips that passed vetting:** watermark scan, no 24 fps, no exact 5/6/8/10/15 s lengths, account read, width of at least 700.
2. **233 of them have a face.** Every 6th frame was scanned with the YuNet face finder (`project/thumb/mine2.py`). For each clip, it kept the sharpest frames with the biggest face, skipping any second where OCR had found text.
3. **One sheet per clip,** with a head-and-shoulders crop of its best frame (`sheet_all.py`). Every clip used in the video was looked at again, two frames each.
4. **A shortlist of 18,** looked at full size and at several seconds each (`look.py`), against the TikTok's signals: black or cream clothes, gold, hand at the face, gaze away, warm light.
5. **The final four,** checked once more:
   - face sharpness at panel size;
   - OCR of the exact frame (clean);
   - OCR of the finished thumbnails (only our words);
   - every face at 2x for logos, labels and artifacts.

| Panel | Creator | Why this frame |
|---|---|---|
| Lipstick at the vanity | @pontevecchioge, 1.0 s | The TikTok's mirror ritual and its candle-lit warmth: an antique mirror, perfume bottles, a black robe, a hand at her lips. Their brand text appears only from 8.5 s; this frame has none. The bottles show no readable label. |
| Black top, gold earring | @sophiiaisabella, 12.8 s | The TikTok's twin: dark hair, black, a chunky gold earring, glossy lips, chin up, looking away. The perfume bottle she holds just before (a readable label at 11.2 s) is out of this frame. |
| Hat, gloves, pearls | @nn07gonzalez, 8.9 s | The strongest elegance shape at feed size (the hat). A gloved hand at the brim and a side glance. It is the sharpest of eight frames between 8.9 and 10.4 s (face sharpness 349; the others 238-346). Her eyes close at 9.2 s, and by 10.4 s she looks straight at the camera. Before 8.6 s a designer bag shows its logo. |
| Fifties, earring in the mirror | @sabrinaluzph, 1.9 s | The same ritual as the TikTok, for our older viewers. The channel promises "at any age", and older viewers asked for this more than any other change (see `elegance-tips-4/THUMBNAIL.md`). Pearls, a black blazer, a calm, knowing look. |

**Rejected, and why:**
- **@AnacksunamunP** (black suit, perfect profile): designer logos on the sunglasses.
- **The rest of the hat clip:** the designer quilted bag shows its logo.
- **@jessyhartel1's café pose:** a soda brand bottle in the frame. She was also the face of the last video's thumbnail.
- **addjewel11** (putting on a gold earring): a magenta dress, off the black-and-gold palette.
- **Brand reels with strong faces** (Fenty Beauty, Lola Cruz, Valnay, GLOWiD): not creators, and they are not in the video.
- **windowthink11** (golden-hour profile): looks AI-generated on a close view. See "One flag on the video" below.

## 5. Design details

- **Crop:** each panel is scaled from the face box so the face is 140-200 px tall. Its center goes where the panel's composition needs it.
  - The two side women look inward, toward the centre and the words.
  - Scaling uses Lanczos only. Nothing is upscaled more than the source allows, and there is no AI upscaling.
- **Grade** (`grade()` in `make.py`):
  - a soft pool of light on each face, with the surroundings 33% darker;
  - warm amber in the shadows;
  - a slight warm shift (R ×1.03, B ×0.93), 6% less saturation and a gentle S-curve.
  - It gives the TikTok's low light without hiding a face.
- **Brightness:**
  - The niche's thumbnails darker than 95 (0-255) have the lowest median multiple, 0.94x, against 1.13x at 95-115.
  - So all three were lifted to 96-109. They stay moody, but no longer dark.
- **Text legibility:**
  - a soft warm-black gradient (blur 60) behind the text block;
  - a two-layer shadow (wide 16 px and tight 4 px);
  - the small line sits clear of the descenders of the big words.
- **Finish:**
  - a light edge vignette;
  - film grain at 2.2/255. It is invisible at feed size and takes away the flat digital look.
  - no logo.

## 6. Feed test

Our three were placed among nine of the niche's biggest real thumbnails:
- Anna Bey (8.7M);
- Jillz Guerin (2.8M);
- Woman of Elegance;
- Mademoiselle Spends;
- Classy Academy's own two best.

Two sizes were tested: YouTube's desktop grid (320x180) and the phone search list (168x94), each in light and dark mode.

- **Ours are the only warm, dark tiles of black-clad women in the set.** Every competitor is bright, pink, red, blue or white. The tile that looks different is the one the eye stops on (the same finding as the elegance-tips research).
- **The big words stay readable at 168x94.** "Do Less" reads biggest; "Never Do This" is fully readable.
- **The hat shape is recognizable even at phone size.**

## Photo sources

All four are frames from clips already in the video and in `ASSET-REGISTER.csv`, with the same permission still needed.

| Creator | Post | Frame | In the video |
|---|---|---|---|
| Ponte Vecchio (@pontevecchioge) | https://www.instagram.com/reel/DYMPzOktms1/ | 1.0 s | 2:07 |
| Sophia Isabella (@sophiiaisabella) | https://www.instagram.com/reel/DT7N6fhjdHJ/ | 12.8 s | 2:13 |
| Nurys Gonzalez (@nn07gonzalez) | https://www.instagram.com/reel/CwYCcs2MvLq/ | 8.9 s | 0:00 |
| Sabrina Luz (@sabrinaluzph) | https://www.instagram.com/p/DLk8acGSnsT/ | 1.9 s | 5:06 |

All four handles are already in the description's credit list. When you send the permission requests, mention the thumbnail too.

## One flag on the video

While checking faces for the thumbnail, **windowthink11** looked AI-generated:
- **Where:** @racheldpauley, https://www.instagram.com/reel/DZ3HmOPk8Rq/, in the video at 0:31-0:37, the "ten habits" line.
- **Why it looks AI:**
  - flawless golden-hour light;
  - airbrushed skin with drawn-looking wrinkles;
  - one 10.9 s post that cuts from a back view to a face close-up, which AI multi-shot tools do.
- **Why the checks missed it:** it passed every automatic check (30 fps, 10.93 s, no watermark).

Ten other lifestyle clips in the video were checked the same way and look like real footage. Replace windowthink11 in v2 of the video, with the user's review changes.

## Code

`project/thumb/`:
- `make.py`: builds the three;
- `feed.py`: the feed test;
- `mine.py` and `mine2.py`: face mining;
- `sheet_all.py`, `cands.py` and `look.py`: review sheets.

Run them from the work folder `hq10/`.
