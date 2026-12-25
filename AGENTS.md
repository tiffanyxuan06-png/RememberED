# Project rules (read before every task)

RememberEd: a learning game where university students solve a pandas merge mystery, then teach it to Bob the sea turtle. ConstructEd 2026 entry. Judging: problem 30%, creativity 25%, prototype 25%, evaluation and planning 20%.

Docs in `docs/`: PRD, TRD, APP_FLOW, BACKEND_SCHEMA, UI_BRIEF, IMPLEMENTATION_PLAN.
The PRD describes the full vision, including things that are NOT built. For what exists, follow TRD and the code.

## Rules
1. Do one phase at a time. After it, list what changed and how I can test it, then stop and wait for my OK.
2. Tick a box in IMPLEMENTATION_PLAN.md only when it is verified; boxes that need a human, only after I say so.
3. The app is one file, `index.html`. Do not rewrite it, move to React, or add a build step. For note upload only, these may be added: `api/notes.js`, `vercel.json` and a `package.json` with no build step. PDF.js loads from cdn.jsdelivr.net. Pictures and fonts are files in `art/`.
4. `index.html` contains very long base64 font lines. Do not print or edit them; search for the function you need.
5. Keep element IDs, state fields and the storage key `remembered-v1`.
6. No login and no new features unless the prompt asks. AI is allowed for one job only: Google Gemini reads notes that a student uploads, through `/api/notes`. The Mei case must keep working without AI.
7. Never commit secrets. The Gemini key lives only in Vercel's settings. Only a Supabase publishable (anon) key may ever be in front-end code.
8. Never invent test results, user quotes or statistics. Label simulated and sample data.
9. Before saying a change is done, run `python tests/test_flow.py` and report the real output.
