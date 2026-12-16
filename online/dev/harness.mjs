// Test harness for Lightning Piggy Quests: runs quests in Node without a browser.
// Usage:  node dev/harness.mjs            (all quests listed in index.html)
//         node dev/harness.mjs mazes map  (only these)
// For each quest it checks: it registers, en and da text have the same keys and list lengths,
// init + render work in both languages, the html has no "undefined", "NaN" or "[object",
// every data-act in the html is handled, and then runs dev/tests/<id>.test.mjs if present.
// A test file exports default async (t) => {...}; QUESTS.md (Testing) lists the helpers on t.
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..");
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const allIds = [...html.matchAll(/<script src="quests\/([a-z0-9-]+)\.js">/g)].map(m => m[1]);
const only = process.argv.slice(2);
const ids = only.length ? only : allIds;

function freshLPQ(questIds) {
  const store = new Map();
  const sandbox = {console, Math, JSON, Object, Array, String, Number, Set, Map, Date, Error, RegExp, Promise, parseInt, parseFloat, isNaN, isFinite,
    localStorage: {getItem: k => store.has(k) ? store.get(k) : null, setItem: (k, v) => store.set(k, String(v)), removeItem: k => store.delete(k)},
    navigator: {language: "en"}};
  sandbox.window = sandbox; sandbox.globalThis = sandbox;
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(path.join(ROOT, "core.js"), "utf8"), sandbox, {filename: "core.js"});
  for (const id of questIds) {
    const f = path.join(ROOT, "quests", id + ".js");
    if (!fs.existsSync(f)) throw new Error(`quests/${id}.js does not exist`);
    vm.runInContext(fs.readFileSync(f, "utf8"), sandbox, {filename: `quests/${id}.js`});
  }
  return sandbox.LPQ;
}

function shape(v, p, out) {
  if (typeof v === "function") { out.push(p + ":fn"); return; }
  if (Array.isArray(v)) { out.push(p + `:arr${v.length}`); v.forEach((x, i) => { if (x && typeof x === "object") shape(x, `${p}[${i}]`, out); }); return; }
  if (v && typeof v === "object") { for (const k of Object.keys(v).sort()) shape(v[k], p ? p + "." + k : k, out); return; }
  out.push(p + ":" + typeof v);
}

function makeT(LPQ, id) {
  const failures = [];
  const t = {
    LPQ, id,
    ok(cond, msg) { if (!cond) failures.push(msg); return !!cond; },
    eq(a, b, msg) { const ok = JSON.stringify(a) === JSON.stringify(b); if (!ok) failures.push(`${msg}: expected ${JSON.stringify(b)}, got ${JSON.stringify(a)}`); return ok; },
    lang(l) { LPQ.S.lang = l; },
    ctx() { return LPQ.ctx(id); },
    state() { return LPQ.state(id); },
    render() { const h = LPQ.byId[id].render(LPQ.ctx(id)); t.checkHtml(h, "render"); return h; },
    // simulate a click on an element with data-act="act" and the given data-* values
    click(act, data = {}) { const el = {dataset: Object.assign({act}, data), closest: () => null, textContent: ""}; const q = LPQ.byId[id]; return q.click ? q.click(act, el, LPQ.ctx(id)) : undefined; },
    // find the data-* attributes of every element with data-act=act in html
    acts(h, act) { return [...h.matchAll(new RegExp(`<[^>]*data-act="${act}"[^>]*>`, "g"))].map(m => Object.fromEntries([...m[0].matchAll(/data-([a-z0-9-]+)="([^"]*)"/g)].map(x => [x[1].replace(/-([a-z])/g, (_, c) => c.toUpperCase()), x[2]]))); },
    done() { return !!LPQ.S.done[id]; },
    reset() { delete LPQ.S.states[id]; delete LPQ.S.done[id]; },
    checkHtml(h, where) {
      if (typeof h !== "string" || !h.length) { failures.push(`${where}: render did not return html`); return; }
      for (const bad of ["undefined", "NaN", "[object", "null<", ">null"]) if (h.includes(bad)) failures.push(`${where}: html contains "${bad}" near: ${h.slice(Math.max(0, h.indexOf(bad) - 80), h.indexOf(bad) + 40).replace(/\s+/g, " ")}`);
    },
    failures
  };
  return t;
}

let failed = 0;
for (const id of ids) {
  const fails = [];
  try {
    const LPQ = freshLPQ([id]);
    const q = LPQ.byId[id];
    if (!q) throw new Error("did not register with id " + id);
    const a = []; shape(q.text.en, "", a);
    for (const lang of LPQ.LANGS.slice(1)) {
      if (!q.text[lang]) { fails.push(`text.${lang} missing`); continue; }
      const b = []; shape(q.text[lang], "", b);
      const diff = a.filter(x => !b.includes(x)).concat(b.filter(x => !a.includes(x)).map(x => lang + " only: " + x));
      if (diff.length) fails.push(`en/${lang} text differ: ` + diff.slice(0, 8).join(", "));
    }
    for (const lang of LPQ.LANGS) for (const k of ["title", "sub", "side"]) if (q.text[lang] && !q.text[lang][k]) fails.push(`text.${lang}.${k} missing`);
    if (!LPQ.GROUPS.includes(q.group)) fails.push("unknown group " + q.group);
    if (!fs.existsSync(path.join(ROOT, "img", "hero", q.hero + ".webp"))) fails.push("hero image missing: " + q.hero);
    for (const lang of LPQ.LANGS.filter(l => q.text[l])) {
      LPQ.S.lang = lang; delete LPQ.S.states[id];
      const t = makeT(LPQ, id);
      const h = t.render();
      const acts = new Set([...h.matchAll(/data-act="([^"]+)"/g)].map(m => m[1]));
      if (acts.size && !q.click) fails.push("html has data-act but quest has no click()");
      const st = JSON.stringify(LPQ.state(id));
      if (st === undefined) fails.push("state is not JSON");
      fails.push(...t.failures.map(f => `[${lang}] ${f}`));
    }
    const tf = path.join(ROOT, "dev", "tests", id + ".test.mjs");
    if (fs.existsSync(tf)) {
      for (const lang of LPQ.LANGS) {
        const L2 = freshLPQ([id]); L2.S.lang = lang;
        const t = makeT(L2, id);
        const mod = await import(url.pathToFileURL(tf).href + "?v=" + lang + Date.now());
        await mod.default(t, lang);
        fails.push(...t.failures.map(f => `[${lang} test] ${f}`));
      }
    } else fails.push("no dev/tests/" + id + ".test.mjs");
  } catch (e) { fails.push("crash: " + (e.stack || e.message).split("\n").slice(0, 3).join(" | ")); }
  if (fails.length) { failed++; console.log(`FAIL ${id}\n  - ` + fails.join("\n  - ")); }
  else console.log(`ok   ${id}`);
}
const missing = allIds.filter(id => !fs.existsSync(path.join(ROOT, "quests", id + ".js")));
if (!only.length && missing.length) console.log("not written yet: " + missing.join(", "));
process.exit(failed ? 1 : 0);
