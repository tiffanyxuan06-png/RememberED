# RememberEd: App Flow

Matches the app in `index.html` after “One path” (27 Dec 2026) and “Add login” (28 Dec). A page is a `step` in the saved state, drawn by `V.<step>`. The new pages are in the last block of the script, after the comment “One path”; they build on the pages above it.

## Overview
```
home -> Start (nickname)  -> story -> map   an empty house, only the student's own notes
     -> Open the demo     -> story -> map   sample notes and two mysteries; own notes can be added
     -> Log in (optional) -> map            the same progress on another computer

map  [Continue: the one next step]
  -> My notes          -> mynotes -> notes (topics) -> nrecall or norder -> nres -> nteach -> house (roof fixed)
                                     notes <-> nask -> ncard;  nrecall <-> ncard;  notes <-> nres (Look back)
                          mynotes -> Data Wrangling -> pre -> guess -> case -> diag -> read -> teach -> apply -> house
                          mynotes -> Plants         -> ppre -> pguess -> pcase -> pdiag -> pread -> pteach -> papply -> house
  -> Bob's house       -> house
  -> My journal        -> card, stuck, dates (three tabs of one book) -> remember / premember when a review is due
  -> Upload my notes   -> upload -> notes
```
Own notes are the main feature. Data Wrangling and Plants work without AI. In an account they are on `mynotes` only after the student has begun them.

## Shared pages
| Page | Student does | Leads to |
|---|---|---|
| `home` | Types a nickname and presses Start, opens the demo, or logs in | `story` the first time, `map` after that |
| `story` | Sees Bob's house, how two roof plates fell when she forgot, and how to help. Can be skipped | `map` |
| `map` | Presses Continue, or picks one of four places | the next step (`nextStep()`), or that place |
| `mynotes` | Picks a set of notes, newest first, or a demo. Five islands at a time, with arrows for more | `notes`, or the next real step of the demo |
| `house` | After a new situation: the roof is fixed. Else Bob's room, with one thing for each topic taught (`GIFTS`) | the next step |
| `card` (My journal, My journey) | Turns the pages of a book: a list, then one page for each set of notes or demo with stamps, how sure they felt and a button to the next step | next step, `nres` (Look back) |
| `dates` (Review dates) | Sees a month calendar. Picks the exam day (up to a year ahead) and moves review dates, by picking a day or with − and + | the other tabs |
| `stuck` (My mix-ups) | Sees one mark for each of their own wrong answers, practises one | the step that trains it |

## Demo cases (about 10 minutes each)
| Step on screen | Data Wrangling | Plants | Condition to continue |
|---|---|---|---|
| Guess | `pre` | `ppre` | both questions answered |
| Guess | `guess` | `pguess` | not empty |
| Investigate | `case` | `pcase` | 1 to 3 of 6 questions asked |
| Investigate | `diag` | `pdiag` | right cause. "Look at the clues again" goes back |
| Investigate | `read` | `pread` | confidence 1 to 5 chosen |
| Teach Bob | `teach` | `pteach` | 20+ characters, right rule, 2 of 3 key points (in Plants, one of them must be the heat idea), or "I explained it, continue" after two tries with the right rule, then Bob's wrong sentence found |
| New situation | `apply` | `papply` | right answer; each retry changes the task |
| Roof | `house` | `house` | - |
| Review | `remember` | `premember` | right answer and a reason of 15+ characters |

The rule is `on` and `how` in Data Wrangling, and "sugar made" and "sugar used" in Plants.

## Own notes
| Page | Student does | Done when |
|---|---|---|
| `upload` | Confirms 18+ with one tick for every upload, chooses a file or drops one (locked until the box is ticked), names the notes, picks an island look. No sample here: the demo has the sample notes. In the demo a label says how long the notes stay | Bob has read the file |
| `notes` | Picks a topic. The next one is already chosen, with its three steps: warm-up, Teach Bob, new situation. “Edit” renames the notes, changes the island or removes them | - |
| `nall` | Optional: the warm-up cards of all topics in one mixed round. Opened with “All topics” on `notes`. Each mark is saved in its own topic; a refresh starts a new round. No Teach Bob here | All cards rated, or “Stop”: a list of topics, the weakest first |
| `nrecall` | Warm-up with flashcards or typing. After the answer, a card can be turned back to the question and over again. Rating a card goes on to the next one. “Skip to Teach Bob” is always there | "Not yet" cards came back once |
| `nres` | Results: every question in one list. After the warm-up the main button is “Now teach Bob”. As “Look back” (from `notes` and the journal) it shows a finished topic | Opens only when all questions of that way are finished |
| `ncard` | Adds, changes or deletes a warm-up card, written on its two sides. “All cards” lists them, with the questions that wait for an answer. Opened from `nrecall` or `nask`; Back leads there | The card is saved, or the question waits for its answer |
| `nmap` | Optional, from the tab “My Mind Map” beside “Topics” on `notes`. The topic that was picked is already picked on the map. Makes a mind map in their own words, asks for Bob’s suggestion, hides branches to practise, saves it as a PDF. “Back” leads to `notes` | - |
| `nask` | Optional: asks one question about the topic. Opened with “Ask Bob” on `notes`; Back leads there. A click on a slide opens all slides to scroll through. Sample notes have one ready question, and nothing is sent. “Make it a card” opens `ncard` | - |
| `nhall` | **Closed since 27 Dec: no button, and old saved progress on this page opens the map.** Chooses a set of notes or a demo in the hall of Bob’s memory palace. Every door opens its own rooms, and the student stays in the palace until “Back outside”. | - |
| `nroom` | **Closed, like `nhall`.** Puts up to 5 cards of one topic on Bob’s things with a story, then walks past them and remembers. The yellow door leads to the next topic, the blue door in the last room to `nhall` | - |
| `norder` | The warm-up of a topic with steps: puts them in order | order is right |
| `nteach` | Explains from memory; the last question is a new situation | key points found; this repairs the roof, then `house` opens |

Data path: browser opens the file -> `POST /api/notes` -> Gemini -> `check()` drops anything without a real quote -> saved in `S.notes`. After that AI is used only by Ask Bob: the question, the topic's page text and Bob's questions -> `POST /api/notes-ask` -> Gemini -> `judge()` keeps an answer only if its quote is on a page.

## Branches and errors
- Top bar: on the map Mute, Help and Settings. Everywhere else one button at the top left, **Back** (inside a set of notes or its steps) or **Exit**, and Help at the right. Study pages show the steps in the middle. Everything is saved, so Exit does not ask.
- Settings (`settings()`, a pop-up with three pages): **Sound and motion** (song, study sounds, volumes; Bluebonnet, Wind and Library play first, and study sounds can be mixed; button sounds, Moving pictures On or Off; the computer's own reduced-motion setting always wins), **My progress** (nickname, change player, Reset; also log in, log out and delete the account), **About** (How to play, Show me around, credits). Arrow keys change the page, Escape closes.
- Guided tour (`tour()`): lights up My notes, Bob's house, My journal and Continue on the real map, one at a time. Starts from the last page of `story`, Help on the map, or Settings. Skip, Back, Escape, and a click on the lit place all work. Nothing is saved.
- Players: `S.name` is the nickname. The player who is in now is saved under `remembered-v1`, the others under `remembered-v1-own:<nickname>` in the same browser. Progress from before there were names goes to the first nickname. The demo (`S.demo`) is not stored under a name. Students can upload their own notes there too, and those go away with it. It keeps its steps until somebody plays with a nickname or logs in; after that it starts fresh.
- Accounts (optional): email and password in a pop-up on the first page or in Settings. The browser stays the source of truth, and a copy goes online. If two computers both changed something, the game asks which one to keep. A forgotten password can’t be reset yet. See BACKEND_SCHEMA.md.
- Phone: sideways only. Board on the left, card on the right, Bob below; only the board and the card scroll. On the map, Mute and Settings are in the ☰ menu. Upright, or a window under 960 px that is taller than wide: "Turn your phone sideways". Progress is kept.
- A half-finished demo goes on where the student stopped, from the map, My notes, My journal and My mix-ups (`nextOf()`). A finished one starts again at the basics check.
- After a click, the result scrolls into view inside the board or the card (`see()`).
- Refresh or reopen: resume from the saved page. A damaged part of the save goes back to its starting value. If the page still cannot be drawn, the first page opens.
- Browser storage full or blocked: saved without the small page pictures if that helps. If not, a pop-up says once that progress can't be saved, and the game goes on.
- Text boxes stop at 2000 characters.
- Reset my progress (in Settings): asks first, clears answers and repairs, keeps uploaded notes, cards, mind maps, the memory palace and the settings.
- Hints: three levels. Show answer asks first and is noted on the card.
- Wrong rule: show the result, Bob names the problem, link to the pandas docs.
- pandas fails or takes over 25 s: imitated merge, labelled. After one long wait, later tries do not wait again; real pandas is used as soon as it is ready.
- If an upload fails, “Open the demo” is offered. Upload problems (`OOPS`): wrong type, broken, over 20 MB, mixed files, locked, no internet, offline, no topic, busy, slow, region, not switched on (no key), refreshed while Bob was reading (`cut`), other. Each has its own message.
- Reviews: 3, 7 and 14 days after finishing, or 1, 3, 7 and 14 if it was hard. None after the exam date. Days are days of the calendar, so a review is due from the morning.

## Must survive any redesign
- The explanation text from `read` is not visible on `teach`.
- The result table is shown.
- The journal shows evidence only: no scores, stars or leaderboard.
- On a phone, the main button is always on screen and the page itself never scrolls.
- The house has three states: damaged, repaired, cracked.
- "Simulated" and sample-file labels stay.
- Element IDs stay (`start, next, run, again, review, navMap, navCard, ...`). New: `user, begin, demo, skip, exit, cont, mynotes, house, stuckbtn, upl, askb, lookb`. An ID may exist only once on a page.
