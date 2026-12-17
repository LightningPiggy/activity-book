// Piggy Pips: checks the word lists and answers against the book source, the coin-to-word mechanism
// (4 flips, heads = 8/4/2/1, tails = 0) for all 16 words, the randomness maths, and plays it like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const GEN = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..", "generator");
const listFrom = (src, re) => { const m = src.match(re); return m ? [...m[1].matchAll(/"([^"]+)"/g)].map(x => x[1]) : null; };

export default async (t, lang) => {
  const q = t.LPQ.byId.pips, L = t.ctx().L;
  t.eq([q.id, q.group, q.hero, q.bolt], ["pips", "bitcoin", "chicken", true], "registration");

  // --- book data
  const book = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
  const enWords = listFrom(book, /PIP_WORDS = \[([^\]]+)\]/);
  t.eq(enWords && enWords.length, 16, "book has 16 PIP_WORDS");
  const trs = {};   // the book's own translation file for each other language
  for (const l of ["da", "de", "es"]) {
    const src = fs.readFileSync(path.join(GEN, `lang_${l}.py`), "utf8");
    const words = listFrom(src, /'''PIP_WORDS = \[[^\]]+\]''',\s*'''PIP_WORDS = \[([^\]]+)\]'''/);
    t.eq(words && words.length, 16, `lang_${l} has 16 PIP_WORDS`);
    if (l !== "da") t.ok(words.every(w => (l === "es" ? /^[A-ZÁÉÍÓÚÑÜ]+$/ : /^[A-Z]+$/).test(w)), `lang_${l} PIP_WORDS are capitals`);
    const warnM = src.match(/'PRACTICE ONLY! This is a game\.[^']*':\s*'([^']+)'/);
    t.ok(!!warnM, `lang_${l} translates the book's warning`);
    // the book's translation of an English string (key and value may be '...' or "...")
    const tr = en => { const e = en.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); const m = src.match(new RegExp(`(['"])${e}\\1:\\s*(['"])((?:(?!\\2).)*)\\2`)); return m ? m[3] : null; };
    trs[l] = {words, warn: warnM && warnM[1], tr};
  }
  if (lang !== "en") {   // strings the quest shares with the book page must be the book's own
    const tr = trs[lang].tr, need = en => { const v = tr(en); t.ok(!!v, `lang_${lang} translates "${en.slice(0, 30)}"`); return v || "\u0000"; };
    t.eq(L.h, need("Piggy Pips: Randomness Lab"), "title is the book's");
    t.eq(L.lead, need("A Bitcoin key starts with a secret number that nobody can guess. At the Piggy Pips workshop, smart savers make one by drawing words from a bowl. Let's try with a coin!"), "lead is the book's");
    t.eq(L.s2, need("2. Make a practice secret"), "section 2 heading is the book's");
    t.eq(L.s3, need("3. Mind-blowing maths"), "section 3 heading is the book's");
    t.eq(L.heads + ":", need("Heads:"), "heads word is the book's");
    t.eq(L.tails + ":", need("Tails:"), "tails word is the book's");
    const write = need("Write H for heads or T for tails. Never pick the side you like: let the coin decide!");
    t.ok(new RegExp(`\\b${L.H}\\b[^.]*${L.heads}`, "i").test(write) && new RegExp(`\\b${L.T}\\b[^.]*${L.tails}`, "i").test(write), "coin letters are the book's");
    t.ok(L.dieTip.endsWith(write.split(/(?<=\.) /).pop()), "never-pick sentence is the book's");
    for (const [k, en] of [["a", "a) With 16 words, how many different 2-word secrets can you make? (16 x 16)"], ["b", "b) How many different 3-word secrets?"], ["c", "c) Each real Bitcoin word is like 11 coin flips. How many flips for 11 words?"]])
      t.eq(L.mq.find(m => m[0] === k)[1], need(en), `maths question ${k} is the book's`);
    // numbers in this language's style, and no English left
    t.ok(L.mq[1][2].includes("4.096") && L.bit.includes("2.048"), "thousands written with a dot");
    t.ok(L.madeWhy("4.096").includes("4.096"), "madeWhy shows the number it is given");
    const all = JSON.stringify(Object.values(L).map(v => typeof v === "function" ? v(1, 2) : v));
    t.ok(!/\b(the|and|you|your|coin|flip|heads|tails|word|secret)\b/i.test(all), "no English words left");
    t.ok(lang === "da" || !/[æøå]/i.test(all), "no Danish letters left");
  }
  const bookWords = lang === "en" ? enWords : trs[lang].words;
  t.eq(L.words, bookWords, "word list matches the book");
  t.eq(L.words.length, 16, "16 words");
  t.ok(/for k, v in enumerate\(\[8, 4, 2, 1\]\)/.test(book), "book boxes are 8, 4, 2, 1");
  t.eq(q.VALUES, [8, 4, 2, 1], "quest boxes are 8, 4, 2, 1");
  t.ok(/for r in range\(3\)/.test(book), "book has 3 word rows");
  t.ok(book.includes(`{16 * 16} b) {16 ** 3:,} c) {11 * 11} flips`), "book answers_text is 16*16, 16**3, 11*11");
  t.eq(q.MATH, {a: 256, b: 4096, c: 121}, "maths answers");
  // the quest's warning is the book's warning (page -> "page" wording is the only change)
  const bookWarn = lang === "en" ? "PRACTICE ONLY! This is a game." : trs[lang].warn.split(/(?<=[.!]) /).slice(0, 2).join(" ");
  t.ok(L.warn.startsWith(bookWarn), "warning text from the book");
  if (lang !== "en") {   // only "book" -> "page" may differ: the last sentence is the book's word for word
    const last = trs[lang].warn.split(/(?<=[.!]) /).pop();
    t.ok(L.warn.endsWith(last), "warning's last sentence is the book's");
  }

  // --- every flip pattern gives the right word number
  const seen = new Set();
  for (let n = 0; n < 16; n++) {
    const four = [8, 4, 2, 1].map(v => (n & v) ? "H" : "T");
    t.eq(q.wordIndex(four), n, `flips ${four.join("")} -> ${n}`);
    seen.add(q.wordIndex(four));
  }
  t.eq(seen.size, 16, "every word can be reached");
  t.eq(q.wordIndex(["T", "T", "T", "T"]), 0, "all tails = word 0");
  t.eq(q.wordIndex(["H", "H", "H", "H"]), 15, "all heads = word 15");

  // --- randomness maths (check against brute force for 20 flips)
  let c4 = 0, half = 0, sw13 = 0;
  for (let m = 0; m < 1 << 20; m++) {
    let run = 1, best = 1, ones = m & 1, sw = 0;
    for (let i = 1; i < 20; i++) { const b = (m >> i) & 1, p = (m >> (i - 1)) & 1; ones += b; if (b === p) run++; else { run = 1; sw++; } if (run > best) best = run; }
    if (best >= 4) c4++; if (ones === 10) half++; if (sw >= 13) sw13++;
  }
  const N = 1 << 20;
  t.ok(Math.abs(q.pStreak(20, 4) - c4 / N) < 1e-12, "streak probability is exact");
  t.ok(Math.abs(q.pExactHalf(20) - half / N) < 1e-12, "exactly-half probability is exact");
  t.ok(Math.abs(q.pSwitchesAtLeast(20, 13) - sw13 / N) < 1e-12, "switch probability is exact");
  t.eq(Math.round(q.pStreak(20, 4) * 10), 8, "about 8 in 10 get a streak of 4+");
  t.eq(Math.round(q.pExactHalf(20) * 100), 18, "about 18 in 100 are exactly half");
  const st = q.stats(["H", "H", "T", "T", "T", "T", "H"]);
  t.eq([st.longest, st.switches, st.heads, st.tails], [4, 2, 3, 4], "stats");

  // --- number parsing in both styles
  for (const [s, v] of [["4096", 4096], ["4,096", 4096], ["4.096", 4096], [" 4 096 ", 4096], ["256", 256], ["abc", null], ["", null]]) t.eq(q.parseNum(s), v, `parse "${s}"`);

  // --- no virtual coin: the quest never draws a random flip itself
  const src = fs.readFileSync(path.join(GEN, "..", "online", "quests", "pips.js"), "utf8");
  t.ok(!/Math\.random|ctx\.rng|crypto/.test(src), "no virtual coin flip in the quest");

  // --- play: 1) made-up flips, like a human (alternating a lot)
  let h = t.render();
  t.ok(h.includes('class="warn"'), "warning shown");
  t.eq(t.acts(h, "fake").filter(a => a.v === "H" || a.v === "T").length, 2, "heads/tails buttons for made-up flips");
  t.ok(!t.acts(h, "real").length, "real-coin test waits for the made-up flips");
  const human = "HTHHTHTTHTHTHHTHTTHT".split("");
  human.forEach(v => t.click("fake", {v}));
  t.click("fake", {v: "H"});
  t.eq(t.state().fake.length, 20, "made-up flips stop at 20");
  h = t.render();
  t.ok(h.includes(L.fakeHuman), "human-made flips get caught");
  t.ok(h.includes(t.ctx().esc(L.streakNo(2, 8))), "streak explanation shown");
  t.ok(h.includes(L.switchMany(15)), "switch explanation shown");
  t.click("fake", {v: "undo"}); t.eq(t.state().fake.length, 19, "undo");
  t.click("fake", {v: "T"});
  // real coin flips (a typical real run with a streak of 5)
  "HHTHHHHHTTHTTTHTHHTT".split("").forEach(v => t.click("real", {v}));
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.realHead(11, 9))), "real coin result shown");
  t.ok(h.includes(t.ctx().esc(L.compare(2, 5))), "made-up vs real compared");
  t.ok(!t.done(), "no bolt for the randomness test alone");
  // a made-up sequence that looks random gets praise
  t.click("fake", {v: "clear"}); t.eq(t.state().real, [], "clearing made-up flips clears the real ones");
  "HHTHHHHHTTHTTTHTHHTT".split("").forEach(v => t.click("fake", {v}));
  h = t.render();
  t.ok(h.includes(L.fakeRandom), "random-looking flips get praise");

  // --- play: 2) make a practice secret with real flips (book mechanism)
  const tries = [[11, 0, 15], [3, 12, 7], [5, 9, 14]];
  for (const want of tries) {
    t.click("flip", {v: "clear"});
    t.render();
    for (const n of want) for (const v of [8, 4, 2, 1]) {
      h = t.render();
      t.ok(t.acts(h, "flip").some(a => a.v === "H"), "flip buttons available");
      if (want === tries[0] && t.state().flips.length === 11) t.ok(!t.done(), "no bolt before the 12th real flip");
      t.click("flip", {v: (n & v) ? "H" : "T"});
    }
    t.click("flip", {v: "H"});
    t.eq(t.state().flips.length, 12, "3 words = 12 flips, no more");
    h = t.render();
    const words = want.map(n => bookWords[n]);
    t.ok(h.includes(t.ctx().esc(words.join(" · "))), `secret ${words.join(" ")} shown`);
    for (const n of want) t.ok(h.includes(`= ${n} &rarr;`), `total ${n} shown`);
    t.ok(t.done(), "bolt awarded after the coin-to-word activity");
  }
  // undo in the middle
  t.click("flip", {v: "clear"}); t.click("flip", {v: "H"}); t.click("flip", {v: "T"}); t.click("flip", {v: "undo"});
  t.eq(t.state().flips, ["H"], "undo a flip");

  // --- play: 3) maths, typed like a child in both number styles
  const inp = (m, value) => q.input({dataset: {m}, value, closest: () => null}, t.ctx());
  inp("a", "250"); h = t.render(); t.ok(h.includes(L.mNo), "wrong answer gets a kind try-again");
  inp("a", "256"); inp("b", lang === "en" ? "4,096" : "4.096"); inp("c", "121");
  h = t.render();
  t.eq((h.match(/class="ans ok"/g) || []).length, 3, "all three maths answers accepted");
  for (const [, , why] of L.mq) t.ok(h.includes(t.ctx().esc(why)), "maths explanation shown");

  // --- language switch keeps the secret (stored as H/T, shown in this language)
  t.lang(lang === "en" ? "da" : "en"); h = t.render(); t.lang(lang);
  t.ok(h.length > 0, "renders after a language switch");
};
