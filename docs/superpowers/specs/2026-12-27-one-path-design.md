# One path: new flow for RememberEd

Status: **built on 27 Dec 2026, with changes that Tiffany asked for on the way.** This is the first plan, kept for the reasons behind it. For what exists now, read `docs/APP_FLOW.md`. The largest changes: a nickname and a separate demo, Bob's story, My journal as a book (with My mix-ups inside), Bob's room, and Ask Bob is open.

## Why

Tiffany: the navigation is not friendly, and some newer ideas do not fit the hackathon. Keep the art, restructure the flow.

Today a new student clicks 7 times before Bob's first question (sample file), can go to 5 islands and 5 top-bar buttons, and must choose between 6 study tools for each topic.

**Goal:** at every moment there is one clear next step, and it leads to teaching Bob.

**Success:**
- Bob's first question from the sample file: 4 clicks from the first page when the warm-up is skipped (now 7).
- A returning student goes on with 1 click.
- No study page shows more than the steps, Help and Exit in the top bar.
- Nothing a student typed is lost by Exit.

**Not in this change:** new art, 3D, the journal as a book, yj's version of My notes as one long scroll, how Bob judges answers, new AI uses.

**Would make it a failure:** a broken demo on 28 Dec; lost saved progress; a teammate's work deleted.

## Approaches considered

| | What | Trade-off |
|---|---|---|
| **A. One path (chosen by Tiffany)** | One Continue button, one fixed path for each topic | Fewest choices. Touches the most pages and the video script |
| B. yj's plan (`prompts/new-map-journal-settings`) | Four-place map, My notes page, Exit | Pictures are ready, but adds a page and keeps 6 tools |
| C. Tidy only | Hide tools, remove double doors, add Exit | Safest, but students still choose how to study |

From B we take the Exit button, the gate and raft pictures, and the demos inside My notes.

## The flow

```
WELCOME (first visit only)
  [Help Bob find Mei]          [Use my own notes]
         |                             |
         |                      Upload, or sample file
         |                             |
         |                      Roadmap: [Start: topic 1]
         v                             v
  Guess > Investigate >         Warm-up >
  Teach Bob > New situation     Teach Bob > New situation
         |                             |
         +------> ROOF FIXED <---------+
                      |
                     MAP  [Continue: next step]
                      |
                   JOURNAL (stamps, review dates, mix-ups)
```

## Pages

### 1. Welcome (`home`)
The "Teach me!" page stays, with yj's art. It explains the game to a judge in one look.
- Two buttons replace "Go to the islands": **Help Bob find Mei** (main) and **Use my own notes** (`#explore`, goes to `upload`).
- The three small pictures become: Solve a mystery, Teach Bob, Fix her roof.
- Shown when there is no progress and no notes. After that, opening the app goes on at the saved page as it does today, and the logo goes to the map.

### 2. Map (`map`)
- Four places: **My notes** (the gate, `isl-portal.webp`), **Bob's house**, **My mix-ups** (the board, `isl-class.webp`), **Upload my notes** (the raft, `isl-raft.webp`). yj has drawn both new pictures already.
- **Data Wrangling and Plants move inside My notes** (Tiffany, 27 Dec). My mix-ups stays on the map (Tiffany, 27 Dec) and is still in the Journal. The old islands leave the background picture (`SC.lake`: `isl-data`, `isl-plant`, `isl-class`, `isl-notes`).
- Bob's box gets one main button, **Continue**, with what it opens written on it, for example "Continue: teach Bob Outliers". It uses the order the map already has: review due, half-finished demo, notes in progress, new demo, add notes.
- The islands stay clickable for students who want to choose.
- Bob's house opens `house`, which explains the roof. No "Go inside".

### 2b. My notes (a page of its own, Tiffany 27 Dec)
- It opens as a new page with golden light. It does not slide in from the map.
- Every island on both pages lights up on hover, focus and touch, like Bob's house.
- One island for each set of the student's own notes, newest first. Then the two demos, **Data Wrangling** and **Plants**, each with a small "Demo" tag. A new student sees the two demos.
- The demos keep the IDs `#start`, `#plants`, `#review`, `#preview` and the same labels (due, half-finished, play again).
- Five islands at a time, with arrows for more. "Add new notes" leaves this page, because the raft does the same.
- Exit goes back to the map.

### 3. Roadmap (`notes`)
- The next topic is already chosen. One main button: **Start: (topic)**. Clicking another topic changes the button.
- The "How do you want to study?" page goes away.

### 4. Study path for own notes
Steps in the top bar: **Warm-up, Teach Bob, New situation**.

| Step | What happens |
|---|---|
| Warm-up | If the topic has steps: Put in order. If not: 3 flashcards, unseen and weakest first. **Skip, teach Bob now** is always there |
| Teach Bob | As now (`nteach`), one question at a time with notes closed |
| New situation | As now, the last question of `nteach` |
| End | Bob's house with the repaired roof. Main button **Continue**, small button **See my journal** (the stamps) |

When a topic is due for review, there is no warm-up: Continue opens Teach Bob at the new situation, as a review does today.

At the end of the warm-up, a small link **Practise all cards** opens the full Recall with "Type it" and "Add my own card". Students' own cards stay usable.

### 5. Demo cases
The pages do not change. The steps are Guess, Investigate, Teach Bob, New situation. "My journal" is no longer called a step. After the new situation, the same roof page as in part 4.

### 6. Top bar

| Where | Shows |
|---|---|
| Map | Exit, logo, then Journal, Help, Settings: icon and word, no boxes |
| Inside a place (My notes, Upload, house, Journal, mix-ups, dates) | Exit, logo, Help. No Map, Journal or Settings |
| Study pages | **Exit** on the left, the steps in the middle as a trail (tick, here, to come), Help on the right. No logo |

- "Tutorial" moves into Settings as "How to play". On study pages a small **?** still opens the help for that page.
- **Exit is top left on every page except Welcome** (Tiffany, 27 Dec). On the map it goes to Welcome.
- **Exit** goes to the map at once, without a question, because everything is saved. It asks only when the browser can't save (`lost`). 
- Two things are lost today and must be saved first: the "why" sentence in a review (`N.why`), and a half-finished Put in order (`N.a`, `N.bag`).
- Phone: the same trail fits. Finished steps can be pressed, so study pages have no Back.

### 7. Journal (`card`)
As now. It is the only way to My review dates. My mix-ups is also on the map.

### 8. Hidden, not deleted
Ask Bob (`nask`), My Mind Map (`nmap`), Memory Palace (`nhall`, `nroom`).
- One switch in the code, `let EXTRAS=false`, controls their buttons. Turning it on brings all of them back.
- Their code, saved data and tests stay. The tests turn the switch on.
- A student whose saved page is one of these opens the map instead. The browser's Back button does the same.
- The write-up lists them under next steps.

## Rules that stay
Element IDs, state fields, storage key `remembered-v1`, one file, no build step, no new AI use. Old saved data must open. Check 1280 x 800, 844 x 390 and 568 x 320. The page never scrolls and the main button is always on screen. Everything works with the keyboard.

## Build order
Each part is one commit and works without the later ones, so we can stop after any of them.

1. Hide the three extras (`EXTRAS`).
2. Top bar, Help and Exit, with the two saving fixes.
3. Welcome page, new map with four places, the two demos inside My notes, the Continue button.
4. Study path for own notes and the roof page at the end.
5. Words: tutorial, `APP_FLOW.md`, `RESTORE.md`, write-up, video script, tutorial pictures `tu1` and `tu3`.

After each part, run at the same time: `test_flow.py`, `test_pages.py --size 1280x800`, `test_pages.py --size 844x390`, and the Node tests. On 27 Dec, before any change, all of them passed. Tests for moved buttons are updated, never deleted to get a pass.

## People
- **Tiffany is the group leader and decides this flow.** yj and tanj482 are only told about it, so that nobody else edits `index.html` during the build.
- **tanj482** added the three extras: tell them they are hidden, not deleted.
- **Tiffany** commits and pushes. Claude gives the commands.
- Record the video after the last part that gets built.

## Claude's own calls, please check
1. Welcome stays as the first page. The sketch in chat started on the map, but a judge would land there with no explanation.
2. A small **?** stays on study pages, so a stuck student still has help.
3. Warm-up is 3 cards and can be skipped.
4. Exit does not ask "Are you sure?".
5. Bob's house page stays, opened only from the map and at the end of a topic.

## Bob's house (reviewed 27 Dec)
- Before: three small pictures of the same house that looked like buttons, and "Damaged" for a new student.
- Now: the house, and one paper that says what the roof needs. Holes: two steps to tick. Whole: the topics taught. Plate slipped: only the topics to teach again.
- Continue goes straight to that step. "Go inside" (Memory Palace) is not in the preview; Tiffany has not decided on it yet.

## Whole flow, version 2 (Tiffany, 27 Dec). This replaces anything above that disagrees
1. **Welcome**: "Start" (or "Continue" for a returning student) and "Try a demo". No "Help Bob find Mei".
2. **Bob's story** (new students only, two short pages, can be skipped): each roof plate is something Bob knows; she forgot, so the plates fell off. "Start" ends at the map, "Try a demo" ends in the Data Wrangling demo.
3. **Island map**: the camera pulls back from the house to the island. This is the main page, so it has **no Exit**. The logo goes to Welcome. Journal, Help and Settings are only here.
4. **Four places**: My notes, Bob's house, My mix-ups, Upload. Each has Exit, back to the map.
5. **Study**: warm-up, Teach Bob, new situation (own notes) or guess, investigate, Teach Bob, new situation (demos).
6. **Roof fixed**, then Continue to the next topic.
7. **Some days later** a plate slips because Bob forgot again. Continue opens that review.
- Bob's house always says why the roof is broken and what fixes it.
- Demos are named after the subject: "Data Wrangling", "Plants".

## Version 3 (Tiffany, 27 Dec). This replaces anything above that disagrees
- **Two starts, saved apart.** "Start with my notes": My notes, My mix-ups, Journal and Bob's wall are empty until the student adds something. "Try a demo": the same places with sample notes (2 topics taught) and the two mysteries. The map says "Demo, with sample notes". The demo never changes the student's own progress. The two mysteries are only in the demo.
- **Bob's house is now the inside.** Bob is in her room. One plate on the wall for each idea she knows, dashed when missing, cracked when it is time to review. A hole in the ceiling with rain until the roof is fixed. "Why does the roof break?" plays the story again.
- **The roof really moves.** Story: words leave the plates, two plates fall, rain. After a topic: the plates fly back and the rain stops. With "Moving pictures: Off" or reduced motion, only the last picture is shown.
- **The turtle line stays** on every page. Where Bob is in the picture (story, house, roof fixed), the small portrait is not shown, so there is only one Bob.
- For the real game: two saved copies need care in `save()`, `sync()` and Reset. Test this first.

## Version 4 (Tiffany, 27 Dec): furniture instead of plates on the wall
- The hexagons on the wall were not clear, so they are gone. **Every topic a student teaches gives Bob one thing for her room**: bed, sofa, bookshelf, window, clock. The label on it is the topic. Grey shapes show what can still come, and "Next" marks the next one.
- Things are earned only by teaching (explain and use it somewhere new). No coins and no shop.
- When it is time to review, the thing gets dusty. Teaching it once more cleans it. Nothing is ever taken away.
- After "You fixed my roof!" the button is "See my new bed": it drops into the room and Bob jumps.
- The furniture is cut from our own room pictures (`furniture.py`). Limit: 5 things. Later topics are only in the journal.

## Version 5 (Tiffany, 27 Dec): Settings, sound and Look back
- **Settings is a study corner** with three pages of one size. "Sound and motion" opens first: 3 songs as records, 5 study sounds as round windows that move when they play, volumes, button and answer sounds, moving pictures. Bob listens. "My progress" shows her house, Saved, Copy my log and a quiet Reset (it was a big red box on the first page). "About": tutorial and credits.
- **Sound** comes from yj's `prompts/sounds`. Until now it was only files and a prompt: no sound was in the game. `sound.js` has the player with four changes: fade in and out, Mute, `library` and `forest` louder (they were 2 to 6 dB quieter than the others), first volumes 50 and 60 (30 and 40 were very hard to hear).
- Music and study sounds are off at first. Nothing plays or loads before the first click.
- **Mute while studying**: Settings is hidden there, so a small button shows when music or a study sound is on.
- In the real game `sfx()` goes where the answer is checked (table in `prompts/sounds/PROMPT.md`). The preview compares before and after a drawing instead.
- **Look back** (yj, commit 2721a3b) opens from Topics for a topic that is taught or started.
- No extra "quiz" page: the game already asks in seven ways (quick check, pick the cause, find Bob's mistake, put in order, flashcards or typing, teach questions, new situation).
- To fill in by the team: the names in Credits ("Team" and "Art").

## Version 6 (Tiffany, 27 Dec): clean roof, clear questions, the journal is a book
- **Roof**: no words on the plates any more. The plates still fall and come back.
- **Questions**: right and wrong had the same dark colour, two questions shared one page, and a grey dashed button looked broken. Now: one question at a time ("Question 1 of 2"), answers A, B, C under each other, green tick or red cross plus a coloured note, and a plain "Next" that wakes up after an answer. Same look for the quick check, "What happened?" and "Bob says it back", in both demos. No new quiz page.
- **Journal**: yj's drawing of an open book (`journal.webp`), with pages that turn: arrows, arrow keys or a swipe. First the contents (12 on one opening), then one opening for each set of notes: left its island, progress and Bob; right its topics, next review and "Look back". A demo page keeps the three stamps. With "Moving pictures" off, pages change without the turn.
- Dates use the same sums as "My review dates" (`daysOf`, `first`, `revs`, `S.exam`); nothing is saved twice.
- In the real game: `V.card` in `index.html`, `journal.webp` to `art/`. Tests that click `[data-w]` tabs in the old card must change.

## Version 7 (Tiffany, 27 Dec): demo and account apart, two books, one way back
This replaces what older versions say about the start page, "My mix-ups" on the map, Journal in the top bar and "Copy my log".

| | Demo | Account |
|---|---|---|
| Start | "Open the demo" | a nickname and "Start". No password, no email |
| Inside | 3 sample sets at different points, 2 mysteries, mix-ups, dates, an exam | an empty house, only the student's own notes |
| Kept | never, fresh each time it is opened | in this browser, one place for each nickname |
| Upload | no. "Use my own notes" leads to the start page | yes. No sample file here |
| Top bar | yellow "Demo" | the nickname |

- **Both go the same way**: start page, Bob's story (2 pages), tutorial (the team's animation, `prompts/tutorial-animation/SCRIPT.md`), island map. With a nickname that is known, straight to the map.
- **Limit**: a nickname is not a lock. On a shared computer, anyone who types the same nickname opens that progress. The page asks for no real name and never lists the names. Nothing goes to a server, so an account does not follow the student to another computer.
- **No room in the browser**: the player is not switched, and a message says so.
- **To the map**: the rain stops, then one camera flies back while Bob's house stays the same house. With "Moving pictures" off it changes at once.
- **Bob's house on the map**: the picture can be clicked too (before: only its label, on computers).
- **My journal** is an island (picture `isl-notes-1.webp`) in the place of My mix-ups. Inside: the book "My journey", the book "My mix-ups", and a calendar for "My review dates" with a turtle for a review and a flag for the exam.
- **One way back**: only the button at the top left. "Back" goes to the page it was opened from, "Exit" goes to the map. "Back to my journal", "Back to the island map", "My notes" (on the roadmap) and "I'm done looking back" are gone.
- **Copy my log** is for our user test. Now in Settings, About: "Helping us test? Copy my answers".
- **In the real game**: rule 6 in `AGENTS.md` says "No login"; it needs a line for nicknames. Progress saved before there were names goes to the first nickname that is typed. Keep `remembered-v1` for the player who is in. Uploaded notes hold pictures, so test two accounts with real PDFs for room in the browser.

## Version 8 (Tiffany, 27 Dec: "My journal is a bit weird")
This replaces the room with two books and a calendar from Version 7.
- **Why it was weird**: an extra page that only had three doors, books that floated on the wall, each name written twice, and the calendar shown twice.
- **Now**: the My journal island opens one book straight away. Three tabs at the top of the book: "My journey" (contents, then one opening for each set of notes), "My mix-ups" (with the number to practise) and "Review dates" (calendar left, days to move right).
- **Way back**: from all three tabs, one "Exit" to the map. "Back" is only left on My notes topics, a card and "Look back".
- A new account has the same book and the same tabs, still empty, with "Upload my notes".

## Version 9 (Tiffany, 27 Dec)
- **The hole in Bob's roof** (inside her room) is drawn again: the whole broken edge, the thickness of the roof, snapped boards, cracks, rainy sky behind it, two chips on the floor. On phones it sits lower, so it is not cut off.
- **Ask Bob is back** (Tiffany's decision; replaces "gone" in older versions). A small button next to "Your roadmap". It asks about the topic that is picked. "Back" leads to the topics; the old "Back to the ways to study" links are gone, also on the card page.
- **Sample notes**: one ready question with a ready answer for each topic, and nothing is sent to Google. The page says so. With a student's own notes it uses `/api/notes-ask`, as now.
- Still out: My Mind Map and Memory Palace.

## Version 10 (Tiffany, 27 Dec: "I can't follow the flow when I open an island in My notes")
- **One set of notes, new page.** Left: "Pick a topic", one card for each topic with its state (Start here, 1 of 3 steps done, Bob knows it, Time to review). Right: the picked topic and its three steps, Warm-up, Teach Bob, New situation, with "Now" on the next one. Same names as in the bar on top while studying.
- The red button always opens the next step. When a topic is done, it says "Next topic".
- The page cards are gone (they looked like buttons, but did nothing). Name, island and Remove are behind one small "Edit" button.
- **Back** from a step leads to this page, so the student sees the new tick. Before, it led to the map.

## Version 11 (Tiffany, 27 Dec: bigger flashcards, no bar)
- **The frame at the bottom is gone on every page**, with the words "Do this now". The buttons stay at the bottom right. Bob speaks in a bubble only in the story, while the student teaches her, for a hint, and when there is an answer, a mistake or news. The hidden words are still there for screen readers.
- **Warm-up cards**: one big card fills the page. On top: small progress marks, Flashcards / Type it, Add my own card. The hint is on the card. Tap the card (or the button, or Space) to turn it over.
- **One tap less for each card**: "Not yet", "Almost" and "Got it" save the mark and open the next card at once (before: pick a mark, then press Next card). Keys 1, 2, 3. A "Not yet" card still comes back once.
- Learned from: Quizlet (tap the card to turn it; sort into Still learning / Know) and Anki (show the answer first, then a mark, with keys). Kept simple: three marks, no settings.
- "Type it" uses the same big card.

## Version 12 (Tiffany, 27 Dec: redesign Teach Bob, own notes)
- **Bob asks, you write big.** Bob sits next to a speech bubble with her question. The writing space under it is almost as wide as the page. The empty "Your notes are closed" board is gone; a small "Notes closed" sign stays at the top.
- **A hint and Bob's reaction are in the same bubble**, under the question, so the student looks at one place.
- **After "Tell Bob"** the sheet has two halves. Not heard yet: your words | what Bob heard. Understood: your words and what Bob heard | the page of your notes, to compare.
- **"Add that part"** is new. Bob said "you can add that part, or go on", but there was no button to do it.
- "See: question 1" opens a question that is already taught (before: "Look again" on the board). During the new situation its page stays closed, as before.
- What Bob checks, the saved words, the hints and the answer are not changed. The page never sends the answer to an AI.
- Learned from: Betty's Brain (the student teaches a character who starts with no knowledge), ReExplain (says back what it understood).
- Not changed: Teach Bob in the two demo mysteries. Their left half shows the tables, which the student needs there.
