# RememberEd: script for the tutorial animation

**The film is made (28 Dec 2026). It is 15.7 seconds long, because it runs 1.15 times faster than this script. For sounds and texts, use the times in [files/NOTES.md](files/NOTES.md), not the ones in the tables below.**

For the team member who makes the animation. Tiffany decides; ask her if something is unclear.

## Where it goes

Nickname → Bob's story (made) → **your animation** → "Go to the map" → island map.

You can see the place now: open `index.html`, type a nickname, press Start, then Next twice. The page is called "How you help Bob". Three still icons are there now. Your animation takes their place.

**What the student must know at the end:** I find something out, I teach Bob in my own words, I use it somewhere new, and that repairs her roof.

**Length:** 15.7 seconds in three parts (the first plan was 18 seconds). It plays once and stops on the last picture. "Go to the map" works from the first second, so nobody has to wait.

## Before you: Bob's story (already made, do not redo)

| Time | Picture | Text on the page |
|---|---|---|
| Page 1 | Bob's house, whole roof, light forest. Bob smiles. | **This is Bob's house.** Each plate on the roof is something Bob knows. |
| Page 2 | It gets dark, rain starts, two roof plates fall. Bob worries. | **Then Bob forgot.** The plates fell off, the rain came in, and she lost everything in her room. |

## Your animation

### Part 1, find out (0 to 6 s)

| Time | What we see | How it moves | Sound |
|---|---|---|---|
| 0.0 to 1.0 | Light background. The Data Wrangling island in the middle. | The island comes up 40 px and stops softly. | none |
| 1.0 to 2.5 | A hand pointer comes from the right and taps the island. | The island lights up (warm yellow glow, as in the game). | `click` |
| 2.5 to 5.0 | Two class lists, side by side. The name "Mei" is on the left list. On the right list her line is empty. | A magnifying glass goes from left to right and stops on the empty line. | none |
| 5.0 to 6.0 | Bob looks in from below, with a question mark. | Bob comes up and tilts her head. | none |

**Text (the game writes it):** 1. Find out what happened.

### Part 2, teach Bob (6 to 12 s)

| Time | What we see | How it moves | Sound |
|---|---|---|---|
| 6.0 to 7.0 | Bob alone, large, on the left. | The lists slide away to the left. | none |
| 7.0 to 9.5 | An empty speech bubble from the right (the student). Three lines fill it. | The lines draw one after the other, like handwriting. No readable words. | none |
| 9.5 to 10.5 | Bob thinks, then her eyes get big. | `bob-think`, then `bob-wow`. A small jump. | `right` |
| 10.5 to 12.0 | Bob smiles. One loose roof plate is next to her. | The plate starts to glow. | none |

**Text (the game writes it):** 2. Teach Bob in your own words.

### Part 3, use it somewhere new (12 to 18 s)

| Time | What we see | How it moves | Sound |
|---|---|---|---|
| 12.0 to 13.5 | Another place: the library. The same kind of two lists, but with books. | Quick slide to the left. | none |
| 13.5 to 14.5 | The missing line gets a green tick. | The tick draws itself. | `right` |
| 14.5 to 16.5 | Bob's house in the rain. Two plates fly from the ground back to the roof. The rain stops. | Same movement as on the page "You fixed my roof!". | `roof`, two times |
| 16.5 to 18.0 | The whole house in the light. Bob is happy next to it. | Bob jumps once. Then everything is still. | `finished` |

**Text (the game writes it):** 3. Use it somewhere new, and her roof is fixed.

## Pictures to use

Only pictures that we already have, so the style stays the same. They are in `art/`:

- Bob: `bob-look.svg`, `bob-think.svg`, `bob-wow.svg`, `bob-smile.svg`, `bob-happy.svg`
- House: `house-b.webp` (holes), `house-f.webp` (whole)
- Island: `isl-data.webp`
- Places: `classroom.webp`, `library-dim.webp`, `library-lit.webp`

You may draw the pointer, the magnifying glass, the lists, the bubble and the tick. Black line `#17130F`, paper `#FFFAEA`, yellow `#F2CE73`, red brown `#99503A`, dark green `#2F5A5F`, tick green `#4E7A35`.

## Rules

- Bob is a **sea turtle**, and she is a "she".
- No words inside the picture. The game writes the text, so it stays sharp on phones. "Mei" on the list is the only exception.
- No voices. The sounds are the ones the team chose, from `prompts/sounds/`. Send the animation **without** sound. The game plays them at the times in `files/NOTES.md`.
- No flashing, and nothing that shakes the whole picture.
- It must be clear without sound.

## What to send

| File | Size |
|---|---|
| `tutorial.mp4` (H.264, no sound track) | 1280 x 720, 30 pictures a second, at most 3 MB |
| `tutorial-1.webp`, `tutorial-2.webp`, `tutorial-3.webp` | 1280 x 720, the best picture of each part, at most 120 KB each |

The three still pictures are for students who turned "Moving pictures" off, and for when the film does not load.

Put the four files in `prompts/tutorial-animation/files/`. Do not change `index.html`; Tiffany's side puts the film in.

## Check before you send

- [ ] Somebody who does not know the game watches it once, without sound, and can say the three steps.
- [ ] The important things stay away from the outer 60 pixels.
- [ ] It is still clear at 400 pixels wide, as on a small phone.
- [ ] The last picture can stay on the screen: a whole house and a happy Bob.
- [ ] You wrote down who made it, and with which tool, for the Credits.
