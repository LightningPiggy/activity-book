// Count & Find: check the book's numbers, every generated picture, and solve it through clicks like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..");
const BOOK_PY = path.join(ROOT, "..", "generator", "book.py");
const LANG_FILE = lang => path.join(ROOT, "..", "generator", `lang_${lang}.py`);
// the book's count labels (book.py labels / answers_text()) per language
const BOOK_LABELS = {
  en: ["bolts", "coins", "keys", "piggies", "stars"],
  da: ["lyn", "mønter", "nøgler", "grise", "stjerner"],
  de: ["Blitze", "Münzen", "Schlüssel", "Schweinchen", "Sterne"],
  es: ["rayos", "monedas", "llaves", "cerditos", "estrellas"]
};
const BOOK_ANSWER = {
  en: "7 bolts, 9 coins, 5 keys, 6 piggies, 8 stars",
  da: "7 lyn, 9 mønter, 5 nøgler, 6 grise, 8 stjerner",
  de: "7 Blitze, 9 Münzen, 5 Schlüssel, 6 Schweinchen, 8 Sterne",
  es: "7 rayos, 9 monedas, 5 llaves, 6 cerditos, 8 estrellas"
};

export default async (t, lang) => {
  const q = t.LPQ.byId.count, L = q.text[lang];

  // 1. the book's data
  const want = {bolt: 7, coin: 9, key: 5, piggy: 6, star: 8};
  t.eq(q.BOOK, want, "quest uses the book's COUNTS");
  if (fs.existsSync(BOOK_PY)) {
    const src = fs.readFileSync(BOOK_PY, "utf8");
    const m = src.match(/^COUNTS\s*=\s*(\{[^}]*\})/m);
    t.ok(m, "COUNTS found in book.py");
    if (m) t.eq(JSON.parse(m[1]), q.BOOK, "COUNTS equals book.py");
  }
  t.eq(q.countsFor(1), want, "picture 1 is the book's page");
  t.eq(q.KINDS, ["bolt", "coin", "key", "piggy", "star"], "kinds in book order");
  // answer row labels: English answers_text() says "7 bolts, 9 coins, 5 keys, 6 piggies, 8 stars"; the others from lang_xx.py
  t.ok(BOOK_LABELS[lang], `book labels known for ${lang}`);
  t.eq(L.plural, BOOK_LABELS[lang], `${lang} labels match the book`);
  if (lang !== "en" && fs.existsSync(LANG_FILE(lang))) {
    const ls = fs.readFileSync(LANG_FILE(lang), "utf8");
    t.ok(ls.includes(`labels = ${JSON.stringify(BOOK_LABELS[lang]).replace(/","/g, '", "')}`), `lang_${lang} has these labels`);
    if (lang !== "da") {
      const m = ls.match(/[A-Z]{2}_COUNT = \{([^}]*)\}/);
      t.ok(m, `lang_${lang} has the answer labels`);
      if (m) t.eq(q.KINDS.map(k => (m[1].match(new RegExp(`"${k}": "([^"]+)"`)) || [])[1]), BOOK_LABELS[lang], `lang_${lang} answers use these labels`);
    }
    // title and lead are the book's own words
    for (const [en, key] of [["Count & Find", "title"], ["Lightning Piggy dropped his things everywhere! Count each kind and write the number in the box.", "lead"]]) {
      const i = ls.indexOf(`'${en}':`);
      t.ok(i >= 0 && ls.slice(i, i + 400).includes(`'${L[key]}'`), `${lang} ${key} is the book's`);
    }
  }
  const she = {en: /\bher\b/.test(L.side) && !/\bhim\b/.test(L.side), da: /hende/.test(L.side),
    de: /\bihr\b/.test(L.side) && !/\b(ihm|ihn|er)\b/.test(L.side), es: /Ayúdala/.test(L.side) && !/Ayúdalo/.test(L.side)};
  t.ok(she[lang], "Torogoz is a she, as in the book");
  for (const k of Object.keys(q.text.en)) t.eq(typeof L[k], typeof q.text.en[k], `${lang}.${k} present`);
  // no untranslated leftovers: every text differs from English (and from Danish for de/es)
  if (lang !== "en") for (const k of Object.keys(q.text.en)) {
    const v = L[k], same = o => typeof v === "function" ? String(v("X", "Y")) === String(o[k]("X", "Y")) : JSON.stringify(v) === JSON.stringify(o[k]);
    t.ok(!same(q.text.en) && (lang === "da" || !same(q.text.da)), `${lang}.${k} is translated`);
  }
  t.ok(L.lead.length > 20 && L.names.length === 5 && L.one.length === 5, "texts complete");

  // 2. every generated picture: right numbers, inside the frame, no overlaps, big tap targets
  for (let seed = 1; seed <= 60; seed++) {
    const sc = q.makeScene(seed), c = sc.counts;
    const per = Object.fromEntries(q.KINDS.map(k => [k, sc.items.filter(p => p.k === k).length]));
    t.eq(per, c, `seed ${seed}: picture has exactly the counts`);
    t.ok(q.KINDS.every(k => c[k] >= 3 && c[k] <= 10) || seed === 1, `seed ${seed}: counts 3..10`);
    t.ok(sc.items.length <= 36, `seed ${seed}: not too many things`);
    t.ok(sc.items.every(p => p.x - q.HIT >= 0 && p.y - q.HIT >= 0 && p.x + q.HIT <= q.W && p.y + q.HIT <= q.H), `seed ${seed}: all inside the picture`);
    let ok = true;
    for (let i = 0; i < sc.items.length; i++) for (let j = i + 1; j < sc.items.length; j++) {
      const a = sc.items[i], b = sc.items[j];
      if (Math.hypot(a.x - b.x, a.y - b.y) < q.GAP - 0.2) ok = false;
    }
    t.ok(ok, `seed ${seed}: no things overlap`);
    t.eq(q.makeScene(seed), sc, `seed ${seed}: same picture every time`);
  }
  t.ok(q.HIT * 2 >= 44 * q.W / 360 * 0.85, "tap circles are big");

  // number parsing
  t.eq([q.parse("7"), q.parse(" 9 "), q.parse("1.0"), q.parse(""), q.parse("x"), q.parse("1,0")], [7, 9, 10, null, null, 10], "parse");

  // 3. play the book page like a child
  t.reset();
  let h = t.render();
  t.eq(t.acts(h, "obj").length, 35, "35 things on the book page");
  // + and - keep focus on themselves (focusing the box would pop up the phone keyboard on every tap)
  for (const act of ["plus", "minus"]) for (const d of t.acts(h, act)) t.ok(!d.focus || !d.focus.startsWith("#cf-" + d.k), `${act} ${d.k} does not focus the input`);
  const ids = new Set([...h.matchAll(/id="([^"]+)"/g)].map(m => m[1]));
  for (const m of h.matchAll(/data-focus="#([^"]+)"/g)) t.ok(ids.has(m[1]), `focus target #${m[1]} exists`);
  t.ok(!h.includes('class="ans ok"') && !h.includes("feedback"), "nothing marked at start");
  t.ok(h.includes("img/hero/piggy.webp") && fs.existsSync(path.join(ROOT, "img/hero/piggy.webp")), "piggy picture used and exists");
  // checking with empty boxes asks for numbers, no bolt
  t.click("check"); h = t.render();
  t.ok(h.includes(L.empty) && !t.done(), "empty boxes: friendly reminder");
  // tap every thing to tick it, counting as we go
  const sc = q.scene(1), counted = {bolt: 0, coin: 0, key: 0, piggy: 0, star: 0};
  for (const a of t.acts(h, "obj")) { t.click("obj", {i: a.i}); counted[sc.items[+a.i].k]++; }
  t.eq(t.state().marks.length, 35, "all things ticked");
  h = t.render();
  t.ok((h.match(/aria-pressed="true"/g) || []).length === 35, "ticks shown");
  t.click("obj", {i: "0"}); t.eq(t.state().marks.length, 34, "tap again removes tick");
  t.click("obj", {i: "0"});
  // a wrong answer first: use + for everything, one too few coins
  for (const k of q.KINDS) for (let n = 0; n < counted[k] - (k === "coin" ? 1 : 0); n++) t.click("plus", {k});
  t.click("check"); h = t.render();
  t.ok(!t.done(), "no bolt for a wrong count");
  t.ok(h.includes(L.someWhy) && h.includes('class="ans no"') && (h.match(/class="ans ok"/g) || []).length === 4, "4 right, coins red");
  // fix it with +, and try - too
  t.click("plus", {k: "coin"}); t.click("plus", {k: "coin"}); t.click("minus", {k: "coin"});
  t.eq(t.state().typed.coin, "9", "coins now 9");
  t.click("check"); h = t.render();
  t.ok(t.done(), "bolt awarded for the book page");
  t.ok(h.includes(L.allRight), "well done shown");
  t.ok(h.includes(BOOK_ANSWER[lang]), "answer matches answers_text()");
  t.click("clear"); t.eq(t.state().marks, [], "ticks cleared");

  // minus never goes below 0
  t.reset(); t.click("minus", {k: "key"}); t.eq(t.state().typed.key, "0", "minus stops at 0");

  // 4. new pictures: type the answers (with stray spaces) and solve; check the bolt each time
  for (let n = 0; n < 6; n++) {
    t.reset();
    for (let i = 0; i <= n; i++) t.click("new");
    const st = t.state(), seed = st.seed;
    t.eq(seed, n + 2, "new picture uses a fresh seed");
    h = t.render();
    t.ok(h.includes(L.newPic), "new picture message");
    const c = q.scene(seed).counts;
    t.eq(t.acts(h, "obj").length, q.KINDS.reduce((a, k) => a + c[k], 0), `seed ${seed}: all things drawn`);
    for (const k of q.KINDS) st.typed[k] = " " + c[k] + " ";
    t.click("check"); t.render();
    t.ok(t.done() && t.state().solved, `seed ${seed}: solved and bolt`);
  }

  // 5. html never too wide: the svg scales, rows use minmax
  t.ok(/\.cf-scene\{width:100%/.test(q.css) && q.css.includes("minmax(0,1fr)"), "responsive css");
};
