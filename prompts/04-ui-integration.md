Phase 4: apply the design in docs/UI_BRIEF.md to index.html.
If the "Design" section of the brief is empty, or the `art/` folder is missing, stop and tell me.

1. Commit the current state first.
2. You may change CSS, SVG art, the images in `art/`, and the layout: the HTML inside each page function, where things sit, and the wording listed in the brief. Do not change the logic: state fields, storage key, page order, pass rules, merge code, question and answer content, and the "Must survive any redesign" rules in docs/APP_FLOW.md all stay.
3. Keep every element ID and what it does. Read "How the design maps to the code" in the brief before you start.
4. Work in this order and run `python tests/test_flow.py` after each group: (a) top bar, steps and Bob's box, (b) home, map, Bob's Home, card, (c) pre, guess, case, diag, read, (d) teach, apply, remember, (e) stuck. Do not edit the tests to make them pass.
5. The app must follow the computer's reduce-motion setting: add `@media (prefers-reduced-motion: reduce)` rules that stop every animation, including the ones inside SVG files. The design canvas ignores this setting, so don't copy that from it. Check one page with the setting on and one with it off.
6. Save screenshots of every page at 390 px and 1280 px into screenshots/ and check for overflow, cut-off pictures and unreadable text.

Show me the test output and the screenshots. Then stop and wait for my OK.
