# Implementation Plan: RememberEd

Rule: one phase at a time. Move on only after I have tested it and said OK. Tick each step here when done.

The prototype (`index.html`) already exists, so phases 2 and 3 are testing and bug fixing, not rewriting.
Deadline: **29 Dec 2026 13:45 Malaysia time**. Target: submit on 28 Dec evening.

Order: everything is tested on localhost first (`node tools/dev.mjs`). Vercel comes last, but no later than the evening of 27 Dec: testers and judges need a link, and problems that only show online need time.

The Phase 6 and 7 ticks on 26 Dec come from prompt 08: `tests/test_flow.py --url` on the public site (real pandas loaded), a new browser with no sign-in, and `docs/WRITEUP.md`. The key in Vercel answers, but the rate limit was not tested, so that box stays empty.

Ticks on 25 Dec come from `tests/test_flow.py` and a browser check at 1280 x 800, 844 x 390 and 568 x 320.

## Phase 0: project setup (25 Dec) - prompt 00
- [x] Project files are on the main branch of the GitHub repository
- [x] `python tests/test_flow.py` passes
- [x] `index.html` opens as a local file
- [x] UI brief received from teammate

## Phase 1: notes reader on localhost (25-26 Dec) - prompt 01
- [x] `node tools/dev.mjs` runs the app and `/api/notes`; full flow passes there with real pandas
- [ ] `GEMINI_API_KEY` put in `.env` by Tiffany
- [x] `tests/notes.test.mjs` covers each status in BACKEND_SCHEMA.md
- [x] A real typed PDF and a real handwritten photo give usable topics (one typed PDF on 28 Dec and one handwritten photo, both worked)
- If it does not work by the night of 26 Dec: keep the sample file and say so in the write-up

## Phase 1b: saved progress (26-27 Dec, only if 1 is done) - prompt 01b
- [ ] `schema.sql` updated, run, anonymous sign-ins on
- [ ] Progress syncs; the game still works if Supabase is down
- [ ] Two browsers each see only their own data
- If it does not work by the night of 27 Dec: leave it out
- Not used: accounts were built in another way on 28 Dec, see “Accounts” below

## Phase 2: Teach Bob + new situation, F6-F7 (25 Dec) - prompt 02
- [x] Under 20 characters cannot be submitted
- [x] `inner` fails (Mei missing)
- [x] `left` + `student_id` + 2 key points passes
- [x] New situation: first answer `right`; after a wrong try, `left`
- [ ] Someone who knows pandas checked the case

## Phase 3: other features, F1-F5 and F8-F12 (26 Dec) - prompt 03
- [x] Full run without getting stuck
- [x] Cannot skip the prerequisite questions or the guess
- [x] At most 3 clue questions
- [x] Simulate 3 days: house cracks, review available
- [x] My mix-ups shows only the own wrong answers

Note upload (F14 to F16) and hints (F13) were added on 25 Dec, see TRD.md.

## Phase 4: UI (26 Dec, teammate) - prompt 04
- [x] UI brief applied (by yj)
- [x] Phase 2 and 3 tests pass again
- [x] Sideways phone layout (by yj): both cases and own notes run through, nothing overflows

## One path: new flow (27 Dec, decided by Tiffany)
- [x] Nickname start and a demo that is kept apart; older saved progress goes to the first nickname
- [x] Map with four places and one Continue button; My notes is a page of its own
- [x] One path for each topic: warm-up, Teach Bob, new situation, then the roof
- [x] My journal as a book with three tabs; Bob's room gets a new thing for each topic
- [x] Exit or Back on every page leads to the map (checked by a test)
- [x] Page and local server work together, with a stand-in for Google (`tests/test_live.py`)
- [x] Tests pass at 1280 x 800, 844 x 390 and 568 x 320
- [x] How to play for the new flow, and a guided tour of the map
- [x] A person played it on a real phone (28 Dec, iPhone 14 Pro Max, one mystery to the end; vivo V70 FE with Android, one topic to the end, not a full test)
- [ ] A person listened to the songs and sounds
- [x] The team's tutorial animation is in (third page of Bob's story)
- [x] Deployed by yj (checked on 28 Dec)

## Changes on 28 Dec
- [x] Demo: the topic Outliers opens Put in order
- [x] Five fixes from the full check, with a test for each (`first_fixes()` in `tests/test_pages.py`)
- [x] Accounts with email and password (`tests/test_login.py`, with a stand-in for Supabase)
- [x] Uploads inside the demo, with a label that says how long the notes stay (`tests/test_live.py`)
- [x] Calendar with real dates: the student picks the exam day and moves reviews (`calendar()` in `tests/test_pages.py`)
- [x] Bluebonnet, Wind and Library play first, study sounds can be mixed (`first_sounds()` in `tests/test_pages.py`)
- [x] Fixes: mind map PDF, short windows, Back without a nickname, refresh during an upload, same file names (`bug_hunt()` in `tests/test_pages.py`)
- [x] The login and everything before it is online (28 Dec: the live page is the same as “Ask Bob says she looks in this topic”)
- [ ] The newest version is deployed by yj (the four lines about uploads, calendar, sounds and fixes)
- [ ] A person made an account and logged in on the live site

## Phase 5: pre-launch check on localhost (27 Dec morning) - prompt 05
- [ ] Every page tried on a real phone held sideways and a second browser
- [x] Error and empty states work
- [x] No API keys in the code

## Phase 6: Vercel (27 Dec evening) - prompt 06
- [ ] Rate limit rule on every path that starts with `/api/notes` (also `/api/notes-ask`), then the key in Vercel
- [x] Public URL opens for someone who is not signed in
- [x] Tests pass on the public URL, with real pandas
- [x] One upload works there (28 Dec, typed PDF, real Gemini)
- [ ] Teammate opens it on a phone; progress survives a refresh

## Phase 7: testing and submission (27-28 Dec) - prompt 07
- [ ] About 5 university students: consent, pre-test, play, post-test (in English). Not done; on 28 Dec three students and one graduate gave feedback, without a pre-test
- [ ] Real results recorded
- [x] English write-up
- [ ] Demo video
- [ ] Submitted on Devpost and links checked

## Before submitting - prompt 08
- [ ] Final integration check passed
