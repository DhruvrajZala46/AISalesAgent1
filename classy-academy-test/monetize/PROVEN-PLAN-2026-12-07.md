# Proven plan to 15 Dec 2026: what went wrong, what the winners do, 58 Shorts, the CTA system (7 Dec 2026)

The owner asked on 7 Dec why YouTube views dropped. The owner asked to compare our Shorts with our best and with the
biggest Diana videos on TikTok, Instagram, Facebook and YouTube, and to copy only what is proven. The owner also
asked to add CTAs that make women 50+ buy, to fix any scheduled Short that needs it, and to post 5-6 a day up to
50-60 Shorts. The goal is $1,000-2,000 by 15 Dec.

Every number below was measured on 7 Dec:
- our Shorts: YouTube Data API, 10:45 UTC;
- other accounts: the Apify datasets and `yt-dlp` searches in `../videos/shorts-week1/research-2026-12-07-winners.md`.

## 1. What went wrong (our own numbers)

All 63 of our Shorts have about **1.0 million views** together. Ranked:

| Short | Views | Length | What it is |
|---|---|---|---|
| Diana's Wedding Tiara Wasn't Royal | 97,644 | 18 s | one surprising wedding fact |
| Diana Said the Wrong Name at Her Wedding | 84,280 | 21 s | one slip at the wedding |
| Princess Diana Was a Mum First | 61,186 | 18 s | one mother moment |
| The First Royal Balcony Kiss, 1981 | 47,978 | 17 s | a wedding-day first |
| "Whatever 'In Love' Means" | 44,436 | 18 s | her own words |
| Diana Did What No Woman Had Done in 300 Years | 44,106 | 16 s | a royal first |
| Why the Press Called Her "Shy Di" | 39,064 | 16 s | one moment |
| 5 Times Diana Broke Royal Rules | 35,975 | 38 s | list |
| Diana Did It First. Kate Did It Too. | 32,471 | 20 s | comparison |
| "There Were Three of Us in This Marriage" | 30,944 | 17 s | her own words |
| ... the other wedding facts | 12,000-29,000 | 16-21 s | |
| The Night Diana Danced With John Travolta (6 Dec) | 13,253 in 16 h | 29 s | famous pairing |
| Diana's Secret Surprise for Charles (6 Dec) | 1,325 in 8 h | 29 s | many text cards |
| Elegance tips, Grace Kelly, the Queen | 300-9,100 | | not Diana |
| The Night Diana Confronted Camilla (6 Dec) | 254 | 28 s | AI voice + end card |
| Diana's Last Phone Call (7 Dec) | 10 | 33 s | AI voice + end card |

**Mistake 1: the AI voice and the end card.**
- Our two Shorts with both got 254 and 10 views. Our silent Shorts got 13,000-98,000.
- An end card makes people swipe away before the loop, so YouTube stops showing the Short.
- Fixed on 7 Dec:
  - the end card was taken out of #49, #53, #55, #59 and #60 (each one re-uploaded);
  - #50 (AI voice) was replaced by #65;
  - no AI voice or end card from now on (see `../videos/shorts-week1/BATCH15.md`).

**Mistake 2: too long, too many text cards.**
- All seven of our top Shorts are **16-21 seconds**, with 9-12 short text beats.
- The Shorts built on 6 Dec for 7-9 Dec are **25-35 seconds**, with **13-23 text cards**. Measured from their build files:
  - #53: 27 s;
  - #55: 32 s;
  - #56: 35 s;
  - #57: 26 s;
  - #59: 28 s;
  - #60: 33 s;
  - #61: 25 s;
  - #62: 26 s.
- That is the length of our list Shorts, which got 5,000-36,000, not the length of our 40,000-98,000 winners.
- The outside winners are shorter still: a median of about 15 s on Instagram and 18 s on TikTok.
- Fix: re-cut the scheduled ones to 15-20 s, keeping only the hook, the one surprise and the ending (section 7).

**Mistake 3: drifting off Diana.**
- Elegance tips, Grace Kelly, the Queen and the wine glass got 189-9,100 views.
- Diana got 12,000-98,000.
- Every Short until 15 Dec is about Diana.

**Not a mistake: five or six a day.**
- YouTube tests each Short on its own small audience first.
- On 29-30 Nov we posted three or four a day, and each one reached 17,000-61,000.

**Likes and comments are low.**
- Ours: 1-2% of views.
- The TikTok winners: 8-19% (dianixi9: 23.3M views, 4.0M likes).
- Their on-screen line asks for a feeling ("He'll never compare to Diana"). Ours states a fact.
- The new feeling-line format (section 3, B) is built to get that reaction.

## 2. What the winners do (studied frame by frame, numbers in the research file)

| Platform | Top Diana videos | Length | What is on screen |
|---|---|---|---|
| TikTok | 24.1M "She a total icon"; 23.3M "He'll never compare to Diana."; 20.9M "she had a freezing stare"; 19.0M "Diana has always been the center of attention."; 13.1M and 9.0M Diana + Michael Jackson; 11.0M "How much pain did she experience..."; 1.9M "she tried to call it off btw" | 15-25 s (median 18 s) | one short line of feeling, the clip's own sound or a song |
| Instagram | 12.1M "How a man in love looks." (Rowan Atkinson, 1984); 9.87M eyebrow raise (1989); 9.82M "She understood everything"; 9.66M the 1981 wedding; 8.70M one clip, Feb 1995; 4.88M the Vienna chair, 1986; 2.73M "so sad"; 2.40M William and Diana | 6-39 s (median 15 s) | one real clip, one line naming a feeling, facts only in the caption |
| YouTube | 10.5M National Geographic "In Her Own Words"; 8.5M her words about Camilla; 7.07M her bold fashion; 5.5M William and Harry, 1993 home video; 5.08M fashion after the divorce | | her own words, style, motherhood |
| Facebook | archive pages: 10-25 s clip + a dated caption (date, place, what happened) + a question = 11,000-53,000 in days | 8-25 s | the story is told in the caption, not on screen |

**How a winner is built, second by second:**
- **0-1 s:** the line is already on screen on the first frame, with no title card and no intro. The first frame shows her face or her full outfit.
- **1-15 s:** either:
  - one real moving clip, slowed a little; or
  - 6-8 cuts that land on the beat of the music.
- **The line:**
  - one or two short lines of feeling or contrast;
  - white text with a thin dark edge, in the upper or lower third, never over her face;
  - no dates and no lessons on screen.
- **The end:** the last frame flows back into the first, so the video loops. No end card. No "follow". No link.
- **The caption:** the date, the place and what happened, then a question.
- **The sound:**
  - TikTok and Instagram: a song, or the clip's own sound;
  - YouTube: our licensed piano, or a beat track cut to the music.

**Topics that win everywhere:**
- her look, aura and style;
- her as a mother;
- the 1981 wedding;
- her own words;
- famous pairings (Michael Jackson, Travolta, Rowan Atkinson);
- small human moments (laughing, a clumsy slip);
- contrast ("her style after...").

**What we never copy:**
- Lines that mock Charles or Camilla ("I love Diana, but not him"). Our voice is calm and kind, so we keep the praise and drop the jab: "No one will ever compare to Diana."
- Actresses (Kristen Stewart, The Crown), AI footage, ghosts, the crash.

## 3. The six formats we use (each one proven twice: by outside winners and by our own numbers)

| | Format | Recipe | Outside proof | Our proof |
|---|---|---|---|---|
| A | One surprising fact | Real 1981 film or photos. 5-8 text beats. Piano. **15-20 s.** Ends on the surprise. | royal-women Shorts on YouTube, median 16.8M (PLAYBOOK, 12 Nov) | Tiara 97.6K, Wrong name 84.3K, Balcony kiss 48.0K, 300 years 44.1K |
| B | One clip, one feeling | One real clip, slowed. One or two lines of feeling. **8-15 s.** Loops. | IG 9.82M, 8.70M, 2.73M; TikTok 20.9M, 19.0M | Shy Di 39.1K (one moment) |
| C | Beat-cut montage | 6-8 real clips or photos, cut on the beat. One contrast line. **12-15 s.** | TikTok 24.1M, 11.0M; IG 39M; YouTube 5.08M | new (#65) |
| D | Famous pairing / human moment | One star or one funny, human moment. **12-20 s.** | TikTok 13.1M, 9.0M, 3.0M; IG 12.1M, 4.88M | Michael Jackson 22.7K, Travolta 13.3K in 16 h |
| E | Her own words | Her words from the record or her tapes, word for word, over real film. **15-20 s.** It leads straight to the audiobook. | National Geographic 10.5M; YouTube 8.5M; TikTok 1.9M | "Whatever in love means" 44.4K, "Three of us" 30.9K |
| M | Mother | Her with William and Harry. Either A or B. **10-18 s.** | IG 2.40M; YouTube 5.5M | Mum first 61.2K |

Rules for every Short (they add to `RUSH-WEEK-PLAN-2026-12-06.md` section 3 and replace its "15-35 seconds"):
- **Length:** 8-20 seconds. Nothing over 20 s.
- **Text:** at most 8 text beats, and the first one is on screen at 0.0 s.
- **What's left out:**
  - no AI voice;
  - no end card;
  - no CTA inside the video;
  - no "follow".
- **Footage:**
  - real only, checked at 100%;
  - no watermarks;
  - no actresses;
  - no AI.
- **Music:** a new window every time (`used_music.txt`).
- **The ending:** it loops, so the last frame matches the first.

## 4. The CTA system: why there was no CTA in the video, and where it goes instead

**Why not in the video:**
- Links inside a Short can't be tapped.
- When we put the CTA inside the video (#46, #47), the Shorts got 254 and 10 views.
- A Short nobody sees sells nothing.

So the CTA goes everywhere a 50+ woman who is already curious will see it:

| Where | Who does it | What it says |
|---|---|---|
| 1. Pinned comment on every Short, within 10 minutes of going public | Owner | rotates the three lines below |
| 2. First line of every description (from Thursday's uploads on) | Me | the same line |
| 3. The channel's first link (lnk.bio): the path "tap our name, then the first link" | Owner | button 1 = the gift line |
| 4. **The Related-video link under every Short**: the only clickable link inside a Short. It opens a long video whose first description line is the Amazon link. | Me (build), owner (set it in Studio, 2 clicks per Short) | needs one 3-5 minute video: "Diana's Wedding: 10 Secrets" from our top Shorts' footage |
| 5. Pinterest pin for every Short, linking straight to lnk.bio | Me | the same line + the Amazon note |
| 6. YouTube Community post once a day, with a photo and a link | Owner (the API can't post these) | "Her story, in her own words → link" |
| 7. Facebook and Instagram: in the caption, "Comment GIFT and we'll send you the link" (ManyChat or a reply by hand) | Owner | the DM carries the link |
| 8. Reply to the first 20 comments on each Short | Owner | "🤍 Her own words are in the audiobook: tap our name, then the first link" |

**The three lines** (we test them, and lnk.bio's clicks per button decide which one stays):
1. 🎁 "Still looking for a Christmas gift for a mum who loved Diana? Her story, in her own words: tap our name, then the first link."
2. 🎧 "What was she really thinking? In 1991 she told her story on tapes she recorded in secret. Tap our name, then the first link."
3. 👑 "Remember 1981? Her story, in her own words: tap our name, then the first link."

These lines are not proven by our own numbers yet. Only the clicks will tell.
- Line 1 uses the December gift season.
- Line 2 uses the curiosity behind National Geographic's 10.5M "In Her Own Words".

Every description and pin also carries:
- the Amazon Associate disclosure;
- never "free";
- never "in her voice" (the audiobook is read by a narrator);
- no link on death topics.

## 5. The count: 58 Shorts from 6 to 15 Dec

| Day (ET) | Shorts | Status |
|---|---|---|
| Sun 6 Dec | 4 (#46, #51, #47, #52) | public |
| Mon 7 Dec | 6 (#48, #53, #49, #54, #65, #66) | scheduled |
| Tue 8 Dec | 6 (#55-#59, #67) | scheduled |
| Wed 9 Dec | 6 (#60-#64, #68) | scheduled |
| Thu 10 - Tue 15 Dec | 36 (6 a day) | plan below |
| **Total** | **58** | |

**Six slots a day:**

| ET | UTC | IST | Format |
|---|---|---|---|
| 7:00 am | 12:00 | 5:30 pm | A (fact) |
| 10:00 am | 15:00 | 8:30 pm | C (montage) |
| 12:30 pm | 17:30 | 11:00 pm | M (mother) |
| 4:00 pm | 21:00 | 2:30 am | B (feeling) |
| 7:30 pm | 00:30 next day | 6:00 am | E (her own words, the CTA Short) |
| 9:30 pm | 02:30 next day | 8:00 am | D (pairing / human moment) |

## 6. The 36 Shorts, Thu 10 - Tue 15 Dec

**Status:**
- **ready**: the footage is on hand and the fact or line is checked;
- **fact check**: verify against two sources before building, and drop the Short if they disagree;
- **footage**: find a clean real clip first (Pinterest archive, Reagan Library, or a credited fan archive); if none is clean, the backup takes the slot.

| # | Day | Fmt | On screen | Proof | Footage | Status |
|---|---|---|---|---|---|---|
| 69 | Thu | A | "When Charles proposed, / she laughed." | TikTok 1.9M (tried to call it off); our engagement Short 44.4K | sad18, engsuit0 (1981) | ready (checked for #50, which never went out) |
| 70 | Thu | C | "Forever an icon." (80s and 90s looks on the beat) | TikTok 24.1M "She a total icon" | qcrowd17, dress3, clutch10, camw1v, pano38, upE | ready |
| 71 | Thu | M | "Her favourite role." (playing with her boys) | IG 2.40M; our Mum first 61.2K | hug1_20 | ready |
| 72 | Thu | B | "The smile the world saw. / The sadness it didn't." | IG 2.73M "so sad"; TikTok 11.0M | sad14, sad26 | ready |
| 73 | Thu | E | "They met 13 times. / Then they married." | National Geographic 10.5M (her tapes) | eng6, engsuit9 | fact check (Morton tapes) |
| 74 | Thu | D | "Two icons. One night. 1988." | TikTok 13.1M + 9.0M; ours 22.7K | mj6, mj10-mj13, mj18 | ready |
| 75 | Fri | A | "Her father had been very ill. / She helped him up the aisle." | IG 9.66M wedding; our wedding facts | wd18, wd25 | fact check |
| 76 | Fri | C | "Dressed to send a message." | YouTube 7.07M "hidden meaning behind her fashion" | clutch36, dress1, sheep0, qh32 | fact check on each look |
| 77 | Fri | M | "Her laugh with her boys." | YouTube 5.5M (1993 with the boys) | tp31, tp26 | ready |
| 78 | Fri | B | "She knelt down to their level." | IG 4.83M "grace, compassion, courage" | kneel16, baby3, kneel15 | ready |
| 79 | Fri | E | "Days before the wedding, / she wanted to call it off." | TikTok 1.9M | wd27, vcl34 | fact check (her tapes) |
| 80 | Fri | D | "How a man in love looks." (Rowan Atkinson, 1984) | IG 12.1M; TikTok 3.0M | find the Royal Variety 1984 clip | footage (backup: Travolta's look, 1985) |
| 81 | Sat | A | "William: the first future king / born in a hospital." | our "300 years" first 44.1K | j56h, c55 photos | fact check |
| 82 | Sat | C | "Her wedding in 15 seconds." | IG 9.66M; our wedding Shorts | wd25, wed8125, wd21, wd1_48, eng6 | ready |
| 83 | Sat | M | "She took them to see real life." (The Passage, 1993) | YouTube 5.5M; Mum first 61.2K | find The Passage 1993 photos | fact check + footage |
| 84 | Sat | B | "All eyes on her." | TikTok 19.0M "center of attention" | qcrowd17, bal5 | ready |
| 85 | Sat | E | "I lead from the heart, / not the head." | National Geographic 10.5M; "Three of us" 30.9K | non-BBC film behind the quote | fact check (exact words) |
| 86 | Sat | D | "The night she knocked over her chair." (Vienna, 1986) | IG 4.88M | find the Vienna 1986 clip | footage (backup: Michael Jackson backstage, mj0) |
| 87 | Sun | A | "Her engagement ring: / Kate wears it now." | ours "Kate too" 32.5K | diring0, diring1 | check that it isn't the same story as #56 (jewels) |
| 88 | Sun | C | "Diana around the world." | TikTok 9.6M "loved and honored cultures" | taj2, x63 (Toronto), baby11 (Australia) | ready |
| 89 | Sun | M | "Royal babies never travelled. / She took William." | Mum first 61.2K | baby11, baby3 | check that it isn't the same story as #45 |
| 90 | Sun | B | "Only 20. / The whole world watching." | IG 9.66M | wd27 | fact check on the clip's date |
| 91 | Sun | E | her own words about her boys (from the record) | YouTube 5.5M + Mum first | hug1_2, sons45 | fact check (exact words) |
| 92 | Sun | D | "Her laugh." (laughing moments on the beat) | TikTok 10.9M "treasure trove of humor" | handshake2, tp31, mj11, upE | ready |
| 93-98 | Mon | | the six formats again, filled from what won Thu-Sat | | | chosen on Sun night from the numbers |
| 99-104 | Tue | | the same, ending on the gift line before the 15 Dec deadline | | | chosen on Mon night |

**The rule that picks Mon and Tue:** after 48 hours, if one format gets twice the views of the others, it takes three slots the next day. This replaces guessing with our own data.

## 7. The scheduled Shorts that get fixed now (re-cut to 15-20 s, same story, same time)

| Short | Goes public (UTC) | Now | Fix |
|---|---|---|---|
| #53 Black dress 1981 | 7 Dec 15:00 | 27.3 s, 15 text cards | cut to the hook + the surprise |
| #49 Wedding | 7 Dec 17:30 | 25.3 s | the same |
| #55 Christening | 8 Dec 12:00 | 31.9 s | the same |
| #56 Jewels / Kate | 8 Dec 15:00 | 34.8 s | the same |
| #57 Piano, Melbourne | 8 Dec 17:30 | 25.6 s | the same |
| #59 Wedding-eve note | 9 Dec 00:30 | 28.2 s | the same |
| #60 Separation 1992 | 9 Dec 12:00 | 33.2 s | the same |
| #61 Kate echoes | 9 Dec 15:00 | 25.4 s | the same |
| #62 First school day | 9 Dec 17:30 | 26.4 s | the same |

**Left as they are:**
- #48 goes public at 12:00 today, too soon to re-cut.
- #58 is already 14.8 s.
- #63 is 19.6 s.
- #54 and #64 are kept, but cut if time allows.

## 8. Honest money outlook

The rates are from `RUSH-WEEK-PLAN-2026-12-06.md` section 5. Replace them with real lnk.bio and Amazon numbers as soon as the owner shares them.

| Step | Rate | 58 Shorts at our ~22K median |
|---|---|---|
| Views | | ~1.3M |
| Viewers who tap the channel name | 0.5-1% | 6,500-13,000 |
| Who tap the lnk.bio link | 2-5% | 130-650 |
| Who reach Amazon | ~50% | 65-325 |
| Audible sign-ups ($20 each) | 5-10% | **3-33 = $60-650** |

- **$2,000 needs about 100 sign-ups.** That is three times the top of this range.
- It becomes possible only if:
  - one or two Shorts break out to 1M+ (the copied 10M formats are our best shot);
  - the Related-video long video turns Short viewers into clicks;
  - Pinterest and Facebook add their own clicks.
- This plan gives the best odds we can find. It is not a promise.

## 9. What only the owner can do

1. **Pin the comment** on each Short within 10 minutes of it going public.
   - The lines are in BATCH13-15.
   - On death topics, pin "Remember her as she lived 🕊️" with no link.
2. **lnk.bio:**
   - button 1 = the gift line;
   - send me the clicks per button for 1-7 Dec, and the Amazon Associates clicks and sign-ups, so section 8 uses real numbers.
3. **Studio:**
   - delete every private "SAFE TO DELETE" video;
   - once the long video is up, set it as the Related video on every Diana Short.
4. **Facebook and Instagram (Meta Business Suite):**
   - skip #50;
   - use the re-cut files when they reach the Drive folder;
   - add a trending sound in the app (the YouTube API can't add licensed songs);
   - add "Comment GIFT" to the caption.
5. **Community post** once a day with the gift line and the link.
6. **Say "ship it" or "change it"** for Thu-Sun (section 6). I build each day the same way and log it in a BATCH file.
