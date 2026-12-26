// node --test tests/dev.test.mjs     checks tools/dev.mjs. No key is used and Google is never called.
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { request } from "node:http";
import { after, before, test } from "node:test";

let child, port;
before(async () => {
  child = spawn(process.execPath, ["tools/dev.mjs"], { env: { ...process.env, PORT: "0", GEMINI_API_KEY: "" } });
  port = await new Promise((ok, no) => { child.stdout.on("data", (d) => { const m = /localhost:(\d+)/.exec(d); if (m) ok(m[1]); }); child.on("exit", no); });
});
after(() => child.kill());
// http.request keeps ".." in the path, fetch would tidy it away
const ask = (path, method = "GET", body, headers = {}) => new Promise((ok, no) => {
  const r = request({ host: "127.0.0.1", port, path, method, headers }, (res) => { let t = ""; res.on("data", (d) => (t += d)); res.on("end", () => ok({ status: res.statusCode, type: res.headers["content-type"], text: t })); });
  r.on("error", no); r.end(body);
});

test("page and pictures", async () => {
  const page = await ask("/?x=1"); assert.equal(page.status, 200); assert.match(page.text, /RememberEd/);
  assert.equal((await ask("/art/bob-smile.svg")).type, "image/svg+xml");
  assert.equal((await ask("/art/none.svg")).status, 404);
});
test("private files are not served", async () => {
  for (const p of ["/.env", "/.env.example", "/.git/config", "/AGENTS.md", "/api/notes.js", "/api/notes-ask.js", "/art/../.env.example", "/art/..%2f.env.example", "/art/..%5c.env.example", "/../index.html/../.env.example"])
    assert.equal((await ask(p)).status, 404, p);
});
test("notes reader answers", async () => {
  assert.equal((await ask("/api/notes")).status, 405);
  const none = await ask("/api/notes", "POST", '{"pages":[{"n":1,"text":"hi"}]}');
  assert.equal(none.status, 503); assert.deepEqual(JSON.parse(none.text), { error: "setup" });
  assert.equal((await ask("/api/notes", "POST", "{}", { "sec-fetch-site": "cross-site" })).status, 403);
  assert.equal((await ask("/api/notes", "POST", "x".repeat(4_500_001))).status, 413);
});
test("Ask Bob answers", async () => {
  assert.equal((await ask("/api/notes-ask")).status, 405);
  const none = await ask("/api/notes-ask", "POST", "{}"); assert.equal(none.status, 503); assert.deepEqual(JSON.parse(none.text), { error: "setup" });
  assert.equal((await ask("/api/notes-ask", "POST", "{}", { "sec-fetch-site": "cross-site" })).status, 403);
  assert.equal((await ask("/api/constructor", "POST", "{}")).status, 404);
});
