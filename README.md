# RememberEd (Turtle Island)

Can you explain it to Bob? Solve why Mei vanished from a merged report, teach it to a sea turtle, then prove it in a new situation.

## Run
Open `index.html` in a browser. Real pandas needs internet; otherwise a labelled imitation is used.

Uploading notes needs the server part. To run everything on your own computer (Node 22 or newer):
```
node tools/dev.mjs
```
Then open http://localhost:3000. For uploads, copy `.env.example` to `.env` and put your own Gemini key in it. `.env` is git-ignored: never commit it. Without a key, uploads are switched off. **Open the demo** on the first page shows labelled sample notes, which send nothing. A file that you upload yourself, also inside the demo, goes to Google Gemini.

To try it on a phone on the same Wi-Fi, run `node tools/dev.mjs --lan` and open the address it prints. Hold the phone sideways.

Going online comes last: see `prompts/06-deploy.md`.

## Test
```
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements-dev.txt
python -m playwright install chromium
python tests/test_flow.py
python tests/test_pages.py
python tests/test_live.py       # page and server together, with a stand-in for Google
python tests/test_login.py      # accounts, with a stand-in for Supabase
node --test tests/*.test.mjs
```
To test with real pandas, start `node tools/dev.mjs` and add `--url http://localhost:3000` to the first test.

## Using the prompts in VS Code
1. Open this folder in VS Code.
2. In your coding agent's chat (Claude Code, Copilot agent mode, etc.), paste the contents of `prompts/00-setup.md`.
3. Test it yourself, reply OK, then paste the next prompt.

Run them in this order:

| Prompt | Does |
|---|---|
| 00-setup | Start of every session: fetch, test, rebuild the graph |
| 01-notes-backend | Notes reader on localhost: key, tests, real files |
| 01b-progress-backend | Older plan for saved progress, not used. Accounts are built, see `docs/BACKEND_SCHEMA.md` |
| 02-teach-and-transfer | Check how Bob judges explanations |
| 03-other-features | Check the rest, on computer and phone size |
| 04-ui-integration | Only when a new design is pushed |
| 05-prelaunch | Errors, browsers, real phone, secrets |
| 06-deploy | Vercel, only when everything above passes on localhost |
| 07-testing-and-submission | User test materials and write-up |
| 08-final-integration | Run last, before submitting |

## Map of the project
```
python tools/graph.py
```
Needs [graphify](https://pypi.org/project/graphifyy/). It links pages, functions, pictures, docs, prompts and commits, and writes `graphify-out/graph.html`. Then ask, for example, `graphify explain "V.teach"`. To undo a change, see `docs/RESTORE.md`.

## Status
Built: a nickname start, a demo with sample notes and two cases (Data Wrangling and Plants), studying your own uploaded notes (also inside the demo), a calendar for review dates and your exam day, My Mind Map, and music and study sounds. Also built: optional accounts with email and password (Supabase). Not built: password reset, class data. Closed for now: Memory Palace. Four people outside the team (three students and one graduate) gave feedback on 28 Dec; the longer test in `testing/TEST_KIT.md` is not done yet.

Fonts: IM Fell DW Pica, Averia Serif Libre, Averia Sans Libre and Courier Prime, SIL Open Font License 1.1.

Music and sounds: CC0, the makers are named in Settings, About.

Mind map: [Mind Elixir](https://github.com/SSShooter/mind-elixir-core) 6.0.4, MIT License, Copyright (c) 2019 DjZhou. It loads from cdn.jsdelivr.net.
