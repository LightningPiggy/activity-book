// Sats Maths: the book's questions and answers (book.py answers_text, lang_da), every generated practice
// question, number parsing in both languages, and solving each level through clicks like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..");
const BOOK_PY = path.join(ROOT, "..", "generator", "book.py");
const LANG_PY = l => path.join(ROOT, "..", "generator", `lang_${l}.py`);
// python source with adjacent string literals joined ("abc " "def" -> "abc def")
const joined = f => fs.readFileSync(f, "utf8").replace(/(["'])\s*\n\s*\1/g, "").replace(/(["'])\s+\1/g, "");
// the German answer key writes the unit "sats" in lower case; the quest writes the German noun "Sats"
const norm = s => s.replace(/×/g, "x").replace(/÷/g, "/").replace(/−/g, "-").replace(/\bSats\b/g, "sats");

export default async (t, lang) => {
  const q = t.LPQ.byId.maths, L = q.text[lang], LV = q.LEVELS;
  const hasBook = fs.existsSync(BOOK_PY) && (lang === "en" || fs.existsSync(LANG_PY(lang)));
  t.ok(hasBook, "book sources found");
  // trSrc: the book's translation for this language (lang_da.py, lang_de.py, lang_es.py)
  const bookSrc = hasBook ? joined(BOOK_PY) : "", trSrc = hasBook && lang !== "en" ? joined(LANG_PY(lang)) : "";
  const src = lang === "en" ? bookSrc : trSrc;

  // 1. chores and book wording
  const m = bookSrc.match(/^CHORES\s*=\s*\[(.*)\]\s*$/m);
  t.ok(m, "CHORES in book.py");
  if (m) {
    const ch = [...m[1].matchAll(/\("([^"]+)",\s*(\d+)\)/g)].map(x => [x[1], +x[2]]);
    t.eq(ch.map(x => x[1]), q.CHORE_SATS, "chore rewards equal book.py CHORES");
    if (lang === "en") t.eq(L.chores, ch.map(x => x[0]), "English chore names equal book.py");
    else for (const c of L.chores) t.ok(trSrc.includes(`'${c}'`), `chore from lang_${lang}: ` + c);
  }
  const texts = [...Object.values(L.bookQ).flat(), ...Object.values(L.lvTitle), ...Object.values(L.lvSub), ...Object.values(L.sec), L.oneBtc, L.chore, L.reward];
  for (const s of texts) t.ok(src.includes(s), `book text (${lang}) found: ${s.slice(0, 50)}`);
  t.eq(L.bookQ.easy.length, 4, "4 story sums"); t.eq(L.bookQ.mid.length, 6, "6 chore questions"); t.eq(L.bookQ.hard.length, 7, "7 big-number questions");
  for (const lv of LV) t.ok(q.BOOK[lv].every(b => b.t == null || L.bookQ[lv][b.t]), lv + ": every book question has text");

  // 2. answers equal answers_text(), computed by the quest
  const want = {
    easy: [[3], [6], [8], [8], [5], [10], [5]],
    mid: [[70], [300], [250], [210], 2, [120]],
    hard: [[50000000], [100000], [210000, 0.0021], [14], [500], [21], [262500]]
  };
  for (const lv of LV) t.eq(q.BOOK[lv].map(b => { const a = q.solve(b); return Array.isArray(a) ? a : a.choice; }), want[lv], lv + ": book answers");
  const ansSrc = lang === "en" ? (() => { const mm = bookSrc.match(/a\["maths1"\][\s\S]*?a\["codes"\]/); return mm ? mm[0] : ""; })() : trSrc
    .replace(/\bSats\b/g, "sats");  // German capitalises the noun; compare like norm() does
  t.ok(ansSrc.includes("1) Piggy 3, Penguin 6, Lion 8."), "count answers in answers_text");
  t.eq(q.BOOK.easy.slice(0, 3).map(b => [b.hero, b.n]), [["piggy", 3], ["penguin", 6], ["lion", 8]], "piggy banks as in the book");
  t.reset();
  const ctx = t.ctx();
  for (const lv of LV) q.BOOK[lv].forEach((b, i) => {
    const v = q.view(b, ctx, lv, 0, i), w = norm(v.why);
    if (b.k === "count") { t.eq(w, `${b.n} ${L.coinsWord} = ${b.n} sats`, "count working"); return; }
    if (b.k === "pool") { t.ok(ansSrc.includes(w.replace(/^10 x 21[.,]000 = /, "")), `${lv}${i}: working in answers_text: ${w}`); return; }
    if (lv === "hard" && b.k !== "share21") {
      // answers_text gives only the result, e.g. "50,000,000 sats", "14 weeks"
      const res = w.split(" = ").pop();
      t.ok(ansSrc.includes(") " + res), `${lv}${i}: result in answers_text: ${res}`);
      return;
    }
    t.ok(ansSrc.includes(w), `${lv}${i}: working in answers_text: ${w}`);
  });

  // 3. parsing typed numbers, both languages
  const P = q.parse;
  t.eq(P("21000"), [21000], "plain"); t.ok(q.matches("21,000", 21000) && q.matches("21.000", 21000) && q.matches("21 000", 21000), "thousands separators");
  t.ok(q.matches("0.0021", 0.0021) && q.matches("0,0021", 0.0021) && q.matches(" 0,0021 BTC", 0.0021), "decimals both ways");
  t.ok(q.matches("50.000.000", 50000000) && q.matches("50,000,000 sats", 50000000) && q.matches("262.500", 262500), "big numbers");
  t.ok(!q.matches("0.5", 5) && !q.matches("2,10", 210) && !q.matches("", 0) && !q.matches("abc", 0), "no false matches");
  t.eq(P(""), null, "empty is null"); t.eq(P("x"), null, "letters only is null");
  t.ok(q.matches(",5", 0.5) && q.matches("1.234,5", 1234.5) && q.matches("1,234.5", 1234.5), "mixed separators");
  t.ok(!q.matches("21.000", 21) && !q.matches("21,000", 21) && !q.matches("1.500", 1.5), "thousands are never read as decimals");
  t.ok(q.matches("0.001", 0.001) && q.matches("0,001", 0.001) && !q.matches("0.001", 1), "0.001 is a decimal");
  t.ok(q.matches("21 sats", 21) && q.matches("14 uger", 14) && q.matches("14 weeks", 14) && q.matches("14 Wochen", 14) && q.matches("14 semanas", 14), "units allowed");
  t.ok(q.matches("14 " + L.weeksU, 14), "this language's week unit allowed");

  // 3b. all text of this language: every string and every generated sentence, no other language left over
  const allText = [];
  const walk = v => { if (typeof v === "string") allText.push(v); else if (typeof v === "function") allText.push(String(v(...[2, 3, 4, 5, 6, 7, "50", "X"].slice(0, v.length)))); else if (v && typeof v === "object") Object.values(v).forEach(walk); };
  walk(L);
  {
    const c0 = t.ctx();
    for (const lv of LV) for (let seed = 0; seed <= 20; seed++) q.questions(lv, seed).forEach((x, i) => { const v = q.view(x, c0, lv, seed, i); allText.push(v.text, v.why); });
  }
  if (lang !== "en") {
    const english = /\b(the|and|how many|each|every|times|chore|reward|tidy|homework|dishes|piggy bank|weeks?|people|saves?|earn(ed|s)?)\b/i;
    for (const s of allText) t.ok(!english.test(s.replace(/Lightning \w+( \w+)?|Hodlnaut|Satoshi Nakamoto/g, "")), `no English left (${lang}): ${s.slice(0, 60)}`);
  }
  if (lang === "de" || lang === "es") for (const s of allText) t.ok(!/[æøåÆØÅ]/.test(s), `no Danish left (${lang}): ${s.slice(0, 60)}`);
  if (lang === "de") {
    for (const s of allText) t.ok(!/\bsats\b/.test(s), `German writes the noun Sats with a capital: ${s.slice(0, 60)}`);
    t.ok(L.sats === "Sats" && L.weeksU === "Wochen", "German units");
  }
  if (lang === "es") {
    for (const s of allText) {
      t.ok(!/\d\.000\.000 personas/.test(s), `Spanish "millones de personas": ${s.slice(0, 60)}`);
      t.ok(!/\b1 veces\b/.test(s) && !/\b([2-9]|\d\d) vez\b/.test(s), `Spanish vez/veces: ${s.slice(0, 60)}`);
      if (/\?/.test(s)) t.ok(/¿/.test(s), `Spanish question opens with ¿: ${s.slice(0, 60)}`);
      if (/!/.test(s)) t.ok(/¡/.test(s), `Spanish exclamation opens with ¡: ${s.slice(0, 60)}`);
    }
  }
  for (const s of allText) t.ok(!/(^|[^\d.,])1 (sats|Sats)\b/.test(s), `one sat, not "1 sats" (${lang}): ${s.slice(0, 60)}`);
  if (lang !== "en") for (const s of allText) t.ok(!/\d,\d{3}\b/.test(s.replace(/\d+,\d+ BTC|0,\d+/g, "")), `thousands written with a dot (${lang}): ${s.slice(0, 60)}`);

  // 4. every generated practice question is sound
  const intKinds = new Set(["count", "add", "sub", "mul", "share", "two", "times", "need", "week", "half", "btc2sats", "weeks", "percent", "fee", "share21"]);
  for (const lv of LV) for (let seed = 1; seed <= 60; seed++) {
    const qs = q.makePractice(lv, seed);
    t.eq(qs.map(x => x.k), [...new Set(q.BOOK[lv].map(b => b.k))], `${lv}/${seed}: same kinds as the book`);
    t.eq(q.makePractice(lv, seed), qs, `${lv}/${seed}: same questions every time`);
    for (const x of qs) {
      const a = q.solve(x);
      if (x.k === "compare") {
        const p1 = x.n1 * q.CHORE_SATS[x.c1], p2 = x.n2 * q.CHORE_SATS[x.c2];
        t.ok(x.c1 !== x.c2 && x.n1 >= 1 && x.n2 >= 1 && x.n2 <= 10 && a.choice === (p1 > p2 ? 0 : p1 < p2 ? 1 : 2), `${lv}/${seed}: compare valid`);
        continue;
      }
      t.ok(a.length >= 1 && a.every(n => Number.isFinite(n) && n > 0), `${lv}/${seed} ${x.k}: positive answers ${JSON.stringify(a)}`);
      if (intKinds.has(x.k)) t.ok(Number.isInteger(a[0]), `${lv}/${seed} ${x.k}: whole-number answer ${a[0]}`);
      if (x.k === "sub") t.ok(x.b < x.a, "sub leaves some");
      if (x.k === "add") t.ok(x.a + x.b <= 20, "add stays small");
      if (x.k === "two") t.ok(x.c1 !== x.c2, "two different chores");
      if (x.k === "need") t.ok(x.have < x.cost, "need: has less than the price");
      if (x.k === "count") t.ok(x.n >= 2 && x.n <= 12, "count 2..12");
      if (x.k === "pool") t.ok(Math.abs(a[1] * 100000000 - a[0]) < 1e-6 && !/e/.test(String(a[1])), "pool BTC = sats / 100,000,000");
      if (x.hero) t.ok(fs.existsSync(path.join(ROOT, "img/hero", x.hero + ".webp")) && x.hero !== x.hero2, "hero picture exists");
      // the right answer, typed the way a child writes it in this language, is accepted
      a.forEach(n => t.ok(q.matches(ctx.num(n), n) && q.matches(String(n), n), `${lv}/${seed}: answer ${n} accepted`));
    }
  }

  // 5. play like a child: every level's book questions, through clicks
  t.reset();
  let h = t.render();
  t.eq(t.acts(h, "level").map(a => a.v), ["easy", "mid", "hard"], "three levels");
  t.ok(h.includes(t.LPQ.esc(L.lvTitle.easy)) && (h.match(/class="mq-coin"/g) || []).length >= 3 + 6 + 8, "easy page shows coins to count");
  // coins come in groups of five that stay together (8 coins = a group of 5 and a group of 3)
  const lionCard = h.split('class="mq-q').find(c => c.includes("img/hero/lion.webp"));
  t.ok(lionCard && (lionCard.match(/class="mq-five"/g) || []).length === 2, "8 coins in two groups");
  // the subtraction shows 4 crossed-out coins of 9
  const subCard = h.split('class="mq-q').find(c => c.includes("img/hero/rabbit.webp"));
  t.ok(subCard && (subCard.match(/mq-spent/g) || []).length === 4 && (subCard.match(/class="mq-coin[ "]/g) || []).length === 9, "9 coins, 4 crossed out");
  t.ok(h.includes("img/hero/piggy.webp") && h.includes("img/hero/lion.webp"), "hero pictures");
  const type = (i, j, value) => {
    const el = {dataset: {q: String(i), j: String(j)}, value, classList: {remove() {}}};
    q.input(el, t.ctx());
  };
  const playLevel = (lv, mistakes) => {
    t.click("level", {v: lv});
    const st = t.state(), seed = st.seed[lv], qs = q.questions(lv, seed);
    let html = t.render();
    t.eq(t.acts(html, "check").length + t.acts(html, "pick").length / 3, qs.length, `${lv}: one answer per question`);
    qs.forEach((x, i) => {
      const a = q.solve(x);
      if (x.k === "compare") {
        if (mistakes) { t.click("pick", {q: String(i), v: String((a.choice + 1) % 3)}); t.eq(st.res[q.key4(lv, seed, i)], false, "wrong choice marked"); t.render(); }
        t.click("pick", {q: String(i), v: String(a.choice)});
      } else {
        if (mistakes) {
          t.click("check", {q: String(i)}); t.eq(st.res[q.key4(lv, seed, i)], "empty", `${lv}${i}: empty asks for a number`);
          t.ok(t.render().includes(L.empty), "empty message shown");
          a.forEach((n, j) => type(i, j, String(n + 1)));
          t.click("check", {q: String(i)}); t.click("check", {q: String(i)});
          const hh = t.render();
          t.ok(st.res[q.key4(lv, seed, i)] === false && hh.includes(L.notYet) && hh.includes(L.howTo), `${lv}${i}: kind feedback and working after 2 tries`);
        }
        a.forEach((n, j) => type(i, j, (i % 2 ? ctx.num(n) : String(n)) + (i % 3 === 0 ? " " : "")));
        t.click("check", {q: String(i)});
      }
      t.eq(st.res[q.key4(lv, seed, i)], true, `${lv}${i}: solved`);
    });
    html = t.render();
    return html;
  };

  // easy, with mistakes first; no bolt until the last book question
  t.click("level", {v: "easy"});
  const st = t.state();
  h = playLevel("easy", true);
  t.ok(t.done(), "bolt after the easy level");
  t.ok(h.includes(L.levelDone) && st.solved.easy, "level done message");

  // a fresh start: bolt only when the whole level is solved
  t.reset();
  t.click("level", {v: "hard"});
  const qsH = q.BOOK.hard;
  qsH.slice(0, -1).forEach((x, i) => { q.solve(x).forEach((n, j) => type(i, j, ctx.num(n))); t.click("check", {q: String(i)}); });
  t.render();
  t.ok(!t.done(), "no bolt with one question left");
  type(qsH.length - 1, 0, ctx.num(262500)); t.click("check", {q: String(qsH.length - 1)}); t.render();
  t.ok(t.done(), "bolt after the hard level");

  t.reset();
  h = playLevel("mid", false);
  t.ok(t.done() && h.includes(L.levelDone), "bolt after the medium level");
  const cmpWhy = q.view(q.BOOK.mid[4], t.ctx(), "mid", 0, 4).why;
  const cmpBook = {en: "Neither! Both earn 100 sats", da: "Ingen af dem! Begge giver 100 sats", de: "Keins! Beides bringt 100 sats", es: "¡Ninguna! Las dos dan 100 sats"}[lang];
  t.ok(cmpBook && ansSrc.includes(cmpBook) && norm(cmpWhy).includes(cmpBook), "compare explained as in answers_text");
  const diff = q.view({k: "compare", c1: 2, n1: 1, c2: 1, n2: 2}, t.ctx(), "mid", 1, 4).why;
  t.ok(diff.includes(L.choreIng[2]) && diff.includes("100") && diff.includes("40"), "compare names the winner: " + diff);
  t.ok(h.includes("<table class=\"mq-chores\"") && L.chores.every(c => h.includes(c)), "chore list shown");

  // practice more: fresh questions, solvable through clicks, back to the book keeps book progress
  for (const lv of LV) {
    t.click("level", {v: lv});
    for (let n = 0; n < 3; n++) {
      t.click("new");
      const s2 = t.state();
      t.ok(s2.seed[lv] > 0, `${lv}: practice seed`);
      h = t.render();
      t.ok(h.includes(t.LPQ.esc(L.practiceLead)) && h.includes(t.LPQ.esc(L.backBook)), "practice mode shown");
      h = playLevel(lv, n === 0);
      t.ok(h.includes(L.pracDone), `${lv}: practice solved`);
    }
    t.click("book");
    t.eq(t.state().seed[lv], 0, "back to book");
  }
  t.click("level", {v: "mid"}); h = t.render();
  t.ok(h.includes(t.LPQ.esc(L.levelDone)), "book progress kept for medium");

  // start over: book answers cleared (bolt kept), practice rounds forget old answers
  t.click("level", {v: "easy"}); h = t.render();
  t.eq(t.acts(h, "redo").length, 0, "no start over before anything is typed");
  playLevel("easy", false); h = t.render();
  t.eq(t.acts(h, "redo").length, 1, "start over button");
  t.click("redo"); h = t.render();
  t.ok(!Object.keys(t.state().res).some(k => k.startsWith("easy-0-")) && t.done() && t.state().solved.easy && !h.includes(t.LPQ.esc(L.levelDone)), "start over clears the easy answers, keeps the bolt");
  t.click("new"); const s1 = t.state().seed.easy; type(0, 0, "5"); t.click("check", {q: "0"});
  t.click("new");
  t.ok(!Object.keys(t.state().typed).some(k => k.startsWith(`easy-${s1}-`)), "old practice answers forgotten");
  t.click("book");
  // every data-act on the page has a handler (click returns something other than false)
  for (const lv of LV) for (const mode of ["book", "new"]) {
    t.click("level", {v: lv}); t.click(mode); h = t.render();
    const acts = [...h.matchAll(/data-act="([^"]+)"/g)].map(x => x[1]);
    for (const a of new Set(acts)) t.ok(["level", "check", "pick", "new", "book", "redo"].includes(a), "known act " + a);
  }
  t.click("book");

  // solved inputs cannot be changed by typing
  const keyMid = q.key4("mid", 0, 0) + "-0", before = t.state().typed[keyMid];
  type(0, 0, "1"); t.eq(t.state().typed[keyMid], before, "solved answers stay");

  // 6. phone friendly: wrapping layout, big inputs, nothing fixed wider than 360px
  t.ok(q.css.includes("flex-wrap:wrap") && q.css.includes("minmax(0,1fr)") && q.css.includes("min-height:48px"), "responsive css");
  t.ok(!/width:\s*(3[7-9]\d|[4-9]\d\d|\d{4,})px/.test(q.css.replace(/max-width:\s*\d+px/g, "")), "no wide fixed widths");
};
