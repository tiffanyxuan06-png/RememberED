Use this when yj pushes a new design. (The design `1c20e3a` and the sideways phone layout `b095a21`, both 25 Dec, are already in.)
Skills: `design:design-critique`, `ecc:browser-qa`, `ecc:accessibility`.

1. Run `git fetch`. Show me the commits, files and size of the change. If I have local changes, tell me before merging. Merge only when I say so.
2. Read the changes in docs/UI_BRIEF.md. The decisions there win over your taste. Do not restyle.
3. Run `python tools/graph.py`, then the tests. Do not edit a test to make it pass.
4. On localhost, take screenshots of every page at 1280 x 800 and on phones held sideways: 844 x 390, 667 x 375 and 568 x 320, with the mouse resting on the chosen answer once. Look at them for overflow, cut-off pictures, unreadable text, missing images and dead buttons. Check one page with reduced motion.
5. Phone rules: the page itself never scrolls, only the board and the card do; the main button is always on screen; upright (390 x 844) shows "Turn your phone sideways" and turning it keeps the answers.
6. Keep the logic: state fields, storage key, element IDs, pass rules, question content, and the "Must survive any redesign" list in docs/APP_FLOW.md.
7. Give me two lists: bugs you fixed (small ones only), and design questions for yj.

Update docs/APP_FLOW.md and docs/RESTORE.md. Give me the git commands. Then stop and wait for my OK.
