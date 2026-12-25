# Implementation Plan: RememberEd

Rule: one phase at a time. Move on only after I have tested it and said OK. Tick each step here when done.

The prototype (`index.html`) already exists, so phases 2 and 3 are testing and bug fixing, not rewriting.
Deadline: **29 Dec 2026 13:45 Malaysia time**. Target: submit on 28 Dec evening.

## Phase 0: project setup (25 Dec) - prompt 00
- [ ] Project files are on the main branch of the GitHub repository
- [ ] `python tests/test_flow.py` passes
- [ ] `index.html` opens by double-click
- [ ] UI brief received from teammate

## Phase 1: put the demo online (25 Dec) - prompt 01
No login. Progress stays in localStorage.
- [ ] Public URL (GitHub Pages)
- [ ] Real pandas loads online (not the imitation)
- [ ] Test: teammate opens it on her phone; progress survives a refresh

## Phase 2: Teach Bob + new situation, F6-F7 (25 Dec) - prompt 02
- [ ] Under 20 characters cannot be submitted
- [ ] `inner` fails (Mei missing)
- [ ] `left` + `student_id` + 2 key points passes
- [ ] New situation: first answer `right`; after a wrong try, `left`
- [ ] Someone who knows pandas checked the case

## Phase 3: other features, F1-F5 and F8-F12 (26 Dec) - prompt 03
- [ ] Full run without getting stuck
- [ ] Cannot skip the prerequisite questions or the guess
- [ ] At most 3 clue questions
- [ ] Simulate 3 days: house cracks, review available
- [ ] My mix-ups shows only the own wrong answers

Note upload (F14 to F16) and hints (F13) were added on 25 Dec, see TRD.md.

## Phase 4: UI (26 Dec, teammate) - prompt 04
- [ ] UI brief applied, styles and art only
- [ ] Phase 2 and 3 tests pass again
- If not ready by the night of 26 Dec, submit with the current UI

## Phase 5: pre-launch check (27 Dec morning) - prompt 05
- [ ] Every page tried on a phone and a second browser
- [ ] Error and empty states work
- [ ] No API keys in the code
- [ ] Link opens for someone who is not signed in

## Phase 6: testing and submission (27-28 Dec) - prompt 06
- [ ] About 5 university students: consent, pre-test, play, post-test (in English)
- [ ] Real results recorded
- [ ] English write-up
- [ ] Demo video
- [ ] Submitted on Devpost and links checked

## Before submitting - prompt 08
- [ ] Final integration check passed

## Later, optional: Supabase - prompt 07
- [ ] `schema.sql` run, anonymous sign-ins on
- [ ] Progress syncs; localStorage still works if Supabase is down
- [ ] Two browsers each see only their own data
