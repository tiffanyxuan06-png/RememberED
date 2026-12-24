Optional: connect Supabase. Do this only after Phase 6 and only if at least a full day remains. Work on a new git branch.

1. Read docs/BACKEND_SCHEMA.md and supabase/schema.sql. Check the current Supabase docs for anonymous sign-ins.
2. Guide me to create the project, run schema.sql and enable anonymous sign-ins. I enter all credentials myself.
3. Add supabase-js from a CDN to index.html. Sign in anonymously, create the participant row, and sync case_progress, attempts and events. Ask for consent before sending any student text.
4. localStorage stays the source of truth: the game must work fully if Supabase is unreachable.
5. Update the on-page privacy text ("Nothing is sent anywhere") so it stays true.
6. Verify with two browsers that each sees only its own rows.

Run the tests. Do not merge into main until I say OK.
