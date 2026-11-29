# DLD Part 2 — "Gurgaon miss kiya, Noida miss kiya — ab Dholera mat miss karna"

Brand: Dream Land Dholera (DLD). Format: 9:16 reel, ~2:30–2:50, female Hindi/Hinglish voiceover.
Editing reference: the 25.6 lakh-view "Script 1" reel (Nestoria Group end card) + the 8.97 lakh "China nahi chahta" reel.

## Script
`voiceover-final.txt` = the user's own script, converted to Devanagari + English words for ElevenLabs.
Changes from the user's draft:
- Removed (user request): "15 saal experience, 3500+ clients, 9+ countries, 40+ projects, 50M sq ft sold".
- "Fujifilm, JSR jaise global suppliers" -> "ASML jaisi global company" (only the Tata–ASML MoU, 16 May 2026, is confirmed).
- "ReNew ka 55-acre solar plant" -> "ReNew ka solar plant already chal raha hai" (ReNew's Dholera plant is ~100 acres and operating).
- Numbers are spelled out in Hindi for the Multilingual v2 model.

Verified 2026 facts used: Ahmedabad–Dholera Expressway (109 km) inaugurated 31 Mar 2026; Cabinet approved the
₹20,667 Cr Ahmedabad–Dholera semi-high-speed rail on 13 May 2026; Dholera airport ~80% complete with runway, taxiway
and ATC tower 100% (14 Jul 2026); Tata Electronics ₹91,000 Cr fab, Dholera fab site notified SEZ (Apr 2026);
Crystal Matrix compound-semiconductor unit approved (May 2026); Noida International Airport (Jewar) opened Mar 2026.

Kept at the user's request, flagged as compliance risk (RERA/ASCI treat return promises strictly):
"pichle paanch saalon mein das guna daam", "five times growth expect", the Adani/L&T/Mahindra/Vedanta/ESSAR line,
"first artificial river", "Asia ka sabse bada cycle track", Halcrow/Palm Jumeirah line.

## Status (29 Nov 2026) — v4 (rebuilt after "too fast, boring, wrong AI/generic clips")
- Voice: ElevenLabs v4 "Saira – Young Influencer Voice" (vghiSqG5ezdhd8F3tKAD), same takes (P1a T6 hook, P2a, P3b, P4a, P5a, P6b),
  now at her natural speed: no tempo change, pauses kept up to 0.55 s, 0.55 s between paragraphs -> 132.1 s (`edit/vo_natural.py`).
  Word times: Whisper large-v3-turbo per paragraph (`edit/words_natural.py`, `edit/vo_words_natural.json`).
- Footage: real only. 15 public YouTube/X videos of Dholera (Feb–Nov 2026), Gurgaon, Noida/Jewar, Shenzhen and Palm Jumeirah,
  downloaded with the user's YouTube login cookies (kept in the session scratchpad only, never committed). Every clip and
  its channel/date/link is in `SOURCES.md`. Rejected: anything with another broker's watermark or phone number
  (BookMyAssets, DholeraTimes, TopDealsDholera, Dholera Insider, Hello Dholera, WildFilmsIndia stock), news tickers, talking heads,
  and the Pinterest "masterplan" image (it is AI-generated: Gemini sparkle mark).
- Edit (`edit/build4.py`): reference-reel style — 47 real shots (mean 2.7 s, like the reference's ~3 s), slow 6% push-in/out,
  plain cuts with 9 soft flashes at section turns, orange 3D labels only on key words, satellite map zoom (slower, 5.9 s),
  white DLD end card with COMMENT "DHOLERA". No stamps, charts, falling money or punch-in blur any more.
- Audio: voice + one calm music bed about 22 dB under the voice + a few soft whooshes/pops, -14 LUFS.
- QA tools: `edit/sheet.py` (centre-crop contact sheets), `edit/scenes.sh` (scene cuts), `edit/shotqa.py` (3 frames per shot).
- Phone number: none yet (user's choice); end card says COMMENT "DHOLERA".

## Open items
- DLD phone number for the white pill + end card (9274411712 is Nestoria Group's number on the reference reel).
