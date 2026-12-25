# Expert check: the Mei case (pandas merge)

RememberEd is a learning game for university students. In this case they find out why a student is missing from a report, then explain it to Bob, a sea turtle. Please check that what we teach is correct. It takes about 10 minutes. You do not need to open the game.

**The story.** The class report was made with `students.merge(submissions, on="student_id")`. Mei is not in it.

| students | | submissions | | |
|---|---|---|---|---|
| S01 | Aina | S01 | Aina | 82 |
| S02 | Ben | S02 | Ben | 74 |
| S03 | Mei | (no row) | | |
| S04 | Ali | S04 | Ali | 90 |
| S05 | Ali | S05 | Ali | 65 |
| (no row) | | S99 | Unknown | 40 |

**The answer we accept:** `on="student_id", how="left"`. All five students stay, and Mei's score is NaN.

| # | What the game says | Correct? (yes / no) | If no, what is wrong? |
|---|---|---|---|
| 1 | Without `how`, merge uses `inner`: only keys found in both tables are kept. So Mei is dropped. | | |
| 2 | `left` keeps every row of the first table, `right` every row of the second, `outer` every row of both. | | |
| 3 | Missing values are filled with NaN. NaN means "no value", not a score of zero. | | |
| 4 | Matching on `name` with `left` gives 7 rows, because the two Alis also get each other's scores. | | |
| 5 | `right` and `outer` are wrong here, because they let in S99, who is not in the class. | | |
| 6 | The key should identify one record. Names can repeat, so use the ID. | | |
| 7 | New situation: a library wants every book, and no unknown books. `loans.merge(books, on="book_id", how=...)` needs `right`. | | |
| 8 | The same with the tables swapped, `books.merge(loans, ...)`, needs `left`. | | |

**How Bob judges the student's own words.** She looks for key words. The rule must be right, and 2 of these 3 ideas must be found:
1. The default merge drops rows with no match.
2. Keep every student.
3. Match on a unique ID, not the name.

- Are these the three most important ideas? Is one missing?
- Would you accept a different solution that we mark as wrong?
- Is any sentence true here, but misleading for a beginner?

Your comments:

Name (optional), what you use pandas for, and date:
