Final integration check. Run this last.

You must use ECC skills for this task. Before step 1, invoke `ecc:verification-loop` (overall check) and `ecc:browser-qa` (live site) with the Skill tool, and say which ones you used in the report. If a skill conflicts with AGENTS.md, AGENTS.md wins. If a skill is unavailable, tell me instead of skipping it silently.

1. Run `python tests/test_flow.py`, again with `--url` against the public site, and `node --test tests/*.test.mjs`.
2. Compare the docs, README, write-up and live app. List every claim the app does not support and every built feature described wrongly, then fix the documents.
3. Check that every box ticked in docs/IMPLEMENTATION_PLAN.md is really done, and list the unticked ones.
4. Check that all links work and the public link opens without signing in.
5. Confirm the deployed version matches the latest commit on main, and that docs/RESTORE.md names it.
6. Do not push. Give me the git commands for anything still uncommitted.

Give me a go / no-go list for submission before 29 Dec 2026 13:45 Malaysia time.
