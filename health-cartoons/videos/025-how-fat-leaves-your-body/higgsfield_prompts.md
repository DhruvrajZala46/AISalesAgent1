# 025: background plates from Higgsfield (Unlimited models only, no credits)

How this works: the cloud session cannot press buttons in Higgsfield, because the Higgsfield connector is read-only.
A Claude session on the user's own computer, with the Claude in Chrome extension, generates the plates in the
user's logged-in Chrome. The cloud session then pulls them with `show_generations`. It takes the newest 8 in this
order, checks each by eye, saves them as `plates/<name>.png` at 3840x2160, makes the blurred copies, and moves the
characters to fit.

v2 changes (29 Nov):
- The arm close-up is now drawn in code, so it needs no plate.
- The fat-cave and muscle doors are animated in code, so plates 2 and 3 ask for a plain wall on the left, with no door.

## Paste this into a Claude session on your computer (Claude desktop app, with Claude in Chrome connected)

```text
Use my Chrome (Claude in Chrome). Open https://higgsfield.ai in a new tab. I am already logged in. Go to the image generator.
For EACH of the 8 prompts below, one at a time, in this order:
  1. Pick the model "Nano Banana 2.1" and make sure "Unlim" is ON. If that model is not available, pick
     "Seedream 4.5", which is marked UNLIMITED.
     NEVER pick a model or setting that costs credits.
  2. Set the aspect ratio to 16:9, the quality to 4K, and the image count to 1.
  3. Paste the prompt, click Generate, and wait until the image has finished before starting the next prompt.
Do not buy anything, do not change account or billing settings, and do not delete anything.
When all 8 have finished, tell me "all 8 done" and close the tab you opened.

1) ROOM: 3D clay animation film still, bright home gym room, pastel sky-blue wall, two large windows with cream venetian blinds, grey-blue curtain on the left, warm honey wooden plank floor, dumbbell rack far left, grey exercise ball far right, empty open floor in the centre, soft daylight, warm rim light, subtle depth of field, Pixar claymation look, empty set, no characters, no people, no text, wide eye-level shot

2) FAT CAVE: 3D clay animation film still, inside the human body: a cozy cave whose walls are glossy buttery golden-amber fat globules of many sizes with oily highlights, lumpy golden fat floor, plain fat-globule wall on the left with no door, large empty open area in the centre and right, warm golden cinematic light, subtle depth of field, Pixar claymation look, empty set, no characters, no text, wide shot

3) MUSCLE CHAMBER: 3D clay animation film still, inside a muscle: dark burgundy chamber with huge striated crimson-pink muscle fibre bundles along the walls, glossy wet highlights, floor of soft pink-red rounded cushion pads, plain fibre wall on the left with no door, purple ambient shadows, large empty space on the right, cinematic light, Pixar claymation look, empty set, no characters, no text, wide shot

4) BLOODSTREAM: 3D clay animation film still, inside a blood vessel: deep crimson tunnel stretching into the distance, glowing red fleshy walls, floating red blood cells (biconcave discs) and small white bubbles, empty space in the middle for a vehicle, cinematic depth, Pixar claymation look, no characters, no text, wide shot

5) LUNG ROAD: 3D clay animation film still, inside the body near the lungs: coral-pink fleshy road, bumpy organic coral walls with purple ambient shadows, a dark ribbed archway tunnel entrance on the right, a round vent high on the left wall, smooth fleshy ground in front, empty space left and centre for a parked van, cinematic light, Pixar claymation look, empty set, no characters, no text, wide shot

6) LUNG OFFICE: 3D clay animation film still, a funny control office inside the lungs: purple-pink fleshy walls with vent grilles near the ceiling, two grey desktop computers on simple desks against the back wall, a thick flexible pipe along the floor, pinkish floor, empty space in the foreground, cinematic light, Pixar claymation look, empty set, no characters, no text, wide shot

7) SUCTION ROOM: 3D clay animation film still, inside the lungs: purple ribbed fleshy room, a large coral-orange suction funnel hanging from the ceiling right of centre, directly below it a round grey stone platform on the floor, empty floor on the left, cinematic light, Pixar claymation look, empty set, no characters, no text, wide shot

8) FLOOR CLOSE-UP: 3D clay animation film still, low close-up of a warm honey wooden plank floor meeting a white baseboard and a pastel blue wall, strong background blur, soft daylight, Pixar claymation look, empty, no characters, no text
```

## Mapping (newest 8 generations, oldest first)
| # | Plate | File |
|---|---|---|
| 1 | Room | `room.png` (+ `roomY` tinted in code) |
| 2 | Fat cave | `fat.png` |
| 3 | Muscle chamber | `muscle.png` |
| 4 | Bloodstream | `blood.png` |
| 5 | Lung road | `road.png` |
| 6 | Lung office | `office.png` |
| 7 | Suction room | `suction.png` |
| 8 | Floor close-up | `floor.png` (splash shot) |

## Used in v2 (29 Nov 2026): the user generated 13 images in Higgsfield (Seedream 4.5 / 5.0 lite, Unlimited)
Pulled with `show_generations` (full res 5120x2880). `use_plate.py <name> <image>` makes `plates/<name>.png` (3840x2160) and the blur.
| Plate | Higgsfield generation | Why this one |
|---|---|---|
| room (+ roomY tinted in code) | 088846fa (hf_20261129_193148) | Wide floor for the bike; the other take had almost no floor |
| fat | 274a32f2 (hf_20261129_193500) | Door low on the left where Blood starts and exits; open centre for Lord Fat |
| muscle | 0fb174aa (hf_20261129_193416) | Richest fibres; the dark organic doorway is the way in (no code door); purple corridor behind the Muscle |
| blood | 477d9c52 (hf_20261129_193448) | The only bloodstream take; its tiny distant van is hidden behind ours |
| road | 58f953af (hf_20261129_193434) | Tunnel right, vent left; a stray van the model drew was inpainted out |
| office | d46ff885 (hf_20261129_193511) | Two desks with computers and the pipe, as asked |
| suction | 28fa3564 (hf_20261129_193520) | Funnel above a stone platform, with clay lungs on the wall |
| floor | 493a189b (hf_20261129_193529) | Wood floor meeting the baseboard and blue wall, blurred |
Not used: 72415303 (room), 2a48ffd3 (fat), a73cc9b2, 05d7ddd5, 26284628 (muscle).
