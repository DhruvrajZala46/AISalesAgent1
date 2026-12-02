# How the channel's videos look, cut and sound (measured, 2 Dec 2026)

These measurements come from the 4 reference videos the user uploaded:
- A: "8 Things Elegant Ladies Never Wear";
- B: "How to Instantly Look More Elegant & Expensive";
- C: "The Most Elegant & Easy Hairstyles";
- D: "How to Dress Elegant".

Voice and music were split with Demucs (htdemucs, two stems) on 150 s of each video. Then every number below was measured on
those stems and on the frames. The work files are in the work folder: `et4/qc`, `et4/sep`, `et4/music` and `et4/voices`.

## Visuals

**Source of the footage**
- Vertical social clips: Pinterest copies of Instagram/TikTok reels.
- Free stock sites and AI clips are never used.

**Layouts (1920x1080)**

| Layout | Measured position |
|---|---|
| Single panel | Centered, full height, about 700 wide |
| Pair | Centered, 606 wide each |
| Three panels | Full-bleed thirds |
| Color dots | 3 dots at the clip's top-right |
| Quote split | Inset clip on the left (60,44,556,988), quote centered on the right |
| Quote alone | On caramel |
| White number cards | Written on in script |
| Title | Over a full-screen clip |

The background is a moving caramel gradient. The logo sits in the top-left corner at about 140 px.

**Fonts**
- Cards and script words: Great Vibes (made a touch heavier).
- Quote serif: Playfair Display, weight about 450.

**Motion**
- The first panel of a scene grows from about 45% at the center (about 0.9 s).
- Later panels unfold from their top-left corner (about 0.4 s).
- A point ends like this: the panels dissolve into the caramel (0.8 s), the caramel turns white (0.5 s), the white holds, and the card text writes on (1.2 s).

**Cuts:** A 5.2 a minute, B 5.8, C 11.1, D 10.3. The median shot is 2.9 to 5.3 s.

## Music

**One track:** A, B and C use the same recording.

| Comparison | 20 s chroma match | Meaning |
|---|---|---|
| A vs B | 0.99 | Same recording |
| A vs C | 0.98 | Same recording |
| A vs D | 0.69 | Same style |

**Character**
- Soft piano with pads and a low pulse.
- 84 to 86% of the energy sits below 150 Hz.
- About 1.8 note onsets a second.
- The level is steady (it varies about 3 dB).

**Level under the voice**

| Video | Music under the voice |
|---|---|
| A | 15.0 dB |
| B | 18.6 dB |
| C | 21.7 dB |
| D | 21.3 dB |
| **Mean** | **19.2 dB** |

There is no ducking: the music is within 2 dB of the same level in pauses and under speech.

## Sound effects: none

- At the cuts, the music stem shows a top-1% transient at:
  - A: 1 of 13 cuts;
  - B: 0 of 12;
  - D: 1 of 25.
- Chance alone would give 0.8 to 1.8.
- C had 7 of 24. Six of them are tonal and the same level as the identical track in A at that moment, so they are piano notes, not effects.
- One isolated accent each in A (74 s) and C (70 s) is not a pattern.

So the new video has **no sound effects**.

## Voice (the narrator)

**Measured on the narrator**
- Pitch: median 153 to 163 Hz.
- Pace while speaking: 167 to 189 words a minute.
- Pauses:
  - after a sentence: median 0.78 to 0.86 s;
  - short pauses: about 0.20 s;
  - pauses take up 25 to 32% of the time.
- Pauses around a "Number one, ..." title: about 2.1 s before the first title and about 0.8 to 1.1 s after it.

**This video:** Kokoro af_heart (the user's choice).
- Every sentence is joined with the channel's pauses:
  - after a sentence: median 0.82 s;
  - short pauses: 0.20 s;
  - pauses take up 28% of the time.
- 2.0 s before "Number one", 1.3 s before each later title, 0.92 s after each title.

## The music chosen for this video

41 openly licensed tracks were ranked by CLAP audio similarity to the channel's own bed:
- Kevin MacLeod (incompetech);
- Scott Buckley.

The two closest by the same composer:
- **"Midvinter"** (0:00 to Number three) and **"A Kind Of Hope"** (from Number three), by Scott Buckley, CC BY 4.0.
- Credit goes in the description (his licence asks for it there).

How the bed is mixed:
- EQ: +3 dB at 110 Hz and -4 dB above 3 kHz, toward the channel's dark bed.
- 3 s crossfade on the dissolve into the Number three card.
- 19.2 dB under the voice.
- No ducking, no effects.
