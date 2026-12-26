# RememberEd: Technical Requirements (TRD)

## 1. Scope
Two cases (Mei disappears from a merged report; the crops got lighter) must run from start to finish in the browser, without an account or AI. Students can also upload their own notes; for that part only, one server function asks Google Gemini to read them.
Deadline: 29 Dec 2026, 13:45 Malaysia time. Only the write-up is mandatory.

| Feature | This prototype | Future (not built) |
|---|---|---|
| Learning flow | Built, 2 cases | More cases and subjects |
| Judging the explanation | Keyword check, also for uploaded notes | AI model with follow-up questions |
| Review | 3, 7 and 14 days after finishing, or 1, 3, 7 and 14 if it was hard; dates can be moved; a simulate button for demos | Reminders outside the app |
| Progress | Browser localStorage | Accounts and database |
| Upload own notes | Built and online, with the key in Vercel; not yet tried with real notes. A labelled sample file works without AI | Accounts, sharing |
| My mix-ups | The student's own wrong answers, kept in the browser | Anonymous class totals |

## 2. Architecture
`index.html` holds the HTML, CSS and vanilla JavaScript. Pictures, fonts and drawn scenes are files in `art/`. There is no build step.
The page loads Pyodide 0.26.4 with pandas, PDF.js for uploaded PDFs, and Mind Elixir 6.0.4 (MIT) when My Mind Map opens, from `cdn.jsdelivr.net`.
`api/notes.js` is one Vercel function. It holds no notes: it sends the text or page pictures to Google Gemini and returns topics, questions, key points and hints. The key is `GEMINI_API_KEY`: in `.env` on localhost, in Vercel's settings on the public site.
`api/notes-ask.js` is the second function (Ask Bob). It uses the same key, model and safety checks. It gets this topic's page text, the question and Bob's own questions without their answers, and returns `answer`, `hint` or `none`.

Upload flow: the browser turns the file into text or small page pictures -> `/api/notes` -> Gemini -> the function drops anything without a page number or quote -> the browser saves the result -> Recall, Put in order and Teach Bob run without AI.

Flow: student writes an explanation and picks a rule -> pandas runs the merge -> code checks the result and keywords -> Bob replies -> understanding card and house update -> state saved to localStorage (`remembered-v1`).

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
| F8 | Understanding card | Three pieces of evidence and attempt counts, no score | Built |
| F9 | Bob's house | Damaged -> repaired -> cracked when review is due | Built |
| F10 | Review | Works after simulate button or 3 real days | Built |
| F11 | My mix-ups | One mark for each of the student's own wrong answers; no class data | Built |
| F12 | Copy session log | Copies JSON; shows a text box if the clipboard is unavailable | Built |
| F13 | Three-level hints and Show answer | Hints escalate; Show answer asks first and is noted on the card | Built |
| F14 | Upload own notes | PDF, JPG or PNG up to 20 MB; clear message for a wrong, big or locked file, a page that can't be read, and a busy or offline AI | Built |
| F15 | Study own notes | Roadmap; Recall with flashcards or typing; Put in order; Teach Bob with a new situation last | Built |
| F20 | My own cards | In Recall: add, change, delete; “No answer yet” list; mixed with Bob’s cards by `deckOf()`. No AI | Built |
| F21 | My Mind Map | Add, edit, delete, undo; Bob’s suggestion from saved cards; hide and check; one-page PDF; kind message if the library can’t load. No AI | Built |
| F22 | Ask Bob | One question at a time, 5 per topic; quote checked on the page; hint for Bob’s own questions; a failed try does not count | Built, tested with fake Gemini replies only |
| F23 | Memory palace | In Bob’s house: a hall with a door for each set of notes and each demo (the wall slides when there are more than 3), a room for each topic, 5 places for cards in each room, a story for each card, and a walk to remember them. A door leads to the next room. No AI, and it never repairs the roof | Built |
| F16 | Several sets of notes | One island for each set, own name and look; the map slides | Built |
| F17 | Plants case | The same steps as the Mei case; each retry of the new situation changes the place. Weights are made up and labelled | Built |
| F18 | My review dates | Dates move one day at a time and are saved at once; nothing is due after the exam date | Built |
| F19 | Bob's mistake on purpose | After a correct rule and reason, the student must find the one wrong sentence before going on | Built |

## 4. State
`pl{the same fields for the Plants case, plus a, b, locked}, dates{case, plants, notes id: [days]}, exam, revs, notes[{id,name,theme,pages,topics,prog}], nid, nt, ok18, keep18, saw, re, first, back, last, help, step, pre, guess, clues, diag, conf, text, key, how, explain, apply, remember, tries{teach,apply,remember}, doneAt, due, log[{t,what,val}]`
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
- Privacy: progress stays on the device; ask consent before collecting logs. Uploaded notes go to Google's free plan, where people may read them and Google may use them. The page says so before the upload and asks the student to confirm they are 18 or over. Not offered in the EEA, the UK or Switzerland.
- Performance: show a waiting message; fall back after 25 s. Real loading time not measured.
- Compatibility: phones are used sideways. Every page fits the screen from 568 x 320 to 1280 x 800, and the board and the paper scroll by themselves. An upright phone or tablet narrower than 960 px shows "Turn your phone sideways". Tested on a computer in Chromium, Firefox and WebKit without a window; not yet on a real phone.
- Accessibility: labels and `aria-live`; no formal audit.
- Security: escape user text before display; no secrets in code.
- Honesty: label simulated dates, sample data and the imitated merge.

## 7. Still to verify
- [x] Real pandas loads on localhost (full flow passed on 25 Dec; first load 13 s in one try)
- [ ] Real Pyodide and pandas load on the public site
- [ ] Upload with a real PDF on the public site with the new look
- [ ] A phone and a second browser
- [ ] Someone who knows pandas checks the case
- [ ] About 5 university students: pre-test, play, post-test
