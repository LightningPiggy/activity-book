// Lightning Crossword: check the words/clues against the book, check many generated layouts,
// then solve the puzzle like a child (tap a square or clue, type letters) and check the bolt.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const GEN = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "../../../generator");

// CW_CLUES dicts from the book (English in book.py, the replacement in lang_da.py / lang_de.py / lang_es.py)
function bookClues(lang) {
  const src = fs.readFileSync(path.join(GEN, lang === "en" ? "book.py" : `lang_${lang}.py`), "utf8");
  const blocks = [...src.matchAll(/CW_CLUES = \{([\s\S]*?)\}/g)].map(m => m[1]);
  const block = lang === "en" ? blocks[0] : blocks[blocks.length - 1];
  return [...block.matchAll(/"([^"]+)":\s*"([^"]+)"/g)].map(m => [m[1], m[2]]);
}

// fake input element for q.input (the harness has no DOM)
const typeIn = (t, k, v) => {
  const el = {dataset: {cw: k}, value: v, closest: () => null};
  return t.LPQ.byId.crossword.input(el, t.ctx());
};

export default async (t, lang) => {
  const q = t.LPQ.byId.crossword, L = q.text[lang];

  // 1. words and clues are the book's
  const book = bookClues(lang);
  t.eq(book.length, 14, "book has 14 crossword clues");
  t.eq(L.words, book.map(b => b[0]), "words match the book");
  t.eq(L.clues, book.map(b => b[1]), "clues match the book");
  t.ok(L.words.every(w => (lang === "da" ? /^[A-ZÆØÅ]+$/ : /^[A-Z]+$/).test(w)), "words are capital letters (A-Z only outside Danish)");
  // the page's own texts that come from the book use the book's wording
  if (lang !== "en") {
    const tr = fs.readFileSync(path.join(GEN, `lang_${lang}.py`), "utf8");
    const bookTr = en => { const m = tr.match(new RegExp(`'${en}':\\s*'([^']+)'`)); return m && m[1]; };
    t.eq(L.title, bookTr("Lightning Crossword"), "title is the book's");
    t.eq(L.across, bookTr("Across"), "Across is the book's");
    t.eq(L.down, bookTr("Down"), "Down is the book's");
    // the book's instruction: its first sentence opens the lead, its second ends the side text
    const instr = bookTr("Use the clues to fill in the grid. Most of the answers are in the origin story!");
    const cut = instr.search(/[.!]\s/) + 1, s1 = instr.slice(0, cut).trim(), s2 = instr.slice(cut).trim();
    t.ok(L.lead.startsWith(s1), "lead starts with the book's instruction");
    t.ok(L.side.endsWith(s2), "side text ends with the book's line about the story");
    // no English left: every text differs from English (the word list only shares names)
    const en = q.text.en;
    for (const k of Object.keys(en)) {
      if (typeof en[k] === "string") t.ok(L[k] !== en[k], `${k} is translated`);
      if (typeof en[k] === "function") t.ok(L[k](1) !== en[k](1) && L[k](3) !== en[k](3), `${k}() is translated`);
    }
    t.ok(L.clues.every((c, i) => c !== en.clues[i]), "every clue is translated");
    t.ok(L.words.filter(w => !en.words.includes(w)).length >= (lang === "de" ? 4 : 5), "common-noun answers are in the page's language");
  }

  // 2. every generated layout is a valid crossword that fits a phone
  for (let seed = 1; seed <= 25; seed++) {
    t.reset(); t.state().seed = seed;
    t.render();
    const p = q.puzzle(t.ctx());
    if (!t.ok(p, `seed ${seed}: layout generated`)) continue;
    const errs = q.checkCW(p.layout, L.words);
    t.ok(!errs.length, `seed ${seed}: valid layout (${errs.join("; ")})`);
    t.eq(p.layout.map(x => x.w).sort(), [...L.words].sort(), `seed ${seed}: every word exactly once`);
    t.ok(p.W <= 11, `seed ${seed}: at most 11 squares wide (got ${p.W})`);
    // every word crosses another word, so it can be found
    for (const w of p.layout) t.ok(q.cellsOf(w).some(k => p.layout.some(o => o !== w && q.cellsOf(o).includes(k))), `seed ${seed}: ${w.w} crosses another word`);
    // numbers: in reading order 1..n, at word starts
    const nums = Object.entries(p.num).sort((a, b) => a[1] - b[1]);
    t.eq(nums.map(n => n[1]), nums.map((_, i) => i + 1), `seed ${seed}: numbers 1..n`);
    const order = nums.map(([k]) => k.split(",").map(Number));
    t.ok(order.every((c, i) => i === 0 || c[1] > order[i - 1][1] || (c[1] === order[i - 1][1] && c[0] > order[i - 1][0])), `seed ${seed}: numbered in reading order`);
    t.ok(p.layout.every(w => p.num[`${w.x},${w.y}`] === w.n), `seed ${seed}: each word has its start number`);
    // solution letters agree with each word
    t.ok(p.layout.every(w => q.cellsOf(w).map(k => p.sol[k]).join("") === w.w), `seed ${seed}: solution spells every word`);
  }
  // the same seed gives the same layout
  t.eq(JSON.stringify(q.makeCW(L.words, 99)), JSON.stringify(q.makeCW(L.words, 99)), "layout is deterministic");

  // 3. the html: one input per letter, clue buttons for every word
  t.reset();
  let h = t.render(), p = q.puzzle(t.ctx());
  t.eq(t.acts(h, "cell").length, Object.keys(p.sol).length, "one input per letter square");
  t.eq(t.acts(h, "clue").length, 14, "14 clue buttons");
  t.ok(h.includes(L.across) && h.includes(L.down), "Across and Down headings");
  for (const w of p.layout) t.ok(h.includes(`<b>${w.n}.</b>`), `clue number ${w.n} shown`);
  t.ok(!h.includes(p.layout[0].w + "<") , "answers are not in the html");
  t.ok(/maxlength="1"/.test(h), "cells take one letter");

  // 4. tapping: tap a crossing square twice switches direction
  const cross = Object.keys(p.sol).find(k => p.layout.filter(w => q.cellsOf(w).includes(k)).length === 2);
  const [cx, cy] = cross.split(",");
  t.click("cell", {x: cx, y: cy});
  const h1 = t.state().sel.h;
  t.click("cell", {x: cx, y: cy});
  t.eq(t.state().sel.h, !h1, "second tap switches across/down");

  // 5. a wrong letter is marked by Check, then fixed
  const w0 = p.layout[0];
  t.click("clue", {w: "0"});
  t.eq(t.state().sel, {x: w0.x, y: w0.y, h: w0.h}, "tapping a clue selects its first square");
  const first = q.cellsOf(w0)[0], wrongCh = w0.w[0] === "Q" ? "X" : "Q";
  typeIn(t, first, wrongCh.toLowerCase());
  t.eq(t.state().typed[first], wrongCh, "typed letter is stored in capitals");
  if (lang === "de" || lang === "es") { // an accented letter counts as the plain grid letter
    typeIn(t, first, "ó"); t.eq(t.state().typed[first], "O", "ó is stored as O");
    t.state().sel = {x: w0.x, y: w0.y, h: w0.h};
    typeIn(t, first, wrongCh.toLowerCase());
  }
  if (lang === "da") { typeIn(t, first, "å"); t.eq(t.state().typed[first], "Å", "å stays Å in Danish"); t.state().sel = {x: w0.x, y: w0.y, h: w0.h}; typeIn(t, first, wrongCh.toLowerCase()); }
  t.eq(t.state().sel, {x: w0.h ? w0.x + 1 : w0.x, y: w0.h ? w0.y : w0.y + 1, h: w0.h}, "typing moves to the next square of the word");
  t.click("check");
  h = t.render();
  t.ok(h.includes(L.wrong(1)), "check says 1 letter needs another look");
  t.ok(/class="cwc[^"]*\bno\b[^"]*" data-k="/.test(h), "wrong square is marked");
  t.ok(!t.done(), "no bolt yet");
  t.click("cell", {x: String(w0.x), y: String(w0.y)});
  typeIn(t, first, w0.w[0]);
  t.ok(!t.render().includes(" no\""), "mark goes away when the letter is changed");
  t.click("check");
  t.ok(t.render().includes(L.goodSoFar), "check praises right letters so far");

  // 6. solve like a child: tap each clue, type each letter of the word in order
  for (const w of [...p.layout].sort((a, b) => a.n - b.n)) {
    t.click("clue", {w: String(p.layout.indexOf(w))});
    for (const k of q.cellsOf(w)) {
      const s = t.state();
      t.eq(`${s.sel.x},${s.sel.y}`, k, `${w.w}: selection follows the word`);
      if (t.done()) break;
      typeIn(t, k, p.sol[k]);
    }
  }
  t.ok(t.done(), "bolt awarded when the crossword is full and right");
  h = t.render();
  t.ok(h.includes(L.done), "well-done message shown");
  t.eq(Object.keys(p.sol).filter(k => t.state().typed[k] !== p.sol[k]).length, 0, "every square is right");

  // 7. hints: pressing "Show a letter" for every square fills the grid but does not earn the bolt
  t.reset();
  t.click("new"); t.render();
  p = q.puzzle(t.ctx());
  const n = Object.keys(p.sol).length;
  for (let i = 0; i < n + 2; i++) t.click("reveal");
  t.ok(Object.keys(p.sol).every(k => t.state().typed[k] === p.sol[k]), "hints can fill the whole grid");
  t.ok(!t.done(), "no bolt for a grid made only of hints");
  h = t.render();
  t.ok(h.includes(L.tooMany) && !h.includes(L.done), "kind message asks the child to type letters themselves");
  t.eq(t.click("reveal"), false, "nothing left to reveal");
  // ... but up to half the letters as hints, the rest typed, earns it and the hints are mentioned kindly
  t.click("clear");
  t.eq(t.state().revealed.length, 0, "clear forgets the hints");
  const half = Math.floor(n / 2);
  for (let i = 0; i < half; i++) t.click("reveal");
  t.eq(t.state().revealed.length, half, `${half} hints used`);
  for (const k of Object.keys(p.sol)) if (t.state().typed[k] !== p.sol[k]) { const [x, y] = k.split(","); t.click("cell", {x, y}); typeIn(t, k, p.sol[k].toLowerCase()); }
  t.ok(t.done(), "solving with some hints earns the bolt");
  h = t.render();
  t.ok(h.includes(L.done) && h.includes(L.helped(half)), "hint count is explained kindly");

  // 8. clear empties the grid; a new puzzle gives a different layout
  t.click("clear");
  t.eq(Object.keys(t.state().typed).length, 0, "clear empties the grid");
  const before = JSON.stringify(q.puzzle(t.ctx()).layout);
  t.click("new"); t.render();
  t.ok(JSON.stringify(q.puzzle(t.ctx()).layout) !== before, "new puzzle has a new layout");

  // 9. changing language mid-puzzle: the old letters are dropped and the other language's puzzle works
  t.reset(); t.render();
  const pa = q.puzzle(t.ctx()), k0 = Object.keys(pa.sol)[0];
  typeIn(t, k0, pa.sol[k0]);
  const other = {en: "da", da: "de", de: "es", es: "en"}[lang];
  t.lang(other);
  h = t.render();
  const pb = q.puzzle(t.ctx());
  t.eq(Object.keys(t.state().typed).length, 0, "letters from the other language are cleared");
  t.eq(pb.layout.map(x => x.w).sort(), [...q.text[other].words].sort(), "the puzzle uses the new language's words");
  t.ok(h.includes(q.text[other].clues[0]), "clues are in the new language");
  t.lang(lang); t.render();
  t.ok(!t.done(), "no bolt from switching language");
};
