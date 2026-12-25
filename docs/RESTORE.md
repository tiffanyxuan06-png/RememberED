# How to go back

Newest first. Add one line for each commit that changes the app or backend.

| Date | Commit | What changed |
|---|---|---|
| 25 Dec | "Make the notes reader safe" | Clear messages for a missing key and a rate limit, broken Gemini replies handled, `tests/notes.test.mjs` |
| 25 Dec | the commit that adds this file | Docs, prompts, `tools/graph.py` and the localhost server `tools/dev.mjs` |
| 25 Dec | the commit just before it | Fixes after checking yj's design (`index.html`, tests) |
| 25 Dec | `9c6cfbe` | yj: sideways phone layout (`b095a21`) |
| 25 Dec | `1c20e3a` | yj: new design, Plants, note upload, `api/notes.js` |
| 24 Dec | `d8a5e0c` | Last version before the new design (one case) |

See what a commit touched: `git show --stat <commit>`, or `graphify explain "<commit>"`.

**Undo one commit, keep everything after it** (safe, makes a new commit):
```powershell
git revert <commit>
```
**Bring back one file as it was:**
```powershell
git restore --source=<commit> -- index.html
```
**Only look at an old version**, then come back:
```powershell
git switch --detach <commit>
```
```powershell
git switch main
```
Do not use a hard reset or a force push: they can delete a teammate's work. Vercel can also put an earlier deployment back from its dashboard (Instant Rollback).
