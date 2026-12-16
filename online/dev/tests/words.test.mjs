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
