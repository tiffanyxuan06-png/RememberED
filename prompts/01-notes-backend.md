Phase 1: make the notes reader safe and proven, on localhost. Vercel comes last (prompt 06). Files: `api/notes.js`, and in `index.html` only `askAI`, `readNotes`, `pack` and `OOPS`. The contract is the table in docs/BACKEND_SCHEMA.md.
Skills: `ecc:tdd-workflow`, `ecc:api-design`, `ecc:security-review`, `ecc:error-handling`.

Before editing, run `graphify explain "POST()"` and `graphify explain "readNotes()"`, and tell me what depends on them.

1. Guide me to make a file named `.env` in the project folder with the line `GEMINI_API_KEY=` and my key. I paste the key there myself, never in chat. Do not open, print or commit `.env`; confirm with `git check-ignore .env`. Start `node tools/dev.mjs` and check that it says the key was found.
2. Write `tests/notes.test.mjs` with Node's own `node:test` (no new packages) and a fake `fetch`. Cover every row of the status table, plus `check()`: a made-up quote is dropped, a wrong page number is corrected, an unreadable page gives no questions, a topic without a new situation is dropped. A test that finds a real bug must fail first; then fix the bug.
3. Give a missing key its own message. Today `setup` tells students to "try again in a minute", which will never help. Say that uploading is not switched on, and offer the sample file.
4. The public site will get a rate limit rule in prompt 06. Prepare for it: make sure a 429 whose reply is not JSON shows the "busy" message.
5. Check the model name in `MODEL` against Google's current model list. Tell me where to see my own daily limit in Google AI Studio. Do not quote limits from memory.
6. With me, on http://localhost:3000: one typed PDF of 5 to 10 pages, one handwritten photo, one locked PDF, one Word file. Use notes with nothing private in them. For each, show topics found, time taken and any wrong or invented question. Compare 10 questions with their page by hand. Report the real numbers, bad ones too.
7. Take one upload through on a phone-sized window (844 x 390), from choosing the file to teaching Bob.
8. Confirm that no notes, file names or keys appear in any `console` line or in the terminal.

Do not add another AI job, another provider, or storage of notes. Run all tests. Update docs/BACKEND_SCHEMA.md, docs/RESTORE.md and the graph. Give me the git commands. Stop and wait for my OK.
