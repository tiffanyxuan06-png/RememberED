# RememberEd: App Flow

home -> map -> pre -> guess -> case -> diag -> read -> teach -> apply -> card -> (3 days) -> remember -> card
One case takes about 10 minutes.

| Page (`step`) | Student does | Condition to continue | Next |
|---|---|---|---|
| `home` | Clicks Start Exploring | none | `map` |
| `map` | Sees Bob's house and the case, clicks Start case | none | `pre` |
| `pre` | Answers 2 questions | both answered | `guess` |
| `guess` | Writes why Mei vanished | not empty | `case` |
| `case` | Reads two tables, asks up to 3 of 6 questions | at least 1 | `diag` |
| `diag` | Picks 1 of 3 causes | correct one | `read` |
| `read` | Reads about `merge`, rates confidence 1-5 | rating chosen | `teach` |
| `teach` | Source hidden; explains, picks key and `how`, watches Bob run it | correct rule + 2 key points | `apply` |
| `apply` | Library data, picks `how` | correct | `card` |
| `card` | Sees evidence, confidence vs result | none | simulate 3 days -> `map` |
| `remember` | Redoes it with a different order, gives a reason | correct | `card` |

## Branches and errors
- The top navigation is always available: home, Island Map, My Journal (card), Bob's Home.
- Refresh or reopen: resume from the saved page.
- Reset my progress: clears everything, stays on the map.
- Where classmates get stuck: sample-data page; Practise goes to `pre`.
- Teach with too little text or no rule: ask to complete, do not run.
- Wrong rule: show the result table, Bob names the problem, link to the pandas docs.
- pandas fails or takes over 25 s: imitated merge, labelled.
- Clipboard unavailable: show the log in a text box.
- After 3 real days: house cracks; "Review now" button on the map and the card.

## Must survive any redesign
- The explanation text from `read` is not visible on `teach`.
- The result table is shown.
- The card shows evidence only: no scores, stars or leaderboard.
- The house has three states: damaged, repaired, cracked.
- "Simulated" and "sample data" labels stay.
- Element IDs stay (`explore, start, next, run, again, later, review, navMap, navCard, ...`).
