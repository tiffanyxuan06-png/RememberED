Phase 1b: save progress in Supabase, without a login screen. Test it on localhost. Start only when prompt 01 is done. If it is not working by the night of 27 Dec, stop and leave it out.
Skills: `ecc:postgres-patterns`, `ecc:database-migrations`, `ecc:security-review`, `ecc:tdd-workflow`.

Work on a new local branch, `progress-backend`. Before editing, run `graphify explain "save()"`, `graphify explain "log()"` and `graphify explain "repair()"`.

1. Read docs/BACKEND_SCHEMA.md. Update `supabase/schema.sql` for every row of its mismatch table. It has never run on a real project, so edit the file instead of adding a migration. Show me the new tables before going on. Prefer fewer tables: one row of progress per person and case, plus `events`, is enough for our evaluation.
2. Keep row level security on every table, each visitor seeing only their own rows. Write a test that signs in as two visitors and proves that neither can read or change the other's rows.
3. Guide me to create the project, run the file in the SQL editor and turn on anonymous sign-ins. I enter all passwords and keys. Only the publishable key goes in `index.html`.
4. Load a fixed version of supabase-js from cdn.jsdelivr.net, only after the student agrees. Ask consent in plain words first, on a page that also fits a phone held sideways: what is sent (answers, explanations, dates), why, and that saying no changes nothing in the game.
5. Sync after `save()`: at most once every few seconds, never blocking a click. localStorage stays the source of truth. If Supabase is slow, paused, blocked or over its limit, the game goes on and tries later without an error page.
6. Never send `S.notes`, page pictures, quotes, file names or text from `notes-*` events.
7. "Reset my progress" also removes this visitor's rows. Add the permission this needs, for own rows only.
8. Correct every sentence that becomes untrue. Search for "this browser", "Only you see this" and "keeps no copy" in `index.html`, README and docs.
9. Test: two browsers, consent refused, offline in the middle of a case, Supabase address blocked, and a save from before this change.

Run all tests. Update docs/RESTORE.md and the graph. Give me the git commands for the branch. Do not merge into main until I say OK.
