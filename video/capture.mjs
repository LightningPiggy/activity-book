// Phone screenshots of the online quests for the intro video, taken from the real page with Brave (headless,
// Chrome DevTools Protocol, nothing to install) at 390 x 844 CSS pixels, 2x: 780 x 1688 PNGs into assets/quests/.
// The page is served from ../online by `python3 -m http.server 8766` (this script starts it).
//
//     node video/capture.mjs            all shots
//     node video/capture.mjs maze home  only shots whose name starts with these
import {spawn} from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const OUT = path.join(HERE, "assets", "quests");
const BRAVE = "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser";
const PORT = 8766, DBG = 9333, BASE = `http://127.0.0.1:${PORT}/index.html`;
fs.mkdirSync(OUT, {recursive: true});
const sleep = ms => new Promise(r => setTimeout(r, ms));

const server = spawn("python3", ["-m", "http.server", String(PORT), "--bind", "127.0.0.1", "-d", path.join(HERE, "..", "online")], {stdio: "ignore"});
const profile = fs.mkdtempSync(path.join(os.tmpdir(), "brave-"));
const brave = spawn(BRAVE, ["--headless=new", `--remote-debugging-port=${DBG}`, `--user-data-dir=${profile}`, "--no-first-run",
  "--hide-scrollbars", "--force-color-profile=srgb", "about:blank"], {stdio: "ignore"});
const done = () => { brave.kill(); server.kill(); };
process.on("exit", done);

let ws, id = 0, loads = 0;
const waiting = new Map();
async function connect() {
  for (let k = 0; k < 50; k++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${DBG}/json`)).json();
      const page = list.find(t => t.type === "page");
      if (page) { ws = new WebSocket(page.webSocketDebuggerUrl); break; }
    } catch (e) { /* not up yet */ }
    await sleep(200);
  }
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } };
}
const send = (method, params = {}) => new Promise((res, rej) => { const n = ++id; waiting.set(n, d => d.error ? rej(new Error(method + ": " + d.error.message)) : res(d.result)); ws.send(JSON.stringify({id: n, method, params})); });
async function js(code) {
  const r = await send("Runtime.evaluate", {expression: `(async () => { ${code} })()`, awaitPromise: true, returnByValue: true});
  if (r.exceptionDetails) throw new Error("page: " + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
  return r.result.value;
}
async function open(hash, lang = "en", done = {}, nym = "PinkPanther21") {
  await send("Page.navigate", {url: BASE + "#home"});
  await sleep(500);
  await js(`localStorage.clear(); localStorage.setItem("lpq-lang", ${JSON.stringify(JSON.stringify(lang))}); localStorage.setItem("lpq-nym", ${JSON.stringify(JSON.stringify(nym))}); localStorage.setItem("lpq-done", ${JSON.stringify(JSON.stringify(done))});`);
  await send("Page.navigate", {url: BASE + "?r=" + (++loads) + "#" + hash});
  await sleep(900);
  await js(`await document.fonts.ready; return 1`);
}
async function shot(name, opts = {}) {
  await sleep(opts.wait ?? 350);
  const p = {format: "png"};
  if (opts.full) {
    const h = await js(`return document.documentElement.scrollHeight`);
    p.captureBeyondViewport = true; p.clip = {x: 0, y: 0, width: 390, height: h, scale: 1};
  }
  const r = await send("Page.captureScreenshot", p);
  fs.writeFileSync(path.join(OUT, name + ".png"), Buffer.from(r.data, "base64"));
  console.log("  " + name);
}
// scroll so that the element `sel` sits `top` CSS px below the top of the screen
const scrollTo = (sel, top = 12) => js(`const e = document.querySelector(${JSON.stringify(sel)}); scrollTo(0, scrollY + e.getBoundingClientRect().top - ${top}); return 1`);
async function tap(x, y) {
  for (const type of ["mousePressed", "mouseReleased"]) await send("Input.dispatchMouseEvent", {type, x, y, button: "left", clickCount: 1});
}
const some = ids => Object.fromEntries(ids.map(i => [i, true]));

const SHOTS = {
  async home() {
    await open("home", "en", some(["story", "meet", "privacy", "codes", "words"]));
    await shot("home-full", {full: true});
    await shot("home-top");
  },
  async "home-da"() {
    await open("home", "da", some(["story", "meet", "privacy", "codes", "words"]), "LyserødPanter21");
    await shot("home-da-top");
  },
  async cert() {
    const all = await (async () => { await open("home"); return js(`return LPQ.quests.filter(q => q.bolt).map(q => q.id)`); })();
    await open("home", "en", some(all));
    await shot("cert-top");
  },
  async maze() {
    await open("mazes");
    await scrollTo(".panel svg", 150);
    const n = await js(`const q = LPQ.byId.mazes, ctx = LPQ.ctx("mazes"), m = q.maze(ctx); window.__p = q.solve(m, 0, m.cols * m.rows - 1); return __p.length`);
    const K = 12;
    for (let k = 0; k <= K; k++) {
      await js(`const s = LPQ.state("mazes"), upto = Math.round(${k} / ${K} * (__p.length - 1)); s.pos = __p[upto]; s.trail = __p.slice(0, upto + 1); s.steps = upto;
        if (upto === __p.length - 1) LPQ.byId.mazes.check(LPQ.ctx("mazes")); LPQ.render(); return 1`);
      await shot("maze-" + String(k).padStart(2, "0"), {wait: 150});
    }
    console.log("  (maze path " + n + " cells)");
  },
  async colour() {
    await open("colour");
    await js(`document.querySelector('.panel [data-act="pick"][data-v="piggy"]').click(); return 1`);
    await sleep(1500);
    await scrollTo(".panel canvas", 330);
    await shot("colour-00");
    // [x, y] as parts of the canvas, and the swatch colour to use
    const taps = [[0.5, 0.62, 0], [0.5, 0.43, 6], [0.38, 0.71, 2], [0.04, 0.04, 11], [0.97, 0.6, 11], [0.25, 0.95, 5]];   // [x, y] as parts of the canvas, palette index
    let k = 1;
    for (const [fx, fy, c] of taps) {
      await js(`document.querySelector('.panel [data-act="colour"][data-v="${c}"]').click(); await new Promise(r => setTimeout(r, 120));
        const cv = [...document.querySelectorAll('.panel canvas')].pop(), r = cv.getBoundingClientRect(); window.__xy = [r.left + r.width * ${fx}, r.top + r.height * ${fy}]; return 1`);
      await tap(...await js(`return __xy`));
      await shot("colour-" + String(k++).padStart(2, "0"), {wait: 300});
    }
  },
  async cross() {
    await open("crossword");
    await scrollTo(".cwgrid", 200);
    await shot("cross-00");
    const words = await js(`const q = LPQ.byId.crossword, p = q.puzzle(LPQ.ctx("crossword")); window.__cw = p; return p.layout.length`);
    for (let k = 0; k < Math.min(words, 7); k++) {
      await js(`const q = LPQ.byId.crossword, s = LPQ.state("crossword"), w = __cw.layout[${k}];
        for (let i = 0; i < w.w.length; i++) { const x = w.x + (w.h ? i : 0), y = w.y + (w.h ? 0 : i); s.typed[x + "," + y] = w.w[i]; }
        s.sel = {x: w.x, y: w.y, h: w.h}; LPQ.render(); return 1`);
      await shot("cross-" + String(k + 1).padStart(2, "0"), {wait: 150});
    }
  },
  async privacy() {
    await open("privacy");
    await scrollTo(".panel h2", 150);
    await shot("privacy-0");
    await js(`document.querySelector('.panel [data-act="pick"][data-v="1"]').click(); return 1`);
    await shot("privacy-1");
  },
  async words() {
    await open("words");
    await scrollTo(".wgrid", 130);
    await shot("words-0");
    await js(`const q = LPQ.byId.words, p = q.puzzle(LPQ.ctx("words")), s = LPQ.state("words"); s.found = Object.keys(p.placed).slice(0, 6); LPQ.render(); return 1`);
    await shot("words-1");
  },
  async sudoku() { await open("sudoku"); await scrollTo(".panel h2", 120); await shot("sudoku-0"); },
  async codes() { await open("codes"); await scrollTo(".panel h2", 120); await shot("codes-0"); },
  async map() { await open("map"); await scrollTo(".panel svg", 100); await shot("map-0"); },
  async spot() { await open("spot"); await scrollTo(".panel svg", 80); await shot("spot-0"); },
  async pips() { await open("pips"); await scrollTo(".panel h2", 120); await shot("pips-0"); },
};

await connect();
await send("Page.enable");
await send("Runtime.enable");
await send("Emulation.setDeviceMetricsOverride", {width: 390, height: 844, deviceScaleFactor: 2, mobile: true});
await send("Emulation.setEmulatedMedia", {features: [{name: "prefers-color-scheme", value: "light"}, {name: "prefers-reduced-motion", value: "reduce"}]});
const only = process.argv.slice(2);
for (const [name, f] of Object.entries(SHOTS)) {
  if (only.length && !only.some(o => name.startsWith(o))) continue;
  console.log(name);
  try { await f(); } catch (e) { console.log("  FAILED: " + e.message); }
}
done();
process.exit(0);
