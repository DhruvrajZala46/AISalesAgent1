# 4 Elegance Tips Every Classy Woman Should Know: thumbnails

Built with the `yt-package` skill (title and thumbnail are one unit). The user asked for:
- a black-and-white vintage look like the TikTok cover they saved ("Elegance tips for classy women");
- the pattern behind the niche's million-view thumbnails.

## The research (2 Dec 2026)

**What was pulled**
- 25 + 20 + 16 YouTube searches a woman would type, for example:
  - "elegance tips for women", "habits of elegant women", "how to be classy";
  - "old money woman habits", "high value woman", "the art of being a woman";
  - this year's results for the main ones.
- The full upload lists of 36 channels in the lane: 22 elegance/etiquette channels and 14 faceless "aesthetic" channels.
- Each video's views divided by its channel's median, so a small channel's breakout counts as much as a big channel's normal video.

**Files:** in the work folder `thumbres/`:
- `search*.json`, `ch/`, `thumbstats.json`;
- the sheets `win1.jpg`, `bw1.jpg`, `faceless.jpg`.

vidIQ had 0 credits left, so everything came from YouTube's own public pages.

### What the winners share

1. **One woman, face clear, looking calm or away. Not shouting.** Every elegance winner over 1M has one woman, close and sharp:
   - Jamila Musayeva "How To Be Elegant" (29x);
   - Anna Bey "10 Things That Tell You Have Class" (3.9M, 14x) and "Elegance Rules";
   - Woman Of Elegance "10 Signs That Show You Are a Classy Lady" (1.5M, 25x);
   - The Feminine Universe "Always Look Pretty" (2.7M, 91x).

   Loud red-arrow thumbnails win in other niches, but not in this one.
2. **Two or three big words, serif or serif + script, on a plain area beside her.**
   - "ELEGANCE RULES"; "HOW TO BE / ELEGANT"; "10 Signs that show / You have CLASS" (script on "class");
   - "Educate / Yourself" (Her Mindset, 2.28M from a 6-video channel).
3. **The words name a quality she has, not the list.**
   - "You have CLASS", "Look Pretty", "Elegance Rules", "Classy Energy".
   - The title already carries the number and the tips. This is our own channel's rule too: the thumbnail must not repeat the title.
4. **Black and white works in this niche.** Across 4,131 videos of 22 elegance channels:

   | Thumbnail | Videos | Median multiple | Share that passed 1M views |
   |---|---|---|---|
   | Black and white | 92 | 1.78x | 5.4% |
   | Color | 4,039 | 1.35x | 2.4% |

   Examples:
   - Persephonesmind's B&W vintage thumbnails: 3.2M and 2.6M (median 2.85x vs 0.99x in color);
   - The Feminine Universe: 8.4x vs 2.2x;
   - What To Wear: 5.5x vs 1.9x.

   The faceless breakouts of the past year are the same quiet, dark editorial look: Her Mindset 2.28M, Madre 760K (298x).
5. **Contrast with the feed.** In a 320x180 test next to six real competitor thumbnails (`feed_test.jpg`), the dark B&W
   options are the only dark tiles. Every other thumbnail in these searches is white, cream or pink. The tile that looks
   different is the one the eye stops on.

**Not copied:** the TikTok cover itself.
- Its photo is a man's hand on a woman's thigh in a pub; the reverse search finds it on adult and "couple" boards.
- It belongs to someone else, and it is off-brand for "calm, kind, timeless elegance".

We kept its look (black and white, film grain, a short white line of text) and used real women from our own video.

## The three

All three use the same grade:
- 1280x720;
- film black and white, with a little warmth like a toned print;
- grain and a soft vignette;
- the woman on the right, fading into charcoal on the left;
- Playfair Display + Great Vibes (the fonts of our video's quotes and cards);
- no logo.

Each was run through `title.py` against the title "4 Elegance Tips Every Classy Woman Should Know".

| | Option 1 (recommended) | Option 2 | Option 3 |
|---|---|---|---|
| File | `T1_something_about_her.jpg` | `T2_she_has_class.jpg` | `T3_ageless_grace.jpg` |
| Words | Something / *about her* | She Has / *Class* | Ageless / *grace* |
| `title.py` | 98/100 | 98/100 | 98/100 |
| Woman | @jessyhartel1 at a Paris café, chin on hand, looking away | @anzakstudio, close portrait, sleek bun | @ManonCrespiRareandBeautiful, silver hair, 50+ |
| Why | The video's own first line ("There's just something about her"), the curiosity gap of the TikTok cover. The café, the posture and the look away are the "quiet elegance" winners. | The proven word ("10 Signs That Show You Have CLASS" 1.5M; "10 Things That Tell You Have Class" 3.9M), the strongest face at feed size. | For our older viewers (their most requested change); the "at any age" promise of the intro. |
| Feed test | Calm, story-like, reads at once | The clearest face and words | Calmest; the face is softer at small size |

**Recommended: Option 1.**
- Its words are the video's hook, so the thumbnail, title and first five seconds make one promise.
- It keeps the mystery of the TikTok cover (who is she, what is it about her?) without its photo.

Upload all three to YouTube Studio's Test & compare. YouTube keeps the one with the most watch time.

The low score on the title check is only the mobile cut: "4 Elegance Tips Every Classy Woman..." still keeps the subject.

## Photo sources

All three are frames from clips already in the video, listed in `ASSET-REGISTER.csv`, with the same permission still needed.

| Option | Creator | Post | Frame |
|---|---|---|---|
| T1 | Jessyhartel (@jessyhartel1) | https://www.instagram.com/reel/C_YAKBSNgJF/ | 2.2 s |
| T2 | Anzak.studio (@anzakstudio) | https://www.instagram.com/reel/DSxfpK4jCaB/ | 5.6 s |
| T3 | Manon Crespi (@ManonCrespiRareandBeautiful) | https://www.instagram.com/reel/C_pky5oxDaD/ | 3.6 s |

Description credit line (once granted): `Thumbnail photo: @jessyhartel1` (or the one used).

## Clips replaced in the video while checking sources for this

The source check run for the thumbnails also read every uploader name in the register. It found:
- a reel from an AI-art account: oldmoney43, "orioninsist | Premium DALL-E 3 Prompts & OpenAI Art";
- short brand reels of 5 to 10 s: elegwalk21 and knitdress0 (AX Paris), tailored47, offshoulder14 (MALLI), modestoutfit39 (exactly 10.0 s);
- handshake22 (3Dplan.online).

All seven were replaced. Each replacement passed:
- the watermark scan and the fps/length check;
- an account read;
- OCR of every frame;
- a 0.5 s strip.

Replacements:

| Out | In |
|---|---|
| oldmoney43 | gettingready4 |
| knitdress0 | camelmono17 |
| tailored47 | modestdress29 |
| skirtknit12 + modestoutfit39 | slitskirt35 |
| offshoulder14 | offshoulder35 |
| elegwalk21 | blackoutfit32 |
| handshake22 | listening29 |

The video was re-rendered (v2 of the video).
