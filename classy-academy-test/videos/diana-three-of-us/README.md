# Diana on Camilla: "There were three of us in this marriage"

Built 11 Dec 2026. Status: waiting for the owner's "ship it, or change it?".

## 1. What it is

A 21.0 s vertical reel (1080x1920, 25 fps) in two versions:

| File | For | Label at the end |
|---|---|---|
| `final_fb.mp4` | Facebook Reel | "Read her own words / link in comments ↓" |
| `final_yt.mp4` | YouTube Short | "Read her own words / tap our name ↓" |

It uses Princess Diana's own words from BBC Panorama (20 Nov 1995). It is our own cut from the full interview, in the
broadcast's own look. There is no music, no voice-over and no AI. The label sends viewers to Andrew Morton's
"Diana: Her True Story - In Her Own Words" (lnk.bio/TheClassyElegance, button 1).

## 2. What went wrong last time, and the fix in this reel

| What went wrong | Evidence | The fix in this reel |
|---|---|---|
| We posted a copy of a viral reel's file, on the platform where it went viral | Meta cuts the reach of duplicate videos (July 2025). Ours used the same frames as wedotv's 19M reel from 20 Sep. | Our own cut from the full interview. It is not a copy of anyone's reel file. |
| Many viewers had already seen that clip | It had 19M views on Facebook less than 3 months earlier | A different moment, Camilla, with proven demand of its own (section 3) |
| The version with the ending ran 36.6 s, 2.5 times the original | wedotv's Facebook winners run 14.7-21.2 s | 21.0 s |
| The ending felt like an ad, and the ask was vague | The owner: "look like ad", "only 3 second vague" | No added ending. The label appears as she says her famous line and stays 5.1 s. It says what she gets (her own words) and where (link in comments / tap our name). |
| The story was hard to follow for someone new | The owner: "I still can't understand full video script" | One thread: a husband who loved someone else, then "I knew it", then "three of us in this marriage". The opening label names who it is about. |
| One reel was a single bet | wedotv: median reel 12,000 views; 10 of 130 reels passed 1M (8%) | This is reel 1 of a 30-day run (section 9) |

## 3. Why this moment

- **The same line, on another channel:** "Princess Diana amazing words about Camilla" (119alias, YouTube `Ocw_OXfZckU`, 27 s)
  had 8,489,344 views when read this week.
- **Our own viewers:** our Short "There Were Three of Us in This Marriage" got 30,944 views. Our median Short gets about
  22,000; our best ("Diana's Wedding Tiara Wasn't Royal") got 97,644.
- **The format:** Diana answering a hard question, in her own words, with subtitles and no music.
  - Our YouTube copy of the 19M reel (`eKxVjbS6raY`) in this format had 10,654 views 11 h after posting. That was our
    fastest start that week.
- **The link to the book:** she has just said, in her own words, that her marriage had three people in it. The book is
  her own account of that marriage, from the tapes she secretly recorded for Andrew Morton. "Read her own words" is the
  next step, not an advert.

## 4. The script

Times are from the finished reel. Words are as in the BBC transcript published by PBS Frontline
(https://www.pbs.org/wgbh/pages/frontline/shows/royals/interviews/bbc.html).

| Time | Who | Words | On screen |
|---|---|---|---|
| 0.40-3.26 | Martin Bashir | "And with a husband who was having a relationship with somebody else?" | Label "When Princess Diana / spoke about Camilla" (0.57-4.23) |
| 3.30-6.22 | Diana | "With a husband who loved someone else, yes." | |
| 6.56 | - | Cut: her smile | |
| 6.86-7.72 | Bashir | "You really thought that?" | |
| 8.12-10.42 | Diana | "Uh, uh. I didn't think that, I knew it." | "uh, uh" is not subtitled |
| 10.52 | - | Cut: a tighter close-up, about a minute later in the interview | |
| 10.82-14.86 | Bashir | "Do you think Mrs Parker-Bowles was a factor in the breakdown of your marriage?" | |
| 15.86-19.28 | Diana | "Well, there were three of us in this marriage, so it was a bit crowded." | Label "Read her own words / link in comments ↓" (Facebook) or "... / tap our name ↓" (YouTube), 15.88-21.00 |
| 19.28-21.00 | Diana | Her smile. The sound fades out over the last 0.6 s. | |

## 5. Is the cut honest?

- **The words:** each exchange runs as she said it. No words are joined into a sentence she did not say.
- **The order:** the three cuts are in the interview's own order.
  - Between cuts 1 and 2, 2.5 s of her silent smile is left out. The pause after "yes" goes from 3.3 s to 0.8 s.
  - Between cuts 2 and 3, about 60 s is left out. In it she says how she knew ("a woman's instinct") and how she was
    isolated.
- **The meaning:** putting the exchanges side by side links "someone else" to Mrs Parker-Bowles. The interview makes
  the same link itself: that question comes a minute later, in the same part of the conversation.
- **The subtitles:** the speech recogniser hears "Was a husband...". The transcript says "With a husband...", and we
  follow the transcript.
- **The sound:** her speech in cuts 1-2 is raised 1.98 dB to match cut 3, because the room level drifted. The whole reel
  is then set to -14 LUFS. Nothing else is changed.
- **The picture:** cropped to 9:16 on her face (OpenCV face tracking, checked by eye) and upscaled. There is no colour
  grade.

## 6. Checks passed

- **Format:** both files are 1080x1920, 25 fps, 525 frames (21.00 s), with AAC 48 kHz stereo sound.
- **Loudness:** -14.1 LUFS integrated, LRA 4.4 LU, true peak -1.5 dBFS, in both files.
- **Sound joins (6.56 and 10.52):** the largest sample steps are 0.0045 and 0.0051. The speech around them reaches
  0.027-0.030 (99th percentile). No clicks.
- **Words:** faster-whisper medium.en on the finished Facebook file hears all six lines in order. Every subtitle starts
  within 0.05 s of its first word.
  - The one exception is "With" at 3.30, which the recogniser misplaces. Its time comes from her voice pitch (about
    220 Hz; Bashir's is about 118 Hz).
- **Pictures:** a sheet of 24 frames (0.00-20.96) shows the labels, subtitles, watermark, both cuts and the framing are
  right. The build checks that every subtitle and label line is no wider than 78% of the frame.
- **Fixed during these checks:**
  1. A tape bar ran across her neck for 3 frames right after the first cut. The cut now starts 3 frames later. A scan of
     all three cuts found no other bar like it.
  2. The one-line subtitle "so it was a bit crowded" overlapped the red label. One-line subtitles now move up while a
     label is on screen.
  3. Her first subtitle came 0.6 s after her first word. It now starts at 3.30.

## 7. Posting package

Facebook caption:
```
The moment Princess Diana spoke about Camilla. (BBC Panorama, 1995)

📖 On tapes she secretly recorded for Andrew Morton, she told the story of her marriage in her own words. Read them - link in the comments 👇

As an Amazon Associate I earn from qualifying purchases.
```

Facebook first comment (pin it):
```
📖 Diana: Her True Story - In Her Own Words 👉 https://lnk.bio/TheClassyElegance

As an Amazon Associate I earn from qualifying purchases.
```

YouTube title:
```
Princess Diana on Camilla: "There were three of us in this marriage"
```

YouTube description:
```
Princess Diana, BBC Panorama, 20 November 1995: "Well, there were three of us in this marriage, so it was a bit crowded."

📖 Her side of the marriage, in her own words: tap our name, then the first link.

As an Amazon Associate I earn from qualifying purchases.
```

YouTube pinned comment:
```
Her side of the marriage, in her own words 📖 Tap our name, then the first link.

As an Amazon Associate I earn from qualifying purchases.
```

## 8. How to post

**Facebook**
1. Post the Facebook file as a Reel on the Page, with the caption.
2. Straight after, add the first comment with the link, and pin it.
3. Optional: if the Page uses ManyChat, add a "Comment BOOK" automation that sends the same link by message. Then add
   "Or comment BOOK and we'll send it to you." to the caption.
4. Don't post the 19M copy again. Every post is a new cut.

**YouTube**
1. Check that the first link on the channel page is lnk.bio/TheClassyElegance. "Tap our name" leads there.
2. Upload the YouTube file as **Private**, with the title and description.
3. After 10-30 minutes, open YouTube Studio → Content → the video → Checks (copyright).
4. If there is no claim, or a claim that only takes the ad money: make it Public and pin the comment. If it is blocked
   worldwide: leave it Private and tell me.

**Scheduled (11 Dec 2026):** YouTube `a5bQF1a7SW8`, Private with publish time 11 Dec 17:30 UTC (12:30 pm ET),
processed and checked. Facebook: the owner posts at the same time. Pinterest: a picture pin (her smile after "a bit
crowded", with the quote), not a video pin, because the sound is BBC Panorama audio. Pin id in
`../day-2026-12-11/README.md`, section 4.

## 9. The next 30 days

**The goal and the honest math**
- 10M views and 100,000 clicks means 1 click for every 100 viewers. Today we get about 1 for every 10,000.
- 60 reels at our median of about 22,000 views make about 1.3M views. 10M needs a few reels to break out past 1M. wedotv,
  a much bigger page, gets about 1 reel in 12 past 1M.
- No single reel does this. The month tests two things: does this format bring views, and does the comment link raise
  clicks per viewer?

**Every day**
- 2 new reels, each built like this one: a different real moment, our own cut from a full source.
- Each reel goes up twice: as a Facebook Reel and as a YouTube Short, with its own label version.

**The format (from this reel)**
- 15-21 s.
- One question and her answer, uncut.
- A red opening label that names who and what in about 5 words.
- Subtitles, no music.
- The ask: a 5-second label over her payoff line, then the link in the first comment (Facebook) or "tap our name"
  (YouTube).

**Measure at 24 h and 72 h**
- For each reel: views, average watch time, shares and link clicks. Clicks come from lnk.bio's stats or the Amazon
  Associates report by day.
- A separate Amazon tracking ID for Facebook would show which platform sells.
- A reel at 3 times our median or more: the next moment from the same story within 2 days.
- Two reels in a row under half our median: drop that kind of moment.

**The next moments to check and build**

Each one gets the same proof check before it is built: its views on other pages and our own past numbers.

1. Panorama 1995: "How did you know it?" / "...a woman's instinct... you just know." (the minute this reel leaves out)
2. Panorama 1995: "There's no better way to dismantle a personality than to isolate it."
3. Panorama 1995: "I'd like to be a queen of people's hearts."
4. Panorama 1995: "She won't go quietly, that's the problem."
5. The engagement interview, 1981: asked if they are in love, Diana says "Of course!" and Charles adds "Whatever 'in love'
   means."
6. Prince Charles, Dimbleby interview, 1994: faithful "until it became irretrievably broken down".

We skip moments that wedotv posted on Facebook recently, for example "I don't want a divorce" (2 Nov).

## 10. How it was made (to rebuild)

1. Get the interview's link: `yt-dlp -g -f "bv*[height=720]+ba/b[height=720]/hls-720/b[height>=480]"
   https://www.dailymotion.com/video/x9mukpk`.
   - It printed one HLS link with picture and sound together.
   - Dailymotion's format names change between requests; this selector worked.
2. Cut 1280-1395 s and re-encode it: `ffmpeg -ss 1280 -t 115 -i <url> -c:v libx264 -crf 10 -c:a pcm_s16le x9d.mkv`.
3. Fonts: Montserrat variable fonts (`Montserrat[wght].ttf`, `Montserrat-Italic[wght].ttf`) from github.com/google/fonts,
   ofl/montserrat.
4. Build: `python3 build.py x9d.mkv <fonts dir> <out dir>`. It writes `final_fb.mp4` and `final_yt.mp4`.
   - `picture.mkv` (the framed picture) is kept between runs. Delete it to redo the framing.

Sources and rights: `SOURCES-LOG.md`. The BBC footage is **unresolved**; the owner decides, which is why YouTube goes
Private first.
