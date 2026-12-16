// Bitcoin's Magic Numbers: check the numbers against the book, then solve it like a child would
// (wrong tries, typed answers in local style, picked choices, tapping "Halve it!") and check the bolt.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const BOOK = fs.readFileSync(path.resolve(HERE, "../../../generator/book.py"), "utf8");
const LANGF = Object.fromEntries(["da", "de", "es"].map(l => [l, fs.readFileSync(path.resolve(HERE, `../../../generator/lang_${l}.py`), "utf8")]));
const DA = LANGF.da;

export default async (t, lang) => {
  const q = t.LPQ.byId.magic, L = t.ctx().L, G = t.ctx().G;
  const byId = Object.fromEntries(q.QS.map(x => [x.id, x]));

  // ---- the book's answers (answers_text(): a["magic"]) evaluated here
  const m = BOOK.match(/a\["magic"\] = \(f"1\) a\) \{60 \/\/ 10\} b\) \{6 \* 24\} c\) \{6 \* 24 \* 14:,\} blocks  2\) ([0-9., ]+)  "\s*f"3\) \{100 \* 210_000:,\}  4\) a\) \{10_500_000 \/\/ 2:,\} b\) \{10_500_000 \/\/ 4:,\} bitcoin"\)/);
  t.ok(m, "book answer line for magic found unchanged");
  t.eq(byId.hour.a, Math.floor(60 / 10), "a) blocks in an hour = 6");
  t.eq(byId.day.a, 6 * 24, "b) blocks in a day = 144");
  t.eq(byId.fort.a, 6 * 24 * 14, "c) blocks in two weeks = 2016");
  t.eq(byId.fort.a, 2016, "difficulty adjustment is 2016 blocks");
  t.eq(byId.total.a, 100 * 210000, "100 x 210,000");
  t.eq(byId.total.a, 21000000, "21 million");
  t.eq(byId.era2.a, Math.floor(10500000 / 2), "era 2 = 5,250,000");
  t.eq(byId.era3.a, Math.floor(10500000 / 4), "era 3 = 2,625,000");
  if (m) t.eq(q.STAIR.join(", "), m[1].trim(), "staircase matches the book's answer");
  t.eq(q.STAIR, [50, 25, 12.5, 6.25, 3.125], "staircase values");
  for (let i = 1; i < q.STAIR.length; i++) t.eq(q.STAIR[i] * 2, q.STAIR[i - 1], `step ${i + 1} is half of step ${i}`);
  for (const [l, f] of Object.entries(LANGF)) t.ok(f.includes("2) 50; 25; 12,5; 6,25; 3,125"), `${l} answers use decimal commas`);
  t.ok(BOOK.includes("Every 210,000 blocks (about 4 years)") && BOOK.includes("10,500,000 bitcoin"), "book facts: 210,000 blocks per era, 10,500,000 in era 1");
  t.eq(10500000, 50 * 210000, "era 1 treasure = 50 x 210,000");

  // every choice list holds the right answer exactly once, and no duplicates
  for (const x of q.QS) {
    t.eq(x.opts.filter(v => v === x.a).length, 1, `${x.id}: right answer among the choices once`);
    t.eq(new Set(x.opts).size, 3, `${x.id}: three different choices`);
  }

  // ---- the wording is the book's (English in book.py, Danish/German/Spanish in lang_da/de/es.py)
  // join Python's implicit string concatenation ("..." "...") so long sentences can be found
  const src = (lang === "en" ? BOOK : LANGF[lang]).replace(/(["'])\s*\n\s*\1/g, "");
  const flat = s => s.replace(/×/g, "x").replace(/\s+/g, " ");
  const quoted = s => flat(src).includes(flat(s));
  for (const k of ["lead", "s2Lead", "s3Lead", "s4Lead"]) t.ok(src.includes(L[k]), `${k} is the book's text`);
  for (const id of ["hour", "day", "fort", "era2", "era3"]) t.ok(src.includes(L.qs[id][0]), `${id} question is the book's text`);
  t.ok(quoted(L.qs.total[0]), "100 x 210,000 is the book's text");
  t.ok(src.includes(L.qs.total[1]), "'and not one more' is the book's text");
  for (const k of ["s1", "s2", "s3", "s4"]) t.ok(src.includes(L[k]), `${k} heading is the book's text`);
  // (the Danish book has a shorter card fact, so the Danish quest keeps its own fuller sentence)
  if (lang !== "da") t.ok(src.includes(L.fact), "fact is the book's text");
  // s1Lead and s1Note may extend the book's (shorter) translation, but must start with it
  if (lang !== "en") {
    const tr = en => { const m = src.match(new RegExp(en.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/'/g, "\\\\?'") + `["']:\\s*\\n?\\s*(["'])(.*?)\\1,`)); return m && m[2]; };
    for (const [k, en] of [["s1Lead", t.LPQ.byId.magic.text.en.s1Lead], ["s1Note", t.LPQ.byId.magic.text.en.s1Note]]) {
      const b = tr(en);
      t.ok(b, `${k}: book translation found`);
      if (b) t.ok(L[k].startsWith(b.replace(/[.!]$/, "")), `${k} starts with the book's text`);
    }
    // no English or Danish left over
    const all = JSON.stringify(L) + [L.era(2), L.stepWhy(50, 25), L.stairWhy("a", "b"), L.progress(1, 7)].join(" ");
    if (lang !== "da") t.ok(!/\b(the|and|blocks|blokke|svar|halvér|Tjek)\b/i.test(all), `${lang}: no English or Danish words left`);
  }
  // numbers in the explanations are the right answers in local format
  const fmt = n => t.ctx().num(n);
  for (const x of q.QS) if (x.id !== "hour") t.ok(L.qs[x.id][2].includes(fmt(x.a)), `${x.id}: explanation says ${fmt(x.a)}`);
  if (lang !== "en") t.ok(!/\d\.\d{1,2}\b(?!\d)/.test(L.s3Lead), `${lang} decimals use a comma`);
  // the units are the book's words for blocks and bitcoin in this language
  if (lang !== "en") {
    const ans = src.match(/a\["magic"\] = \(f"1\) a\) \{60 \/\/ 10\} b\) \{6 \* 24\} c\) \{\w+\(6 \* 24 \* 14\)\} (\S+)  2\)[^]*?\{\w+\(10_500_000 \/\/ 4\)\} (\S+)"\)/);
    t.ok(ans, `${lang}: book answer line for magic found`);
    if (ans) {
      for (const id of ["hour", "day", "fort"]) t.eq(L.qs[id][1], ans[1], `${id} unit is the book's word for blocks`);
      for (const id of ["era2", "era3"]) t.eq(L.qs[id][1], ans[2], `${id} unit is the book's word for bitcoin`);
    }
  }

  // ---- number reading
  for (const [s, v] of [["2016", 2016], ["2,016", 2016], ["2.016", 2016], ["2 016", 2016], ["21.000.000", 21e6], ["21,000,000", 21e6], ["12,5", 12.5], ["12.5", 12.5], [" 144 ", 144], ["6 blocks", 6], ["144 blokke", 144], ["2.016 blokke", 2016], ["144 Blöcke", 144], ["2.016 BLÖCKE", 2016], ["144 bloques", 144], ["21.000.000 bitcoins, ¡ni uno más!", 21e6], ["21.000.000 Bitcoin, kein einziger mehr!", 21e6], ["21,000,000 bitcoin, and not one more!", 21e6], ["6.", 6], ["12,5!", 12.5], ["0,5", 0.5], ["0.5", 0.5], ["21000000", 21e6], ["2.625.000 BITCOINS", 2625000], ["5.250.000 Bitcoin", 5250000]])
    t.eq(q.parse(s), v, `parse ${s}`);
  t.ok(isNaN(q.parse("abc")) && isNaN(q.parse("")) && isNaN(q.parse("six")) && isNaN(q.parse("6x7")), "parse rejects non-numbers");

  // ---- play it like a child
  let h = t.render();
  t.eq(t.acts(h, "check").length, 6, "six questions to check");
  t.eq(t.acts(h, "halve").length, 1, "a Halve button");
  t.ok(h.includes(fmt(50)) && !h.includes(">" + fmt(25) + "<"), "staircase starts at 50 only");
  t.ok(!t.done(), "no bolt at the start");

  // empty check, a non-number, a wrong number: kind feedback, no progress
  t.click("check", {q: "hour"}); h = t.render();
  t.ok(h.includes(t.ctx().esc(L.typeFirst)), "empty check asks to type a number");
  q.input({dataset: {q: "hour"}, value: "lots"}, t.ctx()); t.click("check", {q: "hour"}); h = t.render();
  t.ok(h.includes(t.ctx().esc(L.notNumber)), "non-number is explained");
  q.input({dataset: {q: "hour"}, value: "10"}, t.ctx()); t.click("check", {q: "hour"}); h = t.render();
  t.ok(h.includes(L.notQuite) && h.includes(t.ctx().esc(L.qs.hour[3])), "wrong answer shows a hint");
  t.ok(!t.state().ok.hour, "wrong answer not accepted");

  // typed answers in the child's own style
  const typed = lang === "en" ? {hour: "6", day: "144", fort: "2,016"} : {hour: "6", day: "144", fort: "2.016"};
  for (const [id, v] of Object.entries(typed)) { q.input({dataset: {q: id}, value: v}, t.ctx()); t.click("check", {q: id}); }
  // Enter key works too
  t.ok(q.key({key: "Enter", target: {tagName: "BUTTON", dataset: {q: "total"}, value: ""}, preventDefault() { throw new Error("button Enter blocked"); }}, t.ctx()) !== true, "Enter on a button is left alone");
  t.ok(t.state().last.total === undefined, "Enter on a button gives no feedback");
  t.ok(q.key({key: "Enter", target: {tagName: "INPUT", dataset: {q: "total"}, value: lang === "en" ? "21,000,000" : "21.000.000"}, preventDefault() {}}, t.ctx()) === true, "Enter checks");
  h = t.render();
  for (const id of ["hour", "day", "fort", "total"]) t.ok(t.state().ok[id], `${id} answered by typing`);
  t.ok(h.includes(t.ctx().esc(L.s1Note)), "the thermostat note appears after c)");

  // choices: a wrong pick, then the right one
  t.click("show", {q: "era2"}); h = t.render();
  const picks = t.acts(h, "pick").filter(a => a.q === "era2");
  t.eq(picks.length, 3, "three choices for era 2");
  t.eq(picks.map(p => +p.v).sort((a, b) => a - b), byId.era2.opts.slice().sort((a, b) => a - b), "choices are the defined ones");
  t.click("pick", {q: "era2", v: "10500000"}); t.ok(!t.state().ok.era2, "wrong pick not accepted");
  t.click("pick", {q: "era2", v: String(byId.era2.a)}); t.ok(t.state().ok.era2, "right pick accepted");
  t.click("show", {q: "era3"}); h = t.render();
  t.click("pick", {q: "era3", v: t.acts(h, "pick").find(a => +a.v === byId.era3.a).v });
  t.ok(t.state().ok.era3, "era 3 picked");
  t.render();
  t.ok(!t.done(), "no bolt before the staircase is built");

  // the halving staircase: tap until 3.125
  const shown = [];
  for (let i = 0; i < 10; i++) {
    h = t.render();
    if (!t.acts(h, "halve").length) break;
    t.click("halve");
    shown.push(q.STAIR[t.state().halves]);
  }
  t.eq(shown, [25, 12.5, 6.25, 3.125], "halving gives 25, 12.5, 6.25, 3.125");
  h = t.render();
  for (const v of q.STAIR) t.ok(h.includes(">" + fmt(v) + "<"), `staircase shows ${fmt(v)}`);
  if (lang !== "en") t.ok(h.includes(">12,5<") && h.includes(">3,125<"), `${lang} staircase uses decimal commas`);
  t.ok(h.includes(fmt(96.875)), "sum of the staircase shown");
  const heights = [...h.matchAll(/class="mg-bar[^"]*" style="height:(\d+)px"/g)].map(x => +x[1]);
  t.eq(heights.length, 5, "five bars");
  t.ok(heights.every((v, i) => i === 0 || v < heights[i - 1]), "bars shrink");
  t.ok(t.done(), "bolt when everything is right");
  t.ok(h.includes(t.ctx().esc(L.allDone)), "well done message");

  // again resets, the bolt stays
  t.click("again"); h = t.render();
  t.ok(!Object.keys(t.state().ok).length && t.state().halves === 0, "again starts fresh");
  t.ok(t.done(), "bolt kept");

  // all-choices route also works
  t.reset(); t.render();
  for (const x of q.QS) { t.click("show", {q: x.id}); t.click("pick", {q: x.id, v: String(x.a)}); }
  for (let i = 0; i < 4; i++) t.click("halve");
  t.click("halve");
  t.eq(t.state().halves, 4, "can't halve past 3.125");
  t.ok(t.done(), "bolt by choices too");
};
