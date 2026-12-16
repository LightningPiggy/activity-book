// Match the Shadows: check the puzzle against the book, then solve it by tapping like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const GEN = path.join(HERE, "..", "..", "..", "generator");

// the book's data (generator/book.py), with a copy as a fallback if the generator folder is not there
function bookData() {
  const d = {left: ["piggy", "hodlnaut", "torogoz", "satoshi", "rabbit"], right: ["rabbit", "satoshi", "piggy", "torogoz", "hodlnaut"],
    answer: "Piggy -> 3rd shadow, Hodlnaut -> 5th, Torogoz -> 4th, Satoshi -> 2nd, White Rabbit -> 1st.",
    answers: {da: "Piggy -> 3. skygge, Hodlnaut -> 5., Torogoz -> 4., Satoshi -> 2., Den Hvide Kanin -> 1.",
      de: "Piggy -> 3. Schatten, Hodlnaut -> 5., Torogoz -> 4., Satoshi -> 2., Weißes Kaninchen -> 1.",
      es: "Piggy -> 3.ª sombra, Hodlnaut -> 5.ª, Torogoz -> 4.ª, Satoshi -> 2.ª, Conejo Blanco -> 1.ª"}, fromBook: false};
  try {
    const py = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
    const list = name => JSON.parse(py.match(new RegExp(`^${name} = (\\[[^\\]]*\\])`, "m"))[1]);
    d.left = list("SHADOW_LEFT"); d.right = list("SHADOW_RIGHT");
    d.answer = py.match(/a\["shadow"\] = "([^"]+)"/)[1];
    const answers = {};
    for (const l of ["da", "de", "es"]) {
      const py2 = fs.readFileSync(path.join(GEN, `lang_${l}.py`), "utf8");
      const i = py2.indexOf(`'${d.answer}'`);
      if (i < 0) throw new Error(`answer missing in lang_${l}.py`);
      answers[l] = py2.slice(i).match(/:\s*'([^']+)'/)[1];
    }
    d.answers = answers;
    d.fromBook = true;
  } catch (e) { /* fall back to the copy above */ }
  return d;
}

// "Piggy -> 3rd shadow, Hodlnaut -> 5th, ..." -> {piggy: 3, ...}
const KEY = {"piggy": "piggy", "hodlnaut": "hodlnaut", "torogoz": "torogoz", "satoshi": "satoshi", "white rabbit": "rabbit", "den hvide kanin": "rabbit",
  "weißes kaninchen": "rabbit", "das weiße kaninchen": "rabbit", "conejo blanco": "rabbit", "el conejo blanco": "rabbit"};
function parseAnswer(a) {
  const out = {};
  for (const part of a.replace(/\.$/, "").split(",")) {
    const m = part.trim().match(/^(.+?)\s*->\s*(\d+)/);
    if (m) out[KEY[m[1].trim().toLowerCase()]] = +m[2];
  }
  return out;
}

// what a child sees: which silhouette picture is on each shadow button
function shadowPics(h) {
  return [...h.matchAll(/<button[^>]*data-act="shadow"[^>]*data-i="(\d+)"[^>]*>\s*<img src="img\/sil\/([a-z]+)\.webp"/g)].map(m => [+m[1], m[2]]);
}

export default async (t, lang) => {
  const q = t.LPQ.byId.shadows, B = bookData();
  t.ok(B.fromBook, "read SHADOW_LEFT/SHADOW_RIGHT and the answer from generator/book.py");
  t.eq(q.bolt, true, "quest gives a bolt"); t.eq(q.group, "puzzles", "group"); t.eq(q.hero, "schifty", "hero");

  // the quest uses exactly the book's heroes and order, and the book's answer agrees
  t.eq(JSON.stringify(q.LEFT), JSON.stringify(B.left), "heroes are the book's SHADOW_LEFT");
  t.eq(JSON.stringify(q.BOOK), JSON.stringify(B.right), "first puzzle is the book's SHADOW_RIGHT");
  const ans = parseAnswer(B.answer);
  t.eq(Object.keys(ans).length, 5, "book answer names five heroes");
  for (const l of ["da", "de", "es"]) t.eq(JSON.stringify(parseAnswer(B.answers[l])), JSON.stringify(ans), `${l} book answer says the same as the English one`);
  for (const k of B.left) t.eq(B.right[ans[k] - 1], k, `book answer for ${k} points at its own shadow`);

  // every hero has a shape hint in this language
  for (const k of B.left) t.ok(typeof t.ctx().L.hints[k] === "string" && t.ctx().L.hints[k].length > 20, `hint for ${k}`);

  // images exist for every hero and shadow
  for (const k of B.left) for (const kind of ["hero", "sil"])
    t.ok(fs.existsSync(path.join(HERE, "..", "..", "img", kind, k + ".webp")), `img/${kind}/${k}.webp exists`);

  // the book puzzle: the screen shows the shadows in the book's order
  t.reset();
  let h = t.render();
  t.eq(JSON.stringify(shadowPics(h).map(x => x[1])), JSON.stringify(B.right), "shadows shown in the book's order");
  t.eq(t.acts(h, "hero").map(a => a.k).join(), B.left.join(), "heroes shown in the book's order");
  t.ok(!/data-act="shadow"[^>]*data-pair=/.test(h), "the answer is not hidden in the html before matching");
  t.ok(!t.done(), "no bolt at the start");

  // a wrong match gives a kind hint and does not lock
  const wrongI = B.right.indexOf("rabbit");
  t.click("hero", {k: "piggy"});
  h = t.render();
  t.ok(h.includes('aria-pressed="true"'), "tapped hero is marked as chosen");
  t.click("shadow", {i: String(wrongI)});
  h = t.render();
  t.eq(t.state().matched.length, 0, "wrong pair is not matched");
  t.eq(t.state().wrong, 1, "wrong try counted");
  t.ok(h.includes(t.ctx().G.tryAgain) && h.includes(t.ctx().L.hints.piggy), "wrong pair shows try-again and a hint about the hero");
  t.ok(h.indexOf(t.ctx().L.hints.piggy) < h.indexOf('class="shm"'), "the hint is shown above the puzzle, where a child on a phone sees it");
  t.eq(t.state().sel, null, "after a wrong pair nothing stays chosen");
  // shadow first, then a wrong hero
  t.click("shadow", {i: String(B.right.indexOf("satoshi"))}); t.click("hero", {k: "rabbit"});
  t.eq(t.state().wrong, 2, "wrong pair (shadow first) counted");
  t.eq(t.state().matched.length, 0, "wrong pair (shadow first) is not matched");
  t.ok(t.render().includes(t.ctx().L.hints.rabbit), "hint is about the hero that was chosen");

  // tapping the same hero twice lets go of it; changing your mind on the same side works
  t.click("hero", {k: "torogoz"}); t.click("hero", {k: "torogoz"});
  t.eq(t.state().sel, null, "tap again to let go");
  t.click("hero", {k: "torogoz"}); t.click("hero", {k: "satoshi"});
  t.eq(t.state().sel.k, "satoshi", "changing your mind picks the new hero");
  t.click("hero", {k: "satoshi"});

  // solve with the book's answer; alternate hero-first and shadow-first taps; switch language half way
  const other = lang === "en" ? "da" : "en";
  B.left.forEach((k, n) => {
    if (n === 2) { t.lang(other); t.render(); }
    if (n === 3) t.lang(lang);
    if (n === 4) t.ok(!t.done(), "no bolt before the last pair");
    const i = String(ans[k] - 1);
    if (n % 2) { t.click("shadow", {i}); t.click("hero", {k}); } else { t.click("hero", {k}); t.click("shadow", {i}); }
    h = t.render();
    t.ok(t.state().matched.includes(k), `${k} matched with shadow ${ans[k]}`);
    t.ok(new RegExp(`data-act="shadow" data-i="${i}" data-pair="${k}"`).test(h), `shadow ${ans[k]} locks to ${k}`);
  });
  // tapping a locked hero does nothing
  t.eq(t.click("hero", {k: "piggy"}), false, "locked hero ignores taps");
  t.eq(t.click("shadow", {i: "0"}), false, "locked shadow ignores taps");
  t.eq(t.state().wrong, 2, "taps on locked tiles are not counted as wrong");
  h = t.render();
  t.ok(t.done(), "bolt awarded when all five are matched");
  t.ok(h.includes(t.ctx().L.done), "well-done message shown");

  // new puzzles: every one is a shuffle of the same heroes with no shadow beside its own hero; solve each by looking
  const seen = new Set();
  for (let seed = 1; seed <= 25; seed++) {
    t.reset(); t.state().seed = seed - 1; t.click("new");
    t.eq(t.state().seed, seed, `new puzzle ${seed}: seed moves on`);
    t.eq(t.state().matched.length, 0, `new puzzle ${seed}: starts empty`);
    h = t.render();
    const pics = shadowPics(h);
    const o = pics.map(x => x[1]);
    seen.add(o.join());
    t.eq([...o].sort().join(), [...B.left].sort().join(), `puzzle ${seed}: same five heroes`);
    t.ok(o.every((k, j) => k !== B.left[j]), `puzzle ${seed}: no shadow sits beside its own hero`);
    t.eq(o.join(), q.orderFor(seed).join(), `puzzle ${seed}: screen matches the puzzle`);
    for (const k of t.acts(h, "hero").map(a => a.k)) {
      const [i] = pics.find(x => x[1] === k);
      t.click("hero", {k}); t.click("shadow", {i: String(i)});
    }
    t.render();
    t.eq(t.state().matched.length, 5, `puzzle ${seed}: all matched`);
    t.eq(t.state().wrong, 0, `puzzle ${seed}: no wrong taps`);
    t.ok(t.done(), `puzzle ${seed}: bolt awarded`);
  }
  t.ok(seen.size >= 5, "new puzzles really are different");

  // back to the book's puzzle
  t.click("book");
  t.eq(t.state().seed, 0, "book button returns to the book puzzle");

  // text: names in this language, Danish rabbit name
  const rabbitName = {da: "Den Hvide Kanin", de: "Das Weiße Kaninchen", es: "El Conejo Blanco"}[lang];
  if (rabbitName) t.ok(t.render().includes(rabbitName), `${lang} uses ${rabbitName}`);
  // Spanish says "la sombra del Conejo Blanco", never "de El Conejo Blanco"
  if (lang === "es") {
    t.eq(t.ctx().L.got(t.ctx().names.rabbit), "¡Sí! Es la sombra del Conejo Blanco.", "Spanish: de + el = del");
    t.eq(t.ctx().L.pickShadow(t.ctx().names.satoshi), "Ahora toca la sombra de Satoshi.", "Spanish: de + name");
  }
  // German says "der Schatten vom Weißen Kaninchen", never "von Das Weiße Kaninchen"
  if (lang === "de") {
    t.eq(t.ctx().L.got(t.ctx().names.rabbit), "Ja! Das ist der Schatten vom Weißen Kaninchen.", "German: von + dem = vom");
    t.eq(t.ctx().L.pickShadow(t.ctx().names.satoshi), "Tippe jetzt auf den Schatten von Satoshi.", "German: von + name");
  }
  // every hero name reads correctly in the prompts (no "de El", no "von Das")
  for (const k of B.left) for (const f of ["got", "pickShadow"]) {
    const s = t.ctx().L[f](t.ctx().names[k]);
    t.ok(!/\b(de El|von Das|von Der|von Die)\b/.test(s), `${lang} ${f} for ${k} reads correctly: ${s}`);
  }
  // all texts are filled in and the keys match English
  const en = t.LPQ.byId.shadows.text.en, cur = t.LPQ.byId.shadows.text[lang];
  if (cur) {
    t.eq(Object.keys(cur).sort().join(), Object.keys(en).sort().join(), `${lang} has the same text keys as English`);
    t.eq(Object.keys(cur.hints).sort().join(), Object.keys(en.hints).sort().join(), `${lang} has a hint for every hero`);
    for (const n of [0, 1, 2]) t.ok(typeof cur.doneWhy(n) === "string" && !/undefined/.test(cur.doneWhy(n)), `${lang} doneWhy(${n})`);
    if (lang === "de") t.ok(/1 falschen Versuch geschafft/.test(cur.doneWhy(1)) && /2 falschen Versuchen/.test(cur.doneWhy(2)), "German singular/plural");
    if (lang === "es") t.ok(/1 intento fallido\./.test(cur.doneWhy(1)) && /2 intentos fallidos/.test(cur.doneWhy(2)), "Spanish singular/plural");
  }
  // the page title is the book's title for this page
  const bookTitle = {en: "Match the Shadows", da: "Find skyggerne", de: "Finde die Schatten", es: "Une las sombras"}[lang];
  t.eq(t.ctx().L.title, bookTitle, "title is the book page's title");
};
