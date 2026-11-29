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

## Status (29 Nov 2026)
- Voice: ElevenLabs v4, "Saira – Young Influencer Voice" (vghiSqG5ezdhd8F3tKAD), stability 0.4, similarity 0.85, emotion tags per sentence.
  Hook = audition take T6; P2a, P3b, P4a, P5a, P6b picked by Whisper large-v3-turbo scoring (P4b/P6a said "धुलेरा").
  Pauses >0.30 s cut to 0.20 s, then rubberband 1.07x (formant preserved) -> 118.4 s.
- Script trimmed to fit ~2 min (the full kit script read at a natural pace was ~3.5 min).
- Edit: `edit/build.py` (word-anchored shot list), `edit/maps.py` (EOX Sentinel-2 map zooms), `edit/style.css`.
- Phone number: none yet (user's choice); end card says COMMENT "DHOLERA".

## Open items
- DLD phone number for the white pill + end card (9274411712 is Nestoria Group's number on the reference reel).
