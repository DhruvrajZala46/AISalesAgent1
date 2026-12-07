# Batch 16 - 7 Dec 2026: a link CTA inside every scheduled Short (5 designs to test)

The owner (7 Dec, four messages in a row) asked for:
- a CTA to our link in every Short, which women 50-60+ can read and follow without thinking: where to tap, what to do, and why;
- curiosity strong enough that she can't scroll past, tied to the Short's own topic, and not like a typical ad;
- no "audiobook", no "Amazon" in the CTA (clickbait is fine, the owner said);
- different designs on different Shorts, to test what gets the most clicks;
- the same two-step look as the #46 end card ("1 Tap our name", "2 Then tap the link", our link circled);
- without breaking the proven format.

## What changed

Every scheduled Short with a link (16 of them) was rebuilt and uploaded again, with the same title, tags and
publish time:
- **In the video:** the story plays as before. In the last 3.5-4.5 s a CTA appears over the footage, with no voice
  and no separate end card. Five Shorts run 1.5-2.5 s longer, so the CTA gets reading time after the last line.
- **The description's first two lines** are now the same curiosity line as the video, plus the steps:
  `🤫 <topic line> … / 👉 How: tap our name, @TheClassyElegance, then tap the first link.`
  The Amazon disclosure stays at the bottom, as before.
- **#54 and #58 (death topics)** are unchanged: no link, no CTA, no pin.
- **The old copies** are private with no publish time, titled "SAFE TO DELETE - replaced by <new id>".

## The curiosity lines (all true: her 1991 tapes for Andrew Morton are in the book behind the link)

| Topic | Line |
|---|---|
| #48 Queen of hearts | She said even more / on her secret tapes… |
| #53 Black dress | What she said about that night / is on her secret tapes… |
| #49 Wedding, Camilla | What she said about Camilla / is on her secret tapes… |
| #65 Style after separation | She secretly recorded tapes / about her marriage… |
| #66 Gaze | What was she really thinking? / She said it on her secret tapes… |
| #55 Christening | She said much more / on her secret tapes… |
| #59 Wedding eve | What she felt that night / is on her secret tapes… |
| #67 Taj Mahal | What she felt in that marriage / is on her secret tapes… |
| #60 Separation | Before this, she secretly / recorded tapes about it all… |
| #62, #63, #64, #68 Her boys | What she said about her boys / is on her secret tapes… |
| #56, #57, #61 (Kate, piano) | Diana secretly recorded tapes / about her real life… |

The source for each topic claim:
- **#53, #49, #55, #59:** the quote in the Short itself comes from her tapes.
- **#67, #60, #65:** the tapes cover her marriage.
- **Her boys:** the tapes cover William and Harry.

## The five designs (rotated, so each is tested 3-4 times)

| Design | What she sees | Shorts |
|---|---|---|
| A, button + arrow | the curiosity line at the top; a white button "Tap our name below"; a big arrow pointing down to the channel name | #48, #67, #68 |
| B, two-step card (the #46 look) | the frame dims; the curiosity line; "② Then tap the link" above a copy of our channel header with lnk.bio/TheClassyElegance circled in red and a 👆; "① Tap our name" with a gold arrow to the name | #53, #55, #62, #63 |
| C, numbered steps | the curiosity line in a dark box at the top; a panel "① Tap our name below / ② Then tap the first link"; a gold arrow to the name | #49, #56, #60 |
| D, early banner + steps | from 40% of the Short, a small top banner "🤫 Her secret tapes: tap our name ↓"; then C at the end | #65, #59, #64 |
| E, question + gold button | a question or line in big type; a gold pill "TAP OUR NAME ↓"; "then tap the first link" | #66, #57, #61 |

The tools are in `tools/cta/`:
- `cta3.py` is design A;
- `ctav.py` is designs B to E;
- `tools/build_short.py` gained a `layers` option for picture layers, and `color`, `box`, `boxcolor` and `font` options for text.

## New ids (all verified on YouTube: processed, private, publish time kept)

| # | New id | Goes public (UTC) | Length | Design | Old ids (safe to delete) |
|---|---|---|---|---|---|
| #48 | `uSrUdA1TW3w` | Mon 7 Dec 12:00 | 29 s | A | `jzK0-AE7ReU`, `7GpR21oAzD0` |
| #53 | `KhGjtVp_0cU` | Mon 7 Dec 15:00 | 18 s | B | `p8GN_B8bDus`, `RO0yM6AgVXo` |
| #49 | `Qckw7RdEFY8` | Mon 7 Dec 17:30 | 19 s | C | `gYYaz6Fw9aw`, `6rbJ9MmZUmE` |
| #54 | `bB2yUZqPSIY` | Mon 7 Dec 21:00 | 30 s | none (death topic) | - |
| #65 | `7G3ST7ssmRo` | Tue 8 Dec 00:30 | 15 s | D | `z6dygIZc2ls`, `1bDF4WAls9w` (had a source watermark at 2.7-3.2 s) |
| #66 | `JZKI8hhA3Q8` | Tue 8 Dec 02:30 | 14 s | E | `Hh9YrQgTmvU` |
| #55 | `UlCZQLEcvJU` | Tue 8 Dec 12:00 | 19 s | B | `IexbwBHfS6U` |
| #56 | `ww57q7_k36Y` | Tue 8 Dec 15:00 | 17 s | C | `ZihqU71ZfFk`, `SvCjIdecsT0` (had a photo credit along the bottom edge of the Kate tiara photo at 4.8-6.4 s) |
| #57 | `qGBUCLJHfIQ` | Tue 8 Dec 17:30 | 15 s | E | `MwOIx1Xc26U` |
| #58 | `bx2bhGB-dCQ` | Tue 8 Dec 21:00 | 15 s | none (death topic) | - |
| #59 | `LBWIB1DvMs4` | Wed 9 Dec 00:30 | 18 s | D | `hRIOkJDapm8` |
| #67 | `1RKnhf-KVV4` | Wed 9 Dec 02:30 | 13 s | A | `aoL_mHODaxc` |
| #60 | `XgAkicNcJTM` | Wed 9 Dec 12:00 | 15 s | C | `Ghf6GC3CdmY` |
| #61 | `ZdnTme9RHHk` | Wed 9 Dec 15:00 | 15 s | E | `bZljB2sn6UI` |
| #62 | `N0lc66Rbwgg` | Wed 9 Dec 17:30 | 19 s | B | `wPSQQ-hfFhk` |
| #63 | `mB8TAuHZ-K0` | Wed 9 Dec 21:00 | 20 s | B | `dJCcx3k5kwU` |
| #64 | `pwkW3Sgmz_Y` | Thu 10 Dec 00:30 | 23 s | D | `00zZ02_hXug` |
| #68 | `Sk7f-S2bA3M` | Thu 10 Dec 02:30 | 10 s | A | `ET6yotCNMSQ` |

## How we will know which design wins

Per Short, YouTube Studio shows:
- views;
- "Stayed to watch" (if a design makes people swipe, this drops);
- channel page visits.

lnk.bio shows clicks per day, and Amazon Associates shows clicks and sign-ups. After 24-48 h, compare
channel page visits per 1,000 views, design by design, and keep the winner for Thursday on.

## Pinned comments (the owner pins one within 10 minutes of each Short going public)

The same curiosity line plus the steps, for example for #49:
`🤫 What she said about Camilla is on her secret tapes… 👉 Tap our name, then the first link 🤍`

## Pinterest (no pin for #54 or #58)

From 7 Dec 14:30 UTC the pins are real **video** pins, made through `tools/pins/` (see its README), with the
clean build (no "tap our name" CTA, which means nothing on Pinterest). A video pin doesn't need the Short to be
public on YouTube first.

| # | Pin id | Pinned (UTC) | Kind |
|---|---|---|---|
| #48 | 268175352808941507 | 7 Dec 14:18 | picture (BBC audio, so no video) |
| #53 | 268175352808942129 | 7 Dec 14:31 | video |
| #49 | 268175352808942373 | 7 Dec 14:40 | video |
| #66 | 268175352808942376 | 7 Dec 14:40 | video |
| #65 | 268175352808942711 | 7 Dec 14:51 | video (fixed build; Pinterest refused it twice at 14:46-14:48 after 5 pins in 30 min, then accepted it) |
| #55 | 268175352808943137 | 7 Dec 15:01 | video |
| #57 | 268175352808943436 | 7 Dec 15:08 | video |
| #59 | 268175352808943815 | 7 Dec 15:16 | video |
| #67 | 268175352808944191 | 7 Dec 15:24 | video |
| #60 | 268175352808944471 | 7 Dec 15:32 | video |
| #56 | 268175352808944768 | 7 Dec 15:40 | video (the cropped build, without the photo credit) |
| #61 | 268175352808945375 | 7 Dec 15:48 | video |
| #62 | 268175352808945812 | 7 Dec 15:56 | video |
| #63 | 268175352808946151 | 7 Dec 16:04 | video |
| #64 | 268175352808946504 | 7 Dec 16:12 | video |
| #68 | 268175352808946854 | 7 Dec 16:20 | video |

Every link-eligible Short this week (#48-#68 except #54 and #58) is now on Pinterest: 15 as video pins, #48 as a picture.

### Older Shorts as video pins (best performers first, 8 minutes apart)

Same recipe, with the "🤫 … secret tapes… Tap to find out" line first and the Amazon disclosure last. The morning picture
pins of #25, #45, #20, #22, #21 and #44 (BATCH15) are still up; the owner decides whether to delete them.

| # | Pin id | Pinned (UTC) |
|---|---|---|
| #25 Tiara | 268175352808947190 | 7 Dec 16:28 |
| #20 Wrong name | 268175352808947527 | 7 Dec 16:36 |
| #45 Mum first | 268175352808947917 | 7 Dec 16:44 |

**Stopped at 16:52 UTC:** the owner's Zapier account reached its daily limit of 250 MCP calls (Pro trial). It resets at
00:00 UTC, and paid plans have no daily limit. Pinterest itself refused nothing today after 14:48.

Ready for the next session, in this order (Pinterest media ids, each already uploaded; if one has expired, register the
Drive file again):

| # | Pinterest media id | Cover (s) |
|---|---|---|
| #22 Balcony kiss | 4101273451410728896 | 6 |
| #21 Whatever in love means | 4101321690703874816 | 0 |
| #39 Englishwoman | 4101321848612020032 | 9 |
| #44 Shy Di | 4101321966321302784 | 0 |
| #30 Diana did it first | 4101353866619634368 | 10 |
| #23 Before 21 | 4101354011340266368 | 1 |
| #3 Obey | 4101354148510685056 | 8 |

In Drive, not yet registered: #31 (`1StgQkANGek7gGxzoAj9DY7WWhsm_B1Me`, cover 14) and #37 (`1usNy0DStnddCPdcf2YA6M22YmWhaYddc`, cover 13).
Then: #16, #17, #40, #29, #26, #42, #41, #28, #33, #34, #32, #36, #18, #51, #52, then #15, #24, #2, #35, #27, #13, #14, #5, #12, #4.

No video pin, ever:
- #38 (Diana's own voice from BBC Panorama, like #48);
- #50 (retired);
- #6 and #19 (third-party burned-in text);
- death topics #43, #47, #54 and #58.
