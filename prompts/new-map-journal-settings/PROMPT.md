# RememberEd: new island map, My notes, journal and settings

This file is a prompt for Claude Code. The pictures were made from the real game (commit `6849d27`) with its own art, fonts and colours. The text was checked again with commit `68f7b5d`, which has My Mind Map and Ask Bob. Names, dates and numbers in them are examples.

> **The pictures are only a preview.** They show one idea, not the final design. The person who runs this prompt decides the final view herself.

**For the person who runs it**

1. Finish and push the work that is open now. Two people must not change `index.html` at the same time.
2. Run `git pull`. This folder is `prompts/new-map-journal-settings`.
3. Look at the pictures. You decide the final view: keep it, change it, or choose something else, and tell Claude Code.
4. Paste this into Claude Code. For the next part, change the number.

```
Read prompts/new-map-journal-settings/PROMPT.md and look at every picture in prompts/new-map-journal-settings/pictures.
First review it: compare it with the code we have now, and tell me in easy words what is unclear, risky or out of date. Do not change any file yet.
The pictures are only a preview. Show me the picture for Part 1 and ask me about the final view. Ask me whenever you are uncertain.
After I answer, do Part 1 only.
```

| Part | What | When |
|---|---|---|
| 1 | Settings button | first, the other parts need it |
| 2 | Exit while studying | next, small |
| 3 | New island map and My notes | the biggest part |
| 4 | My Journal as a book | next |
| 5 | Music and sound effects | later, only if there is time |

Stop building on the night of 27 December. Each part works without the parts after it, so you can stop after any part. **Record the demo video after the last part you do**, because the map and the journal will look different.

---

## Rules for Claude Code

- Read `AGENTS.md` and `docs/HANDOFF.md` first. Run `git pull` and check that `git status` is clean.
- **The pictures are only a preview.** Before you build a part, show its picture, say in a few lines what you will build, and ask the person: "Do you want this view, or do you want to change something?" Wait for the answer. What she decides wins over the pictures and the text in this file.
- **Ask when you are uncertain.** Do not guess. If something is unclear, missing, or does not fit the code, stop and ask one short question, with the choices and the one you suggest.
- Do only the part you were asked to do. Then stop, list what changed and how to test it, and wait.
- Never commit and never push. When a part is finished and tested, give the git commands in PowerShell, one per block, with the files by name. A person runs the commands.
- Never open or print `.env`. Do not send anything to Gemini.
- The game stays one file, `index.html`. Keep the storage key `remembered-v1`, the state fields and the element IDs. An ID may move to another place. New fields must work with old saved data (see `fresh()` and `repair()`).
- Follow the view the person chose, and use the CSS that is already there (`.btn`, `.go`, `.lab`, `.paper`, `.box`, `pop()`, `stamp()`). Keep the square buttons with ink borders, the current fonts and the current colours.
- Check each part at 1280 x 800, 844 x 390 and 568 x 320. The page itself never scrolls, and the main button stays on screen.
- Everything must work with the keyboard, and every icon needs a label for screen readers.
- Update the tests that click on things you moved. Do not delete a test to make it pass.
- Update the words in `TUT` and `TFULL`, `docs/APP_FLOW.md`, and one line in `docs/RESTORE.md`.
- After the last part, say: "Please tell yj to deploy."

## The whole flow

![Flow](pictures/0-flow.png)

---

## Part 1: Settings button

![Settings](pictures/5-settings.png)

Add a gear button `#navSet` at the right end of the top bar, after Tutorial. On phones it is a line in the ☰ menu. It opens a pop-up made with `pop()`.

| Group | Line | What it does |
|---|---|---|
| My progress | Saved in this browser | Shows "Saved", or "Can’t be saved" when `lost` is set |
| My progress | Copy my log | Move `#copy` and its message here from My Journal |
| My progress | Reset my progress | Move `#reset` here from the map. Same question first, same rules about what stays |
| Comfort | Moving pictures: On or Off | Off does the same as the computer’s reduced-motion setting. If the computer asks for less motion, it stays off |
| Comfort | Ask the 18+ question again | Sets `S.keep18` back to `undefined`. Show it only when `kept18()` is true |
| About | Credits | See the list below |
| About | Full tutorial | Opens `tutorial(0)` |

- Save the choices in a new field `S.set`. "Reset my progress" keeps them.
- **Leave the Sound group out for now.** It is grey in the picture because it belongs to Part 5. Do not show buttons that do nothing.
- Credits: first check which fonts, libraries and services the code really uses, and check each licence at its source. Name them (fonts, PDF.js, Pyodide, pandas, Mind Elixir, Google Gemini). Leave a clear gap for the team’s names and for who made the art, and ask the person. Do not guess.

**Done when:** a choice is still there after a refresh, Reset and Copy work from every page that shows the gear, and old saved data still opens.

---

## Part 2: Exit while studying

![Study page](pictures/3-study-page.png)

On a study page the top bar shows only: logo, the five steps, **Menu** and **Exit**.

- Study pages: `pre guess case diag read teach apply remember`, the same names with `p` for Plants, and `nrecall ncard norder nteach nmap nask`.
- Hide Island Map, My Journal, Bob’s Home, Tutorial and the gear there. The Menu button opens a small list with Tutorial and Settings.
- On all other pages, the roadmap of a set of notes too, the tabs stay as they are.
- On phones: ☰ with the same two lines, and Exit beside it. Keep the Back button.

![Exit](pictures/4-exit.png)

Exit asks first:

> **Stop here for now?**
> Save your progress. Next time you go on from this same step.
> [Save and exit]  [Keep studying]

- "Save and exit" calls `keep()` and `save()`, then opens the map at My notes. "Keep studying" and Escape close the box.
- The logo asks the same question on a study page.
- The game already saves after each step. So there is no "Exit without saving": it would delete work the student has done.
- The promise must be true. Check every study page: type or pick something, exit, come back. Two things are lost today, because they live only in `N`: the sentence "why" in a new situation or a review (`N.why`), and a half-finished Put in order (`N.a`, `N.bag`). Save them with the progress of that topic.
- If saving is not possible (`lost`), say so in the box: "This browser can’t save. If you close the page, your new progress is lost."

**Done when:** a test exits from Data Wrangling, Plants, Recall, Teach Bob, My Mind Map and Ask Bob, and each one goes on at the same step with the typed words still there.

---

## Part 3: Island map and My notes

### 3a. Island map

![Island map](pictures/1-island-map.png)

Four places only: **My notes** (the gate, left), **Bob’s Home** (middle), **My mix-ups** (top right), **Upload my notes** (the raft, right). Data Wrangling and Plants leave this map.

- Copy `isl-portal.webp` and `isl-raft.webp` from `prompts/new-map-journal-settings/art` to `art/`.
- `SC.lake` in `art/scenes.js` has the old islands drawn into the background. Take out the pictures `isl-notes`, `isl-class`, `isl-data` and `isl-plant`, and the small moving drawings on top of them (pegs, chimney smoke, water lines). Keep the sky, sun, clouds, sea and house. Change it with a small script, because the lines are very long.
- `#mynotes` opens 3b. `#stuckbtn` and `#house` work as now. The raft gets a new ID, `#upl`, and opens the upload page.
- If something is due for review, the My notes label is red and says "Time to review".
- Bob’s sentence says which island to click on. No buttons in her box.

### 3b. My notes

![My notes](pictures/2-my-notes.png)

One long map that slides to the right.

```
 far left                                                          far right
 [Add notes] - [newest notes] - [older notes] - ... - [Data Wrangling] - [Plants]
   raft                                                   Demo            Demo
```

- **Add notes is always first, on the far left.** Then the student’s own notes, newest first. The two demos come last, each with a small "Demo" tag. A new student sees Add notes, Data Wrangling and Plants.
- Islands go up and down in turn, with a dashed line between them. Each keeps the look the student chose (`lookOf`).
- Labels: red for "go on" or "time to review", teal for all taught, cream for a demo not started.
- **Study progress** at the top: topics taught of all topics in the student’s own notes. With no notes yet, count the two demos ("0 of 2 topics").
- Demos: keep the IDs `#start`, `#plants`, `#review` and `#preview`, and use the present rules in `V.map` for which one shows and what the label says.
- Sliding: one box with `overflow-x:auto`. Swipe, trackpad, mouse wheel, arrow keys, the scroll bar and the yellow arrow all work. Hide the arrow when everything fits.
- **The sea and the islands are inside the same sliding box**, so they always move together. In the old version they were two layers, and that caused the bug where islands overlapped.
- Remember how far the student had slid. After an upload, slide to the new island. If something is due, start at that island.
- "Back to the island map" is beside Bob. The browser’s Back button works too (`mark()` and `popstate` use `mapAt`).
- Replace the old pages of five islands (`mapPages`, `perPanel`, `slide`). Search for every place that uses them, also "Go to my notes" in the journal and `keepNotes()`.
- Notes island clicked: open its roadmap as now (`openSet`).

Phone:

![My notes on a phone](pictures/8-phone-my-notes.png)

**Done when:** it works with 0, 1, 4 and 12 sets of notes and a 40-letter name, no island overlaps another, and both demos still start, go on and review from their island. Take a new `art/tu1.webp` for the full tutorial, because it shows the old map.

---

## Part 4: My Journal as a book

![Journal, demo](pictures/6-journal-demo.png)

- Copy `journal.webp` from `prompts/new-map-journal-settings/art` to `art/`. It is the background. No box at the bottom on this page (`nobox`).
- **Left page, the list:** one row for each set of notes and each demo, with its island, name, progress and a calendar tag. The chosen row is yellow. With many notes only the list scrolls. Under it: My review dates (with the calendar icon) and My mix-ups. Bob and her "Do this now" sentence are at the bottom.
- **Right page:** what the student has shown for the chosen row. Click on another row and only the right page changes.
- For a demo, the right page keeps everything from the old card: three stamps, "How sure you felt, and what you showed", and the same main button ("Go to the case", "Try the new situation", "Simulate 3 days later", "Review now and repair").
- ‹ and › go to the row before and after. "Page 3 of 4" counts the rows.
- The five step buttons do not show on this page.
- "Copy my log" is gone from here. It is in Settings.
- Keep the line "Progress stays in this browser only. Notes you upload are read by Google’s AI; RememberEd keeps no copy." at the end of the right page for own notes.

For the student’s own notes, the right page lists the topics. Each one has a tick and its own calendar tag:

![Journal, own notes](pictures/7-journal-notes.png)

**Calendar.** The big bar at the top of the right page shows the next review date.

| Situation | Bar and tag |
|---|---|
| Not finished yet | "Your review dates start when you finish", tag "No date" |
| Date in the future | Green, "Next review: 29 December", "In 3 days" |
| Due | Red, "Next review: today" |
| All reviews done, or the exam is before the next date | "No more reviews" |

- Work out the dates from what is already there: `daysOf`, `doneAt` or `first`, `revsOf`, `S.exam`, `dueNow`. Do not save dates a second time. For a set of notes, use the earliest date of its topics.
- A simulated review stays marked "(simulated)".
- "Change dates" opens My review dates for this row. "Back" returns to this row.

Phone: two columns, and each one scrolls by itself. The main button stays at the bottom right.

![Journal on a phone](pictures/9-phone-journal.png)

**Done when:** the dates in the journal are the same as in My review dates, also after a date or the exam is moved, and it works with 0, 1 and 12 sets of notes.

---

## Part 5: Music and sound effects (later)

Do this only when parts 1 to 4 are finished and online.

**A person chooses the sounds first.** Claude Code must stop and ask for them:

- [ ] One calm background song that can repeat (about 1 to 2 minutes, under 1.5 MB)
- [ ] A click
- [ ] A soft "right" sound
- [ ] A soft "not yet" sound, not a scary one
- [ ] A sound for a new stamp or a repaired roof
- [ ] For each sound: the web page it came from, who made it, and the licence. Copy this into Credits

Places to look: [Kenney](https://kenney.nl/assets/interface-sounds) for clicks, [Pixabay](https://pixabay.com/music/) for music. Read the licence on the page of each sound. Do not use songs from YouTube, Spotify or TikTok.

Then:

- Put the files in `art/sound/`. Add the Sound group to Settings: Music on or off, Sound effects on or off, Volume.
- Music is off until the student turns it on. Browsers block sound before the first click, so start it only after one.
- Stop the music when the tab is hidden. Load the files only when they are needed.
- The game must be complete without sound. No voices: voice is not part of this project.

---

## Test before you say a part is done

```
python tests/test_flow.py
python tests/test_pages.py
node --test tests/*.test.mjs
```

Many tests click `#start`, `#plants` or `#reset` on the map. After Parts 1 and 3 they must open Settings or My notes first. Report the real output. Then play once by hand on http://localhost:3000: map, My notes, Data Wrangling, Exit, go on again, journal.
