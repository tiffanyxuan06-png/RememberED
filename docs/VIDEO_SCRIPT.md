# Demo video script

Length: 2 minutes 45 seconds. Voice: 337 words. Use the live game: https://remembered-chi.vercel.app

**Record only after yj has deployed “One path” (27 Dec).** The script follows the new flow: the first page must have a nickname box and **Open the demo**.

Buttons to click are in **bold**. Text to type is in `grey boxes`. Paste the long answer so that nobody waits for typing.

## Script

| Time | On screen | Click or type | Voice |
|---|---|---|---|
| 0:00-0:16 | First page. Bob and her broken house. | Nothing. Keep the mouse still. | You read your notes, and every line looks familiar. Then the exam asks you to explain the idea, and you get stuck. Many students find this gap too late. RememberEd helps you look for it while you are still studying. |
| 0:16-0:27 | Bob's story: two roof plates fall, it rains. Then the map. | **Open the demo**. **Next**. Wait until the plates have fallen. **Next**. **Go to the map**. | This is Bob. Every plate on her roof is something she knew. Then she forgot. To fix her roof, you have to teach her. |
| 0:27-0:36 | Basics check, two questions. | **Play Data Wrangling**. **One student**. **Next question**. **student_id**. **Continue**. | In our first case, a student called Mei has vanished from a class report. First, a quick basics check. |
| 0:36-0:42 | "Guess first" page. | Type `Someone deleted her row.` Then **Lock my guess**. | Next, we guess. Maybe someone deleted her row? A wrong guess costs nothing. |
| 0:42-0:56 | Clues. The tables and the line of code light up. | **Was Mei's row deleted by hand?** **Did Mei submit the assignment?** **What line of code made the report?** Then **I know what happened**. **The merge only kept students that appear in both tables.** **Continue**. | We can ask three questions. Nobody deleted her. But Mei never submitted, so she is in only one table. The merge kept only students who are in both. |
| 0:56-1:04 | The short explanation and the 1 to 5 rating. | **4**. **Close the book and teach Bob**. | We read a short explanation and rate how well we could explain it. We say four out of five. |
| 1:04-1:18 | Teach Bob, with the notes closed. | Paste the Mei answer (below). **Tell Bob**. | Now the notes are closed, and we teach Bob in our own words. An AI chat explains things to you. Here, you do the explaining. |
| 1:18-1:36 | Bob runs the wrong rule. Seven rows, some of them red. Stay on the red rows for 4 seconds. | **name**. **left**. **Bob, try it**. | Then we give her a rule, and she runs it as real code. Let's match on names. Mei is back, but look at the red rows. Two students are called Ali, and they got each other's scores. |
| 1:36-1:47 | The table changes to five rows. Mei is green. | **Change the rule**. **student_id**. **Bob, try it**. | So we change the rule and match on the student ID. Now the table has five students, and no mix-ups. |
| 1:47-1:55 | "Bob says it back". | **NaN means that Mei scored zero.** Then **Try a new situation**. | Bob makes one mistake on purpose. A missing score is not zero, so we correct her. |
| 1:55-2:03 | The library. Bob puts the books on the shelf. | **right**. **Bob, try it**. | Can we use the idea somewhere new? This library wants every book, even the ones nobody borrowed. |
| 2:03-2:11 | The two plates fly back, the rain stops, Bob jumps. | **See Bob's roof**. Wait 4 seconds. | We explained it, and we used it. So her roof is whole again. |
| 2:11-2:20 | My journal: the page of Data Wrangling with two stamps and the rating. | **See my journal**. **Data Wrangling**. | My journal shows evidence, not a score. We said four out of five, but teaching Bob took two tries. |
| 2:20-2:35 | My notes: the islands. Then the sample notes with their three steps, and one card. | **Exit**. **My notes**. The **Statistics week 3** island. **Start the warm-up**. | You can also upload your own notes. These are only samples. Each topic has one path: a short warm-up, teach Bob, then a new situation. Bob shows the page each answer came from. |
| 2:35-2:45 | First page. Add the link as large text. | Cut here, and show the first page again. | Testing with students is our next step. You can play it now at remembered-chi.vercel.app. |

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
- [ ] Close the F12 panel. **Do not refresh the page after this**, or pandas has to load again.
- [ ] Check that Mute is off only if you want the button sounds in the video. Music: choose none in **Settings**, so the voice stays clear.
- [ ] Copy the Mei answer, so you can paste it.
- [ ] Practise once with the voice. Before every new take: go to the map, click **Use my own notes** (it leaves the demo and opens the first page), then start again with **Open the demo**. The demo is fresh each time.

## While you record

- Do not upload a file. A real upload goes to Google.
- Move the mouse slowly, and wait one second after each result.
- Under Bob's table it must say "Run with real pandas in your browser." If it says "JavaScript imitation", stop and prepare again.

## Before you upload the video

- [ ] It is between 2 and 3 minutes long, and the voice is clear.
- [ ] No name, email, private tab or notification can be seen.
- [ ] The link at the end is easy to read.
- [ ] Check the video rules on https://constructed-2026.devpost.com/
