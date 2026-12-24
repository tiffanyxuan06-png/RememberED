# RememberEd: Backend Schema (not connected yet)

The demo stores progress in localStorage. `supabase/schema.sql` is for later and has **not** been run on a real Supabase project (tested only on local Postgres with a stubbed `auth` schema).

Plan: Supabase anonymous sign-ins, so there is no login screen. An anonymous account can later be converted to a permanent one with the same user ID.

| Table | Holds | localStorage fields | Student may |
|---|---|---|---|
| `cases` | Case list (content stays in front-end code) | none | read |
| `participants` | One per visitor, consent time | none | read, write own |
| `case_progress` | Page, confidence, three evidence flags, dates | `step, conf, explain, apply, remember, doneAt` | read, insert, update own |
| `attempts` | Teach / apply / review attempts | `text, key, how, tries` | read, insert own |
| `events` | Action log | `log, pre, guess, clues, diag` | read, insert own |
| `test_answers` | Pre-test and post-test | none | read, insert; cannot set `is_correct` |
| `stuck_reports` | Most confusing point | none | read, insert, delete own |

- Class totals only through `stuck_summary(case_id)`, shown when at least 5 people reported a topic.
- Correctness is judged in the browser and can be faked. Do not use it for grades.
- Before a public release, enable CAPTCHA for anonymous sign-ins. Default limit: 30 anonymous sign-ins per hour per IP.
- Only the publishable (anon) key may appear in front-end code. Never the service-role key.
