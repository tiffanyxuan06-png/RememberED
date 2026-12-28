# RememberEd: UI Brief

**Owner: yj.** Picture reference: the design canvas (36 pages for computer, the same 36 for phone, 24 wireframes). The app's `case` and `diag` pages share one picture there.

## One path (27 Dec 2026, decided by Tiffany): this part wins where the older text below says something else
The art, colours and fonts stay. What changed:

| Page | Now |
|---|---|
| Top bar | Map: Mute, Help, Settings (on phones Mute and Settings are in ☰). Other pages: Back or Exit at the top left, the steps in the middle, Help at the right. No tabs |
| `home` | Nickname and Start; Open the demo and Log in below it. Log in and a new account are pop-ups |
| `story` | Bob's house loses two roof plates; plates and rain really move. The way to the map is one camera move |
| `map` | Four places: My notes (gate), Bob's house, My journal (book), Upload my notes (raft). They light up on hover, focus and touch. One main button: Continue |
| `mynotes` | A page of its own, with one island for each set of notes and the two mysteries |
| `notes` | Topics on the left, the chosen topic with its three steps on the right |
| `nall` | The same large card, with the name of its topic above it. At the end, one row with a bar for each topic |
| `nrecall` | One large card in the middle, which turns both ways; the small actions are above and below it. No box of Bob |
| `upload` | A large place for the file (a lock until the tick), and one tick box under it. Errors use the same sheet. While Bob reads, the bar and a percentage (an estimate) keep moving and the slides are large |
| `nask` | Bob’s speech bubble holds the question or the answer; the words and the page they come from are right under it. Slides are large, and a click opens all of them. Five dots show the questions left |
| `ncard` | Two sides of one card next to each other: front is the question, back is the answer |
| `norder`, `nres` | One open book: the loose steps, or the score with Bob, on the left page; the order, or every question, on the right page. On phones the steps of Put in order stand in two columns |
| `case`, `diag`, `teach`, `apply`, `remember`, and the same pages of Plants | One open book: clues and tables on the left page, Bob and the student’s part on the right page. On phones the answer buttons come first |
| `nteach` | Bob asks in a speech bubble; the student's words are the largest part; after the answer her page opens beside them |
| `card`, `stuck`, `dates` | One open book with three tabs; pages turn. `dates`: a month calendar on the left (yellow with Bob: review, red with a flag: exam, a border: today, dashed: a day that can be picked), the exam and the reviews on the right, the exam first |
| `house` | Bob's room with one new thing for each topic, or the fixed roof right after a new situation |
| Settings | Sound and motion, My progress (also log in and log out), About |

Still true for each page: 1280 x 800, 844 x 390 and 568 x 320, no page scroll, the main button on screen, 44 px buttons, everything works with the keyboard and with less motion.

## Design

### Colours
| Use | Colour |
|---|---|
| Ink: outlines and text | `#17130F` |
| Card / table paper / table heading | `#E9DDB6` / `#F6EDCF` / `#D9CB9E` |
| Bob's box | `#EFE3BF` |
| Top bar | `#3D2C20` |
| Main button, hover | `#9A5238`, `#7F4029`, text `#FFF6DC` |
| Chosen answer, links, chalkboard | `#2F5A5F` |
| "Do this now" text | `#7F2F20` |
| Clue found / kept row / problem row | `#F2CE73` / `#CFDDA0` / `#E7B49C` |
| Focus outline | `#D9A74C`, 4 px |

Never use colour alone: a kept, missing or wrong row also says so in words or with NaN.

### Fonts
- Headings and logo: IM Fell DW Pica, 34 px. Never put numbers in it, they are hard to read.
- The question a student must answer: Averia Sans Libre bold, 27 px (22 px when it is long or the card has two; 19 and 17 px on phones). It is the biggest text on its card, so the page title above it is small (21 px, 17 px on phones).
- Bob and body text: Averia Serif Libre, 18 px.
- Labels, answers, buttons: Averia Sans Libre, 15 to 19 px.
- Tables and code: Courier Prime, 17 px (13 px in phone tables).

### Layout
- **Computer:** 1280 x 800. Top bar 64 px, then one full scene. Tables and pictures on the left (about 700 px), one paper card on the right (about 490 px), Bob's box over the bottom of the scene.
- **Phone:** sideways only. Top bar with Back, step line, Tutorial and a menu; board or scene on the left, card on the right, Bob's box along the bottom. The page itself never scrolls; the board and the card do. The stage is at least 720 wide and about 372 high and is made bigger or smaller to fill the screen. Held upright, the app asks the student to turn the phone. On the canvas the phone pages are still the old upright ones.
- **Bob's box:** a framed paper box with notched corners (`art/frame.png` as a border image, slice 54). Never a full-width bar. It holds Bob, one "Do this now" line, one sentence from Bob, and the page's main button. On `home` Bob is large in the scene, so the box has no small Bob.
- **Steps:** Guess, Investigate, Teach Bob, New situation, My journal. Steps not reached yet are dashed and cannot be clicked. The steps are hidden on home, map, Bob's Home, stuck, and on the card until the case is finished.
- Buttons are at least 44 px high. Motion is slow and small.
- **Reduce motion (yj decided, Dec 25):** the real app follows the computer's setting. Under `@media (prefers-reduced-motion: reduce)` stop every animation (water, clouds, sunlight, smoke, Bob, page changes) and show the still picture. Nothing may need motion to be understood. The design canvas ignores the setting on purpose, so its animations can be checked, so don't copy that part.

### Pages
| Page | Scene (`art/`) | What is special |
|---|---|---|
| `home` | the house in its real state, inside the forest | Bob stands beside it; card "I know nothing. Teach me." |
| `map` | lake; `hs-b`, `hs-f` or `hs-d`, `isl-data`, `isl-plant-0/1` | Bob's Home and one island per subject. The islands are the buttons; Bob's box has none here. With several sets of notes the map slides right.  |
| `pre` | `classroom.webp` | Class list on the chalkboard. A right answer colours one row, then the ID column |
| `guess` | `classroom.webp` | Mei's desk is the only one with no paper: a clue |
| `case`, `diag` | `board.webp` | Report on a peg line, both tables pinned. Every clue found stays marked. On the right cause, threads join matching rows and Mei's has nothing to tie to |
| `read` | `book.webp` | Text on two book pages, small pictures of which rows each `how` keeps |
| `teach` | `board.webp` | Bob hangs up the students her rule kept, and pins her table |
| `apply`, `remember` | `library-dim`, then `library-lit` when right | Books on a shelf with gaps for missing ones |
| `card` | the house | Three stamps, no score |
| `house` | the house | Small pictures of the three states, the current one marked "Now" |
| `stuck` | `chalk.webp` | "My mix-ups": one chalk mark for each of the student's own wrong answers. No class data. A button back to where the student came from |

### How the design maps to the code
- **Images:** keep them as files in `art/` beside `index.html`. Do not paste them into `index.html`: together they are about 3 MB. Load only the current page's scene.
- **`#key` and `#how`:** the design shows buttons, not dropdowns. Keep the two `<select>` elements as the real values, made visually hidden (1 px, not `display:none`, because the tests use them), with `tabindex="-1"` and `aria-hidden="true"`. The buttons set the select's value.
- **`#next`, `#run`, `#again`, `#start`, `#later`, `#review`, `#explore`, `#tomap`, `#prac`:** same IDs, now inside Bob's box. Where two could show at once, show only the one that is the next step.
- **`#next` on `guess`:** stays clickable when the box is empty, and does not move on.
- **`#out`:** still holds the code in a `<pre>` and the result table, now pinned on the left. Keep the line that says whether real pandas or the imitation ran.
- **`#later`:** keeps going to the map, as the app does now. The design canvas stays on the card there.
- **`#prog`, `#progwrap`:** can be restyled as the steps. Keep the IDs.
- The canvas shows an example explanation in Teach Bob and an example record. The app starts empty and shows the student's real record.

## Constraints (already decided)
- Theme: Bob is a sea turtle, and she is the only character; underwater vintage storybook world.
- Change styles, illustrations and page layout. Keep element IDs, state fields and logic.
- Works on phones held sideways (from 568 x 320) and at 1280 px with no horizontal scroll. Pictures are never cut off.
- Keep the rules under "Must survive any redesign" in APP_FLOW.md.

### Added Dec 25 (from yj's review)

- **Show hint** button in Bob's box on guess, case, diag, teach, apply and remember. Three levels, as in the PRD: where to look, a comparison, half the answer. Hints never block passing.
- **Animation:** use `bob-*.svg` (animated) instead of the still Bob pictures. Slow fish, seaweed, water, clouds, sun, lamps and hanging tags.
- **Flow:** no "match on" choice in the library task (it had one option). After a run the settings are greyed out. A wrong run says what is wrong and that the tables swap next time. Buttons that can't be used yet are dashed and disabled. The explanation box starts empty. One name everywhere: My Journal.
- **Card stamp:** a teal ink stamp with a tick (yj's pick); a pale dashed one when not earned yet.
- **Show answer** button under Show hint on diag, teach, apply and remember. It first asks "Are you sure? Try to recall a little more first." (Let me try again / Show me the answer). The answer is shown, not filled in, and the card says when it was seen.
- **After a wrong rule:** a pink "Not yet. Change an answer above." notice with the reason, and the button reads "Change the rule first" until something changes.
- **Island map:** Bob's Home in the middle, Data Wrangling, My notes, My mix-ups and Plants in a curve round it.
- **Buttons:** no underlined link text anywhere; small actions are paper buttons with a dark border. Reset asks "Are you sure?" first.
- **Special cases** (canvas row): still reading, wrong file type, too big (over 20 MB), locked PDF, upload stopped, no topic found, pandas did not load, offline, welcome back, copying blocked.
- **Upload my notes:** the main feature; the demos, Data Wrangling and Plants, come second. The limits (20 MB, PDF, JPG or PNG, no password) are shown before the student chooses a file. Notes take the file's name, and the student can rename them. The canvas uses a sample file.
- **Where buttons lead:** the map, journal and Bob's Home go to the next real step: the library after teaching Bob, the review when it is due. Nothing sends a student back to the start.
- **Back to clues** is now a button, "Look at the clues again". Show answer appears on the case page only after one question is asked.
- **After a wrong merge rule:** a button to the official pandas page, as the PRD asks.
- **While pandas loads:** the button reads "Running your rule…" and Bob says it can take a few seconds. After 25 s use the "pandas did not load" page.
- **Journal:** buttons for My review dates, My mix-ups and Copy my session log. If copying is blocked, the button leads to the text.

New pages and parts added on Dec 25.

Already in the app: the Tutorial button, Teach Bob from own notes, several sets of notes, island themes, the roadmap for own notes, Recall, Put in order, "A page Bob can't read", the Back buttons, Bob says it back, My review dates, and the Plants case with its review.

What each one is:
- **Tutorial button** at the top right of every page: first a short tutorial for that page, then a button to the full one, which includes how to upload notes. It opens over the page, so no work is lost. Bob is the only character; there is no guide turtle.
- **Bob says it back:** after a right rule, one of Bob's three sentences is wrong on purpose. For Mei: "NaN means that Mei scored zero."
- **Teach Bob from own notes:** one question at a time, notes closed; the page opens after the answer, and the student confirms or corrects what Bob read.
- **My review dates:** 1, 3, 7, 14 days for a hard topic, 3, 7, 14 for an easy one; dates can be moved; an exam date stops later reviews.
- **Plants review after 3 days:** the greenhouse at night with the heater on.
- **Plants case:** the pages `ppre` to `premember`, with the scenes `sheds`, `icy-0`, `icy-1` and `cellar`.
- **Several sets of notes:** one island for each set, with "Add new notes" last.
- **Island themes:** Desk (default), Forest, Beach, Snow, Night sky and Science lab. Chosen while Bob reads the file, or later with "Change island".
- **Roadmap for own notes:** topics in a suggested order, any topic can be opened, up to 8 topics. Each topic has three ways to study: Recall, Put in order, Teach Bob. Only Teach Bob repairs the roof; her last question is a new situation that is not in the notes.
- **Recall:** opens as flashcards, with "Type it" one click away. Students rate themselves, and "Not yet" brings the card back once.
- **A page Bob can't read:** the student can add a clearer page or go on without it.

### Way back (yj, Dec 25)
- My mix-ups and My review dates have "Back to my journal" beside the logo; on phone it is in the top bar too. It returns to the card the student came from. When My mix-ups was opened from the map, it says "Back to the island map".
- The My Journal tab opens the card of the last case the student was in.
- Teach Bob for own notes has "Choose another way to study".
- On phone, each step page after the first has a Back button.
- Every new side page needs a clear way back too.
