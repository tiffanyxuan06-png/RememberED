# RememberEd: Technical Requirements (TRD)

## 1. Scope
One case (Mei disappears from a merged report) must run from start to finish in the browser. No backend, account or AI model.
Deadline: 29 Dec 2026, 13:45 Malaysia time. Only the write-up is mandatory.

| Feature | This prototype | Future (not built) |
|---|---|---|
| Learning flow | Built, 1 case | More cases and subjects |
| Judging the explanation | Keyword check | AI model with follow-up questions |
| Review | After 3 real days, or a simulate button | 1/3/7/14 day schedule |
| Progress | Browser localStorage | Accounts and database |
| Upload own notes | Not built | Planned |
| Class stuck points | Made-up sample data, labelled | Anonymous real totals |

## 2. Architecture
A single static file, `index.html`: HTML, CSS, vanilla JavaScript, inline SVG. Fonts (Alegreya, SIL OFL 1.1) are embedded.
The only external runtime dependency is `cdn.jsdelivr.net` (Pyodide 0.26.4 + pandas).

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
| F11 | Stuck points | Clearly labelled as sample data | Built |
| F12 | Copy session log | Copies JSON; shows a text box if the clipboard is unavailable | Built |
| F13 | Three-level hints and Bob follow-ups | Hints escalate; Bob questions the explanation | Not built |

## 4. State
`step, pre, guess, clues, diag, conf, text, key, how, explain, apply, remember, tries{teach,apply,remember}, doneAt, due, log[{t,what,val}]`
Event names: `precheck0, precheck1, guess, question, diagnosis, confidence, teach, apply, remember, simulate-3-days`. The log contains the student's own text.

## 5. Core logic
**Merge:** load Pyodide on first use and run `left.merge(right, on=key, how=how)`. After 25 s or on error use `jsMerge()` and say so on the page.

**Teach Bob passes only if both hold:**
- Rule: key is `student_id`, every listed student is present, no extra rows. Only `left` passes.
- Explanation hits at least 2 of 3 points: default inner merge drops unmatched rows; keep every student; match on a unique ID.

**New situation and review:** only `how` is checked. First try `loans.merge(books)` expects `right`; the retry swaps the order and expects `left`. The review also asks for a reason (15+ characters) that is not judged.

**Known limits:** keywords match English only; keyword matching is not a reliable measure of understanding; with one scenario and two orders, repeated guessing can pass.

## 6. Non-functional requirements
- Privacy: data stays on the device; ask consent before collecting logs.
- Performance: show a waiting message; fall back after 25 s. Real loading time not measured.
- Compatibility: no horizontal overflow at 390 px and 1280 px. Tested only in headless Chromium.
- Accessibility: labels and `aria-live`; no formal audit.
- Security: escape user text before display; no secrets in code.
- Honesty: label simulated dates, sample data and the imitated merge.

## 7. Still to verify
- [ ] Real Pyodide and pandas load on the public site
- [ ] A phone and a second browser
- [ ] Someone who knows pandas checks the case
- [ ] About 5 university students: pre-test, play, post-test
