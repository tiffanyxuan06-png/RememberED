Phase 3: check what the tests do not cover yet, against docs/APP_FLOW.md.
Skills: `ecc:click-path-audit`, `ecc:e2e-testing`.

1. Run the tests. Already covered: both cases from start to review, refresh, damaged saves, the sample file's Put in order.
2. On http://localhost:3000, at 1280 x 800 and on a phone held sideways (844 x 390), walk the rest: My review dates (move a date, add and remove an exam), Recall in both ways with "Not yet", Teach Bob from notes with "I said this in other words", rename and remove notes, change island, 7 or more sets of notes, Reset, copy log, each Back button, the Tutorial on every page.
3. On the phone size, check what a student can miss: after each main button, is the result, Bob's wrong sentence or the error on screen, or hidden lower in the board or the card?
4. For every button on every page, check that it does what its text says. (On 25 Dec one button did nothing because two elements shared the ID `back`.)
5. Add tests for what matters. List bugs with steps to reproduce, then fix them one at a time, running the tests after each.

Then stop and wait for my OK.
