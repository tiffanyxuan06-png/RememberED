// node --test tests/notes.test.mjs     checks api/notes.js. Gemini is faked: no key is used and Google is never called.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { afterEach, beforeEach, test } from "node:test";
import { POST, check, says as server } from "../api/notes.js";

const PAGES = [
  { n: 1, text: "Osmosis moves water through a membrane from dilute to concentrated solutions." },
  { n: 2, text: "Diffusion spreads particles from crowded regions to empty regions without energy." },
];
const hints = ["Look at page one.", "Think of a sponge.", "It moves…"];
const recall = (more) => ({ question: "What does osmosis move?", answer: "Water through a membrane.", pages: [1], quote: "Osmosis moves water through a membrane", hints, ...more });
const normal = (more) => ({ new_situation: false, question: "Why do smells fill a room?", answer: "They go from crowded regions to empty regions.", pages: [2], quote: "Diffusion spreads particles from crowded regions to empty regions", key_points: [{ point: "start crowded", words: ["crowded"] }, { point: "end empty", words: ["empty"] }], hints, ...more });
const fresh = (more) => ({ new_situation: true, question: "A raisin sits in a glass overnight. What happens?", answer: "It swells because water enters through the membrane.", pages: [1], quote: "Osmosis moves water through a membrane", key_points: [{ point: "it swells", words: ["swells"] }, { point: "membrane lets it in", words: ["membrane"] }], hints, ...more });
const topic = (more) => ({ name: "Osmosis", why: "Start here", recall: [recall()], questions: [normal(), fresh()], steps: { question: "", pages: [], items: [], hints: [] }, ...more });
const notes = (...topics) => ({ unreadable_pages: [], topics });

const real = { fetch: globalThis.fetch, setTimeout: globalThis.setTimeout, error: console.error, log: console.log, warn: console.warn };
let calls, printed;
beforeEach(() => {
  process.env.GEMINI_API_KEY = "fake-key-for-tests"; delete process.env.VERCEL_ENV;
  calls = []; printed = [];
  globalThis.setTimeout = (f) => real.setTimeout(f, 0); // the pauses between tries
  console.error = console.log = console.warn = (...a) => printed.push(a.join(" "));
  gemini(() => { throw new Error("no answer prepared"); });
});
afterEach(() => { Object.assign(globalThis, { fetch: real.fetch, setTimeout: real.setTimeout }); Object.assign(console, { error: real.error, log: real.log, warn: real.warn }); delete process.env.GEMINI_API_KEY; });

function gemini(answer) { globalThis.fetch = async (url, o) => { calls.push({ url, ...o }); return answer(calls.length); }; }
const says = (data) => Response.json({ candidates: [{ content: { parts: [{ text: typeof data === "string" ? data : JSON.stringify(data) }] }, finishReason: "STOP" }] });
const problem = (status) => Response.json({ error: { status: "SOME_STATUS", message: "Osmosis moves water" } }, { status });
const post = async (body = { pages: PAGES }, headers = {}) => {
  const r = await POST(new Request("http://localhost/api/notes", { method: "POST", headers, body: typeof body === "string" ? body : JSON.stringify(body) }));
  return { status: r.status, body: await r.json() };
};
const expect = async (r, status, error) => { r = await r; assert.equal(r.status, status); assert.equal(r.body.error, error); };

test("200: topics come back, the key travels in a header only", async () => {
  gemini(() => says(notes(topic())));
  const r = await post();
  assert.equal(r.status, 200); assert.deepEqual(Object.keys(r.body).sort(), ["topics", "unreadable_pages"]);
  assert.equal(r.body.topics[0].questions.length, 2);
  assert.equal(calls.length, 1); assert.equal(calls[0].headers["x-goog-api-key"], "fake-key-for-tests"); assert.ok(!calls[0].url.includes("fake-key"));
});
test("400 bad_request: wrong shapes never reach Gemini", async () => {
  for (const b of ["not json", "null", {}, { pages: [] }, { pages: [null] }, { pages: [{ n: 0, text: "a" }] }, { pages: [{ n: 1 }] }, { pages: [{ n: 1, text: "a" }, { n: 1, text: "b" }] }, { pages: Array.from({ length: 1001 }, (_, i) => ({ n: i + 1, text: "a" })) }])
    await expect(post(b), 400, "bad_request");
  assert.equal(calls.length, 0);
});
test("403 region and origin", async () => {
  for (const c of ["DE", "GB", "CH", "NO"]) await expect(post(undefined, { "x-vercel-ip-country": c }), 403, "region");
  for (const s of ["cross-site", "same-site", "none"]) await expect(post(undefined, { "sec-fetch-site": s }), 403, "origin");
  assert.equal(calls.length, 0);
  gemini(() => says(notes(topic())));
  assert.equal((await post(undefined, { "x-vercel-ip-country": "MY", "sec-fetch-site": "same-origin" })).status, 200);
});
test("413 too_big", async () => { await expect(post("x".repeat(4_300_001)), 413, "too_big"); assert.equal(calls.length, 0); });
test("429 busy: Gemini's limit is not asked again", async () => { gemini(() => problem(429)); await expect(post(), 429, "busy"); assert.equal(calls.length, 1); });
test("503 busy: an outage is tried 3 times, and can recover", async () => {
  gemini(() => problem(500)); await expect(post(), 503, "busy"); assert.equal(calls.length, 3);
  calls = []; gemini((n) => (n < 2 ? problem(503) : says(notes(topic())))); assert.equal((await post()).status, 200); assert.equal(calls.length, 2);
});
test("502 ai: Gemini refuses", async () => { gemini(() => problem(400)); await expect(post(), 502, "ai"); assert.equal(calls.length, 1); });
test("502 ai: the answer is not JSON, 3 tries", async () => { gemini(() => says("Sorry, I")); await expect(post(), 502, "ai"); assert.equal(calls.length, 3); });
test("502 ai: the answer is JSON but holds no topics list", async () => { for (const x of ["null", "7", "{}"]) { gemini(() => says(x)); await expect(post(), 502, "ai"); } });
test("502 ai: Google's reply itself is broken", async () => { gemini(() => new Response("<html>oops", { status: 200 })); await expect(post(), 502, "ai"); });
test("503 setup: no key, Gemini is not called", async () => { delete process.env.GEMINI_API_KEY; await expect(post(), 503, "setup"); assert.equal(calls.length, 0); });
test("504 slow: no reply in time, or a reply that stops halfway", async () => {
  const late = () => new DOMException("The operation was aborted due to timeout", "TimeoutError");
  gemini(() => { throw late(); }); await expect(post(), 504, "slow");
  gemini(() => new Response(new ReadableStream({ start(c) { c.error(late()); } }), { status: 200 })); await expect(post(), 504, "slow");
  assert.ok(calls.every((c) => c.signal instanceof AbortSignal));
});
test("nothing private is printed", async () => {
  for (const s of [400, 403, 429, 500]) { gemini(() => problem(s)); await post(); }
  gemini(() => says("Osmosis {")); await post();
  assert.ok(!/osmosis|membrane|fake-key/i.test(printed.join("\n")), printed.join("\n"));
});

test("check: a good topic passes whole", () => {
  const r = check(notes(topic()), PAGES);
  assert.deepEqual(r.dropped, []); assert.equal(r.topics[0].recall.length, 1); assert.equal(r.topics[0].questions.at(-1).new_situation, true);
});
test("check: a made-up quote is dropped", () => {
  const made = recall({ question: "Who found osmosis first?", answer: "Professor Bartholomew Quill.", quote: "Professor Bartholomew Quill discovered this in Vienna" });
  const r = check(notes(topic({ recall: [recall(), made] })), PAGES);
  assert.equal(r.topics[0].recall.length, 1); assert.equal(r.dropped[0].why, "quote not on page");
});
test("check: a wrong page number is corrected", () => {
  for (const p of [2, 99]) assert.equal(check(notes(topic({ recall: [recall({ pages: [p] })] })), PAGES).topics[0].recall[0].pages[0], 1);
});
test("check: an unreadable page gives no questions", () => {
  const r = check({ unreadable_pages: [2, 50], topics: [topic({ recall: [recall(), recall({ question: "What does diffusion spread?", answer: "Particles to empty regions.", pages: [2], quote: "Diffusion spreads particles from crowded regions" })], questions: [normal({ pages: [1], quote: "from dilute to concentrated solutions", answer: "From dilute to concentrated.", key_points: [{ point: "dilute", words: ["dilute"] }, { point: "concentrated", words: ["concentrated"] }] }), normal(), fresh()] })] }, PAGES);
  assert.deepEqual(r.unreadable_pages, [2]); // page 50 does not exist
  const t = r.topics[0]; assert.equal(t.recall.length, 1); assert.equal(t.questions.length, 2);
  assert.ok([...t.recall, ...t.questions].every((q) => !q.pages.includes(2)));
});
test("check: a topic without a new situation is dropped", () => {
  const r = check(notes(topic({ questions: [normal()] })), PAGES);
  assert.equal(r.topics.length, 0); assert.match(r.dropped[0].why, /new situation/);
});
test("check: in a new situation, the decision does not take the key words of the reason", () => {
  const q = fresh({ answer: "It swells because osmosis moves water inside.", key_points: [{ point: "it swells", words: ["swells"] }, { point: "osmosis is the cause", words: ["osmosis"] }] });
  const [decision, reason] = check(notes(topic({ questions: [normal(), q] })), PAGES).topics[0].questions.at(-1).key_points;
  assert.ok(reason.words.includes("osmosis")); assert.ok(!decision.words.includes("osmosis"));
});

test("says(): the page and the server judge 20 words the same way", async () => {
  const src = (await readFile(new URL("../index.html", import.meta.url), "utf8")).replaceAll("\r\n", "\n");
  const code = /^const says=([\s\S]+?\}\));?\};?$/m.exec(src)?.[0] ?? /^const says=.*\n.*$/m.exec(src)[0];
  const page = new Function(code + "\nreturn says")();
  const text = "The left join keeps students. Occlusion hides objects, ρ stays at 20%, and set() is empty; don’t use O(n²). Energy-rich cells respired MORE.";
  const words = { occlude: true, occlusion: true, join: true, joined: false, left: true, student: true, Keeping: false, hide: true, object: true, "ρ": true, "20%": true, "set()": true, "o(n²)": true, "don’t": true, respiration: true, "energy-rich": true, more: true, right: false, sugar: false, cell: true };
  assert.equal(Object.keys(words).length, 20);
  for (const [w, want] of Object.entries(words)) { assert.equal(server(text, w), page(text, w), `different: ${w}`); assert.equal(server(text, w), want, w); }
});
