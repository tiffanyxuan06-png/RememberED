# RememberEd test kit

About 25 minutes for each tester. Parts 1 to 5 are for the tester. The last two parts are for the person running the test.

## 1. Before you start

RememberEd is a student project for the ConstructEd 2026 competition. We are testing the game, not you.

- You must be 18 or over and a university or college student.
- Taking part is your choice. You can skip a question or stop at any time, without giving a reason.
- We record your answers, your 1 to 5 rating, where you got stuck and what you say about the game. At the end we ask for the game's log, which holds what you typed in it. You can say no to the log.
- We use a code such as T1 instead of your name. Please do not type your name or other personal details in the game.
- We may publish the results, and short quotes under your code, in our public competition entry.
- Please do not upload your own notes in this test. That part of the game sends files to Google.

Ask the person running the test to delete your answers at any time before the entry is submitted.

- [ ] I am 18 or over, I have read this, and I agree to take part.
- [ ] You may quote my words under my code. (Optional)

Tester code: ______  Date: ______

**Please write all your answers in English.** The game only understands English explanations. Short, simple sentences are fine, and we do not mark grammar.

## 2. Two questions before the game

Work alone, without notes, AI or a search engine. If you do not know, write "I don't know". You will not be told the answers until the end.

A campus café has two tables. In pandas, `merge` joins two tables by matching the values in one column.

`sales`

| sale_id | item_id | cups |
|---|---|---|
| S1 | K1 | 2 |
| S2 | K2 | 1 |
| S3 | K9 | 3 |

`menu`

| item_id | drink |
|---|---|
| K1 | Latte |
| K2 | Mocha |
| K3 | Matcha |

**Question 1.** The café runs `sales.merge(menu, on="item_id")`. Which rows from the two tables are missing from the result, and why?

Answer:

**Question 2.** The owner wants every drink on the menu in the result, even drinks nobody bought, and no unknown items. Complete the line with `inner`, `left`, `right` or `outer`, and explain your choice.

`sales.merge(menu, on="item_id", how="______")`

Answer:

## 3. Play the game

1. Open this link: https://remembered-chi.vercel.app
2. On a phone, turn off the rotation lock and **hold the phone sideways**. A computer works too.
3. Click **Open the demo**, look at Bob's story, then click **Play Data Wrangling** on the map. Play until the library task is finished and you see “You fixed my roof!”.
4. Say out loud what you are thinking, if you are comfortable with that. Use the hints in the game when you are stuck.

## 4. After the game

Close the game first. Work alone again, without notes, AI or a search engine.

**How well could you explain to a classmate which rows a merge keeps?** Circle one.

1 (not at all)   2   3   4   5 (very well)

A sports club has two tables.

`bookings`

| booking_id | member_id | day |
|---|---|---|
| B1 | M1 | Mon |
| B2 | M3 | Tue |
| B3 | M8 | Wed |

`members`

| member_id | member |
|---|---|
| M1 | Hana |
| M2 | Omar |
| M3 | Priya |

**Question 3.** The club runs `bookings.merge(members, on="member_id")`. Which rows from the two tables are missing from the result, and why?

Answer:

**Question 4.** The coach wants every member in the result, even members with no booking, and no unknown members. Complete the line with `inner`, `left`, `right` or `outer`, and explain your choice.

`bookings.merge(members, on="member_id", how="______")`

Answer:

## 5. Two quick questions about the game

1. Where did you get stuck, if anywhere?
2. What would you tell a friend about this game?

## For the person running the test

- Before each tester, open the first page and click **Open the demo**. The demo starts fresh each time.
- Give Part 2 before the tester sees the game, and Part 4 only after they close it. Do not show the answers or say whether an answer is right until Part 5 is done.
- Do not help during the game. If you have to, write down the step and what you said.
- If the tester presses **I explained it, continue**, write "continued without Bob" and the case under Help given. Bob missed their words twice, so read what they wrote before you decide if it was right.
- If the tester agreed to share the log, stay in the demo, open the map, then **Settings**, **About**, press **Copy my answers** and save the text under the tester's code. Do this before anyone opens the demo again.
- Write down exact words for quotes. Leave the quote empty if the tester did not tick the quote box.
- Mark with [ANSWERS.md](ANSWERS.md). Do not show that file to testers.

## Results

Fill in one row for each person who starts, including anyone who stops early. Write "-" for anything you do not have. Never fill a gap with a guess.

| Code | Date | Device | Used pandas `merge` before? | Q1 (0-2) | Q2 (0-2) | Before (0-4) | Rating (1-5) | Q3 (0-2) | Q4 (0-2) | After (0-4) | Finished the game? | Step where stuck | Help given |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | | | | | | | | | | | | | |
| T2 | | | | | | | | | | | | | |
| T3 | | | | | | | | | | | | | |
| T4 | | | | | | | | | | | | | |
| T5 | | | | | | | | | | | | | |

| Code | Quote allowed? | Exact words |
|---|---|---|
| T1 | | |
| T2 | | |
| T3 | | |
| T4 | | |
| T5 | | |
