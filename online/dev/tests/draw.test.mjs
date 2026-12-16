// Invent your own hero: check the prompts against the book page, type into each box like a child,
// use the idea buttons, and check everything is saved (ctx.save) and shown safely. No bolt (creative quest).
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..");
const book = fs.readFileSync(path.join(ROOT, "generator", "book.py"), "utf8");
const langSrc = Object.fromEntries(["da", "de", "es"].map(l => [l, fs.readFileSync(path.join(ROOT, "generator", `lang_${l}.py`), "utf8")]));
// the translation of an English string from lang_<l>.py's TR dict (key line followed by the value line)
const tr = (l, en) => {
  const lines = langSrc[l].split("\n");
  for (let i = 0; i < lines.length - 1; i++) {
    const m = lines[i].trim().match(/^(['"])(.*)\1:\s*$/);
    if (m && m[2].replace(/\\'/g, "'") === en) { const v = lines[i + 1].trim().match(/^(['"])(.*)\1,?\s*$/); return v && v[2]; }
  }
  return null;
};

export default async (t, lang) => {
  const q = t.LPQ.byId.draw;
  t.eq([q.id, q.group, q.hero, q.bolt], ["draw", "create", "love", false], "registration");

  // the book page's four prompts and texts
  const m = book.match(/def page_draw_hero[\s\S]*?fields = \[([^\]]*)\]/);
  t.ok(m, "found page_draw_hero fields in book.py");
  const bookFields = m ? [...m[1].matchAll(/"([^"]*)"/g)].map(x => x[1]) : [];
  t.eq(bookFields.length, 4, "book has four prompts");
  const want = lang === "en" ? bookFields : bookFields.map(s => tr(lang, s));
  t.eq(q.text[lang].labels, want.map(s => s && s.replace(/:$/, "")), "labels match the book");
  for (const k of ["h", "kind", "lead"]) {
    const en = q.text.en[k];
    t.ok(book.includes(`"${en}"`) || book.includes(en.split(". ")[0]), `en.${k} is from the book`);
    if (lang !== "en") t.eq(q.text[lang][k], tr(lang, en), `${lang}.${k} is the book's translation`);
  }
  t.ok(book.includes("Draw your hero holding this sign!") && q.text.en.drawLead.startsWith("Draw your hero holding this sign!"), "sign prompt from the book");
  if (lang !== "en") { const s = tr(lang, "Draw your hero holding this sign!"); t.ok(s && q.text[lang].drawLead.startsWith(s), `${lang} sign prompt from the book`); }
  t.ok(book.includes('"21,000"'), "book's sign shows 21,000");

  // first render: empty boxes, the pad, the safety warning, no bolt
  t.reset();
  let h = t.render();
  const L = q.text[lang];
  for (const f of q.FIELDS) t.ok(h.includes(`data-f="${f}"`) && h.includes(`id="dh-${f}"`), `box for ${f}`);
  t.eq(t.acts(h, "idea").map(a => a.f), q.FIELDS, "one idea button per box");
  t.ok(h.includes('data-pad="draw-hero"') && h.includes('width="900"') && h.includes('height="700"'), "drawing pad draw-hero 900x700");
  t.ok(h.includes('class="warn"') && L.warn.length > 20, "real-name warning shown");
  t.ok(/real name|rigtige navn|echten Namen|nombre real/.test(L.warn), "warning mentions real name");
  t.ok(h.includes(L.empty), "card shows empty fields");
  const bg = decodeURIComponent(q.template(t.ctx()).split(",").slice(1).join(","));
  t.ok(bg.includes(lang === "en" ? "21,000" : "21.000") && bg.includes(">sats<"), "pad template shows the sats sign");
  // the bolt outline uses the book's BOLT points, drawn like bolt(): width 0.7 x height
  const bm = book.match(/^BOLT = \[(.*)\]$/m);
  t.ok(bm, "found BOLT in book.py");
  const bookBolt = bm ? [...bm[1].matchAll(/\(([\d.]+), ([\d.]+)\)/g)].map(x => [+x[1], +x[2]]) : [];
  t.eq(q.BOLT, bookBolt, "bolt points are the book's");
  t.eq(q.boltPath(450, 0, 100), "M458 0 L423 58 L447 58 L437 100 L478 40 L454 40 L470 0 Z", "bolt path: book shape, y flipped");
  t.ok(bg.includes(q.boltPath(450, 48, 104)), "template draws the bolt");

  // every data-act has a handler; idea keeps focus on its own button (no phone keyboard popping up)
  for (const a of [...h.matchAll(/data-act="([^"]+)"/g)].map(x => x[1])) t.ok(["idea", "clear"].includes(a), `handled act ${a}`);
  for (const a of t.acts(h, "idea")) t.eq(a.focus, `#dh-idea-${a.f}`, `idea ${a.f} refocuses its button`);
  t.ok(h.includes(`id="dh-idea-nym"`), "idea button has the id it refocuses");

  // a child types into every box (fake input elements, as the browser would pass them)
  const animal = {en: "a fox", da: "en ræv", de: "ein Fuchs", es: "un zorro"}, goal = {en: "a bike", da: "en cykel", de: "ein Fahrrad", es: "una bici"};
  const typed = {nym: "SparkyZap7", animal: animal[lang], power: "<b>flies & zaps</b>", goal: goal[lang]};
  for (const f of q.FIELDS) {
    const el = {dataset: {f}, value: typed[f], closest: () => null};
    const r = q.input(el, t.ctx());
    t.ok(r !== true, `${f}: typing does not re-render (keeps focus)`);
  }
  t.eq(t.ctx().load("fields", {}), typed, "all prompts saved with ctx.save");
  h = t.render();
  t.ok(h.includes('value="SparkyZap7"'), "nym shown back in its box");
  t.ok(h.includes("&lt;b&gt;flies &amp; zaps&lt;/b&gt;") && !h.includes("<b>flies"), "typed text is escaped");
  t.ok(!h.includes(L.empty), "card filled in");

  // too long text is cut to the max length
  const long = {dataset: {f: "goal"}, value: "x".repeat(100), closest: () => null};
  q.input(long, t.ctx());
  t.eq(long.value.length, q.MAXLEN, "long text cut in the box");
  t.eq(t.ctx().load("fields", {}).goal.length, q.MAXLEN, "long text cut when saved");
  // unknown inputs are ignored
  q.input({dataset: {f: "evil"}, value: "x", closest: () => null}, t.ctx());
  t.ok(!("evil" in t.ctx().load("fields", {})), "unknown field ignored");

  // idea buttons fill in a suggestion from the list, never the same as before
  for (const f of q.FIELDS) {
    const list = L.ideas[f];
    t.eq(new Set(list).size, list.length, `${f}: ideas are all different`);
    let prev = t.ctx().load("fields", {})[f];
    for (let i = 0; i < list.length + 2; i++) {
      t.click("idea", {f});
      const now = t.ctx().load("fields", {})[f];
      t.ok(list.includes(now), `${f}: idea from the list`);
      t.ok(now !== prev, `${f}: idea changed`);
      t.ok(now.length <= q.MAXLEN, `${f}: idea fits the box (${now})`);
      prev = now;
    }
    t.ok(t.render().includes(`value="${t.LPQ.esc(prev)}"`), `${f}: idea shown in the box`);
  }
  t.ok(L.ideas.nym.every(n => /^[A-Za-zÆØÅæøåÄÖÜäöüßÑñÁÉÍÓÚáéíóú0-9]+$/.test(n)), "nym ideas are nym-like (no spaces)");
  if (lang === "de" || lang === "es") {
    t.ok(L.ideas.nym.every(n => /^[A-Za-z0-9]+$/.test(n)), `${lang} nym ideas are plain A-Z (no umlauts, ß or accents)`);
    // no English or Danish left: every text differs from en and da (short cognates like "Idea" excepted)
    const flat = o => typeof o === "string" ? [o] : Object.values(o).flatMap(flat);
    const other = new Set([...flat(q.text.en), ...flat(q.text.da)]);
    const same = flat(L).filter(s => other.has(s) && s.length > 6 && !/^[A-Za-z]+\d*$/.test(s));
    t.eq(same, [], `${lang}: no English or Danish text left`);
  }

  // emoji are never cut in half
  const emo = {dataset: {f: "nym"}, value: "x".repeat(59) + "\u{1F437}", closest: () => null};
  q.input(emo, t.ctx());
  t.eq(emo.value, "x".repeat(59), "half an emoji is dropped");

  // "clear my words" empties every box and the card
  t.click("clear");
  t.eq(t.ctx().load("fields", null), {}, "clear empties the saved words");
  h = t.render();
  for (const f of q.FIELDS) t.ok(h.includes(`id="dh-${f}" data-f="${f}"`) && new RegExp(`id="dh-${f}"[^>]*value=""`).test(h), `${f} box empty after clear`);
  t.eq((h.match(new RegExp(L.empty.replace(/[()]/g, "\\$&"), "g")) || []).length, 4, "card empty after clear");
  t.click("idea", {f: "animal"});
  t.ok(L.ideas.animal.includes(t.ctx().load("fields", {}).animal), "ideas work after clear");

  // creative quest: never a bolt
  t.ok(!t.done(), "no bolt for a creative quest");
};
