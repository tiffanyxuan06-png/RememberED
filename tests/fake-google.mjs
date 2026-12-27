// Stands in for Google in tests/test_live.py, so the real page and the real server can talk with no key and no cost.
// Loaded before the server: node --import ./tests/fake-google.mjs tools/dev.mjs. Nothing leaves this computer.
const h = ["Look at the page.", "Think about the first line.", "It is in the title."];
const quiz = (n, a, b) => ({
  name: `Topic ${n}`, why: "It is in the exam",
  recall: [{ question: `What is ${a}?`, answer: `${a} is ${b}`, pages: [n], quote: `${a} is ${b}`, hints: h }],
  questions: [false, true].map((s) => ({ new_situation: s, question: s ? "A friend needs help. What do you say?" : "Why does it matter?", pages: [n], quote: `${a} is ${b}`, answer: `${a} is ${b}`, key_points: [{ point: a, words: [a.toLowerCase()] }, { point: b, words: b.split(" ").slice(-2) }], hints: h })),
});
globalThis.fetch = async (url, o) => {
  if (!String(url).startsWith("https://generativelanguage.googleapis.com/")) throw new Error("no internet in this test");
  const body = JSON.parse(o.body), text = body.contents[0].parts.map((p) => p.text || "").join("\n");
  const data = text.includes("student_question")
    ? { result: "answer", same_as: 0, answer: "It is the place where sugar is made.", quote: "Chloroplast is the green part that catches light", page: 2 }
    : { unreadable_pages: [], topics: [quiz(1, "Osmosis", "water moving across a membrane"), quiz(2, "Chloroplast", "the green part that catches light")] };
  return Response.json({ candidates: [{ content: { parts: [{ text: JSON.stringify(data) }] } }] });
};
