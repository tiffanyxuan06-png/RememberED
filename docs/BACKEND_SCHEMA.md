# RememberEd: Backend

| Part | State on 28 Dec 2026 | Prompt |
|---|---|---|
| Notes reader, `api/notes.js` | Written by yj. Every status below is tested with a fake Gemini in `tests/notes.test.mjs`. Online since 26 Dec, with the key in Vercel. Tested on 28 Dec on the live site with typed PDF notes and the real Gemini; one handwritten photo also worked. Runs on localhost with `node tools/dev.mjs` | 01, then 06 |
| Accounts, Supabase | Built and switched on, see “Accounts” below. Uses `supabase/accounts.sql` | - |
| Older plan for saved progress | Not built. `supabase/schema.sql` is out of date (see below) and is not used | 01b |

The browser's localStorage (`remembered-v1`) stays the source of truth. The game must work fully with both parts switched off.

**Page and server together:** `python tests/test_live.py` starts the real local server and uses the real page: a PDF goes through `/api/notes` and becomes topics, Ask Bob goes through `/api/notes-ask`, a missing key gives a clear message, and every picture and sound loads. Google is replaced by `tests/fake-google.mjs`, so it needs no key, costs nothing and sends no notes. “One path” (27 Dec) did not change any file in `api/`.

## Notes reader
`POST /api/notes` with `{pages:[{n, text?, image?}]}`. `image` is base64 JPEG without the prefix. Limit about 4.3 MB.

| Status | `error` | Meaning | Message in the app (`OOPS`) |
|---|---|---|---|
| 200 | - | `{unreadable_pages, topics}` | - |
| 400 | `bad_request` | wrong shape | ai |
| 403 | `region` / `origin` | EEA, UK, CH / another website | region / ai |
| 413 | `too_big` | request too large | size |
| 429, 503 | `busy` | Gemini limit or outage; the app waits and retries 3 times | busy |
| 502 | `ai` | Gemini refused, or its reply is not usable JSON | ai |
| 503 | `setup` | `GEMINI_API_KEY` missing; no retry | setup: "not switched on", with a button to the demo |
| 504 | `slow` | over 150 s, also when the reply stops halfway | slow |

A reply without JSON comes from the server itself, for example a rate limit rule. Then the status decides: 413 size, 429 and 503 busy, 504 slow.

On localhost the key comes from `.env`; on the public site, from Vercel's settings.

## Ask Bob
`POST /api/notes-ask` with `{pages:[{n, text}], question, own:[{question, new_situation}]}`. The question has at most 200 letters, the pages at most 130,000 in all. It returns `{result:"answer", answer, quote, page}`, `{result:"hint", about}` (the place in `own`) or `{result:"none"}`. The errors are the same as above; `slow` is over 50 s. Each request costs at most 2 Gemini calls. Every status is tested with a fake Gemini in `tests/notes-ask.test.mjs`. On 28 Dec two questions were also tested with the real Gemini.

The rate limit rule must cover every path that starts with `/api/notes`, so also `/api/notes-ask`.

Known gaps: no limit per visitor yet, and the `sec-fetch-site` check does not stop a script that leaves the header out. So a stranger could use up the free quota. Each request can cost up to 3 Gemini calls.

## Saved progress in the browser (built)
Without an account, a nickname is enough: no password, no email, and the progress is not sent. `remembered-v1` holds the player who is in now, `remembered-v1-own:<nickname>` the others. Anyone who uses the same browser and knows the nickname can open that progress. The demo is not stored under a name. It keeps its steps until somebody plays with a nickname or logs in; after that it is made new.

The sample notes never call `/api/notes-ask`: their answer is ready in the page. A file that a student uploads inside the demo uses both functions like any other upload. It counts for the same limits, and it never goes to Supabase.

## Accounts (built, switched on)
Email and password with Supabase, in `index.html` after the comment “accounts”. To switch it off, empty `CLOUD` at the top of the script: then there is no login button and nothing is sent. The nickname and the demo work with or without it.

- For another project: make a Supabase project, run `supabase/accounts.sql`, turn off “Confirm email” (Supabase's own mail service sends only to the project's team), and put the project address and the **publishable** key in `CLOUD`.
- Table `saves`: one row for each account. Online: email, nickname, answers, cards, and the questions and quotes from the notes. Not online: the file, page pictures and page words.
- The browser stays the source of truth. `rev` stops two computers from writing over each other; if both changed something, the game asks.
- Known gaps: a forgotten password can't be reset, and emails are not checked. Page pictures and Ask Bob need a new upload on another computer.
- `python tests/test_login.py` uses a stand-in for Supabase. On 28 Dec the login was also tested once on the real project with two made-up accounts, which were deleted afterwards.

## Saved progress online with anonymous sign-ins (older plan, not built)
Supabase anonymous sign-ins, so there is no login screen. Only the publishable (anon) key may appear in front-end code, never the service-role key.

What `schema.sql` still has from the old one-case version:

| In the schema | In the app now | Needed |
|---|---|---|
| `cases` has only `mei-merge` | Plants, and own notes | add `plants`; own notes have no fixed case |
| `attempts.how` must be a merge setting | Plants uses "made" and "used" | make it optional, store the answer as JSON |
| `attempts.stage` allows teach, apply, remember | also `notes-teach`, `notes-recall`, `notes-order` | widen, or rely on `events` |
| `events.case_id` is required | `notes-*` events have no case | make it optional |
| one `review_due_at` | `dates`, `revs`, `exam` | store with the progress |
| `stuck_reports`, `stuck_summary()` | removed; My mix-ups is private and local | leave out |

The uploaded file, its page pictures and page words must not go to Supabase. Accounts save the questions and quotes, and the app says so before an account is made.

- Correctness is judged in the browser and can be faked. Do not use it for grades.
- Default limit: 30 anonymous sign-ins per hour per IP address. A class on one Wi-Fi can reach it.
- A free project can be paused after about a week with little use, possibly while judges are looking. The game must not notice.
