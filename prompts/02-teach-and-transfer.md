Phase 2: check how Bob judges an explanation (F6, F7, F17 and F19 in docs/TRD.md). Look at `points()`, `ppoints()`, `says()`, `V.teach`, `V.pteach` and `transfer()` in index.html. The basic pass and fail rules are already tested.
Skills: `ecc:tdd-workflow`, `ecc:ai-regression-testing`.

1. Run the tests. Run `graphify explain "points()"` and `graphify explain "ppoints()"`.
2. Try 10 English explanations for Mei and 10 for Plants, right and wrong, in the way students really write. Show a table of which pass. Include wrong statements that pass and right ones that fail.
3. `says()` exists twice, in `index.html` and in `api/notes.js`. Prove with a test that both give the same answer for 20 words.
4. Propose fixes for real bugs only. Ask before changing the pass rules.
5. Write a one-page sheet for the person who knows pandas, so they can check the Mei case, and one for the Plants case.

Tell me exactly what to click. Then stop and wait for my OK.
