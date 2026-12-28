Read docs/HANDOFF.md first.

# Project rules (read before every task)

RememberEd: a learning game where university students solve a small mystery (two demo cases, or topics from their own notes), then teach it to Bob the sea turtle. ConstructEd 2026 entry. Judging: problem 30%, creativity 25%, prototype 25%, evaluation and planning 20%.

Docs in `docs/`: PRD, TRD, APP_FLOW, BACKEND_SCHEMA, UI_BRIEF, IMPLEMENTATION_PLAN.
The PRD describes the full vision, including things that are NOT built. For what exists, follow TRD and the code.

## Rules
0. **Never push.** Do not run `git push`, open a pull request, or change GitHub, Vercel or Supabase settings. Finish the work locally, then give Tiffany the exact git commands in PowerShell, each in its own block. Tiffany does every push.
1. Do one phase at a time. After it, list what changed and how I can test it, then stop and wait for my OK.
2. Tick a box in IMPLEMENTATION_PLAN.md only when it is verified; boxes that need a human, only after I say so.
3. The app is one file, `index.html`. Do not rewrite it, move to React, or add a build step. For note upload only, these may be added: `api/notes.js`, `api/notes-ask.js` (Ask Bob), `vercel.json` and a `package.json` with no build step. PDF.js loads from cdn.jsdelivr.net. For My Mind Map only, Mind Elixir (`mind-elixir@6.0.4`, MIT) also loads from there, when that page opens. Pictures and fonts are files in `art/`.
4. `index.html` and `art/scenes.js` have very long lines. Do not print them whole; search for the function you need.
5. Keep element IDs, state fields and the storage key `remembered-v1`.
6. Login is optional (email and password with Supabase). The nickname and the demo must always work without an account: no password, nothing is sent. No new features unless the prompt asks. AI is allowed for two jobs only: Google Gemini reads notes that a student uploads, through `/api/notes`, and it looks in those notes for the answer to one question at a time, through `/api/notes-ask` (Ask Bob). It is not a chat box, and it never judges what the student tells Bob. The Mei case must keep working without AI.
7. Never commit secrets. The Gemini key lives only in `.env` on Tiffany's computer (git-ignored; do not open or print it) and in Vercel's settings. Only a Supabase publishable (anon) key may ever be in front-end code.
8. Never invent test results, user quotes or statistics. Label simulated and sample data.
9. Before saying a change is done, run `python tests/test_flow.py`, `python tests/test_pages.py`, `python tests/test_live.py` and `node --test tests/*.test.mjs`, and report the real output.
10. Use skills. Each prompt names the ones to use: load them with the Skill tool before step 1 and list them in your report. If one is missing, say so. If a skill disagrees with this file, this file wins.
11. Use the graph. Before editing, run `graphify query "<what you will change>"` or `graphify explain "<name>"` to see what is linked to it. After editing, run `python tools/graph.py` to rebuild it. Do not use `graphify update`: it cannot read the code inside `index.html`.
12. Keep changes easy to undo: one topic per commit, and add a line to `docs/RESTORE.md` for each one.
13. Localhost first. Test everything with `node tools/dev.mjs` (http://localhost:3000). Vercel comes last, in prompt 06.
14. Phones are used sideways. Check every page change at 1280 x 800, 844 x 390 and 568 x 320. The page itself never scrolls, and the main button stays on screen.
