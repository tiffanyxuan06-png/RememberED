Start of a session. Read AGENTS.md, docs/APP_FLOW.md, docs/TRD.md and docs/BACKEND_SCHEMA.md. Do not change the app yet.
Skills: `graphify`, `ecc:codebase-onboarding`.

1. Run `git fetch` and `git status`. If a teammate pushed, show me who, what changed and which files, then ask before you merge. Never push.
2. Set up the test environment (README "Test") and run `python tests/test_flow.py`.
3. Start `node tools/dev.mjs` and check that http://localhost:3000 opens. All testing uses localhost until prompt 06.
4. Run `python tools/graph.py`, then `graphify query "how does the app flow from map to card"`. Use the graph before you search files by hand.
5. Confirm no .env file or key is tracked.
6. Tell me in 5 lines what is built, what is not, which box in docs/IMPLEMENTATION_PLAN.md is next, and any mismatch between docs and code.

Then stop and wait for my OK.
