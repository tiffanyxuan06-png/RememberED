# RememberEd: music, study noise and sound effects

A prompt for Claude Code. The team chose these sounds.

**For the person who runs it**

1. Push your open work first. Two people must not change `index.html` at the same time.
2. Run `git pull`.
3. Paste this into Claude Code:

```
Read prompts/sounds/PROMPT.md, prompts/sounds/example.js and prompts/sounds/CREDITS.md. Compare them with the code we have now. Tell me in easy words what you will change and what is unclear. Do not change any file yet. After I say yes, build it.
```

---

## Rules for Claude Code

- Read `AGENTS.md` and `docs/HANDOFF.md` first. Check that `git status` is clean.
- This prompt replaces Part 5 of `prompts/new-map-journal-settings/PROMPT.md`. The sounds are already chosen, so do not look for others. It does not need Parts 1 to 4.
- Never commit and never push. At the end, give the git commands in PowerShell, one per block, with the files by name. A person runs them.
- The game stays one file, `index.html`. No library. Keep the storage key, the state fields and the IDs.
- **The game must be complete without sound.** No information may come only from a sound. A missing file, a blocked sound or a page opened as a local file must never show an error or stop the game.
- No voices.

## What the student gets

| Line | Choices | At first |
|---|---|---|
| Music | Off, Bluebonnet, Forget Me Not, Etirwer. Volume | Off |
| Study noise | Off, Rain at the window, Wind in pine trees, Quiet forest, Quiet library, Fireplace. Volume | Off |
| Sound effects | On or off | On, quiet |

One song and one noise can play together. The choice is still there after a refresh. "Reset my progress" keeps it.

**Where the controls go**

- If the Settings button `#navSet` exists: add a group "Sound" to it, and add the lines of `CREDITS.md` to its Credits.
- If not: add a button `#navSnd`, "Sound", inside `<nav id="links">` after Bob’s Home, so phones get it in the ☰ menu. It opens a small pop-up made with `pop()`. Give it an icon like the others. When Settings is built later, the group moves there.
- Add the thanks to the README, beside Fonts and Mind map.

## Build it

1. Move (do not copy) the 15 files from `prompts/sounds/files` to `art/sound`. The site only uploads `art`, so they must be there.
2. Put `example.js` into the script of `index.html`, before `let drawn=""`. It has the player, `sfx(name)`, `roofFixed()`, `soundGroup()` (the controls) and `wireSound()` (makes them work; call it after the pop-up is open). It saves in `S.set.sound`. It was tried in a copy of commit `e2820e8`. Check it against the code we have now.
3. In the Reset code, keep `set` together with `notes`, `ok18` and `keep18`.
4. In `tools/dev.mjs`, add `".mp3": "audio/mpeg"` to `TYPES`.
5. CSS that fits the pop-up:

```css
.snd{display:grid;grid-template-columns:auto 1fr 110px;gap:10px 12px;align-items:center;margin-top:12px}
.snd select{font:inherit;min-height:40px;border:2px solid var(--ink);background:#F6EDCF;color:var(--ink);padding:0 8px;min-width:0}
.snd input[type=range]{width:100%;accent-color:#99503A}
.snd input[type=checkbox]{width:24px;height:24px;accent-color:#99503A;justify-self:start}
```

## When each effect plays

Call `sfx()` where the answer is checked, not where the page is drawn, because `render()` runs many times. One answer makes one sound. The click sound works by itself and stays quiet when another sound plays.

| Sound | When | Where in the code |
|---|---|---|
| `right` or `not-yet` | The student picks the cause | `V.diag`, `V.pdiag`: choice 1 is right |
| `right` or `not-yet` | "Bob says it back" | `wireCatch`: `found(k)` |
| `stamp` | Bob understands for the first time, or "I explained it, continue" | `V.teach`, `V.pteach`: before `explain` becomes true. If it was already true: `right` |
| `not-yet` | Bob does not understand yet | `V.teach`, `V.pteach` |
| `roofFixed()` or `not-yet` | New situation and review, both demos | `transfer()`, `place()`: `good` |
| `right` or `not-yet` | Put in order | `V.norder`: `right` |
| `right` or `not-yet` | Teach Bob from own notes. The last question passed: `roofFixed()` | `V.nteach`: `tell` and `own` |
| `page` | Open My Journal, or change the row or tab in it | `#navCard`, `data-w` |
| `click` | Every other button | in `example.js` |

`roofFixed()` plays the wood board, then the small fanfare. "How much did you remember?" in Recall gets only the click, because the student judges that alone.

If a new page from Parts 1 to 4 already changed one of these places, follow the meaning in this table, not the name.

## Test

```
python tests/test_flow.py
python tests/test_pages.py
node --test tests/*.test.mjs
```

Add a small test: nothing in `art/sound` loads before the first click, music and noise are off for a new student, the choice is there after a refresh and after Reset, and the game goes on when every sound file is blocked.

Then ask the person to listen on http://localhost:3000, because Claude can’t hear:

- [ ] Each song and each noise plays, repeats without a loud jump, and stops with "Off"
- [ ] The two volumes work, and the effects are not too loud
- [ ] Sound stops when you change to another tab, and comes back
- [ ] The pop-up fits at 1280 x 800, 844 x 390 and 568 x 320
- [ ] On a real phone, after the site is updated

Add one line to `docs/RESTORE.md`. When all is done, say: "Please tell yj to deploy."
