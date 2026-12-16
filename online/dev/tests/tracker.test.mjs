// Savings tracker: check the chores and texts against the book (CHORES, page_tracker, lang_da.py), then use it
// like a child: set a goal, tick chores, colour in coins, undo, start again. Check the sums and the progress
// maths with code, and that everything is kept with ctx.save. No bolt (creative quest).
// Danish, German and Spanish are compared with the book's own translations (lang_da/de/es.py).
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..");
const book = fs.readFileSync(path.join(ROOT, "generator", "book.py"), "utf8");
const langSrc = Object.fromEntries(["da", "de", "es"].map(l => [l, fs.readFileSync(path.join(ROOT, "generator", `lang_${l}.py`), "utf8")]));
const trIn = (lang, en) => {
  const lines = langSrc[lang].split("\n");
  for (let i = 0; i < lines.length - 1; i++) {
    const m = lines[i].trim().match(/^(['"])(.*)\1:\s*$/);
    if (m && m[2].replace(/\\'/g, "'") === en) { const v = lines[i + 1].trim().match(/^(['"])(.*)\1,?\s*$/); return v && v[2]; }
  }
  return null;
};
/* the book's text in this test's language (English is the book itself) */
const bookTr = (lang, en) => lang === "en" ? en : trIn(lang, en);

export default async (t, lang) => {
  const q = t.LPQ.byId.tracker, L = q.text[lang];
  t.eq([q.id, q.group, q.hero, q.bolt], ["tracker", "create", "mcpiggy", false], "registration");

  // the book's chore list
  const m = book.match(/^CHORES = \[(.*)\]$/m);
  t.ok(m, "found CHORES in book.py");
  const chores = m ? [...m[1].matchAll(/\("([^"]+)", (\d+)\)/g)].map(x => [x[1], +x[2]]) : [];
  t.eq(chores.length, 4, "book has four chores");
  t.eq(q.CHORE_SATS, chores.map(c => c[1]), "chore sats match the book");
  t.eq(q.text.en.chores, chores.map(c => c[0]), "English chore names match the book");
  if (lang !== "en") t.eq(L.chores, chores.map(c => trIn(lang, c[0])), `${lang} chore names are the book's`);
  t.ok(L.chores.every(Boolean), "every chore has a name");
  // the book's sums with these chores (answers_text maths2 a, b, d)
  const ans = book.match(/a\["maths2"\] = \("([^"]*)/)[1];
  t.ok(ans.includes(`${chores[0][1]} + ${chores[1][1]} = 70`) && ans.includes(`3 x ${chores[2][1]} = 300`) && ans.includes(`7 x ${chores[3][1]} = 210`), "book answers use the same chores");

  // texts from the book's tracker page
  const page = book.match(/def page_tracker[\s\S]*?def page_certificate/)[0];
  const bookStr = {h: "My Sats Savings Tracker", kind: "Saving", lead: "Saving is a superpower! Pick a goal, then colour in one coin each time you save.",
    what: "I'm saving for:", goalL: "My goal:", sideTxt: "Every coin brings you closer to your goal!"};
  for (const [k, en] of Object.entries(bookStr)) {
    t.ok(page.includes(en), `"${en}" is on the book page`);
    t.eq(q.text.en[k], en, `en.${k} from the book`);
    if (lang !== "en") { t.ok(trIn(lang, en), `lang_${lang}.py translates "${en}"`); t.eq(L[k], trIn(lang, en), `${lang}.${k} is the book's translation`); }
  }
  t.eq(L.s3, "3. " + bookTr(lang, "My chore chart"), "chore chart heading from the book");
  t.eq(L.title, bookTr(lang, "My Sats Savings Tracker"), "title is the book's");
  // the first sentence of the chore text is the book's sentence (all languages)
  const choreBook = bookTr(lang, "Lots of families use Lightning Piggy to pay sats for helping at home. Here is the Lightning Piggy family's chore list:");
  t.ok(choreBook && L.choreLead.startsWith(choreBook.split(/(?<=[.!])\s/)[0]), "chore text starts with the book's sentence");
  t.eq(L.cheer.length, 7, "seven encouragements");
  // same keys as English, and no text left in English (or Danish) in the other languages
  t.eq(Object.keys(L).sort(), Object.keys(q.text.en).sort(), `${lang} has the same texts as en`);
  if (lang !== "en") {
    const same = [];
    for (const [k, v] of Object.entries(L)) for (const o of lang === "da" ? ["en"] : ["en", "da"]) {
      const a = typeof v === "function" ? v(7, 9, true) : JSON.stringify(v), e = q.text[o][k], b = typeof e === "function" ? e(7, 9, true) : JSON.stringify(e);
      if (a === b && !["goalPh", "times", "sats", "logChore"].includes(k)) same.push(`${k}=${o}`);
    }
    t.eq(same, [], `${lang}: no texts copied from another language`);
  }

  // number parsing: with or without thousands separators, both languages
  const P = q.parseSats;
  for (const [s, v] of [["21000", 21000], ["21,000", 21000], ["21.000", 21000], ["21 000", 21000], [" 1000 ", 1000], ["1.000.000", 1000000], ["50", 50], ["1000 sats", 1000]])
    t.eq(P(s), v, `parse ${s}`);
  for (const s of ["", "abc", "10.5", "0,5", "1,00", "-5", "12a"]) t.eq(P(s), null, `reject "${s}"`);

  // progress maths, checked against a plain calculation for many goals and totals
  t.eq(q.STEPS, 20, "20 coins in the jar");
  let bad = 0;
  for (const goal of [20, 100, 200, 210, 333, 1000, 2100, 21000, 99999]) {
    t.eq(q.threshold(goal, 19), goal, `goal ${goal}: last coin is the goal`);
    for (const total of [0, 1, Math.floor(goal / 4), Math.floor(goal / 2), goal - 1, goal, goal + 7, goal * 3]) {
      const p = q.progress(total, goal);
      const steps = Math.min(20, Math.floor(total * 20 / goal));
      const pct = Math.min(100, Math.floor(total * 100 / goal));
      if (p.steps !== steps || p.pct !== pct || p.left !== Math.max(0, goal - total) || p.reached !== (total >= goal)) bad++;
    }
  }
  t.eq(bad, 0, "progress steps/percent/left match the plain calculation");
  t.eq(q.progress(500, 1000), {total: 500, steps: 10, pct: 50, left: 500, reached: false}, "half way");
  t.eq(q.progress(0, 0).pct, 0, "no goal: 0%");

  // --- a child uses it ---
  t.reset();
  let h = t.render();
  const N = n => t.ctx().num(n);
  t.ok(h.includes('class="warn"') && h.includes(t.LPQ.esc(L.pretend)) && /pretend|øve-sats|Übungs-Sats|sats de práctica/.test(L.pretend), "pretend-money note shown");
  t.ok(h.includes(L.noGoal), "asks for a goal first");
  t.eq(t.acts(h, "coin").length, 0, "no jar before a goal");
  t.eq(t.acts(h, "chore").map(a => a.i), ["0", "1", "2", "3"], "four chore buttons");
  for (const [i, [name, sats]] of chores.entries()) {
    const nm = bookTr(lang, name);
    t.ok(h.includes(t.LPQ.esc(nm)) && h.includes(L.did(N(sats))), `chore ${i} shows its name and sats`);
  }
  t.eq(t.acts(h, "preset").map(a => +a.v), q.PRESETS, "preset goals shown");

  // typing what they save for (saved straight away) and a goal with a separator
  const what = {en: "a <bike> & helmet", da: "en <cykel> & hjelm", de: "ein <Fahrrad> & Helm", es: "una <bici> & casco"}[lang];
  q.input({dataset: {f: "what"}, value: what}, t.ctx());
  t.eq(t.ctx().load("data", {}).what, what, "what is saved on typing");
  q.input({dataset: {f: "goal"}, value: "1x00"}, t.ctx());
  t.click("setgoal");
  h = t.render();
  t.ok(h.includes(L.badGoal), "kind message for a bad goal");
  t.eq(t.ctx().load("data", {}).goal, 0, "bad goal not saved");
  q.input({dataset: {f: "goal"}, value: "999999999"}, t.ctx());
  t.click("setgoal");
  t.ok(t.render().includes(t.LPQ.esc(L.tooBig(N(q.MAXGOAL)))), "too big goal refused");
  q.input({dataset: {f: "goal"}, value: "5"}, t.ctx());
  t.click("setgoal");
  t.ok(t.render().includes(t.LPQ.esc(L.tooSmall(N(q.MINGOAL)))), "goal below 20 sats refused kindly");
  t.eq(t.ctx().load("data", {}).goal, 0, "tiny goal not saved");
  // a message follows a language change instead of staying in the old language
  const other = lang === "en" ? "da" : "en";
  t.lang(other);
  const hOther = t.render();
  t.ok(hOther.includes(t.LPQ.esc(q.text[other].tooSmall(t.ctx().num(q.MINGOAL)))), "message switches language");
  t.lang(lang);
  q.input({dataset: {f: "goal"}, value: lang === "en" ? "1,000" : "1.000"}, t.ctx());
  t.click("setgoal");
  t.eq(t.ctx().load("data", {}).goal, 1000, "goal 1,000 / 1.000 saved");
  h = t.render();
  t.ok(h.includes(L.goalSet), "goal saved message");
  t.ok(h.includes(t.LPQ.esc(L.forWhat(what))) && !/<(bike|cykel|Fahrrad|bici)>/.test(h), "goal name shown, escaped");
  t.eq(t.acts(h, "coin").length, 20, "20 coins in the jar");
  t.ok(h.includes("0% · " + L.saved(N(0), N(1000))), "0% at the start");
  t.ok(h.includes(L.perCoin(N(50), true)), "each coin = 50 sats");
  t.ok(h.includes(L.cheer[0]), "starting encouragement");
  t.eq(t.acts(h, "coin").map(a => +a.i).slice(-5), [0, 1, 2, 3, 4], "coin 1 is at the bottom of the jar");

  // ticking chores adds their sats; check the running total after each tap
  let expect = 0;
  const plan = [0, 1, 2, 2, 2, 3, 0];
  for (const i of plan) {
    t.click("chore", {i: String(i)});
    expect += chores[i][1];
    const d = q.data(t.ctx());
    t.eq(q.totalOf(d.log), expect, `after chore ${i} total is ${expect}`);
    h = t.render();
    const p = q.progress(expect, 1000);
    t.ok(h.includes(`${N(p.pct)}% · ${L.saved(N(expect), N(1000))}`), `shows ${p.pct}% of the goal`);
    t.eq(t.acts(h, "coin").filter(a => h.includes(`data-i="${a.i}" class="on"`)).length, p.steps, `${p.steps} coins coloured`);
  }
  t.eq(expect, 50 + 20 + 300 + 30 + 50, "450 sats from the chores");
  h = t.render();
  t.ok(h.includes(L.times(3)), "homework ticked 3 times shows ×3");
  t.ok(h.includes(L.cheer[2]), "quarter-way encouragement at 45%");
  t.ok(h.includes(L.left(N(550))), "550 sats to go");
  // the book's sums, done by ticking: tidy + feed = 70, homework ×3 = 300, dishes ×7 = 210
  t.eq(q.CHORE_SATS[0] + q.CHORE_SATS[1], 70, "book a) 70 sats");
  t.eq(3 * q.CHORE_SATS[2], 300, "book b) 300 sats");
  t.eq(7 * q.CHORE_SATS[3], 210, "book d) 210 sats");

  // undo takes the last chore back
  t.click("undo");
  t.eq(q.totalOf(q.data(t.ctx()).log), 400, "undo removes the last 50");

  // tapping a coloured coin keeps it; tapping an empty coin colours in up to there
  t.click("coin", {i: "3"});
  t.ok(t.render().includes(L.already), "already coloured message");
  t.eq(q.totalOf(q.data(t.ctx()).log), 400, "tapping a coloured coin adds nothing");
  t.click("coin", {i: "9"});
  t.eq(q.totalOf(q.data(t.ctx()).log), 500, "coin 10 brings the total to 500");
  h = t.render();
  t.ok(h.includes("50% · ") && h.includes(L.cheer[3]), "halfway");
  t.ok(h.includes(L.logCoin(N(100))), "coin entry listed in latest savings");
  // colour every coin like a child, one at a time
  for (let i = 10; i < 20; i++) {
    t.click("coin", {i: String(i)});
    t.eq(q.progress(q.totalOf(q.data(t.ctx()).log), 1000).steps, i + 1, `coin ${i + 1} coloured`);
  }
  h = t.render();
  t.ok(h.includes("100% · " + L.saved(N(1000), N(1000))) && h.includes(L.cheer[6]), "goal reached and celebrated");
  t.ok(!h.includes(L.left(N(0))), "no 'to go' once reached");
  // a chore after reaching the goal still counts, percent stays at 100
  t.click("chore", {i: "1"});
  t.ok(t.render().includes("100% · " + L.saved(N(1020), N(1000))), "extra sats shown, 100% max");

  // a goal that does not split evenly: 2,100 -> 105 per coin; 210 -> about 11
  t.click("preset", {v: "2100"});
  t.eq(q.data(t.ctx()).goal, 2100, "preset goal saved, chores kept");
  t.ok(t.render().includes(L.perCoin(N(105), true)), "2,100 / 20 = 105 per coin");
  t.click("preset", {v: "7"});
  t.eq(q.data(t.ctx()).goal, 2100, "unknown preset ignored");
  q.input({dataset: {f: "goal"}, value: "210"}, t.ctx());
  t.eq(q.key({key: "Enter", target: {dataset: {f: "goal"}}}, t.ctx()), true, "Enter in the goal box saves it");
  t.eq(q.data(t.ctx()).goal, 210, "goal 210 saved");
  t.ok(t.render().includes(L.perCoin(N(11), false)), "about 11 per coin");

  // start again: asks first, keeps the goal
  t.click("clear");
  h = t.render();
  t.ok(h.includes(L.clearQ) && t.acts(h, "clearyes").length === 1, "asks before emptying");
  t.click("clearno");
  t.ok(q.data(t.ctx()).log.length > 0, "keeping it keeps the log");
  t.click("clear"); t.click("clearyes");
  t.eq(q.data(t.ctx()).log, [], "jar emptied");
  t.eq(q.data(t.ctx()).goal, 210, "goal kept");
  t.ok(t.render().includes(L.cleared), "kind message after emptying");

  // saved data survives a fresh state (as after a reload), and broken data is ignored
  t.click("chore", {i: "2"});
  t.reset();
  h = t.render();
  t.ok(h.includes(L.saved(N(100), N(210))), "progress kept after reload");
  t.ctx().save("data", {what: 5, goal: "lots", log: [{c: 9}, {a: -3}, {a: 2.5}, null, {c: 1}, {c: 9, a: 5}, {a: 1e300}]});
  const d = q.data(t.ctx());
  t.eq([d.what, d.goal, q.totalOf(d.log)], ["", 0, 25], "bad saved data cleaned up");
  t.ctx().save("data", {what: "x", goal: 1000, log: [{c: 9, a: 5}, {c: 2, a: 7}]});
  h = t.render();
  t.eq(q.data(t.ctx()).log, [{a: 5}, {c: 2}], "odd log entries normalised");
  t.ok(h.includes(t.LPQ.esc(L.logCoin(N(5)))) && h.includes(t.LPQ.esc(L.logChore(L.chores[2], N(100)))), "normalised entries listed");
  t.ok(h.includes(L.saved(N(105), N(1000))), "total from normalised entries");
  t.ctx().save("data", {what: "", goal: 10, log: []});
  t.eq(q.data(t.ctx()).goal, 0, "saved goal below the minimum is ignored");

  t.ok(!t.done(), "no bolt for a creative quest");
};
