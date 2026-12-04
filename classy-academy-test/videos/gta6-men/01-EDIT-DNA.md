# How the channel's videos look, cut and sound: re-check for the GTA 6 video (4 Dec 2026)

The user asked for a fresh, careful analysis of every video before this edit. They also said the last video's music
was not good and that it had too many sound effects.

## What was analysed

| Evidence | Videos |
|---|---|
| The full video file: frames, cuts, music (split from the voice with Demucs) | 8 uploads: A "8 Things Elegant Ladies Never Wear" (1.2M), B "How to Instantly Look More Elegant & Expensive" (706K), C "The Most Elegant & Easy Hairstyles" (958K), D "How to Dress Elegant" (641K), E "7 Things Elegant Ladies Never Do in Public" (504K), F "6 Old Money Wardrobe Essentials" (70K), G "The Most Elegant And Expensive Looking Color Combos", H "7 Things Elegant Ladies Never Share" (76K) |
| YouTube storyboard frames and transcripts (October, `VISUAL-EDITING-DNA.md`) | all 30 long uploads |

YouTube refuses downloads from this machine ("Sign in to confirm you're not a bot"), and vidIQ has 0 credits, so the
other 22 videos could not be measured frame by frame this time.

## Music: the exact tracks, found by Shazam

| Track | Where it plays (Shazam samples matched) | What it is |
|---|---|---|
| "Error (Special Version)", listed as Santi Cat | A 3/3, B 3/3, C 3/3, E 2/3, H 1/3 | Listed on the label "Cat Rhythm Record", released 18 Feb 2026, ISRC QZTAY2419273. That is later than the videos, so this listing is a re-upload. The original title is unknown. |
| "October 22nd", Vendla (album "Autumn Diaries", 2021) | D 3/3, F 1/3 | **Epidemic Sound** (label in Shazam's record). Deezer preview check: 0.91 match to D's stem. |
| unknown | G 0/3 | |

- **What the main bed sounds like:**
  - An audio model (CLAP) labels it "smooth lounge jazz" or "café jazz" in A and E alike.
  - Its sound is soft piano over a plucked bass line (sustained notes at 64-128 Hz on the spectrogram), with no drums.
  - 48% of the energy is below 150 Hz.
  - The key is D.
  - It is steady: loudness range 6.3 LU.
- **Why the last video's bed missed:**
  - "Echoes of Home" (Scott Buckley) is labelled "romantic piano ballad".
  - It has only 10% of its energy below 150 Hz.
  - It swells a lot (loudness range 12.1 LU). Swells like these can sound like effects under a calm voice.
- **Level:** 19 dB under the voice on average, with no ducking (measured in `videos/elegance-tips-4/01-EDIT-DNA.md`).

## Sound effects: none

- **Method:** the music stems were checked at every cut, for A to D (December), for E, and now for F, G and H.
- **Result:** F is at chance level (7 against 5.9). G (7 against 4.1) and H (6 against 3.8) are slightly above chance.
- **What those spikes are:** very short broadband clicks, the clip's own sound or a separation artifact. Whooshes,
  which are wider noise sweeps, do not appear.

**So the video has no sound effects.**

## Visuals

- **Sources:**
  - vertical social reels (Pinterest copies of Instagram/TikTok posts);
  - film and TV scenes (H: a candlelit dinner scene, a "Friends" scene, a classic film close-up of a man in a suit);
  - public figures (H: Kate Middleton at Wimbledon).
- **Men appear when the line is about them** (H 0:03, 6:33-6:36). So couples and men are on-DNA for this topic.
- **Layouts**, as measured before:
  - full-screen clips;
  - a title over a clip (a small serif top line plus the title in serif and script);
  - a framed single clip that grows on cream or white;
  - white number cards written on in script;
  - pairs and thirds on the moving caramel;
  - a quote beside a clip on caramel;
  - a white split (clip left, the phrase in black italic serif on the right);
  - a white quote card (a serif line, then a script line).
- **The ending** (checked on all 8):
  - **7 of 8 end on a white card with the small logo**. Old Money is the one dark card. The last video used a black card: a
    mismatch, fixed here.
  - A, C and D use the same final shot before the card: a woman sitting by a big window with coffee. This video ends
    on a calm window shot of its own.

## Cuts (hard cuts found by scene detection; dissolves are missed, so A, B and E read low)

| Video | Length | Cuts per minute | Median shot |
|---|---|---|---|
| A | 8:50 | 3.3 | 7.1 s |
| B | 8:45 | 3.4 | 3.0 s |
| C | 8:14 | 8.9 | 3.4 s |
| D | 8:37 | 7.5 | 5.5 s |
| E | 6:34 | 3.2 | 3.4 s |
| F | 4:15 | 12.0 | 4.1 s |
| G | 5:46 | 10.2 | 3.2 s |
| H | 8:01 | 10.1 | 4.9 s |

The storyboards give about 10.6 new pictures a minute. For this 5:40 video that means about 60 picture changes.

## Voice
Kokoro af_heart at 0.86, joined with the channel's measured pauses:
- 0.72 s after a sentence;
- 2.0 s before "Number one";
- 1.3 s before the other titles and before "And if there's one thing...";
- 0.92 s after a title.

Total 5:40, with speech ending at 5:30. "GTA 6" is spelled "GTA six" for the voice, because Whisper heard the other
spellings as "GTS", "GTI" or "GT, A6".

## The music chosen for this video

The channel's own tracks cannot be licensed here:
- "Error (Special Version)": the original is unknown;
- Vendla "October 22nd": Epidemic Sound, which needs the channel's own subscription.

**How the replacement was found:** 214 openly licensed (CC BY / CC0) jazz and lounge tracks from the Free Music Archive
were ranked by CLAP audio similarity to the channel's own music stems. Then each was checked for drums, steadiness
(loudness range) and low end.

| Track (Ignacio Tapia Carmagnani, album "Summer Is on Its Way") | Similarity to the channel bed | Loudness range | Drums |
|---|---|---|---|
| "Our Open Sky" (0:00 to Number five) | 0.714 (the best of 214) | 6.7 LU (channel 6.3) | none |
| "First Flowers in the Sun" (from Number five) | 0.703 (0.702 to Vendla) | 5.8 LU | none |

- **License:** both CC BY 4.0, checked on each track's own page. The credit goes in the description.
- **Join:** one 3 s crossfade at 3:06, on the dissolve into the Number five card, at the closest harmonic match (chroma
  0.91).
- **Mix:** 19.2 dB under the voice and the same level in pauses (no ducking), no effects.
- **If the channel has an Epidemic Sound subscription,** Vendla "October 22nd" is the channel's own exact track and can
  replace this bed at the same level.
