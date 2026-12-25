Phase 6: put the game online with Vercel. Do this last, when prompts 00 to 05 pass on localhost. No login.
Skills: `ecc:deployment-patterns`, `vercel:env-vars`, `vercel:vercel-firewall`, `ecc:browser-qa`.

Vercel, not GitHub Pages: Pages cannot run `api/notes.js`.

1. Run all tests on localhost. Check `vercel.json` and `package.json`: no build step, `api/notes.js` allowed 180 seconds. Check Vercel's current docs for the free plan's function time limit.
2. Give me the git commands to push. I push.
3. Guide me, one click at a time, to import github.com/tiffanyxuan06-png/RememberED into Vercel. I sign in and press the buttons myself. Framework preset: Other. No build command. Output directory: the root.
4. Before the key goes in, guide me to add one Vercel Firewall rate limit rule for the path `/api/notes`, per IP address, fixed window. Start with 20 requests in 10 minutes, because a long file is sent in parts and busy requests are retried. Check Vercel's docs for what the free plan allows.
5. Guide me to add `GEMINI_API_KEY` under Settings, Environment Variables, for Production and Preview. I paste the key there myself. Never ask me to paste it in chat. Then I redeploy.
6. When I give you the URL, run `python tests/test_flow.py --url <URL>` (real pandas must load). Check that the page opens without signing in, that no file in `art/` returns 404, that `/.env.example` and `/AGENTS.md` hold nothing private, and that opening `/api/notes` in the browser gives an error status, not the source code.
7. With me: upload one typed PDF on the public site. Check that no notes, file names or keys appear in the Vercel logs.
8. Give me the phone checklist from prompt 05 again, for the public link on mobile data.

Done when: the URL opens signed out, and the tests pass on it. Put the URL in README.md and add a line to docs/RESTORE.md. Stop and wait for my OK.
