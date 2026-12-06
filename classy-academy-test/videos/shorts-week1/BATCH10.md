# Batch 10 - Sun 6 Dec: two voiced Diana Shorts with the two-step end card (Audible bridge)

The owner asked for this on 6 Dec: "BUILD BOTH SHORTS ... SCHEDULE WITH PERFECT TITLE, DESCRIPTION, PINNED COMMENT ... THIS TWO TODAY".
The plan behind it is `../../monetize/AUDIBLE-PLAN-2026-12-06.md`, sections 4 and 8.

| # | Goes public (ET) | IST | UTC | Short | Copies | Id |
|---|---|---|---|---|---|---|
| 46 | Sun 6 Dec, 12:30 pm | Sun 11:00 pm | 6 Dec 17:30 | The Night Diana Confronted Camilla 🤍 | Nat Geo "Hear How Diana Confronted Camilla" 10.5M; Camilla-words Short 8.5M | JtnRlrOxIXw |
| 47 | Sun 6 Dec, 7:30 pm | Mon 6:00 am | 7 Dec 00:30 | Diana's Last Phone Call to William and Harry 🤍 | "Haunted by final phone call" 8.6M | nQPEWoiTDmc |

**Upload checks:**
- Both were uploaded private, with publishAt set, through POSTING.md steps 1-3.
- The uploads playlist went from 95 to 97, so there are no empty twins.
- #46 is processed: HD, 28 s.
- #47 was still processing at 13:10 UTC.

## What each Short does

**Format:**
- A calm, voiced story of 27-32 s.
- Real archive film only; serif captions, CE monogram, soft piano.
- Loudness is -14.8 LUFS for #46 and -15.0 LUFS for #47.

**The voice:**
- Kokoro af_heart, speed 0.92.
- Checked with a speech-to-text pass: both read word for word as written.
- Disclosed in the description ("Narration: AI-generated voice.").

**The end card, the last ~6 s:** three layers fade in on the narrator's words.
1. The dim and the open-loop line: "That wasn't the only secret on those tapes." (#46), or "That was the last time they spoke. But she left her whole story, in her own words." (#47).
2. On "Tap our name": a gold numbered circle "1 Tap our name", with a curved gold arrow down to where YouTube shows the channel name.
3. On "then the first link": "2 Then tap the link", over a cream card copying our channel header with lnk.bio/TheClassyElegance circled in red and a 👆. Under it: "Every secret she told, from her own tapes".

The tool is `monetize/tools/endlayers.py`. The layers go on with an ffmpeg overlay (fade-in at the line's start), then `norm.sh`.

## #46 The Night Diana Confronted Camilla

| Time | Voice | Film |
|---|---|---|
| 0.1 | In 1989, at a birthday party, Diana walked straight up to Camilla. | dgown11: Diana in the white strapless gown, car arrival, walking |
| 5.3 | And she said: I know what's going on between you and Charles. | dclose36, close-up ("welondits" mark cropped) |
| 8.9 | Camilla answered: You've got everything you ever wanted. | camil1: Camilla walking, close-up |
| 12.4 | What more do you want? | dclose36 |
| 13.8 | Diana said: I want my husband. | dtape46: Diana, hand over face (1992 home video) |
| 17.2 | She told this story herself, on tapes she secretly recorded. | dsit19: Diana seated, looking down |
| 21.1 | And that wasn't the only secret on those tapes. | dgown11, dinner (end card layer 1) |
| 24.1 | Tap our name, then the first link. | dgown11 (end card layers 2-3) |

**Facts:**
- The party was the 40th birthday of Camilla's sister, Annabel Elliot, in 1989.
- Diana's own account, from the tapes she made for Andrew Morton: "I know what's going on between you and Charles, and I just want you to know that."
- Camilla: "You've got everything you ever wanted… what more do you want?" Outlets print both "do" and "could".
- Diana: "I want my husband."

**Footage:**
- camil1 (cam80_1): Daily Mail.
- dgown11 (di89_11) and dsit19 (di89_19): Wales Royal Fans.
- dclose36 (di89_36): leila potros.
- dtape46 (di89_46): a Pinterest pin, "Princess Diana, 1992".

**Music:** Classical 5 (m712 @ 14 s).

## #47 Diana's Last Phone Call to William and Harry

| Time | Voice | Film |
|---|---|---|
| 0.1 | The last time Diana spoke to William and Harry, they were in a hurry to hang up. | kneel29, sons45 |
| 4.9 | It was August 1997. She called them from Paris. | yacht7: summer 1997 |
| 9.0 | The boys were at Balmoral, playing with their cousins. | harry33: Diana walking with young Harry (TikTok mark cropped) |
| 12.2 | William remembered they were in a desperate rush to say goodbye. | sons45 |
| 15.9 | Harry said he would regret, for the rest of his life, how short that call was. | hug1_2 (slowed 1.2), kneel29 (slowed 1.6) |
| 20.4 | Hours later, she was gone. | qbow12: the sea of flowers at Kensington Palace, from the air |
| 23.2 | That was the last time they spoke. But she left her whole story behind, in her own words. | dtape46, reading (end card layer 1) |
| 28.8 | Tap our name, then the first link. | dtape46 (end card layers 2-3) |

**Facts**, from *Diana, Our Mother: Her Life and Legacy* (ITV/HBO, 2017):
- William: "Harry and I were in a desperate rush to say goodbye… that phone call sticks in my mind quite heavily."
- Harry: "I can't necessarily remember what I said but all I do remember is regretting the rest of my life how short the phone call was."
- The boys were at Balmoral, playing with their cousins. Diana called from Paris.
- Reports differ on the exact day of the call, so the Short says only "August 1997" and "Hours later".
- A first draft said "She never finished that call". That goes further than the sources, which only say the call was short, so it was changed before upload.

**Footage:**
- yacht7 (disum_7): Just Cinema Page.
- harry33 (disum_33): Hind.
- sons45: @allamiaanima.
- hug1_2: @lailaaji1964.
- kneel29 and qbow12: see BATCH9.md and s43.
- dtape46: as above.

**Music:** Classical 4 (m711 @ 40 s).

## Pinned comments (the API cannot pin; the owner posts and pins each one once the Short is public)

#46:
> Diana told this story herself, on the tapes she secretly recorded 🤍 Her whole story is in the audiobook "Diana: Her True Story – In Her Own Words": tap our name, then the first link. (Amazon Associate link: we may earn a small commission, at no extra cost to you.)
> Do you think Diana was right to say it?

#47:
> William said that call "sticks in my mind quite heavily". Harry said he would regret for the rest of his life how short it was 🤍 Diana's whole story, from the tapes she secretly recorded, is in the audiobook "Diana: Her True Story – In Her Own Words": tap our name, then the first link. (Amazon Associate link: we may earn a small commission, at no extra cost to you.)
> Where were you when you heard the news?

## What the bio page must say before 11:00 pm IST today (owner, lnk.bio)

The end card promises "Every secret she told, from her own tapes". The first button must say the same thing, or she
will not trust it:
- Button 1: `🎧 Every secret Diana told on her tapes — listen here` (the Audible link).
- The other fixes are in AUDIBLE-PLAN section 3:
  - Delete the leftover sentence.
  - Use the $10.99 paperback.
  - Add the Christmas gift button.
  - Keep the Associates disclosure.

## Measure (48 h after each goes public)

| Measure | Where |
|---|---|
| Views, the share who stayed to the end, and the share who looped | YouTube Studio |
| Clicks per button | lnk.bio stats |
| Audible sign-ups | Amazon Associates reports, Bounties |

Take the click rate (clicks ÷ views) from these two Shorts and use it in place of the estimates in AUDIBLE-PLAN section 2.
