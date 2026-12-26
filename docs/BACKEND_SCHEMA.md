# RememberEd: Backend

| Part | State on 25 Dec 2026 | Prompt |
|---|---|---|
| Notes reader, `api/notes.js` | Written by yj. Every status below is tested with a fake Gemini in `tests/notes.test.mjs`. Real Gemini test not done yet, and not deployed yet. Runs on localhost with `node tools/dev.mjs` | 01, then 06 |
| Saved progress, Supabase | Not connected. `supabase/schema.sql` is out of date (see below) and has never run on a real project | 01b |

The browser's localStorage (`remembered-v1`) stays the source of truth. The game must work fully with both parts switched off.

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
| 503 | `setup` | `GEMINI_API_KEY` missing; no retry | setup: "not switched on", with the sample file |
| 504 | `slow` | over 150 s, also when the reply stops halfway | slow |

A reply without JSON comes from the server itself, for example a rate limit rule. Then the status decides: 413 size, 429 and 503 busy, 504 slow.

On localhost the key comes from `.env`; on the public site, from Vercel's settings.

## Ask Bob
`POST /api/notes-ask` with `{pages:[{n, text}], question, own:[{question, new_situation}]}`. The question has at most 200 letters, the pages at most 130,000 in all. It returns `{result:"answer", answer, quote, page}`, `{result:"hint", about}` (the place in `own`) or `{result:"none"}`. The errors are the same as above; `slow` is over 50 s. Each request costs at most 2 Gemini calls. Every status is tested with a fake Gemini in `tests/notes-ask.test.mjs`; no real Gemini test yet.

The rate limit rule must cover every path that starts with `/api/notes`, so also `/api/notes-ask`.

Known gaps: no limit per visitor yet, and the `sec-fetch-site` check does not stop a script that leaves the header out. So a stranger could use up the free quota. Each request can cost up to 3 Gemini calls.

## Saved progress (planned)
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

Uploaded notes, page pictures and quotes must not go to Supabase: the app tells students that RememberEd keeps no copy.

- Correctness is judged in the browser and can be faked. Do not use it for grades.
- Default limit: 30 anonymous sign-ins per hour per IP address. A class on one Wi-Fi can reach it.
- A free project can be paused after about a week with little use, possibly while judges are looking. The game must not notice.
