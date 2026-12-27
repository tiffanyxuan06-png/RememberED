// The whole app on this computer, notes reader included. Nothing is deployed.
//   node tools/dev.mjs         http://localhost:3000
//   node tools/dev.mjs --lan   also for a phone on the same Wi-Fi
// The Gemini key is read from .env (git-ignored). Restart after changing .env or a file in api/.
import { createServer } from "node:http";
import { existsSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { networkInterfaces } from "node:os";
import { extname, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(fileURLToPath(import.meta.url), "../.."), art = resolve(root, "art") + sep;
if (existsSync(resolve(root, ".env"))) process.loadEnvFile(resolve(root, ".env"));
const API = { "/api/notes": (await import("../api/notes.js")).POST, "/api/notes-ask": (await import("../api/notes-ask.js")).POST };
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".svg": "image/svg+xml", ".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2", ".mp3": "audio/mpeg", ".mp4": "video/mp4" };
const MAX = 4_500_000; // Vercel refuses a larger request, so refuse it here too

const server = createServer(async (req, res) => {
  const send = (status, body = "", type = "text/plain") => res.writeHead(status, { "content-type": type, "cache-control": "no-store" }).end(body);
  try {
    const path = decodeURIComponent(new URL(req.url, "http://localhost").pathname);
    if (Object.hasOwn(API, path)) {
      if (req.method !== "POST") return send(405);
      const parts = []; let size = 0;
      for await (const p of req) { if ((size += p.length) <= MAX) parts.push(p); }
      if (size > MAX) return send(413);
      const r = await API[path](new Request("http://localhost" + path, { method: "POST", headers: req.headers, body: Buffer.concat(parts) }));
      return send(r.status, await r.text(), r.headers.get("content-type"));
    }
    // only the page and its pictures: never .env, .git or anything else in the folder
    const file = path === "/" ? resolve(root, "index.html") : resolve(root, "." + path);
    if (file !== resolve(root, "index.html") && !file.startsWith(art)) return send(404);
    send(200, await readFile(file), TYPES[extname(file)] || "application/octet-stream");
  } catch (e) {
    if (e.code !== "ENOENT") console.error(e.name, e.code || ""); // never log the notes
    if (!res.headersSent) send(e.code === "ENOENT" ? 404 : 500);
  }
});
const lan = process.argv.includes("--lan");
server.listen(Number(process.env.PORT ?? 3000), lan ? "0.0.0.0" : "127.0.0.1", () => {
  const { port } = server.address();
  console.log(`http://localhost:${port}`);
  if (lan) for (const n of Object.values(networkInterfaces()).flat()) if (n.family === "IPv4" && !n.internal) console.log(`phone: http://${n.address}:${port}`);
  console.log(process.env.GEMINI_API_KEY ? "Gemini key found in .env" : "No Gemini key: put GEMINI_API_KEY in .env to test uploads");
});
