# RememberEd (Turtle Island)

Can you explain it to Bob? Solve why Mei vanished from a merged report, teach it to a sea turtle, then prove it in a new situation.

## Run
Open `index.html` in a browser. Real pandas needs internet; otherwise a labelled imitation is used.

Uploading notes needs the server part. Import this repo into Vercel and add your own Gemini key there as `GEMINI_API_KEY` (never put a key in a file). Without it, the page offers a labelled sample file.

## Test
```
python -m venv .venv
.venv\Scripts\activate          # Windows   (Mac/Linux: source .venv/bin/activate)
pip install -r requirements-dev.txt
python -m playwright install chromium
python tests/test_flow.py
```

## Using the prompts in VS Code
1. Open this folder in VS Code.
2. In your coding agent's chat (Claude Code, Copilot agent mode, etc.), paste the contents of `prompts/00-setup.md`.
3. Test it yourself, reply OK, then paste the next prompt.

| Prompt | Does |
|---|---|
| 00-setup | Read the project, run tests, check git |
| 01-deploy | Public demo on GitHub Pages |
| 02-teach-and-transfer | Check the core feature |
| 03-other-features | Check everything else |
| 04-ui-integration | Apply teammate's design (fill `docs/UI_BRIEF.md` first) |
| 05-prelaunch | Phone, errors, secrets |
| 06-testing-and-submission | User test materials and write-up |
| 07-supabase-optional | Only if time permits; run after 06 |
| 08-final-integration | Run last, before submitting |

## Status
Built: one complete case (Data Wrangling), and studying your own uploaded notes. Not built: the Plants case, review dates, login, class data. No real users have tested it yet.

Fonts: IM Fell DW Pica, Averia Serif Libre, Averia Sans Libre and Courier Prime, SIL Open Font License 1.1.
