# When Princess Diana admitted it - a shot-for-shot copy of wedotv UK's 19M reel (10 Dec 2026)

## 1. What the owner asked (10 Dec)

- About 50 Shorts went out and none went viral. They brought about 100 clicks and no sales.
- The owner's words: "FORGET EVERYTHING… I WANT 1 VIDEO". Find the single most proven viral Diana video and copy it:
  the topic, script, visuals, hook and the same clip found online. Change only the CTA, with or without a voice.
- It goes on YouTube and Facebook. "WHAT IS YOUR MISTAKE." "DON'T CREATE MORE GARBAGE."

## 2. Why this reel

The owner sent three reels from one Facebook page, wedotv UK (a streaming service that posts clips of the royal
documentaries it streams). Numbers as Facebook showed them on 10 Dec 2026:

| Reel | Views | Reactions | Posted | Length | What it is |
|---|---|---|---|---|---|
| [1688708266591045](https://www.facebook.com/reel/1688708266591045) | **19M** | 76K | 20 Sep 2026 | 14.7 s | Panorama 1995: Diana admits the affair with James Hewitt |
| [1815676713094429](https://www.facebook.com/reel/1815676713094429) | 9.6M | 146K | 2 Nov 2026 | 19.2 s | Panorama 1995: "I don't want a divorce" |
| [1814897966297566](https://www.facebook.com/reel/1814897966297566) | 7.9M | 37K | 4 Dec 2026 | 18.8 s | young Prince Charles on marriage |
| [1771240884136433](https://www.facebook.com/reel/1771240884136433) | 5.6M | 11K | 12 Sep 2026 | 21.2 s | Camilla documentary: "those were wild times" |

- The 19M reel is the page's biggest of the 130 reels on its Reels tab. So it is the one we copy.
- The same 130 reels show the honest odds:
  - median: 12,000 views;
  - 1M or more: 10 of 130 (8%);
  - under 20,000: 81 of 130.
- The data field inside the page gives smaller play counts than the label (5.39M for the 19M reel). The label numbers
  are what Facebook shows people.

## 3. The 19M reel, second by second

It is one uncut 14.7 s piece of the documentary "The Private Life of Princess Diana" (21:32.103 to 21:46.80), cropped to
vertical. It has no music, no voice-over of its own and no CTA in the video.

| Time | Picture | Sound | On screen |
|---|---|---|---|
| 0.0-2.5 | James Hewitt in red Life Guards uniform (archive news footage) | Documentary narrator: "Diana admitted her affair with Hewitt." | Subtitle "Diana admitted her affair / with Hewitt" (0.13-2.43). Red label "When Princess Diana / admitted it" fades in at 0.57 |
| 2.5-2.9 | Dissolve to Diana, BBC Panorama, 1995, close-up | | |
| 2.6-4.3 | The crop slides right until her face is centred, then holds | Martin Bashir: "Did your relationship go beyond a close friendship?" | Subtitle (2.43-6.03). The red label cuts out at 4.23 |
| 6.6-8.7 | Diana | "Yes, it did. Yes." | "yes it did yes" |
| 9.0-10.6 | Diana | Bashir: "Were you unfaithful?" | "were you unfaithful?" |
| 11.4-14.0 | Diana | "Yes, I adored him. Yes, I was in love with him." | "yes I adored him", then "yes I was in love with him" |
| 14.7 | It ends on her last word and loops back to "Diana admitted her affair…" | | |

- **The hook:** the claim, said and written in the first second ("Diana admitted her affair with Hewitt"), then her
  own "yes".
- **The caption:** "The moment of truth. When Princess Diana admitted her affair with James Hewitt. 🎬 Watch "Royal
  Documentaries - The Private Life of Princess Diana" for free on wedotv!" It has no link; people search for the name.

## 4. What our copy keeps and what it changes

**Kept, measured on the 19M reel and rebuilt** (all numbers in `build.py`):
- the same 14.7 s of the same documentary, with the same frames, the same narrator line and the same sound;
- the same crop and the same slide onto her face;
- the same subtitles: words, font (Montserrat ExtraBold Italic, white, black outline), size, place and timing;
- the same red label: words, colour, size, place, fade-in and cut-out;
- no music and nothing added.

**Changed:**
1. The wedotv logo (top left) became "The Classy Elegance", in the same place and style.
2. Their CTA line in the caption became ours (section 5). There is no voice and no end card, just like the original:
   our own two Shorts with a CTA inside the video got 254 and 10 views.

**Technical:**
- The original is 720x1280 at 30 fps. Ours is 1080x1920 at 25 fps (the documentary's own frame rate), so it is sharper.
- Sound is at -14 LUFS, peaking at -1 dBTP.
- The file is `Diana-admitted-it-copy-of-19M-reel.mp4` (14.7 s, 13.3 MB). It was sent to the owner and is not in the repo.

**Checks passed:**
- Side by side with the 19M reel at 10 matching times: the same shot, crop, subtitle and label every time.
- A whisper transcript of our final sound gives exactly the five lines above.
- Loudness: -14.2 LUFS; peak: -1.0 dBTP.

### The version with a CTA ending (owner's request, 10 Dec evening)

The owner asked for the CTA to be spoken in the same voice as the opening and to feel like part of the video, not an
ad. It also had to keep watch time and the loop, and give women 50+ who love this story the strongest reason to tap the
link. Every voice in the ending is real; nothing is generated. Built by `build_cta.py`; the files are
`Diana-admitted-it-CTA-facebook.mp4` and `Diana-admitted-it-CTA-youtube.mp4` (25.4 s each, not in the repo).

| Time | Picture | Sound | On screen |
|---|---|---|---|
| 0.00-14.68 | The 19M reel, unchanged | | |
| 14.68-21.00 | Diana, the same Panorama interview, about 15 minutes earlier | Bashir: "Did you ever meet Andrew Morton or personally help him with the book?" Diana: "I never… I never met him, no." | Subtitles in the same style |
| 21.00-23.44 | The documentary's own shot of "Diana: Her True Story" piled in a shop; a hand picks one up | **The opening's narrator:** "She had her secret weapon already primed." | Subtitle, plus the red label "The book was built / on her secret tapes" |
| 23.44-25.36 | The documentary's close-up of the book cover: Diana smiling | Quiet, then it loops | Red label "Read her own words / link in comments ↓" (Facebook) or "… / tap our name ↓" (YouTube) |

**Why this trigger:**
- **It is a twist right after a confession.** She has just admitted the affair. Then she says she never met the author,
  and the book on screen was built on her own secret tapes. That opens one question only the book answers: what did she
  say on those tapes?
- **For women who lived through it, "her own words" means her side, not the palace's.** "In her own words" is the
  most-watched Diana angle we measured: National Geographic's "Diana: In Her Own Words" has 10.5M on YouTube
  (`../../monetize/PROVEN-PLAN-2026-12-07.md`, section 2).
- **It never stops being the video.** It uses the same interview, the same narrator, the documentary's own shot of the
  book, and the same subtitles and red label. There is no new voice, no end card and no music.

**Truth check:**
- She did not meet Morton while the book was made. In 1991 Dr James Colthurst carried her taped answers to him.
- The 1992 book was written from those tapes and from her friends. After her death, Morton printed her words ("In Her
  Own Words", 1997).
- The label says the book was "built on her secret tapes". It does not say she lied.
- In the documentary, the narrator's line is about Morton's book too, and the shot of the book follows it there.

**Not done, and why:**
- An AI copy of the narrator saying "link in the comments" would break the channel's no-AI rule and fake a real man's
  voice. Our two AI-voice Shorts also got 254 and 10 views.
- So every spoken word is real, and the instruction itself is in the red label.

**Checks passed:**
- The first 14.68 s match the approved copy (mean pixel difference 0.5-2.1 of 255; text within 1.5 px).
- Every cut was checked frame by frame, with no stray dissolve frames.
- A whisper transcript of the final sound gives exactly the eight real lines.
- There are no clicks at the joins.
- Loudness is -14.2 LUFS, peaking at -0.9 dBTP.
- Every subtitle line is at most 840 px wide, the 19M reel's own widest.

**Length:** 25.4 s; the proven reels run 14.7-21.2 s. If Facebook shows people leaving at 14.7 s, post the plain version.

## 5. Posting package

The product is Andrew Morton's "Diana: Her True Story – In Her Own Words" (button 1 on lnk.bio).
- In 1991 Diana secretly recorded her story on tapes for Morton.
- The book came out in 1992. At the time, she denied any part in it.
- After her death in 1997, Morton revealed the tapes and printed her words.
- We do not claim the book covers Hewitt, so no line below says or hints that it does.

### Facebook (Reel on the Page)

**Caption.** Line 1 is the 19M reel's own line; line 2 is the same shape as their CTA line and says what the ending
shows. It fits the plain version too.

```
The moment of truth. When Princess Diana admitted her affair with James Hewitt.

📖 She told Bashir she never met Andrew Morton. But his book was built on her own secret tapes. Read her own words - link in the comments 👇

As an Amazon Associate I earn from qualifying purchases.
```

**First comment** (post it yourself right after the reel; links in Facebook comments can be tapped):

```
📖 Diana: Her True Story - In Her Own Words 👉 https://lnk.bio/TheClassyElegance
As an Amazon Associate I earn from qualifying purchases.
```

- If you paste the direct product link from lnk.bio button 1 instead of the lnk.bio address, she needs one tap fewer.
  lnk.bio refuses automated reads from here, so I could not copy that link myself.
- Optional, later: a comment-to-message automation on Facebook ("Comment DIANA and I'll send you the link", ManyChat). It
  puts the link straight into her Messenger (`../../monetize/AUDIBLE-PLAN-2026-12-06.md`). It is not part of the copy.

### YouTube (Short)

**Title** (the 19M reel's caption line, 78 characters):

```
The moment of truth: when Princess Diana admitted her affair with James Hewitt
```

**Description:**

```
The moment of truth. When Princess Diana admitted her affair with James Hewitt (BBC Panorama, 1995).

📖 She told Bashir she never met Andrew Morton. But his book was built on her own secret tapes. Read her own words in "Diana: Her True Story - In Her Own Words": https://lnk.bio/TheClassyElegance

As an Amazon Associate I earn from qualifying purchases.
```

**Pinned comment** (links in Shorts comments and descriptions cannot be tapped, so the comment gives the path):

```
She said she never met him… but the book was built on her secret tapes 📼 Read her own words: tap our name, then the first link 📖
```

- If the long video `1MCQMA14c5E` is public, set it as this Short's **Related video** in Studio.
- **Upload it as Private first** and wait for Studio's copyright check (a few minutes).
  - If it says "No issues found", or "Copyright claim" with the video still viewable, set it to Public.
  - If it says "Blocked", do not publish it. Ask for version B (section 6).

## 6. What to expect - honestly

**Views:**
- The format, the moment and the length are proven: they are the biggest of 130 on that page.
- Views are not proven. Even wedotv, posting this format again and again, passes 1M on only 8% of its reels, and its typical
  reel gets 12,000.
- One copy is one ticket with the best odds we found, not a promise of 10M.

**Clicks:**
- No reel gets 10-20% clicks. Ours were about 100 clicks from about 1 million views, which is about 0.01%.
- A tappable link in the first comment should do better than YouTube's three-tap path, but expect well under 1% of
  viewers (my estimate, not a measured number).
- At 1 million views, every 0.1% is 1,000 clicks.

**Risks** (full detail in `SOURCES-LOG.md`):
- The picture and sound are a documentary and a BBC interview, and we hold no licence. A Facebook Rights Manager or
  YouTube Content ID match can block, mute or claim it.
- On Facebook, Meta's 2025 rule reduces the reach of duplicates of someone else's video. Ours uses the same frames as the
  19M reel.

**Version B, if either happens:**
- It is the same moment in the same format, taken from the Panorama interview itself (Dailymotion x9mukpk / xbrv6ce).
- It starts on Bashir's question, without the documentary's narrator, so it is not a frame-for-frame duplicate of their
  reel.
- It takes about 30 minutes to build on request.

## 7. What went wrong with our Shorts (Nov - Dec 2026)

1. **I designed instead of copying.**
   - I built our own formats: text-card stories, beat-cut montages, piano, pointer arrows, top labels, an AI voice and end
     cards.
   - The 10M+ Diana reels are one raw moment from an interview or documentary, with plain subtitles and one short label.
     Nothing else.
2. **I chose sweet topics.**
   - Ours were the tiara (97,644 views, our best) and the wrong name at the wedding (84,280).
   - Theirs are confessions and conflict in her own voice: the affair (19M), "I don't want a divorce" (9.6M), Charles on
     marriage (7.9M), Camilla (5.6M).
3. **I wrapped even the right moments in our own design.**
   - #48 ("queen of people's hearts") had 17.6 s of her Panorama voice, then 10.6 s of text over piano, a "Tap our
     name below" button and a big arrow.
   - "There were three of us in this marriage" got 30,944 views with us. The same moment, posted by another
     channel as a plain clip with no music, got 8.5M on YouTube.
4. **I put the selling inside the video.**
   - The Shorts with an AI voice and an end card got 254 and 10 views.
   - wedotv sells with one line in the caption and leaves the video untouched.
5. **I sold on the platform where links cannot be tapped.**
   - On YouTube Shorts the path is three taps: our name, then the link page, then the link.
   - The 10M+ winners are Facebook Reels, where a link in the first comment is one tap. We posted mostly on YouTube.
6. **Every Short was a new experiment.** So nothing proven was repeated, and nothing could be measured.

**The rule from now on:**
- Find a winner, trace its exact source and measure it.
- Rebuild it shot for shot.
- Change only the logo and the caption CTA.

## 8. How it was made (to rebuild)

1. The documentary: `yt-dlp -g https://www.dailymotion.com/video/x7okk8a` (720p HLS).
2. Cut doc 1236-1312 s and re-encode it (`ffmpeg -ss 1236 -t 76 -i <url> -c:v libx264 -crf 10 -c:a pcm_s16le docseg.mkv`).
   yt-dlp's `--download-sections` gave a broken file.
3. Montserrat variable fonts (`Montserrat[wght].ttf`, `Montserrat-Italic[wght].ttf`) from github.com/google/fonts, ofl/montserrat.
4. Build: `python3 build.py docseg.mkv <fonts dir> <out dir>`. It writes `final.mp4` after a two-pass loudnorm to -14 LUFS.

How the source was found:
- The 19M reel's caption names the documentary.
- Dailymotion's search found it.
- Cross-correlating the reel's sound against the documentary put the reel at 1292.103 s (score 0.981).
- A word-level transcript gave every subtitle time.

The CTA ending (`build_cta.py`) needs two more cuts:
- the interview copy: `ffmpeg -ss 1455 -t 45 -i <yt-dlp -g url of x9mukpk> -c:v libx264 -crf 10 -c:a pcm_s16le x9mor.mkv`;
- the documentary again: `ffmpeg -ss 1440 -t 35 -i <url of x7okk8a> ... docnar.mkv`.

Then run `python3 build_cta.py docseg.mkv x9mor.mkv docnar.mkv <fonts dir> <out dir>`. It writes `final_fb.mp4` and
`final_yt.mp4`. `x9-grade.json` holds the measured move, scale and colour that make the interview copy look like the
documentary's Panorama shots. They were fitted on the Hewitt answers, which both sources show: x9mukpk time = documentary
time + 1081.483 s.
