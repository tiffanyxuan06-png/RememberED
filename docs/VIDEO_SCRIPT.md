# Demo video script

Length: 2 minutes 45 seconds. Voice: 325 words. Use the live game: https://remembered-chi.vercel.app

Buttons to click are in **bold**. Text to type is in `grey boxes`. Paste the long answer so that nobody waits for typing.

## Script

| Time | On screen | Click or type | Voice |
|---|---|---|---|
| 0:00-0:18 | Home page. Bob and her broken house. | Nothing. Keep the mouse still. | You read your notes, and every line looks familiar. Then the exam asks you to explain the idea, and you get stuck. Many students find this gap too late. RememberEd helps you look for it while you are still studying. |
| 0:18-0:32 | Island map, then the basics check. | **Go to the islands**. The **Data Wrangling** island. **One student**. **student_id**. **Continue**. | This is Bob. She knows nothing, so you have to teach her. In our first case, a student called Mei has vanished from a class report. First, a quick basics check. |
| 0:32-0:40 | "Guess first" page. | Type `Someone deleted her row.` Then **Lock my guess**. | Next, we guess. Maybe someone deleted her row? A wrong guess costs nothing. |
| 0:40-0:56 | Clues. The tables and the line of code light up. | **Was Mei's row deleted by hand?** **Did Mei submit the assignment?** **What line of code made the report?** Then **I know what happened**. **The merge only kept students that appear in both tables.** **Continue**. | We can ask three questions. Nobody deleted her. But Mei never submitted, so she is in only one table. The merge kept only students who are in both. |
| 0:56-1:04 | The short explanation and the 1 to 5 rating. | **4**. **Close the book and teach Bob**. | We read a short explanation and rate how well we could explain it. We say four out of five. |
| 1:04-1:18 | Teach Bob, with the notes closed. | Paste the Mei answer (below). **Tell Bob**. | Now the notes are closed, and we teach Bob in our own words. An AI chat explains things to you. Here, you do the explaining. |
| 1:18-1:36 | Bob runs the wrong rule. Seven rows, some of them red. Stay on the red rows for 4 seconds. | **name**. **left**. **Bob, try it**. | Then we give her a rule, and she runs it as real code. Let's match on names. Mei is back, but look at the red rows. Two students are called Ali, and they got each other's scores. |
| 1:36-1:47 | The table changes to five rows. Mei is green. | **Change the rule**. **student_id**. **Bob, try it**. | So we change the rule and match on the student ID. Now the table has five students, and no mix-ups. |
| 1:47-1:55 | "Bob says it back". | **NaN means that Mei scored zero.** Then **Try a new situation**. | Bob makes one mistake on purpose. A missing score is not zero, so we correct her. |
| 1:55-2:05 | The library. Bob puts the books on the shelf. | **right**. **Bob, try it**. | Can we use the idea somewhere new? This library wants every book, even the ones nobody borrowed. |
| 2:05-2:17 | My Journal: two stamps, the rating and Bob's repaired roof. | **Open my journal**. | My Journal shows evidence, not a score. We said four out of five, but teaching Bob took two tries. And her roof is fixed. |
| 2:17-2:23 | Plants: the cool shed and the heated shed. | **Island Map**. The **Plants** island. | The second case is Plants. Why did a heater make these crops lighter? |
| 2:23-2:35 | Sample notes with the yellow "Sample file" label, then the three ways to study. | **Island Map**. The **My notes** island. **Statistics week 3**. **Mean, median and mode**. **Continue**. | You can also upload your own notes. This is only a sample file. There are three ways to study, and Bob shows the page each question came from. |
| 2:35-2:45 | Home page. Add the link as large text. | Click **RememberEd** at the top left. | Testing with students is our next step. You can play it now at remembered-chi.vercel.app. |

## Exact answers

| Step | Answer | What Bob does |
|---|---|---|
| Guess | `Someone deleted her row.` | Nothing. Any guess is accepted. |
| Mei answer | `The default merge only keeps students found in both tables, so Mei was dropped. Keep every student, and match on the student ID.` | Hears all three key points. She shows this after the right rule. |
| Wrong rule | `name` and `left` | "Mei is here, but I got 7 rows and the two Alis got each other's scores. Is name really unique?" |
| Right rule | `student_id` and `left` | Shows five rows, then says one thing wrong on purpose. |
| Bob's mistake | "NaN means that Mei scored zero." | "Oh, right! Now I have the whole thing. Thank you." |
| Library | `right` | "Every book is listed, and no unknown ones." |

If you choose a wrong answer in the library, the two tables swap places and the answer becomes `left`. Start that part again if this happens.

## Before you record

- [ ] Turn on Do Not Disturb. Close email, chat and all other tabs.
- [ ] Open a **new Guest window** in Chrome. It has no old progress, bookmarks, account picture or saved names.
- [ ] Set the screen to 1920 x 1080 and the zoom to 100%. Press F11 for full screen. A 1280 x 800 window also works.
- [ ] Open https://remembered-chi.vercel.app
- [ ] Press F12, open **Console**, type the line below and press Enter. It loads pandas, which can take 20 seconds or more. Wait until you see `real: true`. If you see `real: false`, check the internet and try again.
  ```
  await merge("students","submissions","student_id","left")
  ```
- [ ] Close the F12 panel. Click **Go to the islands**, then the **Upload my notes** island. On the left, below the file button, click **Try a sample file**. It adds the labelled sample file "Statistics week 3" and uploads nothing. Do not tick the boxes. Leave the button that says **Tick the box first** alone.
- [ ] Click **RememberEd** at the top left. **Do not refresh the page after this**, or pandas has to load again.
- [ ] Copy the Mei answer, so you can paste it.
- [ ] Practise once with the voice. Then open **Island Map**, press **Reset my progress**, then **Reset everything**, and click **RememberEd**. Do the same before every new take. The sample file stays.

## While you record

- Do not choose a file or click **Add new notes**. A real upload goes to Google.
- Move the mouse slowly, and wait one second after each result.
- Under Bob's table it must say "Run with real pandas in your browser." If it says "JavaScript imitation", stop and prepare again.

## Before you upload the video

- [ ] It is between 2 and 3 minutes long, and the voice is clear.
- [ ] No name, email, private tab or notification can be seen.
- [ ] The link at the end is easy to read.
- [ ] Check the video rules on https://constructed-2026.devpost.com/
