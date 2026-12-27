# RememberEd: App Flow

Matches the app in `index.html` as designed and pushed by yj on 25 Dec 2026 (commits `1c20e3a` and `b095a21`). A page is a `step` in the saved state, drawn by `V.<step>`.

## Overview
```
home -> map -> Upload my notes -> upload -> notes -> nrecall (<-> ncard) / norder / nteach -> nres -> notes
                                               notes (roadmap) <-> nmap
                                               notes (ways to study) <-> nask -> ncard
            -> Data Wrangling  -> pre -> guess -> case -> diag -> read -> teach -> apply -> card
            -> Plants          -> ppre -> pguess -> pcase -> pdiag -> pread -> pteach -> papply -> card
            -> Bob's Home      -> house
                                  house -> nhall (hall) <-> nroom (one room for each topic) <-> nroom ... -> nhall
                                  notes (ways to study) -> nroom <-> ncard
            -> My mix-ups      -> stuck
card -> dates, stuck, or (when a review is due) remember / premember -> card
```
Own notes are the main feature. Data Wrangling and Plants are demos that work without AI.

## Shared pages
| Page | Student does | Leads to |
|---|---|---|
| `home` | Reads what the game is | `map` |
| `map` | Picks an island. With saved notes, the map slides to one island per set | the next real step of that island |
| `house` | Sees the roof: damaged, repaired or cracked | the review if due, a half-finished new situation, or `map` |
| `card` (My Journal) | Sees three stamps, and how sure they felt against what they showed | next step, `dates`, `stuck` |
| `dates` | Moves review dates, adds an exam date | back to where it was opened |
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
| My journal | `card` | `card` | - |
| Review | `remember` | `premember` | right answer and a reason of 15+ characters |

The rule is `on` and `how` in Data Wrangling, and "sugar made" and "sugar used" in Plants.

## Own notes
| Page | Student does | Done when |
|---|---|---|
| `upload` | Confirms 18+ (for every upload, or once with "don't ask me again"), chooses a file, names the notes, picks an island look. Or clicks "Try a sample file": the labelled sample opens and nothing is uploaded | Bob has read the file, or the sample is open |
| `notes` | Picks a topic, then a way to study | - |
| `nrecall` | Flashcards or typing, then rates how much was remembered | "Not yet" cards came back once |
| `nres` | Results of one way to study: every question in one list, right the first time or not | Opens only when all questions of that way are finished |
| `ncard` | Adds, changes or deletes a card in Recall. Opened from `notes` after Recall is chosen, or from `nrecall`; Back leads to where the student came from | The card is saved, or the question waits for its answer |
| `nmap` | Optional: makes a mind map in their own words, asks for Bob’s suggestion, hides branches to practise, saves it as a PDF. Opened from the roadmap; Back leads there | - |
| `nask` | Optional: asks one question about the topic. Opened with “I don’t get this part” from `notes`, after a topic is picked; Back leads there. “Make it a card” opens `ncard` | - |
| `nhall` | Optional: chooses a set of notes or a demo in the hall of Bob’s memory palace. Every door opens its own rooms, and the student stays in the palace until “Back outside”. Opened with “Go inside” on `house`; Back leads there | - |
| `nroom` | Optional: puts up to 5 cards of one topic on Bob’s things with a story, then walks past them and remembers. The yellow door leads to the next topic, the blue door in the last room to `nhall` | - |
| `norder` | Puts the steps of the notes in order | order is right |
| `nteach` | Explains from memory; the last question is a new situation | key points found; this repairs the roof |

Data path: browser opens the file -> `POST /api/notes` -> Gemini -> `check()` drops anything without a real quote -> saved in `S.notes`. After that AI is used only by Ask Bob: the question, the topic's page text and Bob's questions -> `POST /api/notes-ask` -> Gemini -> `judge()` keeps an answer only if its quote is on a page.

## Branches and errors
- The top bar is always there: home, Island Map, My Journal, Bob's Home, Tutorial, and the gear for Settings.
- Settings (`settings()`, a pop-up with three pages): **My progress** (Saved or Can’t be saved, Copy my log, Reset my progress), **Comfort** (Moving pictures On or Off, saved in `S.set.calm`; the computer’s own reduced-motion setting always wins; “Ask the 18+ question again” only when that answer is remembered), **About** (Full tutorial, credits). Arrow keys change the page, Escape closes.
- Phone: sideways only. Board on the left, card on the right, Bob below; only the board and the card scroll. The top bar has Back, the step, Tutorial and a menu for the other pages and Settings. Upright, or a window under 960 px that is taller than wide: "Turn your phone sideways". Progress is kept.
- A half-finished demo goes on where the student stopped, from the map, My Journal and My mix-ups (`nextOf()`). A finished one starts again at the basics check.
- After a click, the result scrolls into view inside the board or the card (`see()`).
- Refresh or reopen: resume from the saved page. A damaged part of the save goes back to its starting value. If the page still cannot be drawn, the first page opens.
- Browser storage full or blocked: saved without the small page pictures if that helps. If not, a pop-up says once that progress can't be saved, and the game goes on.
- Text boxes stop at 2000 characters.
- Reset my progress (in Settings): asks first, clears answers and repairs, keeps uploaded notes, cards, mind maps, the memory palace and the settings.
- Hints: three levels. Show answer asks first and is noted on the card.
- Wrong rule: show the result, Bob names the problem, link to the pandas docs.
- pandas fails or takes over 25 s: imitated merge, labelled. After one long wait, later tries do not wait again; real pandas is used as soon as it is ready.
- Upload problems (`OOPS`): wrong type, broken, over 20 MB, mixed files, locked, no internet, offline, no topic, busy, slow, region, not switched on (no key), other. Each has its own message.
- Clipboard blocked: show the log in a text box.
- Reviews: 3, 7 and 14 days after finishing, or 1, 3, 7 and 14 if it was hard. None after the exam date.

## Must survive any redesign
- The explanation text from `read` is not visible on `teach`.
- The result table is shown.
- The card shows evidence only: no scores, stars or leaderboard.
- On a phone, the main button is always on screen and the page itself never scrolls.
- The house has three states: damaged, repaired, cracked.
- "Simulated" and sample-file labels stay.
- Element IDs stay (`explore, start, next, run, again, later, review, navMap, navCard, ...`). An ID may exist only once on a page: `back` belongs to the top bar.
