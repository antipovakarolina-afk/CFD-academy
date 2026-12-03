# Why Cats Purr — 16-bit Pixel RPG · 30 s · vertical 1080×1920

Brief: style 16-bit Pixel RPG (`pixel-rpg`), topic "why cats purr", 30 s, English, narrator Kokoro `af_heart`
(the channel's voice), TikTok vertical. No storyboard stop. Native framebuffer 180×320, ×6 nearest → 1080×1920, 24 fps.

## Three candidate structures
1. **Overworld tour** — a cat walks a top-down house map; each room is a door into one purr fact. Clear, but five
   door transitions in 30 s leaves no time to read.
2. **Stat screen only** — a CAT status page whose rows reveal facts. Readable, but static: no conflict, no turn.
3. **A battle already in progress** (chosen) — a tired human (first-person party, only an HP window) faces a wild CAT.
   The cat "attacks" with purrs; we open the SKILL menu to learn how the move works, watch it in three moods, read the
   item text about bones, then the cat lands its final move, SNEAKY PURR, and wins dinner. The topic hides a battle
   system: *a purr is a move set*. It opens with a hook (a battle mid-fight) and ends on an item fanfare + LEVEL UP.

## Logline and arc
A sleepy human loses a "battle" to a purring cat, and learns that purring is a whole move set, including one built
to win dinner.
Setup: battle, human HP low, cat purrs → HP rises (purrs calm). Turn: menu → how it's made → it's not only happiness.
Ending: SNEAKY PURR, "super effective", the human hands over DINNER; CAT LEVEL UP. Echo: battle frame from shot 1.

## Benchmark (grammar only)
Mid-90s turn-based console RPG battles and menu screens as a system: first-person party windows, typed battle
messages in a thin top window, hand cursor, item-get fanfare, palette dims for danger.
Learn: legibility at 320 px, UI motion (windows slide in, cursor bob), sound-per-UI-event.
Don't take: any game's names, monsters, UI frames, fonts, melodies or jingles. Our font, windows, sprites and
music are original.

## Shot list (native px; camera moves on integer pixels)
| # | t | Framing / angle | Move | Why |
|---|---|---|---|---|
| 1 | 0–~5.5 | Battle side view, locked, cat full-body centre, HP window right | encounter swirl IN from white (mosaic + Bayer) then 1 px screen shake on "purr" | hook: a fight already on; the swirl is the medium's own cut |
| 2 | ~5.5–~11.5 | Locked frame, UI on top third (SKILL menu + PURR stats), cat medium below | windows slide in; cursor hops to PURR; cat vibrates 1 px | "a system speaking": the facts are a skill description |
| 3 | ~11.5–~18 | Side-scroll, cat walks right through 3 rooms (sun / storm / vet) | parallax pan (wall 1×, foreground plants 2×) | a journey through moods; storm room drops palette one step |
| 4 | ~18–~23.5 | Locked inventory screen, BONE large in centre | item list slides in; purr rings pulse (Bayer) | "item text as narration"; the "?" keeps it a hypothesis |
| 5 | ~23.5–30 | Back to the battle frame (bookend), then integer tilt up to the fanfare item | hold → SILENCE → SNEAKY PURR → shake → fanfare → LEVEL UP → title card | the turn lands where the film began |

Signature shot: the silence + SNEAKY PURR + "It's super effective!" shake (shot 5). Native move: **game UI as
narration** (skill and item descriptions) and **level up** at the end; palette step for the scared mood.

## Beat sheet (final numbers come from the voice lengths; picture follows `timeline.js`)
0.0 swirl in · 0.6 "A wild CAT appears!" · 1.2 narrator L1 · 3.0 CAT is purring… HP 12→40 ·
~5.5 mosaic cut to menu · cursor to PURR · L2 (25×/s, in & out) ·
~11.5 pan starts · L3 (happy, scared, hurt → calm down) · rain + palette step in room 2 ·
~18 item screen · L4 (bones heal?) ·
~23.5 battle · 0.5 s true silence · "CAT used SNEAKY PURR!" · L5 · fanfare · LEVEL UP · ~28.6 title card.

## Cue map
120 BPM (0.5 s beat), 4/4. Battle loop (pulse 25 % lead + triangle bass + noise drums, echo) under shots 1, 5;
menu theme (same motif, half-time, no drums) under 2 and 4; walk variation (pulse 12.5 %, light hats) under 3,
minor in the storm room. Cuts on bar lines where the voice allows; fanfare on the downbeat after the silence.

## Sound design
| Section | Bed | Foley | Music |
|---|---|---|---|
| 1 battle | room hum (soft noise, low) | swirl sweep, message blip, **purr** (the one organic sound), HP tick-up | battle loop, ducked under voice |
| 2 menu | — | window slide, cursor blips, select | menu theme |
| 3 walk | birds (room 1), rain + thunder (room 2), soft beep (room 3) | 8-fps paw steps, bit-drop on palette step | walk variation |
| 4 item | — | item select, purr rings, sparkle shimmer | menu theme, thinner |
| 5 battle | room hum | true silence 0.5 s, SNEAKY PURR (purr + rising chirp), shake thump, fanfare, level-up arpeggio | battle loop returns, then fanfare |

## Subtitles and titles
The dialog box is the subtitle: bottom 80 px, layered border (ink / white / silver), dithered dark-blue fill,
32×32 narrator portrait (a little phone with a search glass: the channel), original 5×7 uppercase pixel font,
types at ~40 chars/s, ▼ blinks when done. Battle/system messages in the thin top window. Title card at the end
("WHAT DID I GOOGLE TODAY?") in the pixel font at 2×, ink outline, row gradient, Bayer dissolve in.
`subtitles_en.srt` exported from the same cue array.
