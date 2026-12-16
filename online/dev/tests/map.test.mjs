// Piglet Treasure Map: check the data against the book, then solve it with taps like a child would.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const GEN = path.resolve(HERE, "../../../generator");
const book = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
const LANGF = Object.fromEntries(["da", "de", "es"].map(l => [l, fs.readFileSync(path.join(GEN, `lang_${l}.py`), "utf8")]));
// the book's translation of an English string, from lang_xx.py's TR
const trOf = (src, en) => { const m = src.match(new RegExp(`'${en.replace(/[.?()\\[\]*+^$|{}]/g, c => "\\" + c)}':\\s*'([^']+)'`)); return m && m[1]; };
const pyVal = name => JSON.parse(book.match(new RegExp(`^${name} = (.+)$`, "m"))[1]);

export default async (t, lang) => {
  const q = t.LPQ.byId.map, D = q.data, L = q.text[lang], names = t.LPQ.HERO_NAMES[lang];
  const cellOf = h => t.acts(h, "cell").map(a => a.k);

  // ---- the data is the book's
  t.eq(D.N, pyVal("MAP_N"), "MAP_N");
  t.eq(D.TREES, pyVal("MAP_TREES"), "MAP_TREES");
  t.eq(D.MOUNT, pyVal("MAP_MOUNT"), "MAP_MOUNT");
  t.eq(D.ITEMS, pyVal("MAP_ITEMS"), "MAP_ITEMS");
  t.eq(D.PIGLETS, pyVal("PIGLETS"), "PIGLETS");
  t.eq(q.piglets(0), D.PIGLETS, "seed 0 = the book's Piglets");
  t.ok(book.includes("C2, F4, A5 and E7"), "book question 1 names the Piglets");

  // ---- the answers are the book's answers_text(): 2) E5 3) Satoshi 4) Hodlnaut (E5 -> E3 -> D3) 5) N trees 6) H8
  t.ok(book.includes('a["map"] = ("1) See the map.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  "'), "book answers text unchanged");
  t.ok(book.includes('f"5) {len(MAP_TREES)} trees  6) H8")'), "book answers 5 and 6 unchanged");
  const inv = Object.fromEntries(Object.entries(D.ITEMS).map(([k, v]) => [v, k]));
  t.eq(D.QS[0].ans, "E5", "Q2 rabbit hole"); t.eq(inv.hole, "E5", "hole is in E5");
  t.eq(D.QS[1].ans, "satoshi", "Q3 G2"); t.eq(D.ITEMS.G2, "satoshi", "G2 holds Satoshi");
  t.eq(q.walk("E5", 2, 0), "E3", "Q4 2 up from E5"); t.eq(q.walk("E5", 2, 1), "D3", "Q4 then 1 left");
  t.eq(D.QS[2].ans, D.ITEMS[q.walk(inv.hole, 2, 1)], "Q4 meets Hodlnaut");
  t.eq(D.QS[2].ans, "hodlnaut", "Q4 is Hodlnaut");
  t.eq(D.QS[3].ans, 9, "Q5 9 trees"); t.eq(D.QS[3].ans, pyVal("MAP_TREES").length, "Q5 = len(MAP_TREES)");
  t.eq(D.QS[4].ans, "H8", "Q6 chest"); t.eq(inv.chest, "H8", "chest is in H8");
  for (const [i, Q] of D.QS.entries()) {
    t.eq(Q.opts.filter(o => o === Q.ans).length, 1, `Q${i + 2}: exactly one right option`);
    t.eq(new Set(Q.opts).size, Q.opts.length, `Q${i + 2}: options differ`);
  }
  // the trees explanation lists exactly the book's trees
  const listed = L.quiz[3][1].match(/[A-H][1-8]/g);
  t.eq([...listed].sort(), [...D.TREES].sort(), "tree explanation lists every tree");
  // question wording is the book's (English) / lang_xx.py's (Danish, German, Spanish)
  const tf = LANGF[lang];
  const bookQ = ["2. Which square is the rabbit hole in?", "3. Who is waiting for you in square G2?",
    "4. Start at the rabbit hole. Go 2 squares up and 1 square left. Who do you meet?",
    "5. How many trees can you count on the map?", "6. Which square is the treasure chest in?"];
  bookQ.forEach((b, i) => {
    const want = lang === "en" ? b : trOf(tf, b);
    t.ok(want, `question ${i + 2} found in lang_${lang}.py`);
    t.eq(L.quiz[i][0], want.replace(/^\d\. /, ""), `question ${i + 2} wording`);
  });
  const bookLead = "In real life, Piglets are hidden treasure tags you can hunt for with the Lightning Piggy app. Some even hold real sats! Use the letters across the top and the numbers down the side to find each square. (C2 means column C, row 2.)";
  const bookTip = "Treasure hunting in real life? Always go with a grown-up, stay safe near roads and water, and never post where you live.";
  t.ok(book.includes("find each square. (C2 means column C, row 2.)") && book.replace(/"\s*\n\s*"/g, "").includes(bookTip), "English intro and tip in book.py");
  t.ok(book.includes('"Piglet Treasure Map"'), "title in book.py");
  t.eq(L.lead, lang === "en" ? bookLead : trOf(tf, bookLead), `intro is the book's (${lang})`);
  t.eq(L.tip, lang === "en" ? bookTip : trOf(tf, bookTip), `tip is the book's (${lang})`);
  t.eq(L.title, lang === "en" ? "Piglet Treasure Map" : trOf(tf, "Piglet Treasure Map"), `title is the book's (${lang})`);

  // ---- the map draws every square once, with the right heroes
  t.reset();
  let h = t.render();
  t.eq(cellOf(h).length, 64, "64 squares");
  t.eq(new Set(cellOf(h)).size, 64, "squares are unique");
  for (const k of ["A1", "H1", "A8", "H8", "C2", "E5"]) t.ok(cellOf(h).includes(k), `square ${k} exists`);
  t.ok(h.includes(`aria-label="G2, ${names.satoshi}"`), "Satoshi drawn in G2");
  t.ok(h.includes(`aria-label="D3, ${names.hodlnaut}"`), "Hodlnaut drawn in D3");
  t.ok(h.includes(`aria-label="B7, ${names.rabbit}"`), "rabbit drawn in B7");
  t.eq((h.match(/<circle /g) || []).length, D.TREES.length, "one tree crown per tree");
  t.ok(!h.includes("img/hero/piggy.webp"), "Piglets start hidden");
  // squares tell screen readers what is drawn there
  t.eq((h.match(new RegExp(`, ${L.things.tree}"`, "g")) || []).length, D.TREES.length, "every tree square is labelled");
  t.eq((h.match(new RegExp(`, ${L.things.mount}"`, "g")) || []).length, D.MOUNT.length, "every mountain square is labelled");
  t.ok(h.includes(`aria-label="E5, ${L.things.hole}"`) && h.includes(`aria-label="H8, ${L.things.chest}"`), "hole and chest labelled");
  t.click("bonus"); t.eq(t.state().seed, 0, "no new Piglets before the quest is finished");
  t.ok(h.includes(">A<") && h.includes(">H<") && h.includes(">1<") && h.includes(">8<"), "labels A-H and 1-8");

  // ---- Part 1: a child taps a wrong square first, then the right ones
  t.ok(h.includes(">C2<"), "first target C2 shown");
  t.click("cell", {k: "D2"});
  h = t.render();
  t.ok(h.includes("feedback bad") && h.includes("D2"), "wrong tap explained");
  t.eq(t.state().found, [], "wrong tap finds nothing");
  t.click("cell", {k: "Z9"}); t.eq(t.state().found, [], "nonsense square ignored");
  for (const k of D.PIGLETS) {
    h = t.render();
    t.ok(h.includes(`<b>${k}</b>`), `asked to find ${k}`);
    t.click("cell", {k});
    t.render();
  }
  t.eq(t.state().found, D.PIGLETS, "all Piglets found");
  h = t.render();
  t.eq((h.match(/img\/hero\/piggy\.webp/g) || []).length, 4, "4 Piglets on the map");
  t.ok(!t.done(), "no bolt before the questions");
  t.ok(!h.includes("tm-got"), "no 'just found' highlight during the questions");
  t.click("pick", {v: "9"}); t.click("pick", {v: "-1"}); t.eq(t.state().wrong, [], "bad option index ignored");
  t.click("cell", {k: "A1"}); h = t.render();
  t.ok(h.includes("A1") && t.state().tapped === "A1", "tapping a square names it in part 2");

  // ---- Part 2: questions. First one wrong (then right), the rest right.
  for (let i = 0; i < D.QS.length; i++) {
    h = t.render();
    const Q = D.QS[i], opts = t.acts(h, "pick");
    t.eq(opts.length, Q.opts.length, `Q${i + 2}: options shown`);
    t.ok(h.includes(t.LPQ.esc(L.quiz[i][0])), `Q${i + 2}: question shown`);
    const right = Q.opts.indexOf(Q.ans);
    if (i === 0) {
      t.click("pick", {v: String((right + 1) % Q.opts.length)});
      h = t.render();
      t.ok(h.includes("feedback bad") && !t.state().ok, "wrong answer: try again");
      t.click("next"); t.eq(t.state().qi, 0, "cannot skip before answering right");
    }
    t.click("pick", {v: String(right)});
    h = t.render();
    t.ok(t.state().ok && h.includes("feedback good"), `Q${i + 2}: right answer accepted`);
    t.ok(h.includes(t.LPQ.esc(L.quiz[i][1])), `Q${i + 2}: explanation shown`);
    t.click("next");
  }
  t.eq(t.state().results, [false, true, true, true, true], "results recorded");
  h = t.render();
  t.ok(t.done(), "bolt awarded");
  t.ok(h.includes(t.LPQ.esc(L.done)), "done message");
  t.click("pick", {v: "0"}); t.click("next"); t.eq(t.state().results.length, 5, "finished quiz ignores stray clicks");
  // switching language keeps the state valid: render the other language's text from the same state
  for (const ol of t.LPQ.LANGS) {
    const other = q.text[ol];
    t.ok(other, `text.${ol} exists`);
    t.eq(Object.keys(other).sort(), Object.keys(L).sort(), `same keys as ${ol}`);
    t.eq(Object.keys(other.things).sort(), Object.keys(L.things).sort(), `same things as ${ol}`);
    t.eq(other.quiz.length, L.quiz.length, `same number of questions as ${ol}`);
    for (const [k, v] of Object.entries(L)) t.eq(typeof other[k], typeof v, `${ol}.${k} same type`);
  }
  t.eq(L.quiz.length, D.QS.length, "one text per question");
  t.ok(L.quiz.every(x => x.length === 2 && x.every(y => typeof y === "string" && y)), "question and explanation for each");
  t.ok(L.found(2, 4).includes("2") && L.found(2, 4).includes("4") && L.qOf(1, 5).includes("5"), "counters show the numbers");
  t.ok(L.missWhy("C", "2").includes("C") && L.missWhy("C", "2").includes("2") && L.got("F4").includes("F4") && L.miss("D2").includes("D2"), "squares named in feedback");
  if (lang !== "en") {
    // every string of the language (functions called with sample values), not only the questions
    const all = [];
    const add = v => typeof v === "string" ? all.push(v) : typeof v === "function" ? all.push(v("C", "2")) : Array.isArray(v) ? v.forEach(add) : v && typeof v === "object" ? Object.values(v).forEach(add) : 0;
    add(L);
    for (const x of all) {
      t.ok(!/\b(the|and|square|tree|column|row|who|is|tap|found|next|piglets? found)\b/i.test(x), `no English in ${lang}: ${x}`);
      if (lang !== "da") t.ok(!/\b(felt|kolonne|række|kortet|skattekiste|kaninhul|træ|og|ikke)\b/i.test(x), `no Danish in ${lang}: ${x}`);
    }
    // the map words are the book's own
    const bookThings = {de: {hole: "Kaninchenbau", chest: "Schatzkiste"}, es: {hole: "madriguera", chest: "cofre del tesoro"}}[lang];
    if (bookThings) for (const [k, w] of Object.entries(bookThings)) {
      t.eq(L.things[k], w, `${lang} ${k} word`);
      t.ok(L.quiz.some(([qq]) => qq.includes(w)), `${lang} ${k} word used in the book's questions`);
    }
  }

  // ---- bonus: new hidden Piglets, always 4 different empty squares
  for (let seed = 1; seed <= 40; seed++) {
    const p = q.piglets(seed);
    t.eq(new Set(p).size, 4, `seed ${seed}: 4 different squares`);
    t.ok(p.every(k => /^[A-H][1-8]$/.test(k) && !D.TREES.includes(k) && !D.MOUNT.includes(k) && !D.ITEMS[k]), `seed ${seed}: squares are empty`);
  }
  t.click("bonus"); h = t.render();
  t.eq(t.state().found, [], "bonus hunt starts fresh");
  for (const k of q.piglets(t.state().seed)) { t.ok(t.render().includes(`<b>${k}</b>`), `bonus asks for ${k}`); t.click("cell", {k}); }
  h = t.render();
  t.ok(h.includes(t.LPQ.esc(L.done)), "bonus finished");
  t.click("again"); t.eq(t.state().found, [], "again resets"); t.render();
};
