# 5 Secret Ways Rich People Do Christmas: thumbnails (5 Dec 2026)

**Stage:** 3 thumbnails and the final title, waiting for the user ("ship it, or change it?").

The user's ask:
- not the Classy Academy style, because on this channel it gets about 3% clicks or less;
- study the proven thumbnails for this topic and learn why women click on them;
- build the 3 most proven thumbnails.

The images are not in git (media). They are sent in the chat. They are rebuilt with `thumb/make.py`, and the feed test
with `thumb/feed.py`.

## The final package
**Title (all three thumbnails): 5 Secret Ways Rich People Do Christmas**
- 38 characters, so it shows whole on a mobile feed.
- `title.py` score: 98 with every thumbnail. The thumbnail words never repeat the title.

| | Thumbnail | Words | Real frame (from the video) | Lever |
|---|---|---|---|---|
| **T1 (upload first)** | the gilded club dining room, crystal chandelier, warm gold | **MEMBERS ONLY** | clubdining37, @zeynbsheykhali (video 2:11, "a quiet lunch at their private club") | a peek inside a closed, rich world |
| T2 | the big white house in the snow, every window lit, a wreath in each | **NO MANSION NEEDED** | nighthouse17, @Miriadams1 (video 5:30, "was never really about money") | relief: this is for her too, on any budget |
| T3 | a tall lit tree between white columns under a gallery | **TWO TREES?** | bigtree5, @eugildn (video 3:49, the second tree) | curiosity: a strange, specific habit to explain |

**Use YouTube Studio's Test & compare with these three thumbnails and this one title:**
- Upload with T1 as the main thumbnail.
- Add T2 and T3 to the test.
- YouTube keeps the one with the most watch time.
- Do not edit the title or thumbnail while the test runs: an edit stops it.

**What no thumbnail can promise:** a guaranteed 10M views. The package gives the best odds the data supports, and the test
shows which works on our own viewers.

## The research
**The corpus**
- **Searches:** 36 YouTube searches on the topic, run on 5 Dec 2026, each in two orders (relevance and view count).
  They returned 1,049 videos.
  - The searches covered: rich or old money Christmas, royal Christmas, elegant or classy Christmas, quiet luxury,
    Christmas traditions, European traditions, cozy or slow Christmas, Christmas etiquette, hosting, gifts, and
    Christmas on a budget.
- **Outlier score:** every video is scored against its own channel. Its views are divided by the median views of that
  channel's last 80 uploads (554 channels pulled). 1x means a normal video for that channel; 100x means a breakout.
  This removes the size of the channel, so a small channel's breakout counts as much as a big one's.
- **Filtered:**
  - Videos 4 to 60 minutes long, at most 3 years old, from channels with a median of at least 500 views: 241 videos
    stayed on topic.
  - Of those, 125 came from the 17 searches closest to this video ("rich people christmas", "old money christmas",
    "royal christmas traditions", "elegant christmas", "luxury christmas", "christmas etiquette" and similar).
- **Hand-coded:** 89 of the 125, every thumbnail looked at and coded for 11 features (`thumb/code.py`).
  - Left out: kids' channels, crafts and DIY, music, food, makeup, men's fashion, drama skits and reaction videos.
- **Sheets checked by eye:** all 125 thumbnails; a large side-by-side sheet of same-topic winners and losers; the
  Classy Academy style's 29 thumbnails.

### What the 89 thumbnails show (median outlier score)
| Feature | With it | Without it | 10x or more, with / without |
|---|---|---|---|
| A grand, warm-lit place (palace, club, hotel, mansion) **and** warm gold-red light | **26.9x** (13) | 2.4x | **77%** / 18% |
| A famous face (the Queen, Mary Berry, Martha Stewart, Kendall Jenner) | 18.6x (10) | 2.5x | 70% / 22% |
| A grand or insider place | 15.3x (21) | 2.1x | 57% / 18% |
| Joy or wonder on a face | 5.4x (31) | 2.1x | 39% / 21% |
| Warm gold-red Christmas light | 4.6x (39) | 1.8x | 44% / 14% |
| Text of 1 to 3 words | 4.5x (41) | 2.0x (4 or more words) | 41% / 21% |
| No text at all | 1.7x (20) | 3.5x | 5% / 33% |
| A haul or shopping | 1.5x (17) | 3.7x | 6% / 32% |
| An AI image | 9.7x (16) | 2.1x | 50% / 22% |

- The numbers in brackets are how many thumbnails have the feature.
- **AI images win in this topic** (dreamy palaces, 1960s families). We never use AI. The lesson is what those images
  show: a glowing, idealized rich world. Real footage of a real rich place gives the same promise.
- These are medians from one season's search results, coded by eye. They point the way; they are not a law.

### Same topic, different thumbnail: what changed the result
1. **Up Close, "Feeding the Super Rich" Christmas episode:** one channel, so one channel median (4,450 views), and
   almost the same title.
   - **1,199,579 views (269.6x):** one woman close to the camera in a glittering gold Christmas room, looking at a
     small precious object, with three words in a strip: SUPER RICH CHRISTMAS.
   - **4,199 views (0.94x):** a crowd scene with the label EPISODE 1.
   - **5,791 views (1.3x):** a sister video with a dim room and a woman looking down: GOLDEN PLATE.
   - The weaker two came out later and shared the audience, so not all of the gap is the thumbnail. But a label
     ("Episode 1") promises nothing, and a dim room says nothing about wealth.
2. **Sandringham at Christmas:**
   - **726x:** the Queen's warm smile, big, in a gold and red room with a tree.
   - **26.9x:** the Queen small at a desk.
   - **21.9x:** the Queen smiling in a purple hat in a gold room.
   - **5.0x, 6 days old:** Princess Catherine in front of the house in cold blue snow, BEHIND CLOSED DOORS.
   - Warm light and a big, happy face win. Cold blue loses.
3. **Claridge's hotel at Christmas:**
   - **623.7x (Up Close):** a waiter at work in the gold dining room, with INSIDE CLARIDGES in a strip.
   - **0.99x (Hannah Ricketts, a bigger channel):** a busy decorated lobby, a small presenter and no text.
   - Same place, but one says "you are going inside" and the other is a busy postcard.
4. **Wonders:** the same thumbnail (FORGOTTEN TRADITIONS with a red arrow) on two videos.
   - **11.9x:** "25 Christmas Traditions from the 1960s and 70s that Vanished Completely".
   - **0.33x:** "25 Forgotten Christmas Traditions We Wish Were Still Around".
   - The specific title won. Title and thumbnail work as one unit.

## What makes one video go viral and another not, in this niche
1. **It shows a world she can't normally enter.** A palace, a private club, a grand hotel, a rich family's home. The
   click is a peek behind a closed door. (Grand place: 15.3x against 2.1x.)
2. **The light is warm.** Gold, candlelight, red and green, glowing windows. It reads as rich and cozy at the same time.
   Cold, blue, dim or gray thumbnails sit near 1 to 2x.
3. **One clear subject.** One room, one house, one face, one tree. Busy collages and crowds lose.
4. **A few words that add something to the title.** The words name the world ("SUPER RICH CHRISTMAS") or open a
   question ("Santa?!"). Labels ("Episode 1", "Full Episode") and sentences of 4 or more words do worse. So does no
   text: thumbnails with no text sit at 1.7x.
5. **Beauty to aspire to, never shame.** Thumbnails that mock or scold sit under 1x:
   - "YOUR CHRISTMAS ISN'T OLD MONEY, IT'S JUST TACKY" (0.58x);
   - red-cross / green-tick "never do" grids (0.56 to 0.75x);
   - rich-kid haul commentary (0.5 to 0.85x).
6. **Refinement, not excess.** Hauls and piles of shopping lose with this audience (1.5x median). Our viewers come for
   calm and taste.
7. **A real person's joy helps most when the face is loved.** The Queen, Mary Berry and Martha Stewart (warm, older,
   trusted women) all ran 10x or more. A stranger's face helps less (5.4x), and only with real joy.
8. **The title must be specific.** The Wonders pair shows the same thumbnail failing with a vague title.

## Why women click (our audience: women of every age who love calm, timeless elegance)
- **Curiosity about a closed world.** "Members only", "secret", "inside" promise she will learn what is usually kept
  private. It flatters her, too: she is being let in.
- **Belonging, not envy.** The winners show beauty she would love to live in. They never make her feel poor or judged.
  The channel's own line is the same: "Elegance has never been reserved for the wealthy."
- **Relief.** Christmas is heavy work for many women: hosting, buying, cooking. A promise that it can be calmer and
  cost less is a reason to click.
  - The channel's #2 video promised "No Matter Your Budget" (706K).
  - In this niche, titles with "budget" pass 1M views 14.3% of the time; all titles, 2.5% (`03-SCRIPT.md`).
- **Warmth and nostalgia at Christmas.** Candlelight, wreaths and lit windows feel like the Christmases she remembers or
  wishes she had.
- **A small open question.** Something odd but true ("two trees?") makes her want the answer, and the answer is
  inside the video.

## Why the Classy Academy style is not working here
- **It is their signature.** Three women in a row with one huge word is how Classy Academy looks. Our viewers have
  seen their thumbnails first, so ours can look like a copy.
- **It can't show a place.** A row of three women can't show a palace, a club or a lit house. In this topic, the place
  and its warm light were the strongest proven feature.
- **It varies on its own channel too.** Two of their videos in this search, in the same style:
  - "7 Things Elegant Ladies Never Do in Public": 5.3x;
  - "7 Things Elegant Ladies Never Share": 0.73x.

## The three thumbnails, detail by detail
**For all three:**
- **Images:** one real frame from a clip that is in the video, so the first minutes keep the thumbnail's promise.
  - Cut to 16:9 from the 720x1280 clip and enlarged to 1280x720 with a plain resize, no AI upscaling.
  - At feed size (320 to 400 pixels wide) the frame shows at its own detail.
- **Grade:** light: a little more contrast and warmth, and a soft vignette. Nothing added to the picture.
- **Text:**
  - Anton, a tall, heavy capital font, in white with a soft warm shadow. It reads like the 726x Sandringham thumbnail.
  - 2 to 3 words in 2 lines, placed where the picture is empty or dark, and never bottom-right, where YouTube puts the
    video length.
- **Never on them:**
  - a logo, a badge, an underline or an arrow (the lessons in `workflow/LEARNINGS.md`);
  - a face from a brand advert, a glass of alcohol, or a designer label.

**T1, MEMBERS ONLY**
- **The picture:** the gilded club dining room from 2:11, with a crystal chandelier, a painted ceiling medallion, a
  gold-framed mirror and white tables.
  - It has the strongest feature in the data: a grand place in warm light (26.9x median, 77% of them at 10x or more).
- **The words:** two words name the exclusive world. They are true to the video: Number two, Boxing Day lunch at
  members' clubs.
- **Layout:** the chandelier is at the top center, where the eye goes first; the words sit bottom-left on a soft
  gradient.

**T2, NO MANSION NEEDED**
- **The picture:** a large white house in deep snow at night, every window glowing with a wreath. It reads as an "old
  money" home at once. It is the shot under "The way rich people do Christmas was never really about money" (5:30).
- **The words:** the channel's own proven promise, and the script's opening ("You might think an elegant Christmas
  requires a grand house..."). The picture shows the mansion; the words say she doesn't need one. That small
  contradiction makes people look twice (as in "NOT THE RITZ", 13x).
- **Layout:** the words sit on the dark night sky top-left, so they never cover the windows.

**T3, TWO TREES?**
- **The picture:** a tall tree covered in warm white lights between white columns, under a gallery: grand, warm and
  clearly Christmas.
- **The words:** two words and a question mark open a gap: why two? The video answers it in Number four, the second
  tree.
- **Layout:** the tree is centered-right, and the words sit in the darker left of the frame.

## Feed test
- **What was tested:** the three thumbnails were placed among the 9 most-viewed real results for these searches, at
  home-feed size (320x180) and sidebar size (168x94):
  - "rich people christmas" and "how rich people celebrate christmas";
  - "old money christmas" and "old money christmas traditions";
  - "elegant christmas".
- **Result:** every word stays readable at sidebar size, and each one stands apart from the faces and bright colors
  around it as the calm, warm, rich-looking choice.

## Checks
- **Text and logos:** OCR of each source crop found no text. OCR of each finished thumbnail reads only its own words.
  Each source crop was also viewed at 2x: no logos, labels, bottles or captions.
- **Creators:** all three frames come from clips in the video, whose creators are already in the credit list:
  - @zeynbsheykhali (Pinterest upload);
  - @Miriadams1 (Instagram reel);
  - @eugildn (Pinterest upload).
- **Permission:** a thumbnail is a more prominent use than a clip, so ask these three for it by name when you send the
  permission requests. If one says no, use another thumbnail.
- **Not AI:** each source is a single handheld phone shot:
  - clubdining37: 30 fps, one 10.4 s shot;
  - nighthouse17: 30 fps, one 7.5 s shot;
  - bigtree5: 30 fps, shots of 2.2 and 2.4 s, with the creator's hand in frame.
- **Faces:** every face in the 493 downloaded clips was found and checked (`thumb/faces.py`).
  - No real, non-brand woman's face with Christmas joy was found that was safe to use.
  - The best-looking faces came from brand adverts (pajamas, jewelry, a puzzle brand) or looked AI. So the thumbnails
    lead with the place, the strongest feature that needs no face.

## Found while doing this: one clip in the video looked AI (now replaced)
- **The clip:** onegift36 (@adalysmsantana), at **3:15-3:19.6** of the video: hands tying a gold satin ribbon.
- **The signs:**
  - 24 fps;
  - the post is cut into shots of exactly 10.0 s, 10.0 s and about 5 s each, the lengths AI video tools make;
  - flawless golden "AI Christmas" light;
  - the ribbon changes shape between frames.
- **The other used clips:** all 110 were checked the same way (`thumb/shotlen.py`, now `workflow/tools/shotlen.py`).
  - Four were flagged by length: bookwrite249, calmwoman49, kidsgifts5 and tiebow37.
  - All four are real phone or studio footage on a frame-by-frame look.
- **Done: replaced with ribbontie43**, a real reel by Chantel Mila | Mama Mila (@mama_mila_au),
  https://www.instagram.com/reel/DDrH6Pmzevw/ (uploaded to Pinterest by the creator herself). The same line ("It feels
  personal, intentional..."), the same middle panel, source 2.6-7.1 s.
  - **Checks on the used window:**
    - 30 fps, cut by hand (first cut at 1.87 s), no fixed-length shots (`shotlen.py`: clean);
    - real hands with rings, tying a satin ribbon, viewed at full size;
    - OCR clean in the panel crop; `aiscan.py` 0.00;
    - not a repeat (`xcheck.py`: ok, best distance 16).
  - **Rejected on the way:** ribbontie45, which was the same reel as kraftwrap1, already used at 2:43.
  - **The re-render:** only the middle piece of the video was rendered again; see `00-STATUS.md`.
