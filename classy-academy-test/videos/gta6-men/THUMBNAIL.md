# Elegant Women Don't Date Men Who Play GTA 6: thumbnails

Built with the `yt-package` skill (title and thumbnail are one unit).

The user asked for:
- the psychology of the TikTok the idea came from: "Elegant women don't date men who play GTA 6";
- Classy Academy's proven fonts and structure;
- the best real visuals, every choice reasoned, nothing random.

## The two

| | T1 (recommended) | T2 |
|---|---|---|
| File | `T1_blowout-hero.jpg` | `T2_redlip-hero.jpg` |
| Words | Elegant women don't date / **GTA 6 Men** / it's not about the game | the same as T1 |
| Left | brunette blowout, champagne satin, warm lamp-lit room (@micaelavaldez2) | 90s blowout, black top, gold hoops (@biancabrownmua) |
| Centre | 90s blowout, black top, gold hoops (@biancabrownmua) | red lips, pearl earrings, cream lace cardigan (@kalinkavs) |
| Right | red lips, pearl earrings, cream lace cardigan (@kalinkavs) | brunette blowout, champagne satin, lamp-lit room (@micaelavaldez2) |
| What it tests | the TikTok's twin in the centre | the same words: does the classic red-lip look win as the hero? |
| Mean brightness (0-255) | 105 | 104 |
| Warmth (red ÷ blue) | 1.50 | 1.51 |

**Upload both to YouTube Studio's Test & compare.** The words are the same, so the test isolates the hero photo.

Files are in the work folder `gtathumb/`:
- `out/T1_blowout-hero.jpg` and `out/T2_redlip-hero.jpg`;
- `qc/compare_refs.jpg`: the TikTok's first frame, T1, T2 and two Classy Academy thumbnails side by side;
- `qc/feed_desktop_light.jpg`, `feed_desktop_dark.jpg`, `feed_phone_light.jpg` and `feed_phone_dark.jpg`.

## 1. Why the TikTok stopped millions of women

Every signal in its first frame, what it does to the viewer, and where it is in T1:

| Signal in the first frame | What it does | In T1 |
|---|---|---|
| **One woman talking straight into the lens, mid-sentence.** | It feels like an older sister giving you advice, to you alone. Eye contact is the strongest stop signal a face has. | All three women look straight into the lens. |
| **A 90s brunette blowout and soft glam** (lashes, glossy nude lip). | The look the viewer wants for herself. She stops to look at the hair before she reads a word. | The centre woman is a 90s blowout brunette in soft glam. The left woman has a blowout too. |
| **A warm cream room:** a brass chandelier, lamp glow. | Home, safe, feminine. It is the opposite of a gaming den, so the picture already takes a side. | The left panel is a warm lamp-lit room with a round mirror light. The whole grade is warm cream (red ÷ blue 1.50; the TikTok measures 1.40). |
| **Beige top, cream knit, a diamond ring.** | Quiet luxury: no logo, nothing loud. | Champagne satin; black and gold hoops; a cream lace cardigan and pearls. |
| **The words: identity + rule + a hot, specific name.** "Elegant women" (who she is), "don't date" (a rule), "GTA 6" (the last thing you expect next to "elegant"). | The collision is the pattern break. It also takes the viewer's side on something many women live with: a man who disappears into a screen. And it opens a question: why GTA 6? | The same three parts: "Elegant women don't date" / "GTA 6 Men". |
| **The turn:** "This is not about video games." | A curiosity gap. It also stops the video reading as judgemental. | The small line: "it's not about the game". |

**Not copied:**
- **The TikTok frame itself.** It belongs to someone else.
- **Men or gameplay.** A man with a controller was tried and dropped:
  - the only usable clips showed GTA V gameplay (copyrighted game footage) and no face;
  - a gaming picture pulls gamers, not our viewers;
  - neither the TikTok nor any Classy Academy thumbnail shows a man.

## 2. Classy Academy's structure

**What was kept,** measured from their thumbnails at 1280x720:
- **Panels:** three portrait panels with a wider centre: 0-404, 404-866 and 866-1280.
- **Dividers:** 2 px warm-white lines with a soft glow.
- **Text, three lines, centred, white:**
  - **Top line:** Cinzel (their font), which sets lowercase as small capitals: "ELEGANT WOMEN DON'T DATE", 40 px capital height.
  - **Big words:** Poppins Bold (their font), Title Case, about 104 px capital height.
  - **Small line:** Cinzel, 27 px.
- **Shadow:** a soft dark shadow under the white text.
- **Three different women.** Their "this is what elegant women look like" promise. It covers more viewers than one face does.

**What was changed, and why:**
- **No asterisks, no logo, no red underline.** The user rejected all three before: "looks AI/copy-paste, cluttered" (`workflow/LEARNINGS.md`).
- **A soft warm-dark shade behind the text only** (blur 55). It was approved on earlier thumbnails. The rest stays bright and cream.
- **The text sits at y 334-561** (Classy Academy's sits at about 200-525).
  - Our photos are frames from vertical phone videos.
  - Lower, every face stays above the words (our rule). It also puts the words across the chest, where the TikTok put its text.

## 3. The words

**The pattern that wins in this niche.** Every title in the research set: 4,131 videos from 22 elegance channels (`thumbres/thumbstats.json`).
- **Multiple** = the video's views ÷ its channel's median.
- **Share passing 1M** = the share of videos with 1M+ views.

| Title pattern | Videos | Median multiple | Share passing 1M |
|---|---|---|---|
| "Elegant / classy women don't..." | 101 | 1.69x | **10.9%** |
| "don't" / "never" | 270 | 1.63x | 5.2% |
| Dating (date, men, boyfriend, husband...) | 191 | 1.57x | 3.1% |
| All titles | 4,131 | 1.35x | 2.5% |

Our title, "Elegant Women Don't Date Men Who Play GTA 6", combines the two strongest patterns. The thumbnail keeps both.

- **Why "GTA 6 Men" is the big line:**
  - **The mobile feed cuts the title** to "Elegant Women Don't Date Men Who Play...". The hook, "GTA 6", is exactly what gets lost. The big words carry it back.
  - `title.py` flags this as repeating the title. The repeat is on purpose, as on the habits thumbnail.
  - **"Men" makes it a dating video.** "GTA 6" alone could read as a gaming video and pull the wrong audience.
  - **Three words, with a number.** The skill's limit, and a number beats any adjective.
- **Why the top line is the rule:** the three lines read as one sentence: "Elegant women don't date GTA 6 men". That is the TikTok's sentence, shortened for feed size.
- **Why "it's not about the game":** the TikTok's own turn, and the script's line 2 ("this isn't really about video games"). The thumbnail, the title and the first ten seconds make one promise.
- **Trademark:** "GTA 6" is used only as words, to name the subject. No game art, logo or footage is in the thumbnail.

## 4. The photos: how they were chosen

**Rule:** real creator footage only, from Pinterest, Instagram or TikTok. No AI, no stock site, no brand accounts.

**The search:**
1. **12 Pinterest searches** built from the TikTok's signals: 90s blowout, soft glam brunette, chandelier room, cream outfit at home, talking to camera, pearls, rings, date-night look, elegant GRWM, old-money brunette, ivory knit (`gta6/thumb/searches.txt`).
2. **198 video pins passed the pre-check** (no 24 fps, no exact 5/6/8/10/15 s lengths, width, account read).
3. **29 were downloaded** and passed the AI-watermark scan (`aiscan.py`) and the vetting script.
4. **Face mining:** YuNet found the sharpest frames with the biggest face in each clip (`mine2.py`), joined with the faces already mined from the video's own clips.
5. **820 frames from 457 clips were ranked with CLIP** (ViT-L/14): the new search clips, this video's clips and the habits video's clips. The score is how close each portrait crop is to the TikTok's own frames, plus text prompts for its signals (`rank2.py`).
6. **The top frames were looked at by eye** as portrait sheets, then full size, at several seconds each.
7. **The final three were checked once more:**
   - every face at 2x for logos, labels and artefacts;
   - OCR of the exact frame (clean: no text);
   - OCR of the finished thumbnails (only our three lines);
   - the channel rules: no alcohol, no designer logos, no revealing outfits.

| Panel | Creator | Frame | Why this frame |
|---|---|---|---|
| 90s blowout, black top, gold hoops | @biancabrownmua | 10.8 s | The TikTok's twin: brunette 90s blowout, soft glam, direct gaze. Black and gold is the channel's quiet luxury. It is a makeup artist's own backstage reel (the stylists' hands appear in other frames), so it is real footage, not AI. |
| Blowout in a lamp-lit room | @micaelavaldez2 | 0.4 s | The TikTok's room: warm lamps, a round mirror light, cream walls. A soft smile, direct gaze, champagne satin. The counter bottles behind her are blurred, with no readable label at 2x. |
| Red lips, pearls, cream lace | @kalinkavs | 11.2 s | Classic French elegance, and it echoes the TikTok's cream knit. Direct gaze. The panel is zoomed so a gold belt buckle below the cardigan falls out of frame. |

**Rejected, and why** (the top of the CLIP ranking; sheet in `qc/runnersup.jpg`):
- **thglam47 (@livmuaa), ranked #1:** a low neckline. The channel rule is no revealing outfits.
- **thglam18 and thglam34:** bare shoulders and a low neckline; at feed size thglam34 reads as no top at all.
- **thclassy47:** a red slip dress (revealing, and off the cream palette), and the clip is 28.4 fps.
- **thblow33:** a hand blurs across the frame and the face is soft.
- **thfem20:** a full-length walking shot; the face is too small for a panel.
- **couplelook7** (the first draft's left panel): a photographer's credit in the frame and an off-shoulder top.
- **The gaming-man panel:** GTA V gameplay, no face, the wrong audience (section 1).

## 5. Design details

- **Crop:** each panel is scaled from the YuNet face box so the face is at least 172-232 px tall (more where the frame must still fill the panel). In T1 the centre face sits at y 163 and the side faces at 176-178, so the three eye lines are close.
  - Scaling uses Lanczos only. Nothing is upscaled more than the source allows, and there is no AI upscaling.
- **Grade** (`grade()` in `make.py`), the TikTok's lamp light:
  - a gentle pool of light on each face (the surroundings 12% darker);
  - amber in the shadows, cream in the highlights;
  - a warm shift (R ×1.025, B ×0.95), a 5-10% lift, 3% less saturation and a gentle S-curve.
- **Brightness 104-105.** The TikTok's frame measures 136, but in this niche thumbnails at 95-115 have the best median multiple (1.13x; under 95, 0.94x). So: bright and warm, but not washed out next to the white YouTube feed.
- **Text legibility:**
  - the warm-dark shade behind the text block only;
  - a two-layer shadow (wide 18 px and tight 5 px);
  - the small line sits clear of the big words' descenders.
- **Finish:**
  - a light edge vignette;
  - film grain at 2/255. It is invisible at feed size and takes away the flat digital look;
  - no logo.

## 6. Feed test

Both were placed among ten real thumbnails from the niche's dating and "never" winners:
- Anna Bey's "7 Signs He's A Low-Value Man" (1.2M) and "7 Things Men Notice First" (2.6M);
- Jillz Guerin's red flags, green flags and harsh truths;
- Woman of Elegance (820K), Lisa Glamour, Feminine Universe;
- Classy Academy's "Never Wear" (1.2M) and "Never Do In Public".

Two sizes: YouTube's desktop grid (320x180) and the phone list (168x94), each in light and dark mode.

- **"GTA 6 Men" reads at both sizes.**
- **Ours are the only warm cream-and-brown tiles in the dating set.** The competitors are bright, red or pink, many with a man in the picture. Next to Classy Academy's own two, ours look like the same family.
- **The top line was small at phone size**, so it was raised from 36 to 40 px capital height.

## Photo sources

None of the three is in the video, so they are new rows in `ASSET-REGISTER.csv` (T01-T03), with the same permission still needed. All three were found as Pinterest pins that link to the creator's Instagram post.

| Creator | Post | Frame | Used in |
|---|---|---|---|
| biancabrownmua (@biancabrownmua) | https://www.instagram.com/reel/DIN-BAvzk1W/ | 10.8 s | T1 centre, T2 left |
| Micaela Valdez (@micaelavaldez2) | https://www.instagram.com/reel/DfksV2uBvvU/ | 0.4 s | T1 left, T2 right |
| Kalinka (@kalinkavs) | https://www.instagram.com/reel/Depi7P5tlx4/ | 11.2 s | T1 right, T2 centre |

All three handles are added to the description's credit list. When you send the permission requests, ask about the thumbnail.

## Code

In the work folder `gtathumb/`:
- `make.py`: the builder (panels, grade, Classy Academy type);
- `make_final.py`: T1 and T2;
- `feed.py`: the feed test;
- `rank2.py`: the CLIP ranking;
- `facesheet.py`: review sheets.
