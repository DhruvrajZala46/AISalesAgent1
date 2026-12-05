# Stage 3 - Build the video

Only after the user approved the script. Quality over speed, always: every clip is looked at
frame by frame against the words it sits under. Never guess.

Read first: `classy-academy-test/edit-style-measured.md` (measured on all 37 uploads) and
`classy-academy-test/how-you-edit.md` (the #1 video, second by second). Where they differ on music
level, `edit-style-measured.md` wins (it is the later, separated-audio measurement: ~12 dB under).

## The rules that never change

- **Real footage only. Never AI clips.** The channel has never used them and never will.
- **Every clip researched and logged** (`ASSET-RESEARCH-GUIDE.md`, `videos/<slug>/SOURCES-LOG.md`). Credit is not
  permission. **Each clip used once** per video.
- **No sound effects.** None were found in any of the channel's videos.
- **Music:** one soft solo-piano bed, steady ~12 dB under the voice, no ducking, no lifts in
  pauses, fades in with the first word and out after the end card. Mixkit "Classical 4/5/9/10" by
  Jonny S. (tracks 711, 712, 716, 717, free licence).
- **Voice:** Kokoro `af_heart`, speed **0.80**. Voice at about -17.7 LUFS before the master;
  master to -14 LUFS, true peak -1 dB.
- 1920x1080, 30 fps, delivered at full 1080p (Gofile link + CREDITS.txt).

## Work folder

Media never goes in git. One folder per video in the scratchpad:

```bash
bash classy-academy-test/workflow/setup.sh <scratchpad>/<slug>     # once per video
cd <scratchpad>/<slug>; T=/home/user/AISalesAgent1/classy-academy-test/workflow/tools
cp /home/user/AISalesAgent1/classy-academy-test/videos/<slug>/beats.txt .
echo "<the video title>" > title.txt
```

## Step 1 - The voice

```bash
cp beats.txt beats_tts.txt     # then fix pronunciations in beats_tts.txt only (e.g. "centimetres" -> "centimeters")
python3 $T/tts.py              # tts/c001.wav ... one file per line
```

Listen to every line that has a name, a foreign word or a number. Re-generate a line by deleting
its wav and running `tts.py` again.

Then the word timing (so each picture lands on the word it shows): `pip install faster-whisper` once, then
`python3 $T/words.py <scratchpad>/models` -> `words.json` (the base.en model downloads once, ~150 MB).

## Step 2 - The shot list

For every beat, write what the viewer must SEE while each noun is said (audio = visual, word by
word). Bad first, good second. Women of different ages, sizes and skin tones in every group.

## Step 3 - Sourcing (Pinterest videos, then TikTok/Instagram try-ons via Pinterest)

```bash
python3 $T/pin_search.py whiteshirt="white shirt jeans ballet flats outfit video" cafe="paris cafe terrace woman video"
#   -> pin/<tag>.json + pin/sheet_<tag>.jpg (contact sheet of every video pin)
```

Open every sheet. Write candidates into `picks.md` (`b11 swaps: loafers37 loafers1 kitten23`),
with `SKIP:` lines for rejects and `DUP:` notes for the same clip found twice. Then:

```bash
python3 $T/dlpicks.py         # downloads every key named in picks.md -> raw/<key>.mp4 + raw/meta.json (creator, user, pin url)
python3 $T/shots.py sh        # scene cuts -> shots.json + sh_N.jpg sheets (one frame per shot, with time ranges)
python3 $T/grid.py x          # contact sheets, one frame per shot, to check content
```

## Step 4 - Checks on every clip (all of them, before it goes in the edit)

1. **AI scan:** `python3 $T/aiscan.py` -> `aiscan.json`. Score >= 0.40 = do not use, unless you
   open the full-size corner frames, see no sparkle, and write the key and why in `aiok.txt`.
   The build refuses any flagged clip that is not in `aiok.txt`.
   Then `python3 $T/shotlen.py ASSET-REGISTER.csv raw`: AI video tools export 24 fps clips cut into shots of exactly
   5, 6, 8, 10 or 15 s. View every LOOK at full size and replace it unless it is clearly real (a polished AI clip
   passed the watermark scan in the Christmas video; `LEARNINGS.md`).
2. **By eye:** AI tells - waxy skin, morphing hands or jewellery, text that melts, a too-perfect
   cinematic look, "AI" in the pin text, content-farm accounts, uploader names with gemini / veo /
   sora / ai in them (`raw/meta.json`). When in doubt, leave it out.
3. **Content:** frame by frame, the clip shows exactly what the words say (the piece, the colour,
   the action). Shot sheets show one frame per shot only, so look INSIDE each take too:
   `python3 $T/strips.py st/a key1 key2 ...` (a frame every ~2 s) and `key:a:b` to zoom on a before -> after.
   Write each verified segment in `ok.txt`: `loafers29 1.0-9.2 : camel loafers walking, cobbles (b10)`.
4. **Quality:** no watermarks over the subject, no big text overlays, no low-res (`L` on the grid),
   HDR clips are tone-mapped automatically, no logos of luxury brands.

## Step 5 - The edit (`edit.py`)

**For speech, behaviour and habit videos (since Oct 2026): the creator's own teaching layouts.** Measured in her
"6 Ways to INSTANTLY Sound More Elegant" (`../VISUAL-EDITING-DNA.md`); full example and helpers:
`../videos/speak-elegantly-2/edit.py`.
- `card()`: a white card per habit.
- `quote()`: the reason or payoff as one sentence on caramel.
- `framed()` + `phrase()`: a rounded framed clip on cream with the exact words in script beside it (struck-through
  "before", script "after"). This is the layout of Part 1's replay peaks.
- `word_card()`: one word alone ("Like", "Just.", "Pardon?").
- `comment()`: a viewer's comment quoted, with no name.
- `full()`: full-screen scenes for the place.
- `FILMAUDIO` + `gaps.json`: a named woman heard in her own (rights-logged) footage.

These layouts are drawn only by the browser renderer (`npx hyperframes render`, about 2.3 frames/s here, ~95 min for
8 min). `ffr.py` does not know the cream, framed or phrase layers yet.

**Default since the body-shape video (Oct 2026): the "demo" edit.** Evidence: `videos/body-shape/edit-evidence.md`
(the topic winners' replay peaks + the 79-video study); full example: `videos/body-shape/edit.py`.
1. White number card per point (unchanged), point 1 by 0:30.
2. **One real woman per point** in one frame on the left (`demo([(C(key,a,b), t), ...], t_end)`), doing the tip on
   herself: her mistake (brief) -> her fix (long) -> her walking off happy. Never 6-8 women from 6-8 creators in one point.
   Search with the word "video" in every query, and look for creators' own do/don't or before/after reels.
3. **The tip drawn on her at the word** (measured on full frames with a 160 px grid: `fr.py`, 720x1280 space):
   `hline`/`vline`/`ring`/`vshape`/`arrow` + `tag('label', ...)`; a held frame `C(key, t, t)` while lines are drawn.
4. **A tick/cross list builds on the right**, one line per instruction, timed to the words: `kicker('name', ...)` +
   `steps([('no', 'the mistake', t), ('yes', 'the fix', t), ...], t_end)`.
5. Burned-in captions / watermarks: crop past them with `CROP['key'] = (x0, y0, h)` (cut at 2x, stays sharp).
6. Kept: full-screen only for hook, guide plug, ending; guide plug <= 10 s at the end of point 4; the recap brings each
   point's woman back while the checklist ticks.

**The earlier "stage" edit** (from the replay study of 79 videos,
`classy-academy-test/research-2026-10-12-edit-evidence.md`; the full example is
`videos/dressing-rules/edit.py`):

1. White number card for every point (2.67x more often at replay peaks than chance).
2. Then ONE calm centred frame for the whole point: `stage([(C(key,a,b), t), ...], t_end)`. The frame never moves;
   the pictures change inside it with a soft dissolve, a new picture at least every 5 s, each on the exact word
   it shows: `at(14, "navy blazer")` (word timing from `python3 $T/words.py <model_dir>` -> `words.json`).
3. The same woman from the mistake to the fix where the footage allows (the same clip may come back with
   different seconds; `build.py` refuses repeated footage), marked beside the frame:
   `mark('no', 'all loose', t0, t1)` / `mark('yes', 'the balance', t0, t1)`. Show the mistake briefly, the fix longer.
4. One word-timed `row` only where the script lists 2-4 things, with short labels.
5. Full-screen `canvas_full` only for the hook, the title, the guide plug and the ending (it sits at dips otherwise).
6. No quote overlays: text is the card, a mark word or a row label. Guide plug at the END of a point, <=10 s,
   the next number card right after it. Reach point 1 by 0:30.

The older helpers below still work and are used inside this format (row, pair, canvas_full, card):

`edit.py` is the beat-by-beat edit, executed by `build.py`. Start from
`$T/edit_example_french.py` (the full French video) and keep its grammar:

| Helper | What it is on screen | When the channel uses it |
|---|---|---|
| `card("1. Heels you can't walk in", i)` | white screen, black script wipes in | every new point |
| `canvas_full(C(key,a,b), t0, t1)` | blurred copy fills frame, sharp vertical clip centred | emotion, scene-setting, exits |
| `row([...], [t...], t_end, labels=[...])` | 2-4 clips edge to edge, one appears per spoken item | lists ("beige, sage, navy") |
| `pair([...], [t...], t_end, labels=[...])` | two clips side by side on the caramel backdrop | X vs Y, two swaps |
| `single(C(...), t0, t1)` | one clip grows from the centre on the backdrop | the swap, "instead..." |
| `compare(a, b, 'Heavy', 'Elegant comfort', ...)` | two panels with small headers | before / after |
| `quote_side(C(...), t0, t1, 'line 1', '<i>word</i>', t2)` | clip on the left, the principle line on the right | the principle line |
| `text('walk with <i>ease</i>', 'q1', t0, t1)` | the one line to remember, one word in script | the principle, never captions |

Times come from the voice: `st(i)` start of line i, `en(i)` end, `wd(i, 0.4)` 40% through it.
`C('loafers29', 1.0, 9.2)` = the verified segment from `ok.txt`.

Keep: the intro title card with the episode number, the stylist-guide haze card (now at the end of a
point, <=10 s), the checklist recap and the white CE end card. (The older targets "34% caramel time,
a layout change every 9 s" came from raw views and did not survive the age adjustment in the 79-video
study; follow the stage rules above instead.)

## Step 6 - Build, look, fix

```bash
python3 $T/build.py        # -> index.html, assets/mix.wav, beats.json, CREDITS.txt; prints SHORT clips and words/min
npx hyperframes lint
npx hyperframes snapshot --at 12.5 --no-end -o snaps     # look at any moment before rendering
```

Fix every line `build.py` prints under `SHORT:` (a clip shorter than the time it must cover).
Check the voice-to-picture sync at every number card and every list.

## Step 7 - Render and QA

Render with the fast renderer (`tools/ffr.py`, ~4.3 min per minute of video here; the browser
renderer takes ~11). It draws the same page with FFmpeg and must match the browser before a full run:

```bash
node $T/ffr_capture.js $PWD $PWD $PWD/ff/sprites       # text + graphics captured once from Chrome (fonts match)
npx hyperframes snapshot --at 5,40,100,200,350,450,530,560 --no-end -o snapcmp   # browser frames: every layout type
python3 $T/ffr_cmp.py                                   # every moment must show a mean diff < 10; look at ffr_cmp_*.jpg
python3 $T/ffr.py . 0 <duration> out/<slug>_v1.mp4 4    # run in the background; <duration> = data-duration in index.html
# fallback only: npx hyperframes render -o out/<slug>_v1.mp4 --workers 4   (~11 min per minute)
python3 $T/qa.py out/<slug>_v1.mp4      # black frames, frozen picture, loudness, silence (music must never drop)
python3 $T/empty.py out/<slug>_v1.mp4   # bare caramel backdrop while the voice talks = a gap to fill (text screens excepted)
python3 $T/flash.py                     # clips with built-in dark flashes
```

Then a per-second contact sheet of the whole video, looked at end to end: no empty backdrop while
the voice talks about something, no clip that contradicts the words, no repeated clip, no AI.
Fix, rebuild, re-render, re-check until all of it is clean.

## Hand back

Upload the 1080p file and CREDITS.txt to Gofile
(`curl -sS --max-time 1700 -F "file=@out/<slug>_v1.mp4" https://upload.gofile.io/uploadfile`,
then the credits into the same folder), send the link, the runtime, the QA numbers
(LUFS, black frames: 0, freezes: 0), the number of clips and creators. Keep `edit.py`, `picks.md`,
`ok.txt` and `CREDITS.txt` in `classy-academy-test/videos/<slug>/` (text only) and commit them.
