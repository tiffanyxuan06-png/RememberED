# How to go back

Newest first. Add one line for each commit that changes the app or backend.

| Date | Commit | What changed |
|---|---|---|
| 28 Dec | "Add All topics" | “All topics” on `V.notes` and the new page `V.nall` (last block of the script): the warm-up cards of all topics, mixed. Marks go into the old field `got`. No new saved data. Tests: `all_topics()` in `tests/test_pages.py` |
| 28 Dec | "New layout for upload, Ask Bob and own cards" | `V.upload`, `V.nask` and `V.ncard` are wrapped once more at the end of the script (comment “Upload, Ask Bob, My own card”) and use the desk of Teach Bob; CSS is at the end of the style block. New: a file can be dropped on the upload page (after the tick), the list of cards opens from “All cards” (`#mycards`), and a warm-up card turns both ways after the answer (last `V.nrecall`). `readNotes()` puts the page pictures in the new place. The pages in Ask Bob are large (`slides()`), and a click opens all slides to scroll (`openSlides()`). New saved data: large page pictures in the browser’s IndexedDB `remembered-pages` (`keepBig()`, removed by `dropBig()`); `remembered-v1` is the same. One tick for every upload: `kept18()`, the second box and `#ask18` in Settings are gone, and the old field `keep18` is not used. While Bob reads, `moveOn()` keeps the bar and its percentage going and `drawBig()` draws the slides. Older notes show the small pictures |
| 28 Dec | "Add tutorial film, remove copy button" | Settings, About: the row “Helping us test?” is gone, with its code (also in the older `settings()`). The log is still saved. Credits say who made the art. Third page of `V.story`: the team’s film from `art/tutorial/` in place of three icons (`loadFilm()`, `showFilm()`, `noFilm()`, `dropFilm()`), with times from `prompts/tutorial-animation/files/NOTES.md`. New saved field `film`: it plays once for each nickname, then three still pictures. `sfx()` now returns its sound, so it can be stopped. Tests: `film()` in `tests/test_pages.py` |
| 27 Dec | "New How to play and a guided tour" | How to play has five pages for the new flow (`HOWTO`, before `TFULL` with seven old pages; pictures `art/how1.webp` to `how4.webp`). Guided tour of the map (`tour`, `STOPS`, buttons `showme`, `tourgo`, `stour`): only when the student asks. Help texts of old pages corrected. Nothing new is saved. The old pictures `art/tu1.webp` to `tu7.webp` are still there, but not used |
| 27 Dec | "Add team names" | The names of the team in Settings, About, Credits (`CREDITS`) |
| 27 Dec | "One path" | New flow, all in the last block of the script in `index.html` (comment “One path (27 Dec 2026)”). It wraps the older pages, so undoing this one commit brings the old flow back. New: nickname and demo (`enter()`, keys `remembered-v1-own:<nickname>`), `V.story`, `V.mynotes`, Continue (`nextStep()`), topics page, warm-up, card and Teach Bob layouts, journal book, Bob's room (`GIFTS`), sounds, new Settings. `V.nres` is now also Look back. My Mind Map and Memory Palace have no button. New saved fields: `name`, `demo`, `seen`, `set.sound`, `since` in notes, `warm` in `prog`. **If you go back:** progress of other nicknames stays in the browser but the old version does not show it. New files: `art/furniture/`, `art/sound/`, `art/journal.webp`, `art/isl-portal.webp`, `art/isl-raft.webp`, `tests/test_live.py`, `tests/fake-google.mjs`. `api/` did not change |
| 27 Dec | "Add results page" | New page `V.nres`: when every question of Recall, Put in order or Teach Bob is finished, one list shows how each went (`allDone()`), and a finished way on the study page opens it. “Try hard cards again” starts Recall with those cards only (`hard`, `N.only`). `V.nlook`, its buttons and “Look again” in `V.nteach` are gone. New saved fields in `prog`: `tries`, `ord`, `peek`, and `only` in `rec`; older notes open as before. Tests: `results()` in `tests/test_pages.py`, in place of `look_again()` and `look_back()` |
| 27 Dec | `2721a3b` "Add Look back" | Page `V.nlook` (Look back), new saved fields `typed` in `prog` and `lw`. Finished topics and ways to study are green (`stateOf()`). Small page pictures show the whole slide |
| 27 Dec | "Add Settings" | Gear `#navSet` after Tutorial (in the ☰ menu on phones) opens `settings()`. `#reset` left the map and `#copy` left My Journal for Settings; the 18+ button `#ask18` left the upload page for Settings. New saved field `set` (`set.calm` for Moving pictures, class `calm` on `<html>`); older saved data opens with `set:{}`. Tests: `open_settings()` and the settings checks in `tests/test_pages.py` |
| 27 Dec | "Fix PDF symbols, skipped pages, look again" | Signs from the Symbol and Wingdings fonts (`plain()`, `pageText()`) show as “=”, “→”, “π” and not as an empty box. Notes saved before are repaired when the game opens. The roadmap in `V.notes` names the pages without questions (`noPages()`). In `V.nteach` a taught question is a button that shows it again (`N.look`); new saved field `words` in `prog`, older notes open as before. Tests: `symbols()`, `skipped()` and `look_again()` in `tests/test_pages.py` |
| 27 Dec | "Keep the palace inside Bob's house" | Demo doors are always open; "Add my own card" from a room is written in that room (`roomLook()`); the room no longer links back to the study page |
| 27 Dec | "Fix memory palace, add demo doors" | Eight palace bugs (double click, old ticks, place of an own card, drafts, score with two tabs, walk after a refresh, long words, back link); sliding wall in `V.nhall`; rooms for the two demos (`DEMOS`, `demoOf()`). The words of two book pages moved to `MERGES` and `GAIN`, unchanged. New saved field `demos` |
| 27 Dec | "Add memory palace" | New pages `V.nhall` and `V.nroom`, 11 pictures `art/pal-*.webp`, button “Go inside” in `V.house`, link “Remember it in Bob’s memory palace” in `V.notes`, the way back to a room in `V.ncard`, scene kind `pal`. New saved fields `pal` and `room` in each set of notes; older notes open as before. Tests: `palace()` in `tests/test_pages.py` |
| 27 Dec | "Add Ask Bob" | New page `V.nask`, button “I don’t get this part” in `V.notes`, new `api/notes-ask.js` (also in `vercel.json` and `tools/dev.mjs`), shared parts of `api/notes.js` exported. New saved fields `pgText` and `ask` in each set of notes; older notes open as before. Tests: `ask_bob()` in `tests/test_pages.py`, `tests/notes-ask.test.mjs` |
| 27 Dec | "New home page in a cream frame" | `V.home` and `HOW`: no box at the bottom (`nobox` in `desk()`), three steps and one button. Home CSS (`.home`, `.hsteps`), closer forest (`--hs2`, `--hx2`, `--hy2` in `fit()`) |
| 26 Dec | "Add My Mind Map" | New page `V.nmap` with `mapLib()`, `mapOf()`, `printMap()`; button on the roadmap in `V.notes`; `tellLost()` taken out of `render()`. New saved field `map` in each set of notes; older notes open as before. One new library from jsDelivr. Tests in `mind_map()` in `tests/test_pages.py` |
| 26 Dec | "Add my own cards to Recall" | New page `V.ncard`, `deckOf()`, `tidy()`; `V.nrecall` reads the mixed cards. New saved field `cards` in each set of notes; older notes open as before. Tests in `cards()` in `tests/test_pages.py` |
| 26 Dec | "Answers typed in Recall are kept" | `keepRec()` in `V.nrecall`: saved as `rec` with the progress of the topic. Test in `rest()` in `tests/test_pages.py` |
| 26 Dec | "Old mix-up marks stay away" | `since` on the sample notes in `openSample()`, used in `mixups()`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "The simulated review uses no real date" | `reviewed()`: only a review that is really due counts. The first real one clears `due`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "Recall again keeps Done 3 of 3" | `V.nrecall`: new ratings are added to `p.got`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "Play again is a fresh game" | `play()`, `over()` and `nextOf()`: answers are cleared, stamps and dates stay. New saved fields `re` and `first`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "The Back button goes one page back" | `mark()` and the `popstate` listener before `go()`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "Words typed to Bob about own notes are kept" | `draft` in `V.nteach`, saved with the progress of the topic. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "My Journal remembers that the answer was shown" | `sawAnswer()` and `markHelp()` after `desk()`. New saved field `saw`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "A clearer photo asks the 18+ question" | `BOX18()` in `askPage()`. Tests in `rest()` in `tests/test_pages.py` |
| 26 Dec | "One review is enough after a long break" | `nextRev()` before `reviewed()`, also for own notes in `V.nteach`: review dates that have passed count as done. Tests in `serious()` in `tests/test_pages.py` |
| 26 Dec | "Two tabs keep the same progress" | `sync()` after `fit()`, and `seen` in `save()`: a tab takes over what another tab saved, and stays on its own page. Tests in `serious()` |
| 26 Dec | "A finished upload does not interrupt the student" | `keepNotes()`: the current notes and topic change only when the student is on the upload page. Tests in `serious()` |
| 26 Dec | "My Journal shows the classroom for Data Wrangling" | `reportBoard()` before `V.guess`, used in both places. In the journal, Mei is back on the board only after Bob was taught. It replaces the island with two tables. Tests in `tests/test_pages.py` |
| 26 Dec | "Upload other notes from the roadmap" | `V.notes`: `#more` and "Saved" at the top (`.uprow`), and a box that asks to keep or remove the notes. Notes were already saved by themselves; that is not changed. Tests in `tests/test_pages.py` |
| 26 Dec | "The 18+ question has a second box: don't ask me again" | `agree`, `kept18()` and `used18()` before `V.upload`, new saved field `keep18`. Nothing is sent without box 1 or a remembered yes. Someone who ticked the old box is asked once more. The server is not changed. Tests in `tests/test_pages.py` |
| 26 Dec | "Upload page: file button on the board, sample file below it" | `V.upload`: both buttons are on the board, also after an error, and Bob's box has none. The tick box is still needed for a real file. While Bob reads, the island is a picture button (`isleBtn()`, also for Change island on the notes page) and Stop is a link, like Choose another file in `askPage()`. Tests in `tests/test_pages.py` |
| 26 Dec | "My Journal shows the island of the tab, and undo looks different" | Scene `isle` in `scene()` and `isles()` before `V.card`: Data Wrangling and My notes show their island from the map in place of Bob's house. Plants is not changed. In Put in order, `.undo` is a link with an arrow, made by `link()`, also for Look at the clues again, Choose another way to study, Back to my roadmap and Remove these notes. Tests in `tests/test_pages.py` |
| 26 Dec | "The question is the biggest text on its card" | Class `ask` on every question (`mid` for two on one card, `long` for long ones from own notes), and a smaller page title above it. Only sizes and line breaks: the words and the judging are not changed. Test in `tests/test_pages.py` |
| 26 Dec | "Bug 3: The library pictures swap with the line of code" | `transfer()`: the first table in the line is the picture on the left, also in the review. The answers are not changed. Tests in `tests/test_pages.py` |
| 26 Dec | "Bug 2: The island map opens in the right place at once" | `slide(v,jump)` in `V.map`: a map opened from another page does not slide any more, so the background and the islands never overlap. The arrows and My notes on the map still slide. Tests in `tests/test_pages.py` (`map_moves`) |
| 26 Dec | "Bug 1: The answer covers all three ideas for Mei" | The bold text of The answer in Teach Bob, step 1 (`V.teach`) now says why Mei vanished, to keep every student, and to match on the unique student ID. Bob's judging is not changed. Tests in `tests/test_pages.py` |
| 26 Dec | "Prompt 08: final check, bring the docs up to date" | Video script uses "Try a sample file" instead of the Console. Handoff, plan ticks, README, `docs/APP_FLOW.md` and `docs/TRD.md` match the live game (`78fe3e4`). The game is not changed |
| 26 Dec | "Offer the sample file on the upload page" | "Try a sample file" is on the board of Upload my notes, not only after an error (`V.upload`). Three tests in `tests/test_pages.py` |
| 26 Dec | "Phase 7: demo video script" | New `docs/VIDEO_SCRIPT.md`. The game is not changed |
| 26 Dec | "Phase 7: write-up for Devpost" | New `docs/WRITEUP.md`. The game is not changed |
| 26 Dec | "Let students go on when Bob misses good words" | After two tries with the right rule, Teach Bob shows "I explained it, continue" in Mei and Plants (`ownBtn`). The log says so. Tests in `tests/test_pages.py`, one line in the test kit |
| 26 Dec | "Bob hears that plants can't make enough" | `PPTS`: "can't make enough" (also "cant" and "cannot") counts as used faster than made. Four tests in `tests/test_flow.py` |
| 26 Dec | "Fix 3: Bob hears that the sugar made is not enough" | `PPTS`: "make … is not enough" counts as used faster than made, and "not a lot of light" as dim light. Three tests in `tests/test_flow.py`, one line in `docs/APP_FLOW.md` |
| 26 Dec | "Fix 2: Plants needs the heat idea" | `ppass()`: the student must say that heat makes respiration or sugar use go up, plus one more idea. Bob also hears "not much light" and "ligth". Tests in `tests/test_flow.py`, one line each in `docs/TRD.md` and `docs/CHECK_PLANTS.md` |
| 26 Dec | "Fix 1: Bob understands more ways to explain Mei" | `points()` also hears "didnt hand in", "inner … delete", "only … both table" and "keep the whole class". Three tests in `tests/test_flow.py` |
| 25 Dec | "Phase 7: user test kit" | `testing/TEST_KIT.md` (consent, questions, results table) and `testing/ANSWERS.md` (marking). The game is not changed |
| 25 Dec | "Upload only the game files to Vercel" | `.vercelignore` keeps `.env` and other private files off Vercel, `.gitignore` ignores Vercel's local files |
| 25 Dec | "Phase 5: pre-launch check, say when progress cannot be saved" | `save()` tells the student once when the browser cannot save, and leaves out page pictures when room is short. Text boxes stop at 2000 characters. Slow pandas is waited for once, and asked for again after a failure. Saved data that cannot be drawn opens the first page. Closing the keyboard after turning the phone fills the screen again. Tests take `--browser firefox` or `webkit` |
| 25 Dec | "Phase 4: UI check, islands go on where you stopped" | `nextOf()` opens a half-finished demo at its next step. The reason for a wrong rule and the current roof state scroll into view on a phone. The imitation label and the "can't read" page card are no longer cut |
| 25 Dec | "Phase 3: show every result on a phone, fix notes pages" | On a phone the result of a click scrolls into view (`see()`). Recall no longer promises a third round, own words are not mix-ups, My notes opens at the due set, naming notes is not interrupted. New `tests/test_pages.py` |
| 25 Dec | "Check how Bob judges answers" | Bob reads across new lines, and matches whole words in Plants (`points`, `PPTS`). A test that both copies of `says()` agree, and sheets for the experts: `docs/CHECK_MEI.md`, `docs/CHECK_PLANTS.md` |
| 25 Dec | "Make the notes reader safe" | Clear messages for a missing key and a rate limit, broken Gemini replies handled, `tests/notes.test.mjs` |
| 25 Dec | the commit that adds this file | Docs, prompts, `tools/graph.py` and the localhost server `tools/dev.mjs` |
| 25 Dec | the commit just before it | Fixes after checking yj's design (`index.html`, tests) |
| 25 Dec | `9c6cfbe` | yj: sideways phone layout (`b095a21`) |
| 25 Dec | `1c20e3a` | yj: new design, Plants, note upload, `api/notes.js` |
| 24 Dec | `d8a5e0c` | Last version before the new design (one case) |

See what a commit touched: `git show --stat <commit>`, or `graphify explain "<commit>"`.

**Undo one commit, keep everything after it** (safe, makes a new commit):
```powershell
git revert <commit>
```
**Bring back one file as it was:**
```powershell
git restore --source=<commit> -- index.html
```
**Only look at an old version**, then come back:
```powershell
git switch --detach <commit>
```
```powershell
git switch main
```
Do not use a hard reset or a force push: they can delete a teammate's work. Vercel can also put an earlier deployment back from its dashboard (Instant Rollback).
