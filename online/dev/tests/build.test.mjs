// Piggy Build Challenge: check the texts against the book page (and its Danish, German and Spanish), tick every box like a child,
// type a case name, check everything is saved with ctx.save, answer the open-source question, clear with
// confirmation, and check the safety notes and the link. No bolt (creative quest).
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..");
// book.py with adjacent string literals joined ("abc "\n   "def" -> "abc def")
const book = fs.readFileSync(path.join(ROOT, "generator", "book.py"), "utf8").replace(/"\s*\n\s*"/g, "");
const langSrc = {};
for (const lg of ["da", "de", "es"]) langSrc[lg] = fs.readFileSync(path.join(ROOT, "generator", `lang_${lg}.py`), "utf8");
const unq = s => s.replace(/\\'/g, "'").replace(/\\"/g, '"');
// the book's translation (TR in generator/lang_<lg>.py) of an English string
const trLang = (lg, en) => {
  const lines = langSrc[lg].split("\n");
  for (let i = 0; i < lines.length - 1; i++) {
    const m = lines[i].trim().match(/^(['"])(.*)\1:\s*$/);
    if (m && unq(m[2]) === en) { const v = lines[i + 1].trim().match(/^(['"])(.*)\1,?\s*$/); return v && unq(v[2]); }
  }
  return null;
};
const strs = src => [...src.matchAll(/"((?:[^"\\]|\\.)*)"/g)].map(x => unq(x[1]));

export default async (t, lang) => {
  const q = t.LPQ.byId.build, L = q.text[lang], E = q.text.en;
  t.eq([q.id, q.group, q.hero, q.bolt], ["build", "create", "squirrel", false], "registration");
  t.ok(L.side.includes(t.ctx().names.squirrel), "side text uses the hero's name");
  t.ok(!/[Ee]gern|[Ee]ichh[öo]rnchen|[Aa]rdilla/.test(L.side), "hero name not translated");
  const tr = en => lang === "en" ? en : trLang(lang, en);

  // ---- texts from the book page ----
  const page = book.match(/def page_build_challenge\(c\):[\s\S]*?end_page\(c\)/);
  t.ok(page, "found page_build_challenge");
  const P = page ? page[0] : "";
  const hdr = strs(P.match(/header\(c,[\s\S]*?\)\n/)[0]);
  t.eq(E.h, hdr[0], "title from book"); t.eq(E.kind, hdr[1], "kind from book"); t.eq(E.lead, hdr[2], "lead from book");
  t.eq(L.h, tr(hdr[0]), "title language"); t.eq(L.kind, tr(hdr[1]), "kind language"); t.eq(L.lead, tr(hdr[2]), "lead language");
  const mats = strs(P.match(/\("My materials", \[([\s\S]*?)\]\)/)[1]);
  const design = strs(P.match(/\("Designer checklist", \[([\s\S]*?)\]\)/)[1]);
  t.eq(mats.length, 6, "book has 6 materials"); t.eq(design.length, 6, "book has 6 designer checks");
  t.eq(L.materials, mats.slice(0, 5).map(tr), "materials match the book");
  t.eq(L.other, tr(mats[5]).replace(/\s*_+$/, ""), "'something else' matches the book");
  t.eq(L.design, design.map(tr), "designer checklist matches the book");
  t.eq(L.materialsH, tr("My materials"), "materials heading"); t.eq(L.designH, tr("Designer checklist"), "designer heading");
  t.eq(L.nameL, tr("My case is called:"), "name label");
  const tip = strs(P.match(/tip\(c, ([\s\S]*?), y/)[1])[0];
  t.eq(L.tip, tr(tip), "grown-up tip from the book");
  // parts and jobs (page_how_it_works PARTS)
  const parts = [...book.match(/PARTS = \[([\s\S]*?)\n\]/)[1].matchAll(/\("([^"]*)", "([^"]*)"\)/g)].map(m => [m[1], m[2]]);
  t.eq(parts.length, 7, "book has 7 parts");
  t.eq(L.parts, parts.map(([a, b]) => [tr(a) || a, tr(b)]), "parts and jobs match the book");
  const howSub = tr(book.match(/subtitle="(A Lightning Piggy is a tiny computer[^"]*)"/)[1]);
  t.ok(L.partsLead.startsWith(howSub.split(". ")[0] + "."), "parts lead from the book");
  // open source tip and quiz question from the book
  const os = book.match(/"(Lightning Piggy is open source: anyone can read[^"]*)"/)[1];
  t.eq(L.os, tr(os), "open source tip from the book");
  const qm = book.match(/\("Lightning Piggy is \\"open source\\". That means...",\s*\[([^\]]*)\], (\d)\)/);
  t.ok(qm, "found the open-source quiz question");
  t.eq(L.q, tr('Lightning Piggy is "open source". That means...'), "quiz question");
  t.eq(L.opts, strs(qm[1]).map(tr), "quiz options from the book");
  t.eq(qm[2], "0", "book answer is the first option");
  for (const k of ["materials", "design", "parts", "steps", "safe", "opts"]) t.eq(L[k].length, E[k].length, `${k} same length`);
  t.eq(Object.keys(L).sort(), Object.keys(E).sort(), "same keys as English");
  t.eq(typeof L.progress, "function", "progress is a function");
  if (lang !== "en") {
    // no English or Danish left: no string equal to the English or Danish one (part names like "WiFi" and the term "open source" may stay)
    const flat = o => Object.entries(o).filter(([k]) => !["parts", "progress", "osH"].includes(k)).flatMap(([, v]) => Array.isArray(v) ? v : [v]);
    const en = new Set(flat(E)), da = lang === "da" ? new Set() : new Set(flat(q.text.da));
    for (const x of flat(L)) t.ok(!en.has(x) && !da.has(x), "translated: " + String(x).slice(0, 30));
    for (const [i, [, job]] of L.parts.entries()) t.ok(job !== E.parts[i][1], "part job translated: " + job.slice(0, 30));
    t.ok(!/\b(grown-up|the|and|your|piggy case|tick)\b/i.test(flat(L).join(" ")), "no English words");
  }

  // ---- first render ----
  let h = t.render();
  const total = L.steps.length + L.materials.length + 1 + L.design.length;
  t.ok(h.includes(t.ctx().esc(L.progress(0, total))), "starts at 0 ticked");
  t.ok(h.includes('href="https://lightningpiggy.com"') && h.includes('rel="noopener noreferrer"'), "link to lightningpiggy.com");
  t.eq((h.match(/href="/g) || []).length, 1, "only one link");
  t.ok(h.includes('class="warn bc-warn"'), "safety notes for grown-ups");
  for (const x of L.safe) t.ok(h.includes(t.ctx().esc(x)), "safety note shown: " + x.slice(0, 30));
  t.ok(!/<img[^>]+src="(?!img\/)/.test(h), "only relative image paths");
  const ticks = t.acts(h, "tick").map(a => a.k);
  t.eq(ticks.length, total + L.parts.length, "one tick button per item");
  t.eq(new Set(ticks).size, ticks.length, "tick keys unique");
  for (const p of L.parts) t.ok(!h.includes(t.ctx().esc(p[1])), "job hidden before tapping: " + p[0]);

  // ---- tick everything like a child ----
  for (const k of ticks) { t.click("tick", {k}); }
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.progress(total, total))), "all ticked");
  t.ok(h.includes(t.ctx().esc(L.readyH)), "ready message shown");
  for (const p of L.parts) t.ok(h.includes(t.ctx().esc(p[1])), "job shown after tapping: " + p[0]);
  t.eq(Object.keys(t.ctx().load("ticks", {})).sort(), [...ticks].sort(), "ticks saved with ctx.save");
  t.ok(!t.done(), "no bolt for a creative quest");
  // untick one: no longer ready
  t.click("tick", {k: "d2"});
  h = t.render();
  t.ok(!h.includes(t.ctx().esc(L.readyH)) && h.includes(t.ctx().esc(L.progress(total - 1, total))), "untick works");
  t.click("tick", {k: "d2"});
  // bad keys are ignored
  t.eq(t.click("tick", {k: "z9"}), false, "unknown key ignored");
  t.eq(t.click("tick", {k: "d99"}), false, "out-of-range key ignored");

  // ---- type a case name and something else ----
  const box = (f, v) => ({dataset: {f}, value: v});
  q.input(box("name", "Sir <b>Oink</b>"), t.ctx());
  const long = box("other", "x".repeat(100));
  q.input(long, t.ctx());
  t.eq(long.value.length, 40, "long text is cut to 40");
  t.eq(t.ctx().load("fields", {}), {name: "Sir <b>Oink</b>", other: "x".repeat(40)}, "fields saved");
  h = t.render();
  t.ok(h.includes("Sir &lt;b&gt;Oink&lt;/b&gt;") && !h.includes("<b>Oink"), "name is escaped");

  // ---- open-source question ----
  const opts = t.acts(h, "quiz").map(a => +a.v);
  t.eq(opts.sort(), [0, 1, 2], "three quiz options");
  t.click("quiz", {v: "1"});
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.qNo)), "wrong answer gets a kind hint");
  t.click("quiz", {v: "0"});
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.qWhy)) && h.includes('class="opt right"'), "right answer explained");

  // ---- language switch keeps ticks (keys do not depend on language) ----
  const other = lang === "en" ? "da" : "en";
  t.lang(other); h = t.render();
  t.ok(h.includes(t.ctx().esc(q.text[other].progress(total, total))), "ticks kept after switching language");
  t.lang(lang);

  // ---- clear, with confirmation ----
  t.click("clear"); h = t.render();
  t.ok(h.includes(t.ctx().esc(L.sure)), "asks before clearing");
  t.click("clearNo"); h = t.render();
  t.ok(h.includes(t.ctx().esc(L.progress(total, total))), "No keeps the ticks");
  t.click("clear"); t.click("clearYes"); h = t.render();
  t.ok(h.includes(t.ctx().esc(L.progress(0, total))), "Yes clears the ticks");
  t.eq(t.ctx().load("fields", {}), {}, "Yes clears the words");
  t.ok(!t.done(), "still no bolt");

  // every data-act in the html is handled
  for (const act of new Set([...h.matchAll(/data-act="([^"]+)"/g)].map(m => m[1]))) t.ok(["tick", "quiz", "clear", "clearYes", "clearNo"].includes(act), "handled act " + act);
};
