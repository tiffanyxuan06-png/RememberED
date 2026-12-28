# RememberEd: can you explain it to Bob?

RememberEd is a browser game for university students. You solve a small mystery, then teach the answer to Bob, a sea turtle who knows nothing. If Bob does not hear enough of the key ideas in your words, she asks you to say more. In the Mei case she also runs the rule you give her, so you see the result.

- Play it: https://remembered-chi.vercel.app (type any nickname or open the demo, no account needed; on a phone, turn it sideways)
- Code: https://github.com/tiffanyxuan06-png/RememberED

## The educational problem

A student reads the lecture notes and every line looks familiar. In the exam, or on a new dataset, they cannot explain the idea or use it. Recognising an idea and being able to use it feel the same while you study, so students find the gap late.

Research on college students describes parts of this problem:

- **Students often choose rereading.** In a survey of 177 college students, most reread their notes or textbook, and relatively few tested themselves. The authors say that reading the same text again often adds only a little learning. They also suggest that many students have "illusions of competence" while they study ([Karpicke, Butler and Roediger, 2009](https://pubmed.ncbi.nlm.nih.gov/19358016/)).
- **Feeling is a poor guide.** In a study of university physics classes, students in active classes learned more than students in lectures, but felt that they had learned less ([Deslauriers et al., 2019](https://pubmed.ncbi.nlm.nih.gov/31484770/)).
- **AI can hide the gap.** A preprint, not yet peer reviewed, followed learning data over ten years. After ChatGPT was released, the time college students spent on maths problems that AI can easily answer fell by about 27%. The odds of a correct answer on supervised memory checks fell by about 25% ([Rismanchian et al., 2026](https://arxiv.org/abs/2605.21629)).

Our two demo topics show what this looks like in class. A student can copy a line of pandas code that joins two tables and never notice that it removed a person from the report. A student can also remember that "warmth helps plants grow" and not see why a heater can make plants lighter in dim light.

RememberEd is for university and college students aged 18 and over who can follow a lecture but cannot yet explain or use what they heard. We want them to find the gap while they are still studying.

## Our inspiration

We are university students, and we wanted a study tool that is fun enough to come back to and that really helps us understand our courses. We often feel ready after reading our notes, then get stuck when we have to explain or use the idea. We combined ideas from the whole team, including a town where each building is a concept, into one game about teaching Bob.

One research idea also shaped the design. In Betty's Brain, school pupils teach a computer character that reasons from what it was taught. In a study of 8th-grade students, those who believed they were teaching the character spent more time on learning activities and learned more ([Chase et al., 2009](https://eric.ed.gov/?id=EJ855299)). Those students were much younger than ours, so this does not show that our game works.

## What we built

A student starts with a nickname and an empty house. Bob's story shows why her roof is broken: each plate was something she knew, and then she forgot. From then on, the map has one main button for the next step. **Open the demo** shows the same game with sample notes and two demo cases inside.

There are two demo cases. In **Data Wrangling**, Mei is on the class list but missing from the report. In **Plants**, the crops in a heated shed lose weight. Each case has the same steps:

1. **Guess.** Answer two basic questions, then guess the cause. A wrong guess costs nothing.
2. **Investigate.** Ask up to three of six questions, find the cause and read a short explanation. Then rate from 1 to 5 how well you could explain it.
3. **Teach Bob.** The explanation closes. You write why it happened in your own words and give Bob a rule. In the Mei case, Bob runs your rule as a pandas merge and shows the table. If you match on names, two students called Ali get each other's scores.
4. **Correct Bob.** Bob repeats the idea with one mistake on purpose, and you have to find it.
5. **Use it somewhere new.** Solve a different situation, such as a library list. If you get it wrong, the task changes before you try again.
6. **See your evidence.** My Journal shows "Can explain", "Can apply" and "Still remembers", with no score. It puts your 1 to 5 rating next to the number of tries you needed.

Bob's broken roof is repaired when you have explained the idea and used it somewhere new, and she gets one new thing for her empty room. There are no points and no shop: the only way to get it is to teach. Review dates follow after 3, 7 and 14 days, with an extra review after 1 day if the topic was hard. Students see them in a calendar, where they can move them and mark their exam day. Hints have three levels. A part of the journal called My mix-ups collects your own wrong answers so you can practise them.

**Your own notes.** Students can also upload a PDF or photos of their notes. The game is built to turn them into topics with page numbers. Each topic has one path: a short warm-up with cards (or putting steps in order, when the notes contain steps), then teaching Bob, then a new situation. The demo has labelled sample notes, so anyone can see these pages without uploading anything. Students can also add their own file there. On 28 December we tried it with a typed PDF and the real AI service, and the topics and page numbers were right. One person also uploaded a photo of handwritten notes, and it worked.

## What is original

Teaching a computer character is not a new idea. Our contribution is how we combine it with other steps:

- **Your rule has consequences.** In the Mei case, your rule runs as real code, and you see who disappears or gets the wrong score.
- **Explaining once is not enough.** You also have to correct Bob and solve a situation you have not seen.
- **You compare feeling with evidence.** The rating you gave before teaching stays beside what you did afterwards.
- **The story supports the learning.** You start with a question to solve, and Bob's roof shows what you have proved and what is due for review.

## How we made it

The game is one HTML page with plain JavaScript and no build step. Real pandas runs inside the browser through Pyodide. If it cannot load, the game uses a JavaScript imitation and says so. With a nickname, progress stays in the student's browser and there is no password. A student can also create an account with an email and a password. Then Supabase, an online database, keeps their progress, cards, and the questions and quotes from their notes, so they can go on from another computer. The uploaded file and its page pictures are not saved there. A forgotten password can't be reset yet.

Only the notes upload and Ask Bob use AI. A small server function sends the pages to Google Gemini and asks for topics and questions. Our code then checks the reply. On pages with readable text, it rejects questions whose supporting words are not on the page. Photos have no text to compare, so the student is asked to check what Bob read. After that, studying needs no AI. Ask Bob is optional: the student asks one question about a topic, and Google Gemini looks for the answer in those pages. Our code shows an answer only if its quote is really on the page. The two demo cases never use it.

One extra page is a mind map: students build one map of all their topics in their own words, hide the branches to test themselves, and save it as a PDF. It is optional, so the path stays clear. Another page, a memory palace, is in the code but closed in this version. The mind map uses [Mind Elixir](https://github.com/SSShooter/mind-elixir-core), an open-source library by DjZhou (MIT License).

**AI tools we used to build it.** We used Claude Code, an AI coding assistant, to help write and test code, to write project documents and to draft this write-up. We also used Claude chat to plan the work, check results and write some of our prompts. We used ChatGPT to make images and help with the design, and Claude to improve the design. Our prompts are in the public repository.

## Challenges

**Judging a free explanation is hard.** Bob looks for key words, so she can be wrong. In our last check, she misjudged 8 of 20 **AI-written sample answers, not real students**. She refused five good answers and accepted three wrong ones. One good answer said that the merge "throws away people who are not in both", and Bob missed it.

Bob therefore tells students that she can miss good wording. If the rule is right but she misses the words twice, the student can press "I explained it, continue". The right words alone are not enough either: the student must also give the right rule, find Bob's mistake and solve the new situation.

**Fitting it on a phone.** The board, the task and Bob have to share a small screen. We designed the phone version to be held sideways. We tested it at phone sizes on a computer. On 28 December, one team member also played one mystery to the end on an iPhone. One person played one topic to the end on an Android phone, where the page looked very flat.

## Evaluation: what we know and what we do not

**Four people outside our team gave feedback on 28 December: three students and one graduate.** This is too few to show that the game improves learning.

**Students A and B** played the Mei case and answered our questions. AI helped us to write up their answers.

| | Student A | Student B |
|---|---|---|
| Studies | Artificial Intelligence, new to pandas | Computer Science, knows some Python |
| Device | Windows laptop, Chrome | MacBook Air, Safari |
| Time to finish | 18 minutes | 11 minutes |
| What was not clear | Why Mei disappeared, and inner and left merge | Which three questions were most useful |
| Bob understood | After some tries | The first time |
| Ease | 3 of 5 | 4 of 5 |
| Afterwards, explained why Mei was missing | Correctly | Correctly |
| Would like | More simple examples before teaching Bob | A short explanation after each activity |

Both would use it for their own notes, and neither saw anything broken. There was no test before playing, so we do not know what they could already explain.

**Persons C and D** tried the game and wrote freely, so we have no times or scores from them.

- **Person C, a new business graduate with little coding knowledge, on a phone.** Liked the design, teaching Bob and fixing her house. Was confused at first, but the hints and steps helped. Would like larger text and tables on phones, an upright phone mode, business topics, and more flexible understanding of answers in their own words. "It makes studying feel more like playing a game instead of just memorising notes or answering questions."
- **Person D, a Year 2 AI student.** Liked learning by teaching Bob, the art, and the house as a reward. Would like difficulty levels, better understanding of different explanations, a way to see which part they are still weak at, and a less crowded phone page. "its not just another ai chatbot or quiz website"

**What C and D both said:** Bob should understand more ways to explain the same idea, and the phone pages need work. The first point fits our own check, where Bob misjudged 8 of 20 AI-written sample answers.

**Our own tests, by one team member on 28 December:**

- **iPhone 14 Pro Max, Safari, held sideways:** one mystery played to the end. Real pandas and the mind map worked. We saw two problems: signs in Bob's house covered each other, and clouds sat on top of each other when motion was off. Both are fixed.
- **Notes upload with the real Gemini, on the live site:** with typed PDF notes, the topics and page numbers were right.
- **Ask Bob with the real Gemini, two questions:** one answer was right, with the right page and quote. The answer to the other was in a different topic. Bob said she could not find it and did not guess. We then made her words clearer.

**Handwritten notes, one test:** one person outside our team uploaded a photo of handwritten notes, and it worked smoothly.

**One Android phone, not a full test:** on 28 December, one person used a vivo V70 FE, held sideways, and reached the end page of one topic, with "Can apply". The browser's bars at the top and bottom took much of the screen, so the page looked very flat and they had to scroll. They had no other problem.

**Automated tests** cover both cases, the notes pages and the login, including error messages and small screens. They only show that the software works as we designed it. They use fake AI replies, and the login test uses a stand-in for the online database.

Other limits:

- There are only two demo cases. Experts in pandas and biology have not checked them yet.
- In the demo cases, Bob understands English only.
- The new situations have few versions, so a student could pass by guessing again.
- Uploaded notes, and questions to Ask Bob, go to Google's free Gemini plan. [Google's terms](https://ai.google.dev/gemini-api/terms) say that people may read this content and that it can be used to improve Google's products. The game tells students this and asks them to confirm that they are 18 or older and that the file holds nothing private.

## Next steps

These are plans, not things we have already done.

1. **Help Bob understand more wordings.** She should accept more ways to explain the same idea.
2. **Make phone pages easier to use.** Larger text and tables, less on each page, and a better fit on short phone screens, where the browser's bars take much of the space.
3. **Show what is still weak.** Add a page that shows students which part they still need to work on.
4. **Explain more along the way.** Add more simple examples before teaching Bob, and a short explanation after each activity.
5. **Test with about five university students.** Our [test kit](https://github.com/tiffanyxuan06-png/RememberED/blob/main/testing/TEST_KIT.md) is ready. We estimate that it takes about 25 minutes, but nobody has timed it yet. Students give consent, answer two questions, play the Mei case, rate themselves, then answer two questions about a new situation. We will record their scores, where they got stuck and any help we gave. A group this small, with no comparison group, can show usability problems and early signs only.
6. **Fix what they find.** We will use real student answers to improve how Bob judges explanations.
7. **Compare it with AI chat.** We plan to split 10 to 16 students at random between RememberEd and an ordinary AI chat, with the same topic and study time. We will test them straight away and again three days later. The person marking will not know who was in which group.
8. **Check the content and more devices.** Experts will review both cases, and we will test more handwritten notes and more phones, with more than one topic on Android.
