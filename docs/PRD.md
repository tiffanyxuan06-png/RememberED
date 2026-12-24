# PRD: RememberEd (Turtle Island): Can you explain it to Bob?

## Product and problem

RememberEd is a learning game designed first for university students and usable by other learners too: they work backwards to find the cause of a case, then teach it to Bob, a turtle classmate. The competition version covers only the Data Wrangling case about Mei; multiple subject islands and turning course slides into cases are long-term goals. Target competition: ConstructEd 2026.

**Problem statement:** Students often cannot tell the difference between recognizing course material and being able to recall, explain, and apply it on their own. They find out only when they have to apply it, and when stuck they do not know where they went wrong.

**Problems to solve** (still hypotheses, to be checked through interviews):

- Students think they understood after a lecture, but cannot do it on a different dataset.
- They copy pandas code but cannot say why the data should be cleaned that way.
- AI assistants hand over the answer, so students skip the thinking.

**Primary users:** university students who can follow a lecture but cannot explain or use what they heard. The first testers are students taking data courses.

**Also suitable for:** secondary school students and self-learners. The same flow (guess, read the explanation, teach Bob, change the situation) works for any topic with clear concepts to check. Neither group has been tested, and the competition version adds no features just for them.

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
| 6 After class | Mark the most confusing point | Lecturers and classmates cannot see where people are stuck | Anonymous summary |

The mystery creates suspense, teaching Bob forces a clear explanation, and running the rule exposes what was explained wrongly. A guide turtle walks new users through first.

**Designed but not yet in the prototype** (everything below on these is a proposal): guide turtle, Bob’s follow-up questions and deliberate mistakes, three-level hints, voice input, review after 1/3/7/14 days, fixed places on the island.

The sections below follow the order of the flow. The current prototype implements only part of it (see MVP scope).

### 1 Before class

**Prerequisite check** (for gaps in foundations): 2 questions before the case, such as what one row stands for and which column to match on. The explanation shows as soon as an answer is chosen.

**Guess before class:** about 3 minutes to see the puzzle and guess the cause before the lecture. Wrong guesses cost nothing, and students go into class with a question. The case is reused as is. This rests on a [summary of try-first research](https://www.weforum.org/stories/2021/09/students-who-productively-fail-learn-more/), but a poor design may not work, so we need to test it ourselves.

### 2 Mystery case

**When stuck:** three levels of hints: point to a clue, give an analogy, give half the answer. Using hints does not stop a student from passing.

### 3 Teach Bob

**Two turtles:** the guide turtle only teaches how to play. Bob is the study partner: he asks why, points out missing steps, gives hints and sometimes says something wrong on purpose for the student to correct. There is no separate AI tutor chat box.

**How students answer:** the guess is typed; clues and diagnosis are multiple choice. Teaching Bob has two parts: type an explanation in your own words, then pick the merge rule from drop-downs (which column to match, which rows to keep), and Bob carries it out.

**Confidence check** (for feeling they understand): before teaching, students rate 1–5 how well they can explain it; after the new-situation task, the rating is shown beside what actually happened.

**Notes closed** (for AI doing the work): the source is hidden while teaching. The system only points out which key point is missing; it does not write it or give full answers.

**Feedback:** the merge result and Bob’s reaction; the explanation is checked for three key points by keyword (good wording may be missed). A wrong rule comes with a link to the official pandas documentation. No total score.

### 4 New situation

Passing depends on solving a changed situation alone, not on whether Bob was “persuaded”.

### 5 Record and review

**Understanding record card:** no score per concept, only whether three pieces of evidence are there: **can explain** (taught Bob with notes closed), **can apply** (new-situation task), **still remembers** (teach again 3 days later). The competition version shows the third with a labelled simulated date. This is a design proposal; its effect has not been tested.

**Bob’s home:** a damaged house is a reminder. It is broken until there is evidence for “can explain” and “can apply”, then repaired; cracks return when the 3-day review is due. Wrong guesses, retries and days away cost nothing extra, and it can be repaired at any time.

**Review schedule:** a hard topic is reviewed the next day, then after 3, 7 and 14 days once familiar. Students can change dates and enter an exam date; no pre-exam review is scheduled after the exam.

**Memory by place:** each topic sits at the same spot on the island. This is an interface choice, not evidence of learning.

### 6 After class: where classmates get stuck

**Stuck-points page:** students mark what confuses them most; the system summarises it anonymously for the class, for example “many mix up the left and right tables”, with a direct link to practise that case and teach Bob. The competition version has no real classmate data, and the page says it is a sample.

### Throughout

**The selling point is the whole process:** recall → correct (with a source link) → change the situation → test again days later. Teaching others is only one step, and research on it is mixed ([review](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2022.842668/full)).

## MVP scope and levels

**Competition scope (narrowed 2026-12-24):** only one complete case, about Mei. The plant case and PDF upload are future plans. The prototype (`index.html`) (first version) already has: the full flow, Bob merging data by the chosen rule, the understanding record card and a sample stuck-points page. There is no AI model; explanations are checked by keyword.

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
| Map, one complete Mei case, teaching Bob, key-point feedback, guess before class, prerequisite check, confidence check, stuck-points page (sample data), understanding record card | Must |
| Case 1 verified by running pandas in the browser | Must |
| Bob’s home: one item damaged and repaired | Must |
| Pre-test, post-test and learning records | Must |
| Upload a PDF, pick a topic, produce questions with page numbers; ask for another page if unreadable, never invent page numbers (future plan, not this time) | Should |
| Guide turtle tutorial, voice explanations, review dates | Should |
| Login, library, dashboard, exam mode, smart notebook, outside research, progress report, lecturer view of stuck points | Later |
| Multiplayer, leaderboard, shop, phone app | Will not do |

The clues and answers for the Mei case are written in advance, so the demo does not depend on AI making questions live. Someone who knows the subject still has to check them before submission (not done yet).

**Demo order:** prerequisite check → one wrong guess → find clues → give Bob a wrong rule and see the result → correct it → new-situation task → understanding record card.

## Technical approach and DeepTutor

**Current prototype (built):** a single HTML page with JavaScript. pandas runs in the browser through Pyodide (online loading not yet tested); if it fails to load, a clearly labelled JavaScript imitation of the merge is used. Progress is stored only in the local browser. No backend, no AI model.

**Everything below about DeepTutor, a backend and models is a future plan and has not been built.** DeepTutor is licensed under Apache-2.0 and is a candidate backend for the material library.

[DeepTutor](https://github.com/HKUDS/DeepTutor) offers a knowledge base, Mastery Path, quizzes, a CLI and a Python SDK, but its project page describes no ready-made “student teaches the AI” mode. When slide upload is built, first try the SDK for content with sources; if that fails, use a light retriever of our own.

| Layer | Choice | Cost |
|---|---|---|
| Front end | React + Vite, islands in SVG | Open source |
| Code check | Pyodide, pandas in the browser | Open source, no server |
| Backend | Supabase (optional, see BACKEND_SCHEMA.md) | Free tier |
| Retrieval | DeepTutor, or our own | Open source |
| Model (local) | [Ollama](https://hkuds.github.io/DeepTutor/guide/pre-config.html), for chat and embeddings | No API fee, needs a capable computer |
| Model (cloud) | Gemini API [free tier](https://ai.google.dev/gemini-api/docs/pricing) | Limited quota; not open source |

Open-source code does not mean a free model. Content sent to the Gemini free tier is used to improve Google products, so lecturers’ slides and personal information should not be sent directly.

**Data flow (current prototype):** the student types an explanation and picks a rule → code runs the merge → result and keywords are checked → Bob responds → record card and house update.

**Data flow (future):** material → split and retrieve → knowledge points → student explains → model turns the explanation into a rule → student confirms → run and judge.

**Bob does not use knowledge of his own:** in the current prototype he only carries out the rule chosen in the drop-downs.

**Non-code subjects (future):** check against a fixed list of key points plus a new situation; less reliable than running code.

## Evaluation, risks and next steps

Small controlled tests to answer: does teaching the turtle lead to better understanding than asking an AI directly? Everything below is a plan; there are no results yet.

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
| Typing explanations is tiring | Voice input, one question per turn |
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

The limits come from a [review of non-interactive teaching](https://link.springer.com/article/10.1007/s10648-021-09643-4). It studied explaining without dialogue, so it applies only indirectly, and its conclusions are preliminary.

| Limit found | Design response |
|---|---|
| With little prior knowledge, no better than rereading | Learn before teaching: solve the case and read the explanation first |
| Mostly no effect on procedural content | Students explain only the “why”; procedures are practised by running code |
| Written explaining is weaker than spoken | Voice explanations, with text as the alternative |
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
