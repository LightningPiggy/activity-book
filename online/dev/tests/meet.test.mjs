// Meet the Heroes: check every fact against the book, browse the gallery, and play the "Who is this?" game
// through clicks like a child (one wrong answer, the rest right), over several seeds.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ONLINE = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..");
const GEN = path.join(ONLINE, "..", "generator");
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;"})[c]);

export default async (t, lang) => {
  const q = t.LPQ.byId.meet, L = q.text[lang], names = t.LPQ.HERO_NAMES[lang];
  // Book text, with Python string continuations joined and escapes removed.
  const book = fs.readFileSync(path.join(GEN, "book.py"), "utf8").replace(/"\s*\n\s*"/g, "").replace(/\\"/g, "\"");
  // The book's translation for this language (lang_da.py, lang_de.py, lang_es.py).
  const tr = lang === "en" ? "" : fs.readFileSync(path.join(GEN, `lang_${lang}.py`), "utf8").replace(/\\'/g, "'").replace(/\\"/g, "\"");
  const src = lang === "en" ? book : tr;

  // ---- the book's data
  t.eq(q.KEYS.length, 22, "22 heroes");
  t.eq(new Set(q.KEYS).size, 22, "no hero twice");
  for (const k of q.KEYS) {
    t.ok(names[k], `name for ${k}`);
    t.ok(fs.existsSync(path.join(ONLINE, "img", "hero", k + ".webp")), `img/hero/${k}.webp exists`);
    t.ok(fs.existsSync(path.join(ONLINE, "img", "sil", k + ".webp")), `img/sil/${k}.webp exists`);
    t.ok(L.facts[k] && src.includes(L.facts[k]), `${lang} fact for ${k} is the book's text`);
  }
  t.eq(Object.keys(L.facts).sort(), [...q.KEYS].sort(), "a fact for every hero, and only those");
  // each English fact belongs to the right hero (not just somewhere in the book)
  const bookFacts = {};
  for (const m of book.matchAll(/colouring_page\(c, "([a-z]+)", "[^"]*",\s*"((?:[^"\\]|\\.|"(?=[^,)]))*)"/g)) bookFacts[m[1]] = m[2];
  for (const m of book.matchAll(/colouring_quad\(c, \[([^\]]+)\], "[^"]*",\s*\[([^\]]+)\]\)/g)) {
    const ks = [...m[1].matchAll(/"([a-z]+)"/g)].map(x => x[1]), fs2 = [...m[2].matchAll(/"([^"]+)"/g)].map(x => x[1]);
    ks.forEach((k, i) => { bookFacts[k] = fs2[i]; });
  }
  const craig = book.match(/\("craig", "([^)]*)"\)/);
  if (craig) bookFacts.craig = craig[1];
  for (const k of q.KEYS) t.eq(q.text.en.facts[k], bookFacts[k], `English fact for ${k} is the one on ${k}'s own book page`);
  // each translated text is the TR translation of its English text (lang_xx.py writes 'en':\n        'xx')
  if (lang !== "en") {
    const pairs = [["h", q.text.en.h, L.h], ["lead", q.text.en.lead, L.lead], ["odd", q.text.en.odd, L.odd], ["oddAns", q.text.en.oddAns, L.oddAns],
      ...q.KEYS.map(k => [k, q.text.en.facts[k], L.facts[k]]), ...q.GROUPS.map(([g]) => [g, q.text.en.groups[g], L.groups[g]])];
    for (const [k, e, d] of pairs) t.ok([`'${e}'`, `"${e}"`].some(qe => [`'${d}'`, `"${d}"`].some(qd => tr.includes(`${qe}:\n        ${qd}`))), `${lang} ${k} is the TR translation of the English`);
  }
  // groups match page_meet in book.py
  const meetSrc = book.slice(book.indexOf("def page_meet"), book.indexOf("def colouring_page"));
  const bookGroups = [...meetSrc.matchAll(/\("([^"]+)", \[([^\]]+)\]\)/g)].map(m => [m[1], [...m[2].matchAll(/"([a-z]+)"/g)].map(x => x[1])]);
  t.eq(bookGroups.length, 3, "book has 3 hero groups");
  bookGroups.forEach(([gname, keys], i) => {
    t.eq(q.GROUPS[i][1], keys, `group ${gname} has the book's heroes in order`);
    const gl = L.groups[q.GROUPS[i][0]];
    t.ok(lang === "en" ? gl === gname : [`'${gl}'`, `"${gl}"`].some(x => tr.includes(`'${gname}':\n        ${x}`)), `group title ${gl} is the book's`);
  });
  for (const k of ["lead", "odd", "oddAns"]) t.ok(src.includes(L[k]), `${k} is the book's text`);
  t.ok(book.includes(`a["meet"] = "${q.text.en.oddAns}"`), "odd-one-out answer matches answers_text()");
  if (lang !== "en") t.ok([`'${L.oddAns}'`, `"${L.oddAns}"`].some(x => tr.includes(`'${q.text.en.oddAns}':\n        ${x}`)), `${lang} answer is the TR translation`);

  // ---- every generated game is valid
  for (let seed = 1; seed <= 60; seed++) {
    const rs = q.makeRounds(seed);
    t.eq(rs.length, 6, `seed ${seed}: 6 rounds`);
    t.eq(new Set(rs.map(r => r.k)).size, 6, `seed ${seed}: 6 different heroes`);
    t.eq(JSON.stringify(q.makeRounds(seed)), JSON.stringify(rs), `seed ${seed}: same seed, same game`);
    for (const r of rs) {
      t.ok(q.KEYS.includes(r.k), `seed ${seed}: real hero ${r.k}`);
      t.eq(r.opts.length, 3, `seed ${seed}: 3 choices`);
      t.eq(new Set(r.opts).size, 3, `seed ${seed}: choices differ`);
      t.eq(r.opts.filter(o => o === r.k).length, 1, `seed ${seed}: right answer offered once`);
      t.ok(r.opts.every(o => q.KEYS.includes(o)), `seed ${seed}: choices are heroes`);
      for (const a of r.opts) for (const b of r.opts) if (a !== b) t.ok(!q.ALIKE.some(g => g.includes(a) && g.includes(b)), `seed ${seed}: ${a} and ${b} look too alike to share a round`);
    }
  }
  t.ok(JSON.stringify(q.makeRounds(1)) !== JSON.stringify(q.makeRounds(2)), "new seed gives a new game");

  // ---- gallery: tap every hero, read its fact, close it
  t.reset();
  let h = t.render();
  const cards = t.acts(h, "open");
  t.eq(cards.map(c => c.k), q.KEYS, "gallery shows every hero card");
  for (const g of q.GROUPS) t.ok(h.includes(esc(L.groups[g[0]])), `group heading ${g[0]} shown`);
  for (const c of cards) {
    t.click("open", {k: c.k});
    h = t.render();
    t.ok(h.includes(esc(L.facts[c.k])), `tapping ${c.k} shows its fact`);
    t.ok(h.includes(`img/hero/${c.k}.webp" alt="${esc(names[c.k])}"`), `big picture of ${c.k} with its name`);
    const g = q.GROUPS.find(x => x[1].includes(c.k)), gi = q.GROUPS.indexOf(g), next = q.GROUPS[gi + 1];
    const at = h.indexOf("mt-big");
    t.ok(at > h.indexOf(`data-k="${g[1][g[1].length - 1]}"`) && (!next || at < h.indexOf(esc(L.groups[next[0]]))), `${c.k}'s big card opens under its own group`);
    t.ok(h.includes(`data-focus='[data-act="open"][data-k="${c.k}"]'`), `Close sends focus back to ${c.k}'s card`);
  }
  t.click("close"); h = t.render();
  t.ok(!h.includes("mt-big"), "close hides the big card");
  t.ok(!h.includes(esc(L.oddAns)), "odd-one-out answer hidden at first");
  t.click("odd"); h = t.render();
  t.ok(h.includes(esc(L.oddAns)), "odd-one-out answer shown after tap");
  t.ok(!t.done(), "no bolt just for browsing");

  // ---- play the game like a child
  t.click("view", {v: "game"});
  for (let game = 0; game < 3; game++) {
    if (game === 1) t.click("mode", {v: "sil"});
    const st = t.state();
    t.eq(st.rounds, q.makeRounds(st.seed), `game ${game}: rounds come from the seed`);
    for (let i = 0; i < 6; i++) {
      h = t.render();
      const r = t.state().rounds[i];
      t.ok(h.includes(`img/${t.state().mode === "sil" ? "sil" : "hero"}/${r.k}.webp`), `game ${game} round ${i}: shows the hero's ${t.state().mode}`);
      t.ok(!h.includes(esc(L.facts[r.k])), `game ${game} round ${i}: fact not given away before answering`);
      const opts = t.acts(h, "pick").map(o => o.k);
      t.eq(opts, r.opts, `game ${game} round ${i}: the 3 name buttons`);
      for (const o of opts) t.ok(h.includes(`>${esc(names[o])}</button>`), `name ${o} shown on its button`);
      t.eq(t.acts(h, "next").length, 0, "no Next before answering");
      const wrong = opts.find(o => o !== r.k);
      const choice = game === 0 && i === 0 ? wrong : r.k;
      t.click("pick", {k: choice});
      t.click("pick", {k: r.k}); // a second tap is ignored
      h = t.render();
      if (choice === r.k) t.ok(h.includes(esc(t.ctx().G.right)), "right answer praised");
      else t.ok(h.includes(esc(L.itWas(names[r.k]))) && h.includes("opt wrong"), "wrong answer shows the right hero kindly");
      t.ok(h.includes(esc(L.facts[r.k])), "fact explained after answering");
      t.eq(t.acts(h, "next").length, 1, "Next button after answering");
      if (game === 0 && i === 5) t.ok(!t.done(), "no bolt before the last round is finished");
      t.click("next");
    }
    h = t.render();
    const score = game === 0 ? 5 : 6;
    t.eq(t.state().answers.filter(Boolean).length, score, `game ${game}: score`);
    t.ok(h.includes(esc(L.done(score, 6))), `game ${game}: score shown`);
    t.ok(t.done(), `game ${game}: bolt awarded`);
    const seed = t.state().seed;
    t.click("again");
    t.eq(t.state().seed, seed + 1, "play again uses a new seed");
    t.eq(t.state().i, 0, "play again starts at round 1");
  }
  t.click("view", {v: "meet"});
  t.ok(t.render().includes('data-act="open"'), "back to the gallery");
};
