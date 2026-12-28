<div align="center">

<img src="art/bob-happy.svg" alt="Bob, a sea turtle with round glasses, smiling" width="150">

# 🐢 RememberEd

**Can you explain it to Bob?**

Solve a small mystery, teach it to a sea turtle, and fix her roof. 🏠

### [🎮 Play it now](https://remembered-chi.vercel.app)

No account needed. On a phone, turn it sideways. 📱

</div>

---

## 💭 Why we made it

You read your notes and every line looks familiar. Then the exam asks you to *explain* it, and your mind goes blank. 😵

RememberEd helps university and college students (18 and over) find that gap **while they are still studying**. You don't just read the answer: you teach it to Bob, who knows nothing yet.

This gap is a real problem:

- 📖 **Many students only reread.** In a survey of 177 college students, most reread their notes or textbook, and relatively few tested themselves ([Karpicke, Butler and Roediger, 2009](https://pubmed.ncbi.nlm.nih.gov/19358016/)).
- 🤔 **Feeling ready is a poor guide.** In university physics classes, students in active classes learned more than students in lectures, but felt that they had learned less ([Deslauriers et al., 2019](https://pubmed.ncbi.nlm.nih.gov/31484770/)).

We are university students too, so we know this feeling. We were also inspired by Betty's Brain, where school pupils teach a computer character ([Chase et al., 2009](https://eric.ed.gov/?id=EJ855299)).

## 🌊 How it works

| 🔍 Solve | 💬 Teach | 🏠 Repair |
|:---:|:---:|:---:|
| <img src="art/tutorial/tutorial-1.webp" alt="Bob looks at two tables. Mei is in the first one and missing from the second" width="260"> | <img src="art/tutorial/tutorial-2.webp" alt="Bob listens to an explanation, and a roof plate glows" width="260"> | <img src="art/tutorial/tutorial-3.webp" alt="Bob smiles beside her house with a repaired roof" width="260"> |
| Mei is on the class list but not in the report. Why? | Close the notes and explain it in your own words | Use the idea somewhere new, and Bob's roof is fixed |

There are no points and no shop. The only way to fix the roof is to teach. 💚

**The real game:**

<img src="docs/screenshots/map.webp" alt="The island map: My notes, Bob's house, My journal and Upload my notes" width="49%"> <img src="docs/screenshots/teach.webp" alt="Teach Bob in Mei's mystery, after Bob has run the student's rule" width="49%">

## 💡 What makes it different

Teaching a computer character is not a new idea. What we add is the way it fits together:

- 🐼 **Your rule has consequences.** In Mei's mystery, Bob runs your rule as real code, and you see who disappears or gets the wrong score.
- 🙃 **Explaining once is not enough.** You also use the idea in a new situation. In the mysteries, Bob makes one mistake on purpose too, and you have to find it.
- ⚖️ **You compare feeling with evidence.** In the mysteries, you rate how well you could explain it *before* you teach. Your journal shows that beside how many tries you needed.
- 🏠 **The story is the progress bar.** Bob's roof shows what you have proved and what is due for review.

## ✨ What's inside

- 🕵️ **Two demo mysteries:** Data Wrangling (who made Mei disappear?) and Plants (why did the crops get lighter?)
- 📚 **Your own notes:** upload a PDF or photos, and Bob turns them into topics with page numbers
- 🃏 **Warm-ups:** flashcards, typing, or putting steps in order
- 🙋 **Ask Bob:** she looks for the answer in your notes and shows you the page
- 🗺️ **My Mind Map:** build it in your own words and save it as a PDF
- 📖 **My journal:** your journey, your mix-ups and your review dates
- 📅 **Calendar:** pick your exam day and move your reviews
- 🎵 **Music and study sounds:** for a cosy study session
- 🔐 **Optional account:** continue on another computer

## 🚀 Try it in one minute

1. Open the [game](https://remembered-chi.vercel.app).
2. Type any nickname, or press **Open the demo** for sample notes and both mysteries.
3. Press the big button at the bottom right of the map. It always shows your next step. 🐾

## 🔒 Good to know before you upload

- Uploaded notes and Ask Bob questions go to **Google Gemini** (free plan). People at Google may read them, and Google may use them to improve its products.
- Only upload if you are 18 or older, and never upload anything private.
- The two mysteries and the sample notes send nothing to an AI.
- With a nickname, your progress stays in your browser. With an account, a copy is saved online in Supabase.

## 💻 Run it on your computer

You need [Node](https://nodejs.org) 22 or newer.

```
git clone https://github.com/tiffanyxuan06-png/RememberED.git
cd RememberED
node tools/dev.mjs
```

Then open http://localhost:3000. That's it, nothing to install or build. 🎉

- 📤 **To upload notes:** copy `.env.example` to `.env` and add your own Gemini key. Never commit `.env`. Without a key, uploads and new Ask Bob questions are off. Everything else still works.
- 📱 **To try it on a phone:** use the same Wi-Fi, run `node tools/dev.mjs --lan` and open the address it prints.

<details>
<summary>🧪 <b>Run the tests</b></summary>

You also need Python. Set up once:

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
python -m playwright install chromium
```

On Mac or Linux, use `source .venv/bin/activate` for the second line.

Then run:

```
python tests/test_flow.py
python tests/test_pages.py
python tests/test_live.py
python tests/test_login.py
node --test tests/*.test.mjs
```

The tests use stand-ins for Google and Supabase, so they send nothing to them. To test with real pandas, start `node tools/dev.mjs` and add `--url http://localhost:3000` to the first test.

</details>

## 🧩 How it's built

| Part | Made with |
|---|---|
| 🖼️ The game | One `index.html` with plain JavaScript, no build step |
| 🐼 Mei's mystery | Real pandas in the browser, through Pyodide. Without internet, a labelled imitation |
| 🤖 Reading notes, Ask Bob | Google Gemini, through two small functions in `api/` |
| 🔐 Accounts | Supabase |
| ☁️ Hosting | Vercel |

Gemini never judges what you tell Bob. The game does that itself, by looking for key ideas in your words.

<details>
<summary>📁 <b>Find your way around the folders</b></summary>

| Folder | What's in it |
|---|---|
| `index.html` | The whole game |
| `api/` | Reads notes and answers Ask Bob |
| `art/` | Pictures, fonts and sounds |
| `docs/` | Plans, app flow and write-up. Teammates: start with [HANDOFF.md](docs/HANDOFF.md) |
| `prompts/` | The prompts we gave our AI coding assistant. Start with `00-setup.md` |
| `supabase/` | Database setup |
| `testing/` | Test kit for students |
| `tests/` | Automatic tests |
| `tools/` | Local server and project map |

To draw a map of the project, install [graphify](https://pypi.org/project/graphifyy/) and run `python tools/graph.py`. To undo a change, see [RESTORE.md](docs/RESTORE.md).

</details>

## 🧪 What we learned from testers

On 28 December, four people outside our team gave feedback: three students and one graduate.

- ✅ Two students finished Mei's mystery, in 18 and 11 minutes. Afterwards, both explained correctly why Mei was missing.
- 💬 "It makes studying feel more like playing a game instead of just memorising notes or answering questions." (business graduate)
- 🔧 The other two both said that Bob should understand more ways to explain the same idea, and that the phone pages need work.

This is too few people to show that the game improves learning, and there was no test before playing.

## 🌱 Still growing

What is not perfect yet:

- 🐢 Bob looks for key words, so she can miss a good answer or accept a wrong one. In our own check, she misjudged 8 of 20 AI-written sample answers. In the mysteries she understands only English.
- 📱 On some phones the page looks flat, and you need to scroll.
- 🔑 A forgotten password can't be reset yet.

What we plan next:

1. Help Bob understand more ways to say the same thing.
2. Make the phone pages easier to use.
3. Show students which part they are still weak at.
4. Add more simple examples, and a short explanation after each activity.
5. Test with more students, with questions before and after the game. Our [test kit](testing/TEST_KIT.md) is ready.
6. Compare it with an ordinary AI chat: 10 to 16 students, chosen at random, tested straight away and again three days later.
7. Ask experts to check the two mysteries.

📝 The full story is in our [write-up](docs/WRITEUP.md).

## 💚 Team and thanks

Made for **ConstructEd 2026** by Tan Yuen Jin, Bernice Tan Jiawen, Lo Xin Ling and Ng Jing Xuan, with help from AI.

🤖 **AI tools we used:** Claude Code to help write and test code and to write documents, Claude chat to plan and check, and ChatGPT and Claude for pictures and design.

- 🔤 **Fonts:** IM Fell DW Pica, Averia Serif Libre, Averia Sans Libre and Courier Prime (SIL Open Font License 1.1)
- 🎵 **Music and sounds:** CC0. The makers are named in the game, under Settings, About
- 🗺️ **Mind map:** [Mind Elixir](https://github.com/SSShooter/mind-elixir-core) 6.0.4, MIT License, Copyright (c) 2019 DjZhou
- 📄 **PDF reader:** PDF.js by Mozilla (Apache License 2.0)
- 🐼 **Python:** Pyodide (Mozilla Public License 2.0) and pandas (BSD 3-Clause License)

<div align="center">

**Bob is waiting for you. 🐢💬**

</div>
