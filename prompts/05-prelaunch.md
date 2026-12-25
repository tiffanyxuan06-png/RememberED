Phase 5: pre-launch check, on localhost (`node tools/dev.mjs`).
Skills: `ecc:security-review`, `ecc:accessibility`, `ecc:browser-qa`.

1. Test these states and fix what breaks: offline, pandas slower than 25 s, clipboard blocked, browser storage full, no saved progress, very long input, notes reader without a key or over its limit, HTML typed into the text boxes.
2. Run the flow in Chromium, Firefox and WebKit at 1280 x 800 and on phones held sideways: 844 x 390, 667 x 375 and 568 x 320. Also try 844 x 300, because a phone browser's address bar takes height.
3. Phone states: turn upright and back in the middle of an answer, open the keyboard on Teach Bob, open the menu, the Tutorial and a hint. No answer may be lost and the main button must stay on screen.
4. Search the repository and git history for API keys or secrets.
5. Check accessibility: keyboard only, labels, contrast. On small phones, measure button height and text size as shown on screen. Known on 25 Dec: at 844 x 390 the top bar buttons are 38 to 41 px high; at 568 x 320 buttons shrink to 28 to 40 px and the smallest text to 9.5 px. List them for yj; do not restyle.
6. Real phone: I run `node tools/dev.mjs --lan`, connect the phone to the same Wi-Fi (at home, not a public one) and open the address it prints. Windows may ask to allow Node on private networks. Give me a short checklist: rotation lock on, address bar, keyboard, one upload from the camera roll, one full case.

Report what you actually tested and what you could not. Then stop and wait for my OK.
