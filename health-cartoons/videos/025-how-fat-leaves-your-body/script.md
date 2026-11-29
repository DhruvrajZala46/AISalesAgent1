# 025 - Where Does Fat Go When You Burn It? (16:9, 148.5 s)

Status (29 Nov 2026): **v2** (after the user's audit of v1): voices recast, every audited beat re-staged, Higgsfield backgrounds. See LEARNINGS rows 35-36.

**Reference:** the user's mp4 "How Fat Actually Leaves Your Body" (854x480, 24 fps, 148.5 s, -8.3 LUFS). It is a 2D/3D comedy explainer
with no burned-in captions.

**How it was studied:**
- frames every 0.5 s (`pairsheet.py` puts ours above theirs);
- 55 hard cuts found by frame difference;
- whisper word timings;
- a sound map from a demucs split plus AudioSet labels on every effect hit (LEARNINGS row 34);
- voice pitch per line.

**What we copy, and what we don't:**
- **Copied:** the hook, beats, scene order, staging, shot sizes, cut times, line timing, gags (the toe-ring kiss, the battery, the
  mouth full of space, the van, the "surprise" open loop, the lungs' prank, the sweat-drop payoff), colour palette, SFX moments and
  the quiet music bed.
- **Ours:** every drawing (all code), the voices, the music and SFX files, and the wording. Each line keeps the reference's meaning
  and length but uses our own words, because a word-for-word copy of their script and character designs risks copyright and
  reused-content strikes. This is the repo rule in CLAUDE.md.

**Facts (checked):**
- When fat is burned, fatty acids travel in the blood to working muscle. There they are broken down by beta-oxidation into
  acetyl-CoA, which enters the Krebs cycle.
- That releases energy and leaves carbon dioxide and water.
- About 84% of the fat's mass is breathed out as CO2. The rest leaves as water through urine, sweat, breath and other fluids
  (Meerman & Brown, BMJ 2014).

## Cast v2 (eleven_v4, one light Latin-American comedic tone; flow qzswI3gpcVBx7BW3RTUE, 2 takes per line; `voices.txt`)
| Role | Voice | Voice ID | Pitch shift |
|---|---|---|---|
| Narrator, exerciser | Pedro - Warm & Charismatic Latin Voice | Dn7kHvEWEQXbRGLGqWJV | 0 |
| Blood | Ivan | IP2syKL31S2JthzSSfZH | +2.5 st |
| Lord Belly Fat | Paul Urbina #3 | r2goToszgNLUzvFARGqy | -1.5 st |
| Fatty Acid | Andres - Relaxed & Friendly | CR5fqDWc0nqGXKY6jm0K | +2.5 st |
| Muscle | Pablo Marshal | OhisAd2u8Q6qSA4xXAAT | 0 |
| CO2 | Leon - calm warm soothing | 9I8OM7BKDhhx93fHDyDo | 0 |
| H2O | Voz Denisse | JLjbyFxQ9y50fnjDTvoD | 0 |
| Lung workers | Luis Carlos - Northern Mexican Accent | 5sPGxVw5vqj7a08c5Xbw | +0.5 st |
| "WHAAAT?!" | Pedro + Ivan + Paul layered | - | - |

## v2 staging fixes (each one checked next to the reference frame at the same second)
- 0:08 the dive lands on the belly button. 0:34 Blood kneels behind the raised toe, holds the ring with both hands and kisses the gem (hearts, MWAH).
- 0:38 the navel strains and pops the orb, which flies at the camera, drops into the next shot and splats into Fatty Acid. 0:42 hands meet in the middle.
- 0:53 Fatty Acid and Blood come out of the muscle room's organic doorway together. 1:06 Fatty Acid arcs into the open mouth (clipped by the lips), the cheeks bulge.
- 1:10 labels sit clear of the tongue. 1:12 the Muscle puffs its cheeks and spits CO2 and H2O out of its mouth. No yellow zigzag bar. 1:23 hands meet.
- 1:24 the van is empty until each one boards by the sliding side door; then their window head appears (no clones).
- 1:36 CO2 steps out of the side door and walks up the road into the tunnel. 2:00 the lung workers have arms; one holds a grey remote and presses the red button; CO2 is pulled up into the funnel.
- 2:18 a readable shoulder, arm, elbow and hand on the handlebar; the drop slides down and drips off the elbow; 2:23 a crown splash and a smiling puddle.
- Every shot has a slow camera push and drift, so fewer frames are frozen.

Takes are picked by whisper accuracy, then pitch range (`takes/scores.json`). Each line is placed at the reference's start time, or
right after the previous line if that one runs long, and is sped up by at most 25% to fit its slot (`prep_voice.py`, `voice_proc.json`).

## Lines: the reference's meaning, our words (start times in our video)
| # | Start | Who | Our line |
|---|---|---|---|
| 1 | 0.08 | Narrator | Here's something wild: when you exercise, the fat you burn actually leaves your body as gas and water! |
| 2 | 5.46 | All | WHAAAT?! |
| 3 | 6.57 | Narrator | Let me show you how it goes. |
| 4 | 9.92 | Blood | Your Majesty, Lord Belly Fat... the brain sent me here with a huge request. |
| 5 | 15.22 | Lord Fat | Don't tell me. You're out of sugar again, and now you want a little piece of my energy. |
| 6 | 20.88 | Blood | Exactly, Your Majesty. The muscle is almost out of power. |
| 7 | 24.22 | Lord Fat | Then show me some respect. Kiss my toe ring... and you'll get what you came for. |
| 8 | 30.20 | Blood | Ugh... the things I have to do just to help this guy lose weight. |
| 9 | 34.20 | Blood | Mwah! |
| 10 | 35.04 | Lord Fat | Mmm. Very well. Hnnnngh! |
| 11-13 | 40.46 | Fatty Acid | Yo, yo, yo! What's up, Blood? / Fatty Acid. Good to meet ya! / Nothing left for me here. Let's roll when you're ready. |
| 14 | 47.10 | Blood | Thank you so much, Lord Fat! See you next time! |
| 15-16 | 53.66 | Fatty Acid | Hey hey! It's me! / I made it! Blood got me here as fast as he could. |
| 17 | 59.12 | Muscle | Finally! I'm down to one percent battery! |
| 18 | 63.80 | Fatty Acid | Okay, say "aah" then! |
| 19 | 73.02 | Muscle | Whoa! Yes! Now I can keep on pumping! |
| 20-22 | 77.30 | CO2 / H2O | Hey there. I'm CO2, nice to meet you. / I'm H2O, but my friends call me Water! / Water it is. Cool. |
| 23 | 84.37 | Blood | Okay team, let's move, we've still got a long way to go! |
| 24-25 | 90.76 | Blood | First stop: the lungs! / Okay CO2, this is where you get off. |
| 26 | 95.15 | CO2 | Huh, that was a quick trip... but that's fine. Take care, guys! |
| 27 | 100.52 | H2O | And where are you dropping me off? |
| 28 | 102.34 | Blood | How do you want to leave? Pee, sweat, or... surprise? |
| 29 | 107.28 | H2O | Hmm... surprise me! I wanna see what happens! |
| 30 | 110.52 | Blood | Okay... surprise it is! |
| 31-32 | 113.94 | Lung worker | Come on in, right this way. Don't be scared. / Just stand on that platform and count to five. |
| 33 | 119.32 | CO2 | Okay... here goes. One... two... (then sucked up: "Whoa-aaah!") |
| 34 | 123.51 | Lung workers | Hahaha! Works every time! |
| 35 | 125.6 | Exerciser | (panting, long exhale) |
| 36-37 | 128.4 | CO2 | Whoa! I'm out! I'm free! / Next stop: photosynthesis! See ya, amigo! |
| 38 | 134.5 | Exerciser | Ahh, that feels good... there goes a little of my fat. |
| 39-40 | 138.30 | H2O | Hey! I'm free too! / Wheee! Subscribe for more! |

## Shot timeline (cut times = the reference's; `build_audio.py` EV, `parts_025.js` SHOTS)
| Time | Set | Shot |
|---|---|---|
| 0.0-1.45 | Room | Exerciser close-up, panting and sweating (room blurred behind) |
| 1.45-2.67 | Room | Pull back to the wide: exerciser pedalling the grey bike, blue wall, blinds, wooden floor |
| 2.67-6.38 | Infographic | Yellow-tinted room, navy silhouette; glow on the belly, yellow arrow, grey cloud, blue drop; **"WHAT!!?"** burst at 5.4 |
| 6.38-9.0 | Room | Wide, then a fast dive into the belly (8.0-9.0) |
| 9.0-30.0 | Fat cave | Blood at the porthole door; Lord Belly Fat towering; close-ups back and forth; the energy orb on his fingertip; tilt down to the toe ring with sparkles |
| 30.0-39.6 | Fat cave | Blood sighs, walks over, kneels and kisses the ring; Lord Fat strains; the navel pops a glossy orb |
| 39.6-50.75 | Fat cave | The orb lands and forms Fatty Acid; handshake; wide; Blood waves; both leave by the door, which slams |
| 50.75-53.33 | Room | The exerciser keeps pedalling |
| 53.33-68.4 | Muscle | Fatty Acid comes in, Blood drops in; the huge tired Muscle with its tongue out; battery **1%**; "say aah"; Fatty Acid jumps into its mouth; chewing |
| 68.4-71.9 | Mouth | A starry space inside the mouth: **BETA OXIDATION**, **ACETYL CoA**, **KREBS CYCLE** pop and float |
| 71.9-77.0 | Muscle | CO2 and H2O pop out; a yellow burst; battery 4% -> 7% -> **54%**; the Muscle is hyped |
| 77.0-87.3 | Muscle | CO2 and H2O meet (CO₂ and H₂O labels), handshake; everyone heads for the red van |
| 87.3-90.3 | Bloodstream | The red van drives through floating red cells, bubbles trailing |
| 90.3-114.3 | Lung road | The van skids in beside the tunnel with the lungs sign; window close-ups; CO2 hops out and walks into the tunnel; "pee, sweat, or surprise?" with three fingers; H2O smirks; the van leaves; the lungs sign |
| 114.3-125.1 | Lungs | A worker hugs CO2 and walks him over; the funnel room: CO2 on the platform counts, the button, he is sucked up; the workers laugh |
| 125.1-137.7 | Room close-ups | The exerciser breathes out and CO2 floats free; CO2 close-up; the exerciser smiles |
| 137.7-148.5 | Skin / room / floor | The sweat drop is H2O (the surprise payoff): it slides down the skin, drops, splashes on the wooden floor; **SUBSCRIBE!** with an arrow |

## Sound (reference's map -> ours)
- **Music:** the reference has a pizzicato strings and double-bass bed about 27 dB under the voice. We use Mixkit 508 "Jazz 2" (double
  bass, cello, strings) at the same level.
- **Effects at the reference's moments:** bike whirr; a pop and whistle for the infographic; an impact and boing on WHAT; a whoosh and
  low boom into the belly; fat squelches; a chime for the orb; sparkle bells on the ring; a kiss pop; a wet pop and slap for the orb;
  a boing on the handshake; a door slam; low-battery beeps; a boing for the jump, a gulp and crunchy chewing; bubbling in the mouth;
  a pop for CO2 and H2O; a power-up arpeggio; whistles on the labels; footsteps; engine hum and bubbles; a tyre screech and bubbles;
  footsteps into the tunnel; a suspense chime; an engine rev; a button click, a rising vacuum whoosh and a yell; the exhale whistle;
  a slide-whistle zip and splash; an outro pop and chime.

## Upload block
**Title:** Where Does Fat Go When You Burn It? 😮

**Description:**
When you burn fat, it doesn't just "melt away". Most of it leaves your body as carbon dioxide you breathe out, and the rest as water. 💨💧
Follow Blood, Fatty Acid, CO2 and H2O on their trip from your belly to your muscles and out through your lungs and your sweat.
Fact check: about 84% of burned fat leaves as CO2 through the lungs, about 16% as water (Meerman & Brown, BMJ 2014).
A cartoon for general education, not medical advice.
#fatloss #weightloss #exercise #humanbody #animation #health #science

**Tags:** where does fat go, how fat leaves the body, fat loss explained, how do you lose fat, fat burning, weight loss science,
CO2 and water, beta oxidation, krebs cycle, body cartoon, health animation, GiggleMD

## Checks on the final file (v2, same tools on ours and on the reference)
| Measure | Reference | v1 | **v2** |
|---|---|---|---|
| Size / frame rate / length | 854x480, 24 fps, 148.5 s | 1920x1080, 30 fps, 148.5 s | **1920x1080, 30 fps, 148.5 s** |
| Loudness | -8.3 LUFS | -10.4 LUFS | **-10.6 LUFS** (peak -0.2 dBFS) |
| Music + SFX under the voice | -26.8 dB | -27.9 dB | **-27.3 dB** |
| SFX hits a minute | 64 | 65 | **63** |
| Still frames | 36.9% | 54.6% | **24.8%** (target was under 25%) |
| Drawing changes a second | 19.2 | 14.6 | **25.7** |
| Outline at 720 px | 3.0 px | 4.0 px | **3.0 px** |
| Words recognised by whisper | - | 295 of 318 | **290 of 318**; the misses are sounds (Ugh, Mwah, Mmm, Hnnngh, the yell, the laugh, the pants), spellings (1 percent, wanna, pea/pee), "toe ring" heard as "toe-rate" and "Fatty" as "Batty" (same takes as v1) |

**Still different, honestly:**
- The backgrounds are now image-generated 3D clay plates (Higgsfield). The characters are still our flat code drawings, so they sit on top of the
  3D sets in a different style from the reference's characters.
- The master is about 2 dB quieter than the reference, which clips.
