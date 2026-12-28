# PRD: RememberEd (Turtle Island): Can you explain it to Bob?

## Product and problem

RememberEd is a learning game for university and college students aged 18 and over: they work backwards to find the cause of a case, then teach it to Bob, a turtle classmate. **Main feature: students upload their own notes and teach them to Bob**, so the game works for the course they are really taking. Two demo subjects, Data Wrangling and Plants, let anyone try it without a file. In the prototype, both demo subjects and uploading your own notes are built. A student starts with a nickname and an empty house; **Open the demo** shows the same game with sample notes and the two demo subjects inside. Target competition: ConstructEd 2026.

**Problem statement:** Students often cannot tell the difference between recognizing course material and being able to recall, explain, and apply it on their own. They find out only when they have to apply it, and when stuck they do not know where they went wrong.

**Problems to solve** (still hypotheses, to be checked through interviews):

- Students think they understood after a lecture, but cannot do it on a different dataset.
- They copy pandas code but cannot say why the data should be cleaned that way.
- AI assistants hand over the answer, so students skip the thinking.

**Primary users:** university and college students aged 18 and over who can follow a lecture but cannot explain or use what they heard. The first testers are students taking data courses.

**Also suitable for:** adult self-learners (18 and over). The same flow (guess, read the explanation, teach Bob, change the situation) works for any topic with clear concepts to check. This group has not been tested, and the competition version adds no features just for them.

**Why 18 and over:** the upload feature uses Google Gemini’s free API, and [Google’s terms](https://ai.google.dev/gemini-api/terms) do not allow it in apps aimed at, or likely to be used by, people under 18.

**Research background (US):** grades have not moved with ability.

- At UC San Diego, the share of new students needing remedial secondary-school maths rose from 0.5% in 2020 to 11.8% in 2025. The [university report](https://senate.ucsd.edu/media/740347/sawg-report-on-admissions-review-docs.pdf) discusses pandemic learning loss, dropping standardised tests, grade inflation and enrolment growth. This is one university.
- University grading is getting higher: the share of A grades at Harvard College rose from 24% in 2005 to 60.2% in 2025 ([citing the college’s report](https://whatisagoodgpa.com/grade-inflation)). One college does not represent the US.
- Signs of AI doing the work: a [preprint](https://arxiv.org/pdf/2605.21629) found that after ChatGPT was released, the time university students spent on maths questions that AI can easily answer fell by about 27% in total. Not yet peer reviewed.

**Why readiness is falling while GPA holds, and our response**

| Cause | Evidence | Our response |
|---|---|---|
| More lenient grading | After North Carolina relaxed its grading scale, average GPA rose 0.27 while exam scores stayed flat ([study summary](https://fordhaminstitute.org/national/commentary/grading-standards-and-student-effort-short-run-versus-long-run-effects)) | Understanding record card |
| No zeros, minimum grades | Students know they can pass with missing work ([report](https://www.chalkbeat.org/2026/09/21/worried-about-grade-inflation-this-state-ended-no-zeros-grading/)) | Unlimited retries, but you pass only with evidence of understanding |
| AI doing the work | See the preprint above | Teach Bob with the notes closed |
| Gaps in foundations | See the UC San Diego report above | Short prerequisite check |
| Pandemic, long absence | Absence is likely one factor in falling scores ([Urban Institute](https://www.urban.org/urban-wire/new-math-and-reading-data-illustrate-state-postpandemic-high-school-achievement-and)) | Outside what this product solves |

## Core gameplay

**The logic in one line:** cannot tell “looks familiar” from “can use it” → guess, investigate, then read → teach Bob from memory → verify in a new situation → keep the evidence → test again when due.

| Stage | What the student does | Problem it targets | Evidence left |
|---|---|---|---|
| 1 Before class | Prerequisite check, guess | Gaps in foundations | First guess |
| 2 Mystery case | Find clues, find the cause, read | Copying code without knowing why | Diagnosis |
| 3 Teach Bob | Self-rate, explain with notes closed | AI doing the work, feeling they understand | Can explain |
| 4 New situation | Do it alone on new data | Fails on a different dataset | Can apply |
| 5 Record and review | See the record card, teach again when due | Lenient grades, forgetting | Still remembers |
| 6 After class | See your own mix-ups and practise one | Students do not know where they went wrong | Own wrong answers, private to the student |

The mystery creates suspense, teaching Bob forces a clear explanation, and running the rule exposes what was explained wrongly. A Help button at the top right explains the page. “Show me around” is a guided tour of the map with four stops, and it starts only when the student asks for it. “How to play” has five short pages. Both are in Help on the map and in Settings, under About.

**One path (27 December):** at every moment there is one clear next step, and it leads to teaching Bob. The map has one main button, Continue, with what it opens written on it. A topic from the student’s own notes has a fixed order: warm-up, Teach Bob, new situation.

**Designed but not yet in the prototype** (everything below on these is a proposal): Bob’s follow-up questions. Built since 25 December: the Plants case, Bob’s mistake on purpose, review after 1/3/7/14 days with dates the student can move, uploading your own notes, the Help button, three-level hints, Bob’s story at the start, a nickname for each player, a demo that is kept apart, things for Bob’s room, sound, optional accounts with email and password, and the My mix-ups page (it replaced the sample stuck-points page).

The sections below follow the order of the flow. The current prototype implements only part of it (see MVP scope).

### Main feature: upload your own notes

**Why it matters:** students can use the game for their own course, not only for the cases we wrote.

1. **See the limits first:** up to 20 MB, PDF, JPG or PNG, no password. One chapter or one week works best.
2. **Name the notes:** the file name is filled in, and the student can change it. If two sets have the same name, the second one gets a number. The name shows on the island map and in the review dates. The student can also choose the island’s look: Desk (the default), Forest, Beach, Snow, Night sky or Science lab. It can be changed at any time and has no effect on learning or progress.
3. **Check the pages:** if Bob cannot read a page, she asks for a clearer one, reads it, and puts it in place of the old one. The student can also go on without it. She never guesses or invents a page number. If the page is refreshed while Bob is reading, the browser asks first, and then the student has to choose the file again.
4. **Pick a topic:** Bob lists the topics she found in a suggested order, up to 8. The next one is already chosen, and the three steps are shown beside it. The student can pick any other topic.
5. **Warm-up, then Teach Bob, with the notes closed.** The warm-up can be skipped:
   - **Warm-up with cards (Recall):** use flashcards (the default) or type the answer. With flashcards, the student thinks of the answer, then turns the card over: a short answer, the page number and the words from the page. The card can be turned back and over again. With typing, they write what they remember, then open the page. Both ways, they say how much they remembered. “Not yet” brings the question back once at the end. A topic has about 8 to 10 cards, fewer for short notes.
   - **My own cards (optional, in the warm-up):** the student writes a question and an answer, page number optional, up to 20 cards for each topic. These cards are mixed with Bob’s, one of each in turn, in flashcards and in typing. A card without an answer waits in a “No answer yet” list and is not counted. Any card can be changed or deleted after it is turned over. Bob does not check these cards and says so; after a change, the old quote is not shown as proof. No AI is used.
   - **My Mind Map (optional, a yellow tab beside “Topics”; closed on 27 December, open again since 28 December):** one map for each set of notes. It starts with the notes’ name and the topic names only. The student adds branches in their own words, and can edit, delete, undo, and drag on a computer. “Ask for Bob’s suggestion” offers Bob’s saved Recall questions and answers for that topic, labelled “Bob” with the page number; it never shows Teach Bob answers. “Hide my branches” turns branches into “?” for practice. “Save as PDF” prints the map on one A4 page. No new AI request is made, and the map does not repair the roof.
   - **Ask Bob (optional, on the page with the topics):** one question at a time, at most 200 letters, 5 for each topic. It is not an AI tutor chat box. Gemini looks only in this topic’s pages. Bob gives one of three replies: a short answer with the page and the exact quote; a small hint, if it is one of her own questions (only the page for the new situation); or “I can’t find this in this topic”. After an answer the student can make a card, and the answer box is empty. Sample notes have one ready question with a ready answer, and send nothing. Tested with fake replies, and on 28 December with two questions to the real Gemini.
   - **Memory palace (finished, but closed since 27 December: no button opens it, so that the path stays short):** each set of notes has a door in Bob’s hall, and so does each demo, and each topic has a room (bedroom, kitchen, living room, garden, then again in new colours). The student puts up to 5 cards on Bob’s things and writes a strange little story for each. On the walk the answer is hidden: the student remembers, looks, and says “I remembered” or “Not yet”. No AI, no judging, and it does not repair the roof.
   - **Put in order:** if a topic has steps, this is its warm-up: put the steps from the notes in the right order. If it has no steps, Bob does not make any up, and the warm-up is the cards.
   - **Teach Bob:** Bob asks questions, each with the page it came from. Then the page opens beside the student’s own words, and the student can correct what Bob heard.
   - **Results and Look back:** after the warm-up, one list shows how each question went, and the hard cards can be tried again. A finished topic has “Look back”, with the student’s own words and the answers.
6. **Use it somewhere new:** the last question in Teach Bob is always a **new situation** that is not in the notes. For example, if the notes say why plants need light: “A plant is moved into a dark cupboard for two weeks. What happens to it, and why?”

The warm-up is practice. In Teach Bob, the normal questions show “can explain” and the new situation shows “can apply”. With both, Bob’s roof is repaired and she gets something new for her room, as in the demo subjects.

**Status:** built. On 28 December, typed PDF notes were tested on the live site with the real Gemini: topics and page numbers were right. One person outside the team also uploaded a handwritten photo, and it worked smoothly. Google Gemini’s free API reads the file through `/api/notes`; answers are then checked in the browser by keyword, without AI. On 27 December the way from the page to the server and back was tested on a computer with a stand-in for Google (`tests/test_live.py`). It needs a Vercel project with a Gemini key, so it does not work on GitHub Pages. The handwritten photo is the only recorded test of this part by a person outside the team, and nobody has checked the questions it writes for other subjects.

### 1 Before class

**Prerequisite check** (for gaps in foundations): 2 questions before the case, such as what one row stands for and which column to match on. The explanation shows as soon as an answer is chosen.

**Guess before class:** about 3 minutes to see the puzzle and guess the cause before the lecture. Wrong guesses cost nothing, and students go into class with a question. The case is reused as is. This rests on a [summary of try-first research](https://www.weforum.org/stories/2021/09/students-who-productively-fail-learn-more/), but a poor design may not work, so we need to test it ourselves.

### 2 Mystery case

**When stuck:** three levels of hints: point to a clue, give an analogy, give half the answer. Using hints does not stop a student from passing.

### 3 Teach Bob

**One character:** Bob is the only one. Bob is female (she, her). She is the study partner: she asks why, points out missing steps, gives hints and sometimes says something wrong on purpose for the student to correct. There is no separate AI tutor chat box: Ask Bob takes one question at a time, keeps no conversation and answers only from the student’s own pages.

**How students answer:** the guess is typed; clues and diagnosis are multiple choice. Teaching Bob has two parts: type an explanation in your own words, then pick the merge rule with buttons (which column to match, which rows to keep), and Bob carries it out.

**Confidence check** (for feeling they understand): before teaching, students rate 1–5 how well they can explain it; after the new-situation task, the rating is shown beside what actually happened.

**Notes closed** (for AI doing the work): the source is hidden while teaching. The system only points out which key point is missing; it does not write it or give full answers.

**Feedback:** the merge result and Bob’s reaction; the explanation is checked for three key points by keyword (good wording may be missed). A wrong rule comes with a link to the official pandas documentation. No total score.

### 4 New situation

Passing depends on solving a changed situation alone, not on whether Bob was “persuaded”.

### 5 Record and review

**Understanding record card:** no score per concept, only whether three pieces of evidence are there: **can explain** (taught Bob with notes closed), **can apply** (new-situation task), **still remembers** (teach again 3 days later). The competition version shows the third with a labelled simulated date. This is a design proposal; its effect has not been tested.

**Bob’s home:** a damaged house is a reminder. It is broken until there is evidence for “can explain” and “can apply”, then repaired. Any island can repair it, including the student’s own notes; cracks return when the 3-day review is due. Wrong guesses, retries and days away cost nothing extra, and it can be repaired at any time. When Bob forgets, a roof plate slips and her things get dusty.

**Bob’s room:** it starts empty. Each topic that is taught and used somewhere new gives her one thing: a bed, a sofa, a bookshelf, a window, a clock. There is no shop and there are no points: the only way to get a thing is to teach.

**Bob’s story:** before the first visit to the map, two short pages show why the roof is broken: each plate is something Bob knew, and then she forgot. A third page says how the student helps. It can be skipped.

**Review schedule:** a hard topic is reviewed the next day, then after 3, 7 and 14 days once familiar. A calendar shows the month with real dates. Students pick their own exam day, up to a year ahead, and can move each review to another day. No review is scheduled after the exam.

**Memory by place:** each topic sits at the same spot on the island. This is an interface choice, not evidence of learning.

### 6 After class: my mix-ups

**My mix-ups page:** each wrong answer leaves a mark next to the idea it belongs to, for example “left or right”. The student picks one, thinks about a short question, and goes straight to the step that practises it. It is a part of My journal, a book with three tabs: My journey (one page for each set of notes or demo), My mix-ups and Review dates. The marks are private to the student. Nothing is shared with a class, and the game has no class page. With an account, they are saved online with the rest of the progress, and only that student can open them.

### Nickname, demo and account

- **Start:** the student types a nickname. There is no password and no email. Progress stays in this browser, one place for each nickname. Anyone on the same browser who types the same nickname opens that progress; the page says so.
- **Open the demo:** the same places, with three sets of sample notes and both mysteries inside, each at another point. It keeps its steps until somebody plays with a nickname or logs in; then it starts fresh. It never touches a player’s progress. The sample notes are labelled, and they send nothing to Google. Since 28 December students can also upload their own file inside the demo, with the same tick box as everywhere else. That file does go to Google, and the notes go away when the demo starts fresh; the upload page says so.
- **Account (optional, built on 28 December):** email and password. Progress, cards, and the questions and quotes from the notes are saved online (Supabase), so the student can go on from another computer. The uploaded file and its pictures are not. A forgotten password can’t be reset yet.

### Throughout

**The selling point is the whole process:** recall → correct (with a source link) → change the situation → test again days later. Teaching others is only one step, and research on it is mixed ([review](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2022.842668/full)).

## MVP scope and levels

**Competition scope (updated 2026-12-25):** uploading your own notes is a main feature, together with one complete case about Mei. Both are built. The plant case is the second demo subject, also built; its science still needs a check by someone who knows the subject. The prototype (`index.html`) has: the full Mei flow, Bob merging data by the chosen rule, the understanding record card, the My mix-ups page, and note upload with a fixed path for each topic. On 27 December the flow was made shorter (“One path”). An AI model only reads uploaded notes; explanations are checked by keyword.

|  | Mei case |
|---|---|
| Subject | Data Wrangling (pandas) |
| Puzzle | After the class list is merged with scores, Mei disappears from the report |
| Clues | Two tables (5 students on the list, two of them called Ali; the score table has an unknown ID S99); ask at most 3 of 6 questions |
| To explain | The default inner join keeps only IDs found in both tables; with the list on the left, use a left join matched on student_id |
| Check | Bob runs the merge with the student’s rule and the result shows at once |
| New situation | Library: list every book, including never-borrowed ones, with no unknown books |

Trap: two students are both called Ali, so merging on name mixes their scores. Course reference: [pandas DataFrame.merge documentation](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html).

| Feature | Priority |
|---|---|
| Upload several sets of notes (PDF, JPG or PNG), each with its own name, island and island look; the island map slides sideways when there are more; follow a suggested order, warm up, teach Bob, get questions with page numbers; ask for another page if unreadable, never invent page numbers (built) | Must |
| Map, one complete Mei case, teaching Bob, key-point feedback, guess before class, prerequisite check, confidence check, my mix-ups page (own wrong answers), understanding record card | Must |
| Case 1 verified by running pandas in the browser | Must |
| Bob’s home: one item damaged and repaired | Must |
| Pre-test, post-test and learning records | Must |
| Help on every page, with a full tutorial; review dates in a calendar; music, study sounds and button sounds with a mute button (one song, Wind and Library play first, and students can change them) (built) | Should |
| More ways to study your own notes: Investigation and Problem Solving modes; choosing how to guess (multiple choice, typing or arranging blocks); Exam Mode with practice questions and mistake analysis | Later |
| Optional accounts with email and password, progress on several computers (built) | Should |
| Password reset, library, dashboard, smart notebook, outside research, progress report, class and lecturer view of stuck points | Later |
| Multiplayer, leaderboard, shop, phone app | Will not do |

The clues and answers for the Mei case are written in advance, so the demo does not depend on AI making questions live. Someone who knows the subject still has to check them before submission (not done yet).

**Demo order:** Open the demo → Bob’s story → prerequisite check → one wrong guess → find clues → give Bob a wrong rule and see the result → correct it → new-situation task → Bob’s roof is fixed → My journal.

## Technical approach and DeepTutor

**Current prototype (built):** a single HTML page with JavaScript, plus two small server functions that use Google Gemini: `/api/notes` reads uploaded notes, and `/api/notes-ask` answers one question about them. pandas runs in the browser through Pyodide; if it fails to load, a clearly labelled JavaScript imitation of the merge is used. Progress is stored in the local browser, and also in Supabase if the student makes an account.

**Everything below about DeepTutor, another backend and models is a future plan and has not been built.** DeepTutor is licensed under Apache-2.0 and is a candidate backend for the material library.

[DeepTutor](https://github.com/HKUDS/DeepTutor) offers a knowledge base, Mastery Path, quizzes, a CLI and a Python SDK, but its project page describes no ready-made “student teaches the AI” mode. When slide upload is built, first try the SDK for content with sources; if that fails, use a light retriever of our own.

| Layer | Choice | Cost |
|---|---|---|
| Front end | React + Vite, islands in SVG | Open source |
| Code check | Pyodide, pandas in the browser | Open source, no server |
| Backend | Supabase (already used for accounts, see BACKEND_SCHEMA.md) | Free tier |
| Retrieval | DeepTutor, or our own | Open source |
| Model (local) | [Ollama](https://ollama.com), for chat and embeddings | No API fee, needs a capable computer |
| Model (cloud) | Gemini API [free tier](https://ai.google.dev/gemini-api/docs/pricing) | Limited quota; not open source |

Open-source code does not mean a free model. Content sent to the Gemini free tier is used to improve Google products, so lecturers’ slides and personal information should not be sent directly.

**Data flow (current prototype):** the student types an explanation and picks a rule → code runs the merge → result and keywords are checked → Bob responds → record card and house update.

**Data flow (future):** material → split and retrieve → knowledge points → student explains → model turns the explanation into a rule → student confirms → run and judge.

**Bob does not use knowledge of her own:** in the current prototype she only carries out the rule the student picked.

**Non-code subjects (future):** check against a fixed list of key points plus a new situation; less reliable than running code.

## Evaluation, risks and next steps

Small controlled tests to answer: does teaching the turtle lead to better understanding than asking an AI directly? Everything below is a plan, and these tests are not done yet. On 28 December four people outside the team gave feedback, three students and one graduate, without a test before playing: see “Evaluation” in `docs/WRITEUP.md`.

**Competition evaluation (27 December, what is feasible):** about 5 university students; 2 pre-test questions → use the prototype → 2 post-test questions in a changed situation; record the gap between self-rating and performance, the step where they got stuck, and their own words. A small sample with no control group shows only usability and early signs. The two-group study below is the next step.

- Recruit 10–16 university students and split them at random: RememberEd or ordinary AI chat. Both see the same material; test only the join concept in the Mei case at first.
- Both groups take the same pre-test and study for the same time.
- Immediate post-test in a new situation, then again 3 days later; the marker does not know the groups.
- Record score gain, ability to give reasons, hints used, drop-out rate and felt frustration.

Three things to watch: correct answers in a new situation, ability to give the reason, and recall after 3 days. The sample is small, so we can only report trends, not significant effects. Participants give informed consent and records are anonymous.

| Risk | Response |
|---|---|
| The turtle or host says something wrong | Preset levels use fixed answers checked by code |
| The student understands nothing and cannot teach | Guided reading and three levels of hints |
| Typing explanations is tiring | One short question per turn |
| Game art eats development time | Build the loop first; islands are static SVG |

**Fit with judging criteria:** problem clarity (30%) from the research background and 5-person test quotes; creativity (25%) from the record card and Bob following your rule; prototype (25%) from the playable Mei case; evaluation and planning (20%) from the pre/post test and the next controlled study.

**Next steps**

- Confirm deadline and format (29 December 13:45 Malaysia time; only the write-up is required)
- Clickable prototype of the Mei case
- 25 Dec: play it through twice, confirm real pandas runs, invite 5 classmates
- 26 Dec: first draft of the English write-up
- 27 Dec: 5-person test (pre/post, self-rating, quotes)
- 28 Dec: finalise, record video, submit on Devpost

## Appendix: learning science

“Teaching others” has research support, but it cannot be called the fastest or best way to learn. The common claim that people remember 90% of what they teach comes from the [learning pyramid](https://en.wikipedia.org/wiki/Learning_pyramid), whose numbers have no reliable research behind them.

Support: pupils studying for a [teachable agent](https://purl.stanford.edu/zm369yx3532) engaged more and learned more, with low achievers gaining most (Chase et al., 2009; fifth and eighth graders).

The limits come from a [review of non-interactive teaching](https://dspace.library.uu.nl/bitstream/handle/1874/423964/s10648_021_09643_4.pdf?sequence=1). It studied explaining without dialogue, so it applies only indirectly, and its conclusions are preliminary.

| Limit found | Design response |
|---|---|
| With little prior knowledge, no better than rereading | Learn before teaching: solve the case and read the explanation first |
| Mostly no effect on procedural content | Students explain only the “why”; procedures are practised by running code |
| Written explaining is weaker than spoken | Known limit: explanations are typed, so they are kept short, one question at a time |
| No difference on low-complexity content | Levels use only easily misunderstood concepts |

How we describe it: **learning by teaching, plus hands-on checking and immediate feedback**.

## Appendix: competitors and UI/UX references

Many products already let you teach an AI, so that alone is not original. This search found none that combines lateral-thinking puzzles, teaching a turtle and real code checking, which does not prove none exists.

| Product | What it does | Worth borrowing | How RememberEd differs |
|---|---|---|---|
| [Teach Stu](https://devpost.com/software/teach-stu) (LA Hacks 2026) | Upload material, teach a confused AI student | Material beside the chat; one progress bar; contradictions cost progress | Code results decide right and wrong, not only AI judgement |
| [Feynman Classroom](https://github.com/yanqing11/feynman-classroom) (Chinese open source, maths) | Explain to an AI pupil, an AI teacher scores | Separate questioner and assessor; report lists specific gaps | Several subjects, levels, runnable code |
| [ReExplain](https://www.producthunt.com/posts/reexplain) | Upload a PDF, pick a concept, explain it back | Short flow, explaining starts quickly | Story and suspense, not just chat |
| [Betty’s Brain](https://purl.stanford.edu/zm369yx3532) (research system) | Students teach an agent that reasons from what it was taught | The turtle can only use the rules you taught | University students, their own material |

**UI/UX principles** (drawn from the products above):

- Material or data table on the left, turtle chat on the right.
- The turtle asks one question at a time.
- Show what it has learned through its face and “notebook”, with few scores.
- Works on phone and computer; code levels are mainly for computer.

**Xiaohongshu references** (searched 2026-12-24; only covers viewed, except KnowBack):

| Post | What we saw | How we borrow it |
|---|---|---|
| AI study app built by one person in 3 weeks wins gold (KnowBack) | Explain-back scored by AI, spaced review, a squirrel companion; author reports a STEM2Connect gold award | Raising a character is appealing; Feynman scoring alone would clash |
| Uki lateral-thinking puzzle screen | Puzzle card on top, chat bubbles below, short replies such as “no” | Use this structure for the puzzle page |
| The Lantern Gate | 3D island scene, character with a task, very little text | Visual direction for the island map |
| Hackathon game UI praised by viewers (AI cooking) | Bright 3D farm home page with one big start button | One entry point on the home page |

Colour suggestion: sea blue, sand yellow, turtle green; rounded cards; keep chat and code areas clean, decoration only on the map page.
