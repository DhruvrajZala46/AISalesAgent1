# Batch 11 - Mon 7 Dec: three Diana Shorts in three formats (real voice, silent text + piano, voiced list)

On 6 Dec the owner asked for this: "SCHEDULE IT, NOW MAKE ... BEST MULTIPLE 3 REELS AND SCHEDULE PERFECTLY ... HOOK, BODY, STORY AND NO MUSIC, WITH MUSIC ... CTA".
The plan behind it is `../../monetize/AUDIBLE-PLAN-2026-12-06.md` section 9.

| # | Goes public (ET) | IST | UTC | Format | Short | Id |
|---|---|---|---|---|---|---|
| 48 | Mon 7 Dec, 7:00 am | Mon 5:30 pm | 7 Dec 12:00 | Her real voice, no music under it, no end card | Listen to Diana's Answer: “Will You Ever Be Queen?” 🤍 | jzK0-AE7ReU |
| 49 | Mon 7 Dec, 12:30 pm | Mon 11:00 pm | 7 Dec 17:30 | Silent text + piano (our best format), end card | On Her Wedding Day, Diana Looked for One Face 🤍 | Sx6MshgCNvY |
| 50 | Mon 7 Dec, 7:30 pm | Tue 6:00 am | 8 Dec 00:30 | Voiced numbered list, end card | 3 Secrets Diana Told on Her Secret Tapes 🤍 | p857_N_ks3E |

**Upload checks (6 Dec, 14:30 UTC):**
- All three are processed and HD (29 s, 26 s, 29 s), private, with publishAt set.
- The uploads playlist went from 97 to 104. The 4 extra items are private, have no publishAt and are renamed. Deleting
  them is the owner's call (Studio):
  - `mMpxu62fz8E` "EMPTY DUPLICATE - safe to delete": the first step-1 call for #48 timed out at Zapier's 60 s
    limit, and YouTube still made an empty record. It appeared in the playlist only after the retry.
  - `b4X1RtwkzuE`, `ws0OFQDo9bc`, `hOh_pUCNJQ8` "REPLACED - safe to delete (old #48/#49/#50)": the first uploads.
    `tools/textfit.py` was run only after them, and found 2-3 lines per Short at 78-85% of the width, under
    YouTube's like button. All three were rebuilt with every line at 77% or less and uploaded again (the ids above).

## Why these three (the research, 6 Dec)

1. **Our own Shorts.**
   - The silent text + piano wedding Shorts are our winners: 97K, 84K, 59K, 47K, 44K.
   - The voiced list did 35K. The real-voice Panorama Short did 30K.
2. **The niche.**
   - Real-voice clips run with no music under her voice, e.g. the firefighter clip (17.1M) and "three of us" (8.5M, 27 s).
   - The silent royal mega-hits run on one slow, emotional song (29M, 15.7M, 13.2M).
   - The voiced lists are 40-55 s, with a shot every 2.4-4.3 s (21-27M).
   - 39 of 43 Shorts over 5M have text on frame 1.
   - Under 40 s does best.
3. **The mix.** Two Shorts with the end card and one pure. This also measures what the end card costs in retention.

## #48 Listen to Diana's Answer: “Will You Ever Be Queen?”

Her real voice runs for 17.6 s with no music under it. Then 10.6 s of text with piano. The loop goes from "The queen of
people's hearts." back to the question.

| Time | Audio | Film | Text |
|---|---|---|---|
| 0.0 | Bashir: "Do you think you'll ever be queen?" | pano3 (Diana listening; @thelookfolder logo and subtitles cropped) | 1995. Diana was asked: / “Do you think / you'll ever be Queen?” |
| 2.8 | Diana (smiles): "No, I don't. No." | qh22 4.81 (lip-synced) | “No, I don't. No.” |
| 5.7 | "Why do you think that?" | qh22 8.21 | “Why do you think that?” |
| 6.9 | "I'd like to be a queen of people's hearts, in people's hearts…" | qh22 11.61, then qh32 19.0 (Diana given flowers) | “I'd like to be a queen / of people's hearts…” |
| 10.8 | "…but I don't see myself being queen of this country." | qh22 15.96 | “…but I don't see myself / being queen of this country.” |
| 14.1 | "But someone's got to go out there and love people and show it." | qh22 46.20 (lip-synced, -1.30 s), kneel28 15.0 (kneeling for a boy's flowers) | “Someone's got to / go out there and love people / and show it.” |
| 17.6 | piano fades in | qbow12 9.0 (the sea of flowers from the air) | Two years later, / the people answered. |
| 21.1 | piano | qbow2 3.85 (the flowers), 9.15 (a mourner, x1.2 slow) | About a million bouquets / were left outside her home. |
| 24.6 | piano | handshake9 17.0 (Diana smiling in a crowd) | The queen / of people's hearts. |

A small label sits at the top for 0-17.6 s: "Her real voice · BBC Panorama, 1995".

**Audio** (`pqueen.mp4`, the clean Panorama audio from the Internet Archive, 103 s):
- Six cuts in archive seconds: 0.00-2.80, 4.80-7.70, 8.20-9.40, 11.60-15.50, 15.95-19.25, 47.50-51.00.
- Each cut has 15 ms fades. The joined track gets highpass 70 Hz and afftdn nf=-25.
- Then acompressor (threshold -26 dB, ratio 4, makeup 6 dB) and alimiter 0.89.
- Music: "Classical 5" from 146 s, starting at 17.2 s with a 1.5 s fade-in, at -2 dB.
- loudnorm gives -13.9 LUFS. The voice part is -13.4 and the piano part -14.5.
- Speech-to-text reads all six lines word for word.

**Facts:**
- BBC Panorama, aired 20 Nov 1995. "I'd like to be a queen of people's hearts, in people's hearts, but I don't see
  myself being queen of this country."
- "An estimated 1 million bouquets" were left outside Kensington Palace (CBS). The Short says "About a million". The
  Guinness count varies.

**Risk:**
- The audio is the BBC's. Since 2021 the BBC has said it will not show or license the interview again, and William
  said it should never be aired again.
- So a BBC Content ID claim, a muted clip or a takedown is possible.
- Precedent: s38 ("three of us", also Panorama audio) is still up.

**Footage:**
- pano3: @thelookfolder.
- qh22: Milisick.
- qh32: welondits.
- qbow2: xzladydi.
- handshake9: @thesun_flowers (1989).
- kneel28 and qbow12: Pinterest archive (see BATCH9.md and s43).

## #49 On Her Wedding Day, Diana Looked for One Face

| Time | Film | Text |
|---|---|---|
| 0.0 | vcl38 19.5 (Diana smiling under the veil) | July 29, 1981. / On her wedding day, / Diana looked for one face. |
| 3.2 | wd1_1 5.33 (St Paul's aisle from above, x1.12 slow; "Welon" mark cropped) | Among 3,500 guests, / she found her. |
| 6.3 | camw1 slow push-in, 0-3.6 s (the real press photo: the guests, Diana's veil passing at the bottom, Camilla circled in red) | Camilla. |
| 9.9 | camw1 3.6-7.6 s (closer on Camilla) | “I spotted Camilla, / pale grey, veiled pillbox hat.” + small "Diana, on her secret tapes" |
| 13.9 | wed814 22.5 (Diana and Charles, Diana looking down) | The world saw a fairytale. / Diana saw Camilla. |
| 17.3 | dtape46 21.4 (Diana talking to camera, 1992 home video) | She told this story herself, / on her secret tapes. |
| 20.7 | wed814 31.0 + end card at 20.9 / 21.9 / 22.9 | "That wasn't the only secret / on her tapes." then steps 1 and 2 |

**camw1** is the wider of two Pinterest photos of the guests. The closer one (GH.M.ISSA, a PNG) was **not used**: its
order-of-service text was garbled and the hands were waxy, which means AI upscaling. See LEARNINGS.

**Facts:**
- Diana's tapes for Andrew Morton: "I spotted Camilla, pale grey, veiled pillbox hat."
- She also said "I looked for her". Outlets print both "up" and "down" the aisle, so the Short names no aisle.
- 3,500 guests at St Paul's Cathedral.

**Music:** "Classical 9" (m716 @ 84 s). Loudness -15.6 LUFS.

**Footage:** wd1_1: welondits. camw1: Explorer (Pinterest). vcl38, wed814 and dtape46: Pinterest archive.

## #50 3 Secrets Diana Told on Her Secret Tapes

Kokoro af_heart, speed 0.95, checked with speech-to-text. Two words were changed so the voice says them clearly:
"he'd had made" became "Charles had made", and "call it all off" became "cancel the wedding".

| Time | Voice | Film | Text |
|---|---|---|---|
| 0.1 | Three secrets Diana told, on the tapes she secretly recorded. | dtape46 16.9 (hand on her forehead, 1992) | 3 secrets Diana told / on her secret tapes |
| 4.3 | One. When Charles proposed, she laughed. She thought it was a joke. | sad18 0.3 (the 1981 engagement interview; timestamp cropped), engsuit0 0.5 | 1. When Charles proposed, / she laughed. |
| 8.2 | Two. Days before the wedding, she found a bracelet Charles had made for Camilla. | engsuit4 0.1 (engagement walk), camil1 0.1 | 2. Days before the wedding, / a bracelet for Camilla. |
| 13.0 | She wanted to cancel the wedding. | sad18 5.5 (black and white close-up) | She wanted to / cancel the wedding. |
| 15.0 | Three. On their honeymoon, two photos of Camilla fell out of his diary. | hon10 0.3 (Balmoral honeymoon photocall, Aug 1981, real film) | 3. On their honeymoon, / two photos of Camilla / fell out of his diary. |
| 19.5 | And his cufflinks had two C's, entwined. | engsuit9 23.08 (wedding-day steps, x1.3 slow; "lady.diana.legacy" mark cropped) | His cufflinks: / two C's, entwined. |
| 22.2 | And those weren't the only secrets on her tapes. | dtape46 26.0 (reading) + end card layer 1 | "Those weren't the only secrets / on her tapes." |
| 25.0 | Tap our name, then the first link. | dtape46 34.1 + layers 2 (25.16) and 3 (25.86) | steps 1 and 2 |

**Facts** (all from Diana's own account on the 1991 tapes, *Diana: Her True Story – In Her Own Words*; the proposal
also from the tape transcripts CNN aired in 2004):
1. **The proposal:** she laughed and thought "this is a joke".
2. **The bracelet:** days before the wedding she found a bracelet Charles had made for Camilla. She wanted to cancel,
   and her sisters talked her out of it. Not used: the "tea towel" quote (not verified) and the engraving (sources
   differ between "GF" and "F&G").
3. **The honeymoon:** two photos of Camilla fell out of his diary, and he wore cufflinks with two C's entwined.

**Music:** "Classical 10" (m717 @ 118 s). Loudness -15.1 LUFS.

**Footage:**
- hon10: Emey.
- engsuit0: @raufaisha109.
- engsuit4: @emearaa.
- camil1: Daily Mail.
- engsuit9: lady.diana.legacy.
- sad18 and dtape46: Pinterest archive.

## Pinned comments (the API cannot pin: the owner posts and pins each one when the Short goes public)

#48:
> "Someone's got to go out there and love people and show it." She did 🤍 Her whole story, from the tapes she secretly recorded, is in the audiobook "Diana: Her True Story – In Her Own Words": tap our name, then the first link. (Amazon Associate link: we may earn a small commission, at no extra cost to you.)
> What do you remember most about her?

#49:
> Diana told this herself, on the tapes she secretly recorded: "I spotted Camilla, pale grey, veiled pillbox hat." 🤍 Every secret she told is in the audiobook "Diana: Her True Story – In Her Own Words": tap our name, then the first link. (Amazon Associate link: we may earn a small commission, at no extra cost to you.)
> Did you watch the wedding in 1981?

#50:
> All three come from Diana's own account, on the tapes she secretly recorded in 1991 🤍 Every secret she told is in the audiobook "Diana: Her True Story – In Her Own Words": tap our name, then the first link. (Amazon Associate link: we may earn a small commission, at no extra cost to you.)
> Which one surprised you most?

## Honesty rules used in titles and CTAs

- "Listen" is used only on #48, the one Short with her real voice.
- The audiobook is read by actors, not by Diana. So no title, card or comment says it is her voice. Saying so would
  break the Amazon Associates rules and the FTC rules, and risk the account and the bounties.
- The CTA promises "every secret she told, from her own tapes". That is true: the book is built on her tape
  transcripts.
- No "free".

## Measure (48 h after each goes public)

| Measure | Where | Question |
|---|---|---|
| Views, share who stayed to the end, share who looped | YouTube Studio | Does real voice (#48) beat silent (#49) and voiced list (#50)? |
| Share who stayed in #49 and #50 vs #48 | YouTube Studio | What does the end card cost in retention? |
| Clicks per button | lnk.bio stats | Which format sends the most clicks per 1,000 views? |
| Audible sign-ups | Amazon Associates, Bounties | Clicks to sign-ups |
