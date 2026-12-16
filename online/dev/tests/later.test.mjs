// Now or Later?: the book's numbers and wording (generator/new/later), number parsing, the goal calculator,
// and solving the story maths through taps and typing like a child, in every language.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..");
const NEW = path.join(ROOT, "..", "generator", "new", "later");
// python source with adjacent string literals joined ("abc " "def" -> "abc def")
const joined = f => fs.readFileSync(f, "utf8").replace(/(["'])\s*\n\s*\1/g, "").replace(/(["'])\s+\1/g, "");

export default async (t, lang) => {
  const q = t.LPQ.byId.later, L = q.text[lang], en = q.text.en;

  // 1. the book's numbers and words
  const pagePy = path.join(NEW, "page.py");
  t.ok(fs.existsSync(pagePy), "book page source found");
  if (fs.existsSync(pagePy)) {
    const py = joined(pagePy);
    const num = name => { const m = py.match(new RegExp(`^${name}\\s*=\\s*(\\d+)`, "m")); return m ? +m[1] : null; };
    t.eq([num("LATER_EARN"), num("LATER_SWEET"), num("LATER_KITE"), num("LATER_WEEKS")], [q.EARN, q.SWEET, q.KITE, q.WEEKS], "story numbers equal the book");
    const nuts = py.match(/^LATER_NUTS\s*=\s*\((\d+),\s*(\d+)\)/m), goals = py.match(/^LATER_GOALS\s*=\s*(\[.*\])/m);
    t.eq(nuts && [+nuts[1], +nuts[2]], q.NUTS, "nuts equal the book");
    t.eq(goals && JSON.parse(goals[1].replace(/\(/g, "[").replace(/\)/g, "]")), q.GOALS, "goal rows equal the book");
    const src = lang === "en" ? py : joined(path.join(NEW, `tr_${lang}.py`));
    const has = s => src.includes(`"${s}"`) || src.includes(`'${s}'`);
    for (const s of [L.title, L.pathA, L.pathB, L.nutsStory, L.nutsQ, L.tip]) t.ok(has(s), `book text (${lang}): ${s.slice(0, 60)}`);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) t.ok(has(L.wyr[i][j]), `would-you-rather ${i} is the book's (${lang}): ${L.wyr[i][j]}`);
  }

  // 2. the maths, computed
  t.eq(q.totals(), [10, 20, 30, 40], "path B totals");
  t.eq(q.kiteWeek(), 4, "kite in week 4, not before");
  t.eq(q.totals().filter(s => s >= q.KITE).length, 1, "only one week reaches the kite: a unique answer");
  t.eq(q.GOALS.map(([p, g]) => q.weeksFor(p, g)), [6, 5], "book goal rows: 6 and 5 weeks");
  t.eq(q.weeksFor(15, 40), 3, "15 a week for 40: rounded up to 3");
  t.eq(q.weeksFor(40, 40), 1, "goal reached in exactly one week");

  // 3. typed numbers
  t.eq(q.parse("40"), 40, "plain"); t.eq(q.parse(" 40 sats"), 40, "with unit"); t.eq(q.parse("0"), 0, "zero");
  t.eq(q.parse("1,000"), 1000, "thousands comma"); t.eq(q.parse("1.000"), 1000, "thousands dot"); t.eq(q.parse("1 000"), 1000, "thousands space");
  t.eq(q.parse(""), null, "empty"); t.eq(q.parse("abc"), null, "letters"); t.eq(q.parse("2,5"), null, "not a whole number"); t.eq(q.parse("0.5"), null, "no decimals");
  t.eq(q.calc("0", "40"), null, "0 a week is not allowed"); t.eq(q.calc("5", ""), null, "goal needed");
  t.eq(q.calc("5", "30"), {per: 5, goal: 30, weeks: 6, kind: "exact"}, "calc exact");
  t.eq(q.calc("15", "40"), {per: 15, goal: 40, weeks: 3, kind: "up", lo: 2, loSats: 30, hiSats: 45}, "calc rounds up");
  t.eq(q.calc("50", "40"), {per: 50, goal: 40, weeks: 1, kind: "one"}, "calc one week");
  for (let p = 1; p <= 60; p++) for (let g = 1; g <= 300; g += 7) {
    const r = q.calc(String(p), String(g));
    if (!(r.weeks * p >= g && (r.weeks - 1) * p < g)) { t.ok(false, `calc ${p}/${g} gives the smallest week count`); break; }
  }

  // 4. text: translated, numbers in this language's style
  if (lang !== "en") for (const k of ["title", "sub", "side", "lead", "pathA", "pathB", "aRight", "bRight", "kiteQ", "bothWhy", "wyrLead", "tip", "calcLead"]) t.ok(L[k] !== en[k], `${k} is translated`);
  if (lang !== "en") L.wyr.forEach((w, i) => w.forEach((x, j) => t.ok(x !== en.wyr[i][j], `wyr ${i}.${j} is translated`)));
  t.eq(L.wyr.length, 4, "four would-you-rather choices");

  // 5. solve the story like a child
  t.reset();
  const typeIn = (k, v) => q.input({dataset: {in: k}, value: v, classList: {remove() {}}}, t.ctx());
  let h = t.render();
  t.ok(!t.done(), "no bolt at the start");
  t.eq(t.acts(h, "path").map(a => a.p), ["a", "b"], "two paths to tap");
  t.click("path", {p: "a"}); h = t.render();
  t.ok(t.acts(h, "check").some(a => a.g === "a"), "path A has a check button");
  typeIn("a", "5"); t.click("check", {g: "a"}); h = t.render();
  t.eq(t.state().res.a, false, "5 sats left is wrong"); t.ok(h.includes(t.ctx().esc(L.aHint)), "a kind hint for path A");
  typeIn("a", "0"); t.click("check", {g: "a"}); h = t.render();
  t.eq(t.state().res.a, true, "0 sats left is right"); t.ok(h.includes(t.ctx().esc(L.aRight)), "path A explained");
  t.ok(!t.done(), "no bolt after path A alone");
  t.click("path", {p: "b"}); h = t.render();
  t.eq(t.acts(h, "kite").length, 0, "kite question waits for the totals");
  typeIn("b2", "20"); typeIn("b3", "30 sats"); typeIn("b4", "50");
  t.click("check", {g: "b"}); h = t.render();
  t.eq(t.state().res.b, false, "a wrong total is caught"); t.ok(h.includes(t.ctx().esc(L.bHint)), "a kind hint for path B");
  t.eq(t.click("kite", {w: "4"}), false, "kite cannot be picked before the totals are right");
  typeIn("b4", "40"); t.click("check", {g: "b"}); h = t.render();
  t.eq(t.state().res.b, true, "10, 20, 30, 40");
  t.eq(t.acts(h, "kite").map(a => a.w), ["1", "2", "3", "4"], "four weeks to choose from");
  t.click("kite", {w: "3"}); h = t.render();
  t.ok(!t.done(), "week 3 does not give the bolt");
  t.ok(h.includes(t.ctx().esc(L.kiteShort(t.ctx().num(3), t.ctx().num(30), t.ctx().num(10)))), "week 3 explained: 10 sats short");
  t.click("kite", {w: "4"}); h = t.render();
  t.ok(t.done(), "bolt when the story maths are right");
  t.ok(h.includes(t.ctx().esc(L.bothWhy)), "both paths make sense");

  // 6. would you rather: every choice is fine and explained
  L.wyr.forEach((w, i) => [0, 1].forEach(c => {
    t.click("wyr", {i: String(i), c: String(c)}); const hh = t.render();
    t.ok(hh.includes(t.ctx().esc(w[2 + c])), `choice ${i}.${c} explained`);
    t.ok(!hh.includes("feedback bad"), `choice ${i}.${c} is never wrong`);
  }));

  // 7. the squirrel's nuts
  typeIn("nuts", "11"); t.click("check", {g: "nuts"}); t.eq(t.state().res.nuts, false, "11 nuts is wrong");
  typeIn("nuts", "30"); t.click("check", {g: "nuts"}); h = t.render();
  t.eq(t.state().res.nuts, true, "30 nuts"); t.ok(h.includes(t.ctx().esc(L.nutsRight)), "nuts explained");

  // 8. the goal calculator
  t.click("ex", {i: "0"}); h = t.render();
  t.eq(t.state().calc.weeks, 6, "book row a: 6 weeks"); t.ok(h.includes(t.ctx().esc(L.weeksTxt("6"))), "6 weeks shown");
  t.click("ex", {i: "1"}); t.eq(t.state().calc.weeks, 5, "book row b: 5 weeks");
  typeIn("per", "15"); typeIn("goal", "40"); t.click("calc"); h = t.render();
  const N = t.ctx().num, wt = n => L.weeksTxt(N(n));
  t.ok(h.includes(t.ctx().esc(L.calcUp(N(40), N(15), wt(2), N(30), wt(3), N(45)))), "rounding up explained");
  typeIn("per", "1"); typeIn("goal", lang === "en" ? "1,000" : "1.000"); t.click("calc"); h = t.render();
  t.eq(t.state().calc.weeks, 1000, "thousands separator typed"); t.ok(h.includes(t.ctx().esc(L.calcLong)), "long goals get a kind note");
  t.ok(h.includes(N(1000)), "big numbers in this language's style");
  typeIn("per", "0"); t.click("calc"); h = t.render();
  t.eq(t.state().calc, "bad", "0 a week asks for a better number"); t.ok(h.includes(t.ctx().esc(L.calcBad)), "bad input explained");
  t.ok(t.done(), "bolt kept");
};
