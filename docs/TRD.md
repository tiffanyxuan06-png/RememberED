# RememberEd: Technical Requirements (TRD)

## 1. Scope
Two cases (Mei disappears from a merged report; the crops got lighter) must run from start to finish in the browser, without an online account or AI. Students can also upload their own notes; for that part and for Ask Bob, two server functions ask Google Gemini. An account (Supabase) is optional.
Deadline: 29 Dec 2026, 13:45 Malaysia time. Only the write-up is mandatory.

| Feature | This prototype | Future (not built) |
|---|---|---|
| Learning flow | Built, 2 cases | More cases and subjects |
| Judging the explanation | Keyword check, also for uploaded notes | AI model with follow-up questions |
| Review | 3, 7 and 14 days after finishing, or 1, 3, 7 and 14 if it was hard; dates can be moved, and the exam day is picked in a calendar; a simulate button for demos | Reminders outside the app |
| Progress | Browser localStorage, one place for each nickname; no password. Large page pictures: IndexedDB `remembered-pages` in the same browser, never sent, removed with the notes. Optional account with email and password: a copy of the progress in Supabase | Password reset |
| Upload own notes | Built and online, with the key in Vercel; tested on 28 Dec with typed PDF notes and the real Gemini; one handwritten photo also worked. The demo has labelled sample notes that work without AI | Sharing |
| My mix-ups | The student's own wrong answers, kept in the browser | Anonymous class totals |

## 2. Architecture
`index.html` holds the HTML, CSS and vanilla JavaScript. Pictures, fonts, sounds (`art/sound/`, about 6 MB; each file loads only when it plays, and the first three, about 2 MB, load after the first click) and drawn scenes are files in `art/`. There is no build step.
The page loads Pyodide 0.26.4 with pandas, PDF.js for uploaded PDFs, and Mind Elixir 6.0.4 (MIT) when My Mind Map opens, from `cdn.jsdelivr.net`.
`api/notes.js` is one Vercel function. It holds no notes: it sends the text or page pictures to Google Gemini and returns topics, questions, key points and hints. The key is `GEMINI_API_KEY`: in `.env` on localhost, in Vercel's settings on the public site.
Accounts talk to Supabase straight from the page (the block “accounts” in `index.html`), with the publishable key only. Each account has one row in the table `saves`, and only its owner can read it. `CLOUD` empty = switched off.
`api/notes-ask.js` is the second function (Ask Bob). It uses the same key, model and safety checks. It gets this topic's page text, the question and Bob's own questions without their answers, and returns `answer`, `hint` or `none`.

Upload flow: the browser turns the file into text or small page pictures -> `/api/notes` -> Gemini -> the function drops anything without a page number or quote -> the browser saves the result -> the warm-up and Teach Bob run without AI. `tests/test_live.py` checks this whole way, and Ask Bob, with a real PDF, the real page and the real local server; only Google is a stand-in (`tests/fake-google.mjs`).

Flow: student writes an explanation and picks a rule -> pandas runs the merge -> code checks the result and keywords -> Bob replies -> house update and journal -> state saved to localStorage (`remembered-v1`).

## 3. Features and acceptance criteria

| ID | Feature | Acceptance criteria | Status |
|---|---|---|---|
| F1 | Prerequisite check | Both questions answered to continue; a wrong answer shows a catch-up card | Built |
| F2 | Guess first | Empty guess cannot continue; wrong guesses cost nothing | Built |
| F3 | Clues | At most 3 of 6 questions; at least 1 to continue | Built |
| F4 | Diagnosis | Wrong choice shows a hint; only the right one continues | Built |
| F5 | Read and self-rate | A 1-5 confidence rating is required | Built |
| F6 | Teach Bob | Explanation of at least 20 characters; runs the chosen rule and shows the table | Built |
| F7 | New situation | Table order swaps on each retry | Built |
| F8 | Understanding card (a page of My journal) | Three pieces of evidence and attempt counts, no score | Built |
| F9 | Bob's house | Damaged -> repaired -> a plate slips when review is due. Bob's room gets one thing for each topic taught | Built |
| F10 | Review | Works after simulate button or 3 real days | Built |
| F11 | My mix-ups | One mark for each of the student's own wrong answers; no class data | Built |
| F13 | Three-level hints and Show answer | Hints escalate; Show answer asks first and is noted on the card | Built |
| F14 | Upload own notes | PDF, JPG or PNG up to 20 MB; clear message for a wrong, big or locked file, a page that can't be read, a refresh while Bob reads, and a busy or offline AI. Works in the demo too. The same name twice gets a number | Built |
| F15 | Study own notes | One path for each topic: warm-up (Put in order if the topic has steps, else flashcards or typing; can be skipped), Teach Bob, new situation; then the roof. Results and Look back | Built |
| F20 | My own cards | In the warm-up: add, change, delete; “No answer yet” list; mixed with Bob’s cards by `deckOf()`. No AI | Built |
| F21 | My Mind Map | Add, edit, delete, undo; Bob’s suggestion from saved cards; hide and check; one-page PDF; kind message if the library can’t load. No AI | Built, open again since 28 Dec (button `#mymap` on the topics page) |
| F22 | Ask Bob | One question at a time, 5 per topic; quote checked on the page; hint for Bob’s own questions; a failed try does not count. Sample notes use a ready answer and send nothing | Built, tested with fake Gemini replies, and on 28 Dec with two questions to the real Gemini |
| F23 | Memory palace | In Bob’s house: a hall with a door for each set of notes and each demo (the wall slides when there are more than 3), a room for each topic, 5 places for cards in each room, a story for each card, and a walk to remember them. A door leads to the next room. No AI, and it never repairs the roof | Built, closed since 27 Dec (no button) |
| F16 | Several sets of notes | Page My notes: one island for each set, own name and look, five at a time | Built |
| F17 | Plants case | The same steps as the Mei case; each retry of the new situation changes the place. Weights are made up and labelled | Built |
| F18 | My review dates | A month calendar with real dates. The student picks the exam day and moves each review; saved at once; nothing is due after the exam date | Built |
| F19 | Bob's mistake on purpose | After a correct rule and reason, the student must find the one wrong sentence before going on | Built |
| F24 | Nickname and demo | A name is needed to start; players and the demo never see each other's progress; notes uploaded in the demo go away with it, and the upload page says so; older progress goes to the first nickname; if the browser is full, nobody is switched and nothing is lost | Built |
| F25 | One next step | Continue on the map opens the one next step: review due, half-finished work, next topic, or upload | Built |
| F26 | Bob's story | Three pages before the first map, can be skipped; opens again from Bob's house. The third page plays the team's film (15.7 seconds, `art/tutorial/`) once for each nickname; with “Moving pictures” off, or if it can't load, it shows three still pictures | Built |
| F28 | How to play and guided tour | Five pages with pictures; a tour of four places on the real map that starts only when asked and can be stopped at any time | Built |
| F29 | Accounts (optional) | Email and password; the same progress on another computer; asks before anything is overwritten; the demo never goes online; the game works without it. No password reset | Built, tested with a stand-in (`tests/test_login.py`) and once on the real project with two made-up accounts |
| F27 | Sound | One song at a time, study sounds that can be mixed, button and answer sounds, volumes and Mute. Bluebonnet, Wind and Library play first; a saved choice stays. No sound before the first click; the game works without sound | Built; nobody has written down a listening check |

## 4. State
`pl{the same fields for the Plants case, plus a, b, locked}, dates{case, plants, notes id: [days]}, exam, revs, notes[{id,name,theme,pages,topics,prog}], nid, nt, ok18, keep18, name, acct, demo, seen, set{calm, sound}, saw, re, first, back, last, help, step, pre, guess, clues, diag, conf, text, key, how, explain, apply, remember, tries{teach,apply,remember}, doneAt, due, log[{t,what,val}]`
Players: the storage key `remembered-v1` holds the player who is in now, `remembered-v1-own:<nickname>` each other player. `S.acct` is the ID of the account, if there is one; its session is under `remembered-v1-auth`. `S.demo` marks the demo, made by `demoData()`. It keeps its steps until somebody plays with a nickname or logs in; after that it is made new. `seen` is the number of things in Bob's room that the student has seen. `set` stays the same when players change.
Own cards: `notes[].cards[topic] = {own:[{id,q,a,pg}], next, edit:{Bob’s card: {q,a,pg}}, gone:[Bob’s cards]}`. `topics[].recall` never changes. Bob’s card has its place in `recall` as ID, as in older saved notes; the student’s cards are `m1`, `m2`... and an ID is never used twice, so `prog[topic].got` and the log stay on the right card. `prog[topic].form` keeps a half-written card.
Ask Bob: `notes[].pgText = {page: text}` holds the words of the topics' pages (8,000 letters a page, 300,000 in all). It is missing in older notes, and `1` when the browser had no room. `notes[].ask[topic] = {n, q, open, last}`: questions used, the typed question, and the last reply. Reset keeps it, so it gives no new questions. Three guards protect Bob's questions: the server compares the words before it asks Gemini, Gemini names the matching question, and the page hides an answer that has every key point of a Teach Bob question. The hint is Bob's saved first hint, not new AI text.

Memory palace: `notes[].pal[topic][place 0 to 4] = {c, w, g}`: the ID of the card (as in `deckOf()`), the student’s story, and `wordsKey()` of the card when it was remembered on the last walk, so a changed card loses its tick. `notes[].room` is the last room. Stories that are not finished wait in `prog[topic].story[place]`, and a walk that has started in `prog[topic].walk`. All are missing in older notes. A deleted card leaves its place empty. Reset keeps the cards and stories and removes the ticks. The doors are worked out from the saved notes each time (`doorsNow()`), so removing notes removes the door and its rooms. The demos use the same rooms: their cards come from the cases (`DEMOS`), what the student makes is in `S.demos[case or plants]`. Every door opens its own rooms, and no button in the palace leads to the cases, the notes or Teach Bob. Pages: `V.nhall` and `V.nroom`; pictures: `art/pal-*.webp`.
Mind map: `notes[].map = {kids:{n:[branches], 0:[branches], ...}, next}`; `n` hangs on the notes’ name, a number on that topic. A branch is `{id,x,c}`, plus `q:1` on a question from Bob and `k` (topic:card), `pg` on her answer. At most about 120 branches, 80 letters each (Bob’s answers 160). Topic names are not saved in the map. Undo is kept only while the page is open. The library shows text as text: never use its `markdown` or `dangerouslySetInnerHTML`. Dragging is off on phones and touch screens, because it missed in tests.
Event names: `precheck0, precheck1, guess, question, diagnosis, confidence, teach, apply, remember, simulate-3-days, catch, own-words`, `plants-*` for the Plants case and `notes-*` for own notes. The log contains the student's own text.

## 5. Core logic
**Merge:** load Pyodide on first use and run `left.merge(right, on=key, how=how)`. After 25 s or on error use `jsMerge()` and say so on the page. The 25 s wait happens once per visit; after an error the next try asks for pandas again.

**Teach Bob passes only if both hold:**
- Rule: key is `student_id`, every listed student is present, no extra rows. Only `left` passes.
- Explanation hits at least 2 of 3 points: default inner merge drops unmatched rows; keep every student; match on a unique ID.

**Plants passes only if both hold:** sugar made is "same" and sugar used is "more", and the explanation says that warmth speeds up using, plus at least 1 of 2 more points: dim light keeps making low; more used than made means losing weight.

**New situation and review:** only `how` is checked. First try `loans.merge(books)` expects `right`; the retry swaps the order and expects `left`. The review also asks for a reason (15+ characters) that is not judged.

**Known limits:** keywords match English only; keyword matching is not a reliable measure of understanding; with one scenario and two orders, repeated guessing can pass.

## 6. Non-functional requirements
- Privacy: with a nickname, progress stays on the device. With an account, the email, nickname, answers, cards, and the questions and quotes from the notes are saved online; the file, its pictures and page words are not. The page says so before the account is made. Ask consent before collecting logs. Uploaded notes go to Google's free plan, where people may read them and Google may use them. The page says so before the upload and asks the student to confirm they are 18 or over. Not offered in the EEA, the UK or Switzerland.
- Performance: show a waiting message; fall back after 25 s. Real loading time not measured.
- Compatibility: phones are used sideways. Every page fits the screen from 568 x 320 to 1280 x 800, and the board and the paper scroll by themselves. An upright phone or tablet narrower than 960 px shows "Turn your phone sideways". Tested on a computer in Chromium, Firefox and WebKit without a window. On 28 Dec one mystery was played to the end on an iPhone 14 Pro Max (Safari), and one topic on one Android phone (vivo V70 FE), which is not a full test. There the browser's bars took much of the screen, so the page looked very flat and the person had to scroll.
- Accessibility: labels and `aria-live`; no formal audit.
- Security: escape user text before display; no secrets in code.
- Honesty: label simulated dates, sample data and the imitated merge.

## 7. Still to verify
- [x] Page and local server work together: upload of a PDF, Ask Bob, no key, every picture and sound (27 Dec, `tests/test_live.py`, Google is a stand-in)
- [x] Real pandas loads on localhost (full flow passed on 25 Dec; first load 13 s in one try)
- [x] Real Pyodide and pandas load on the public site (checked again on 28 Dec)
- [ ] The login on the public site. The code is online (checked on 28 Dec), but nobody has written down a try there
- [x] Upload with a real PDF on the public site with the new flow (28 Dec, typed notes)
- [x] A phone and a second browser (28 Dec: iPhone with Safari, Windows with Chrome, MacBook with Safari, one mystery on each; one topic on an Android phone; not every page)
- [ ] Someone who knows pandas checks the case
- [ ] About 5 university students: pre-test, play, post-test
