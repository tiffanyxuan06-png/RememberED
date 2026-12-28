# Handoff: read this first

For the RememberEd team and their Claude Code. Written on 26 Dec 2026, when yj finished their part. Updated on 26 Dec after the final check (prompt 08), on 27 Dec for the new flow “One path”, and on 28 Dec for the login, the calendar, the first sounds and uploads in the demo.

- Live game: https://remembered-chi.vercel.app
- Contest page: https://constructed-2026.devpost.com/
- **Submit on the evening of 28 Dec.** The deadline is 29 Dec 2026, 1:45 pm Malaysia time.

**Do this next:** yj deploys the newest version. Then a person does the open checks in part 6: the login, the video and Devpost.

## 0. New on 27 Dec: “One path”

Tiffany (group leader) decided a new flow. It is on the live site, and so is the login: on 28 Dec the live page was the same as the commit “Ask Bob says she looks in this topic”. **Not online until yj deploys:** uploads in the demo, the calendar, the first sounds, and the fixes of “bug hunt” below. Run `git pull` before you edit `index.html`.

- Start with a nickname (no password, nothing is sent), or **Open the demo**: sample notes and both mysteries. It keeps its steps until somebody plays with a nickname or logs in. Then it starts fresh.
- **New on 28 Dec, login:** optional accounts with email and password (Supabase), so progress can go on from another computer. The nickname and the demo work without one. Details and known gaps: `docs/BACKEND_SCHEMA.md`.
- **New on 28 Dec, demo:** in Statistics week 3, the topic Outliers opens Put in order.
- **New on 28 Dec, first sounds:** Bluebonnet, Wind and Library play after the first click, until the student changes them in Settings.
- **New on 28 Dec, calendar:** Review dates shows a real month. Students pick their own exam day, up to a year ahead, and can move each review to another day.
- **New on 28 Dec, uploads in the demo:** the raft on the map opens the upload page in the demo too. Those notes go away when the demo starts fresh. A real upload goes to Gemini, also from the demo.
- **New on 28 Dec, bug hunt:** the mind map PDF, short windows, the Back button without a nickname, a refresh while Bob reads a file (the browser asks first), and the same file name twice.
- **New on 28 Dec, five fixes:** Put in order shows all steps, phones show the answer buttons, the red threads in Mei, the tick of a finished warm-up, and the words about the demo.
- The map has four places and one main button, **Continue**.
- A topic from the notes has one path: warm-up, Teach Bob, new situation, then Bob's roof is fixed.
- My journal is a book with My journey, My mix-ups and Review dates. Bob gets something new for her room for each topic.
- The results page made on 27 Dec is used after the warm-up and as **Look back**.
- **My Mind Map is open again** (yj, 28 Dec): a yellow tab beside “Topics” in each set of notes. It is optional and does not change the roof.
- Memory Palace is **closed, not deleted**: no button opens it, its code and saved data stay.
- **Show me around** is a guided tour of the map (four stops). It starts from the last page of Bob's story, Help on the map, or Settings. How to play has five new pages.
- `docs/APP_FLOW.md` has all pages. `docs/RESTORE.md` says how to go back.

**Still needs a person:** a full test on an Android phone, listening to the sounds, and every open box in part 6.

Part 1 below is the state of 26 Dec.

## 1. Where we are

The live game is commit `78fe3e4`, "Offer the sample file on the upload page". On 26 Dec, prompt 08 checked that the live site serves exactly this commit. Automatic tests passed that day, on a computer and on the live site.

**Done**
- Both cases: Mei (Data Wrangling) and Plants.
- Island map, My Journal, review dates, and pages for uploaded notes with a sample file.
- **Try a sample file** is on the upload page. It shows the notes pages with a labelled sample and uploads nothing.
- `docs/WRITEUP.md` (for Devpost) and `docs/VIDEO_SCRIPT.md` are written and pushed.
- The final check (prompt 08) ran on 26 Dec. The Gemini key is set in Vercel: this was checked without sending anything to Gemini.
- The notes reader code. Its tests use fake replies, not real Gemini.
- The game is online and opens without sign-in. A limit stops too many uploads: 20 requests in 10 minutes from one internet address.
- "I explained it, continue": if the rule is right but Bob misses the student's words twice, the student can go on.
- The test kit for students: `testing/TEST_KIT.md`.
- 28 Dec: four people outside the team gave feedback: three students and one graduate. Two of the students answered our questions after the Mei case; the other two people wrote freely. The results are in `docs/WRITEUP.md`, under “Evaluation”.
- 28 Dec: one mystery played to the end on an iPhone 14 Pro Max (Safari, sideways). Real pandas and My Mind Map worked.
- 28 Dec: one topic played to the end on one Android phone (vivo V70 FE, sideways). Not a full test. The browser's bars took much of the screen, so the page looked very flat and the person had to scroll. No other problem.
- One person outside the team uploaded a photo of handwritten notes, and it worked smoothly.
- 28 Dec: typed PDF notes and two Ask Bob questions with the real Gemini. Details are in `docs/WRITEUP.md`.

**Not done**
- The longer student test in `testing/TEST_KIT.md`, with questions before and after playing. Its results table is empty.
- A full test on an Android phone. Only one topic was played, on one phone.
- The demo video is not recorded, and nothing is submitted on Devpost.
- `docs/CHECK_MEI.md` and `docs/CHECK_PLANTS.md` still need a person who knows pandas and one who knows biology.
- `testing/ANSWERS.md` is not on GitHub. We only need it for the longer student test. This repo is public, so add the file to `.gitignore` before you save it.
- The older plan for saved progress (prompt 01b) is not used. Accounts were built on 28 Dec in another way.
- Prompt 08 ticked the boxes in `docs/IMPLEMENTATION_PLAN.md` that it could check. The empty boxes need a person (more phone checks, experts, the longer student test, video, Devpost) or were left out on purpose (the older plan for saved progress). The rate limit was not tested, so that box is still empty.

**Known problems**
- **Bob looks for key words, so she can be wrong.** In the last check she judged 8 of 20 sample answers wrongly: 5 of 10 in Mei and 3 of 10 in Plants. Claude wrote those answers. They are not from students.
  - She refused 5 good answers. Example: "Mei is on the class list but not in the submissions table. The merge throws away people who are not in both. Start from the class list and leave her score empty."
  - She accepted 3 wrong answers, all in Mei. Example: "Use an inner join, it keeps all the students as long as they have an id."
- The upload limit counts everyone on the same Wi-Fi together, so a full classroom could reach it.
- Bob understands only English.
- The test `tests/test_flow.py` once stopped with a time-out at the button "Go to the islands" on 26 Dec. The next three runs passed. If it happens again, run the test again before you look for a bug.

## 2. Rules

1. Read `AGENTS.md` before any work.
2. Run `git pull` before you start.
3. Only one person works on one step at a time. Tell the team which step you are doing.
4. Claude never commits and never pushes. After each finished step, Claude stops and gives the git commands. A person runs them.
5. Never open or print `.env`. Never put a key, email or private information in a file: this repo is public.
6. Do not send anything to Gemini without asking a person first. Uploading a file on the live site sends it to Gemini.
7. Do not delete `.vercelignore`. It keeps `.env` and other private files off the website.
8. If a skill or `graphify` is missing, say so and continue.

## 3. Deploy: only yj can update the website

**A push does not update the website.**

Every time `index.html`, `api/`, `art/`, `package.json` or `vercel.json` changes, Claude must say after the push:

> Please tell yj to deploy.

Changes only in `docs/`, `testing/`, `tests/` or `prompts/` do not need a deploy.

If the new version is broken, tell yj. yj can put the version before it back in Vercel (Instant Rollback).

## 4. Phase 07: what is left

We skip the longer student test, because we have no time. Four people outside the team gave feedback on 28 Dec. The write-up and the video script are done. What is left needs a person:

- Record the video with `docs/VIDEO_SCRIPT.md`. Check the video rules on the contest page first.
- Submit on Devpost: the write-up, the video, the live link and the GitHub link.

Rules that still hold:

1. **Sample answers (optional).** Claude may write sample answers and run them through Bob's real judging code. Always label them **"AI-written sample answers, not real students"**.
   - Open the game, press F12, open **Console**, and type one of these with your own answer:
   - Mei: `points('your answer').filter(x=>x.ok).length>=2`
   - Plants: `ppass(ppoints('your answer'))`
   - `true` means Bob accepts the words. `false` means she asks for more. The student must also pick the right rule in the game.
2. **Never invent testers, scores, ratings or quotes.** Leave the results table in `testing/TEST_KIT.md` empty.
3. **If you change the write-up**, it must still say honestly that only four people outside the team gave feedback (three students and one graduate), with no test before playing, must not claim that the game improves learning, must say that Bob looks for key words and can be wrong, and must claim only what is built.

## 5. Prompt 08 and debugging

Prompt 08 ran on 26 Dec. It found no new bugs in the game; the known problems are in part 1. If you find a bug:

1. Play the whole game and write the bug down (part C below).
2. Fix the serious bugs first, one at a time. Test after each fix.
3. After the push, say: "Please tell yj to deploy."
4. Tell yj about the last change early on 28 Dec (part 7).

### HOW TO OPEN THE GAME

#### A. The real live game (what judges see)

1. Open https://remembered-chi.vercel.app in Chrome or Edge. You need no sign-in and no commands.
2. On a phone, open the same link and turn the phone sideways.
3. If it looks old, press **Ctrl + F5**.

It shows the version yj deployed last. New changes are **not** here until yj deploys.

#### B. The game on your own computer (to check changes before they go online)

You need Node 22 or newer. To check, type `node -v`.

1. Open the RememberED folder in VS Code.
2. Click the menu **Terminal**, then **New Terminal**.
3. Type this and press Enter:
   ```
   git pull
   ```
4. Type this and press Enter:
   ```
   node tools/dev.mjs
   ```
5. Open http://localhost:3000 in the browser. Only this computer can open it.
6. After a change in `index.html`, refresh the page. After a change in a file in `api/`, stop the game and start it again.
7. To stop, click in the terminal and press **Ctrl + C**.

Good to know:
- **You do not need a Gemini key.** Do not ask yj for it. Without a key, everything works except reading your own uploaded notes. An upload then says "Uploading is not switched on". To see the notes pages, click **Open the demo** on the first page. Its sample notes upload nothing.
- If your computer has a `.env` file with a key, an upload here goes to real Gemini. Ask the team first.
- If you see `EADDRINUSE`, the game is already running in another terminal. Use that one, or stop it first.

#### C. How to debug

1. Play the whole game: the start with a nickname, then the demo with Mei, Plants, the map, My journal and the sample notes.
2. For each bug, write down:
   - which page
   - what you clicked
   - what happened
   - what should happen
   - and add a screenshot
3. If something breaks, press **F12**, open **Console**, and copy the red text to Claude Code.
4. Fix one bug at a time on localhost. Run the tests (part D), then commit and push.
5. Tell yj to deploy. After yj deploys, check the same bug again on the live game.

#### D. How to run the tests (Windows)

Do this once on each computer. It needs Python:
```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt
.venv\Scripts\python -m playwright install chromium
```

Then, after each fix:
```
.venv\Scripts\python tests/test_flow.py
.venv\Scripts\python tests/test_pages.py
.venv\Scripts\python tests/test_live.py
.venv\Scripts\python tests/test_login.py
node --test tests/*.test.mjs
```

The first four must end with "All checks passed". The last one must say `fail 0`. These tests send nothing to Gemini or Supabase. `test_live.py` starts the real server with a stand-in for Google. To test one part of the pages faster, add for example `--only cards --size 844x390`.

## 6. A person must still check

- [ ] The live game on a real phone, held sideways, from start to finish. (28 Dec: one mystery played to the end on an iPhone, and one topic on an Android phone. The other pages were not all checked.)
- [x] One real notes upload on the live site (28 Dec, typed PDF). The person must be 18 or older, and the file must have no private notes, because it goes to Google. If it does not work, tell the team and say so in the write-up.
- [ ] Create an account on the live site, log out, and log in again. A forgotten password can’t be reset.
- [ ] Supabase can pause a free project after about a week with little use. Log in every few days until the judging is over.
- [ ] Open the contest page in a browser and read the rules for the video and the submission. It blocks automatic checks, so Claude could not open it.
- [ ] Record the demo video with `docs/VIDEO_SCRIPT.md`.
- [ ] Submit on Devpost, then open every link in the submission once.

## 7. Time

- **28 Dec, evening:** submit on Devpost.
- **29 Dec, 1:45 pm Malaysia time:** the deadline.
- Tell yj about the last change to the game early on 28 Dec, so there is time to deploy it and test the live site.
