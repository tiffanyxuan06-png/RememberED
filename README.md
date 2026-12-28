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

RememberEd helps university students find that gap **while they are still studying**. You don't just read the answer: you teach it to Bob, who knows nothing yet.

## 🌊 How it works

| 🔍 Solve | 💬 Teach | 🏠 Repair |
|:---:|:---:|:---:|
| <img src="art/tutorial/tutorial-1.webp" alt="Bob looks at two tables. Mei is in the first one and missing from the second" width="260"> | <img src="art/tutorial/tutorial-2.webp" alt="Bob listens to an explanation, and a roof plate glows" width="260"> | <img src="art/tutorial/tutorial-3.webp" alt="Bob smiles beside her house with a repaired roof" width="260"> |
| Mei is on the class list but not in the report. Why? | Close the notes and explain it in your own words | Use the idea somewhere new, and Bob's roof is fixed |

There are no points and no shop. The only way to fix the roof is to teach. 💚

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
3. Press **Continue** on the map. It always shows your next step. 🐾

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

## 🌱 Still growing

We want to be honest about what is not perfect yet:

- 🐢 Bob looks for key words, so she can miss a good answer or accept a wrong one. In the mysteries she understands only English.
- 👥 Four people outside our team have given feedback. That is too few to show that the game improves learning.
- 📱 On some phones the page looks flat, and you need to scroll.
- 🔑 A forgotten password can't be reset yet.

Next, we want to help Bob understand more ways to say the same thing, and make the phone pages easier to use. Read more in our [write-up](docs/WRITEUP.md).

## 💚 Team and thanks

Made for **ConstructEd 2026** by Tan Yuen Jin, Bernice Tan Jiawen, Lo Xin Ling and Ng Jing Xuan, with help from Claude and ChatGPT.

- 🔤 **Fonts:** IM Fell DW Pica, Averia Serif Libre, Averia Sans Libre and Courier Prime (SIL Open Font License 1.1)
- 🎵 **Music and sounds:** CC0. The makers are named in the game, under Settings, About
- 🗺️ **Mind map:** [Mind Elixir](https://github.com/SSShooter/mind-elixir-core) 6.0.4, MIT License, Copyright (c) 2019 DjZhou
- 📄 **PDF reader:** PDF.js by Mozilla (Apache License 2.0)
- 🐼 **Python:** Pyodide (Mozilla Public License 2.0) and pandas (BSD 3-Clause License)

<div align="center">

**Bob is waiting for you. 🐢💬**

</div>
