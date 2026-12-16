// Opens intro.html in headless Brave (served by serve.py, which this starts) with the given query and waits
// until it has saved what it was asked to: frames, stills or cues.
//
//     node video/render.mjs "stills=2,12.5"      node video/render.mjs cues      node video/render.mjs save
import {spawn} from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const BRAVE = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser", DBG = 9334;
const query = process.argv[2] || "t=0", PORT = process.env.VIDEO_PORT || "8768";
const sleep = ms => new Promise(r => setTimeout(r, ms));
const server = spawn("python3", [path.join(HERE, "serve.py")], {stdio: "ignore", env: {...process.env, VIDEO_PORT: PORT}});
const profile = fs.mkdtempSync(path.join(os.tmpdir(), "brave-"));
const brave = spawn(BRAVE, ["--headless=new", `--remote-debugging-port=${DBG}`, `--user-data-dir=${profile}`, "--no-first-run",
  "--force-color-profile=srgb", "--window-size=1920,1080", "about:blank"], {stdio: "ignore"});
process.on("exit", () => { brave.kill(); server.kill(); });

let ws, id = 0; const waiting = new Map();
for (let k = 0; k < 60 && !ws; k++) {
  try { const p = (await (await fetch(`http://127.0.0.1:${DBG}/json`)).json()).find(t => t.type === "page"); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); break; } } catch (e) {}
  await sleep(200);
}
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
const send = (method, params = {}) => new Promise(res => { const n = ++id; waiting.set(n, res); ws.send(JSON.stringify({id: n, method, params})); });
await send("Runtime.enable");
const errors = [];
ws.addEventListener("message", m => { const d = JSON.parse(m.data); if (d.method === "Runtime.exceptionThrown") errors.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text); });
await sleep(300);
await send("Page.navigate", {url: `http://127.0.0.1:${PORT}/video/intro.html?${query}`});
const t0 = Date.now(); let last = "";
while (true) {
  await sleep(1000);
  const r = await send("Runtime.evaluate", {expression: "document.title", returnByValue: true});
  const title = r.result?.result?.value || "";
  if (title !== last) { console.log(title); last = title; }
  if (errors.length) { console.log("ERROR: " + errors.join("\n")); process.exit(1); }
  if (/saved|ready/.test(title) || (query.startsWith("t=") && Date.now() - t0 > 4000)) break;
  if (Date.now() - t0 > 20 * 60 * 1000) { console.log("timed out"); process.exit(1); }
}
process.exit(0);
