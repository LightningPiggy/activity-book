// Solve the puzzle by tapping first and last letters, in both modes and a few seeds.
// Checks the word lists and labels against the book: generator/book.py (en) and lang_<lang>.py (TR and SRC).
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const GEN = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..", "generator");
const book = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
const words = s => [...s.matchAll(/"([^"]+)"/g)].map(m => m[1]);
// the book's word list that starts with `start`: in book.py for en, else the SRC replacement right after the English list
function bookList(src, start, translated) {
  const i = src.indexOf(start);
  if (i < 0) return null;
  let j = src.indexOf("]", i);
  if (translated) { const k = src.indexOf("[", j); j = src.indexOf("]", k); return words(src.slice(k, j + 1)); }
  return words(src.slice(i, j + 1));
}

export default async (t, lang) => {
  const q = t.LPQ.byId.words, L = q.text[lang];
  const src = lang === "en" ? book : fs.readFileSync(path.join(GEN, `lang_${lang}.py`), "utf8");
  const tr = en => {
    if (lang === "en") return en;
    const lines = src.split("\n");
    for (let i = 0; i < lines.length - 1; i++) if (lines[i].trim() === `'${en}':`) return lines[i + 1].trim().replace(/^['"]|['"],$/g, "");
    return null;
  };
  const easyB = bookList(src, '["PIGGY", "SATS", "SAVE"', lang !== "en"), hardB = bookList(src, '["LIGHTNING", "BITCOIN", "HODLNAUT"', lang !== "en");
  t.ok(easyB && easyB.length === 10, `book's easy list found (${easyB})`);
  t.ok(hardB && hardB.length === 15, `book's hard list found (${hardB})`);
  if (easyB) t.eq(L.easyW, easyB, "easy words are the book's");
  if (hardB) t.ok(L.hardW.every(w => hardB.includes(w)), `hard words come from the book's list: ${L.hardW.filter(w => !hardB.includes(w))}`);
  t.eq(new Set(L.hardW).size, L.hardW.length, "no duplicate hard words");
  for (const w of [...L.easyW, ...L.hardW]) t.ok(/^[A-Z]+$/.test(w), `word ${w} is A-Z capitals`);
  t.ok(L.easyW.every(w => w.length <= 10) && L.hardW.every(w => w.length <= 12), "words fit the grid");
  // filler letters: A-Z, except Danish which also has its own letters (Æ Ø Å) like the book's grids
  t.ok((lang === "da" ? /^[A-ZÆØÅ]+$/ : /^[A-Z]+$/).test(L.filler), `filler letters ok: ${L.filler}`);
  // title and labels as in the book
  // same keys as English, no empty strings
  t.eq(Object.keys(L).sort(), Object.keys(q.text.en).sort(), "same text keys as English");
  for (const [k, v] of Object.entries(L)) if (typeof v === "string") t.ok(v.trim().length > 0, `${k} is not empty`);
  const low = s => (s || "").toLowerCase();
  t.eq(low(L.title), low(tr("Word search")), "title is the book's");
  t.eq(low(`${L.title}: ${L.easy}`), low(tr("Word Search: Easy")), "easy label is the book's");
  t.eq(low(`${L.title}: ${L.tricky}`), low(tr("Word Search: Brain-Buster")), "brain-buster label is the book's");
  if (lang !== "en") t.ok(L.side.includes(tr("The White Rabbit")), "White Rabbit named as in the book");

  // no grid may spell a rude or offensive word, in any direction: the list works, it is the printed book's too
  // (generator/puzzles.py), no word to find holds one, and none is in the first 300 puzzles of each level
  const rot = s => s.replace(/[A-Z]/g, c => String.fromCharCode((c.charCodeAt(0) - 52) % 26 + 65));
  const pz = fs.readFileSync(path.join(GEN, "puzzles.py"), "utf8"), from = pz.indexOf("NEVER = ");
  t.eq(q.never, rot(words(pz.slice(from, pz.indexOf('"rot13"', from))).join("")).split(" "), "the list is the printed book's");
  t.ok(q.never.length > 100 && q.never.every(w => /^[A-ZÆØÅ]{3,}$/.test(w)), "the list is read");
  const lines = g => { const n = g.length, out = []; for (let k = 0; k < n; k++) { out.push(g[k], g.map(r => r[k]).join("")); }
    for (let d = 1 - n; d < n; d++) { let a = "", b = ""; for (let y = 0; y < n; y++) { a += g[y][y + d] || ""; b += g[y][n - 1 - y - d] || ""; } out.push(a, b); }
    return out.flatMap(l => [l, [...l].reverse().join("")]); };
  for (const w of [...L.easyW, ...L.hardW]) for (const l of [w, [...w].reverse().join("")]) t.ok(!q.never.some(b => l.includes(b)), `${w} holds a word of the list`);
  for (const mode of ["easy", "tricky"]) { t.reset(); t.click("mode", {v: mode}); for (let seed = 1; seed <= 300; seed++) {
    t.state().seed = seed; const p = q.puzzle(t.ctx());
    if (!t.ok(p, `${mode}/${seed}: puzzle generated`)) continue;
    const all = lines(p.g), bad = q.never.filter(b => all.some(l => l.includes(b)));
    t.ok(!bad.length, `${mode}/${seed}: the grid spells ${bad.length} word(s) of the list`);
  } }

  for (const mode of ["easy", "tricky"]) for (const seed of [1, 2, 3]) {
    t.reset(); t.click("mode", {v: mode}); t.state().seed = seed;
    t.render();
    const p = q.puzzle(t.ctx());
    t.ok(p, `${mode}/${seed}: puzzle generated`);
    if (!p) continue;
    t.eq(Object.keys(p.placed).sort(), [...(mode === "easy" ? L.easyW : L.hardW)].sort(), `${mode}/${seed}: the language's words are placed`);
    t.ok(p.g.join("").split("").every(ch => L.filler.includes(ch) || (mode === "easy" ? L.easyW : L.hardW).some(w => w.includes(ch))), `${mode}/${seed}: grid uses the language's letters`);
    for (const [w, [x, y, ex, ey]] of Object.entries(p.placed)) { t.click("cell", {i: String(y * p.n + x)}); t.click("cell", {i: String(ey * p.n + ex)}); }
    t.eq(t.state().found.length, Object.keys(p.placed).length, `${mode}/${seed}: all words found`);
    t.render();
    t.ok(t.done(), `${mode}/${seed}: bolt awarded`);
  }
};
