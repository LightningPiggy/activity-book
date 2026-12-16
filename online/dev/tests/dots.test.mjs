// Dot-to-dot: solve both pictures by tapping the dots like a child (with a few mistakes), check the bolt,
// and check the dots against the book page "Dot-to-dot Piggy" (answers: "Join all 53 dots to reveal Lightning Piggy!").
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const ONLINE = path.resolve(HERE, "..", "..");
const BOOK_N = 53; // page_dots.n in generator/book.py, run on the book's piggy silhouette

export default async (t, lang) => {
  const q = t.LPQ.byId.dots, P = q.PICS, L = t.ctx().L;
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);

  // ---- the book's dots
  t.eq(P.piggy.pts.length, BOOK_N, "piggy has the book's number of dots");
  const minY = Math.min(...P.piggy.pts.map(p => p[1]));
  t.eq(P.piggy.pts[0][1], minY, "dot 1 is the top-most dot, as in the book");
  t.ok(L.pics[0].includes(String(BOOK_N)), "piggy button names the book's dot count");
  t.ok(L.doneP(BOOK_N).includes(String(BOOK_N)), "done message has the count");
  // the book's answer, also in Danish
  const book = fs.readFileSync(path.join(ONLINE, "..", "generator", "book.py"), "utf8");
  t.ok(book.includes("Join all {page_dots.n} dots to reveal Lightning Piggy!"), "book answer text found");
  t.ok(book.includes('"Dot-to-dot Piggy"'), "book page title found");
  // in the other languages: the page title, the lead and the done message use the book's own translation (generator/lang_xx.py)
  if (lang !== "en") {
    const tr = fs.readFileSync(path.join(ONLINE, "..", "generator", `lang_${lang}.py`), "utf8");
    t.ok(tr.includes(`'Dot-to-dot Piggy':\n        '${L.h}'`), `page title is the book's ${lang} title`);
    const leadBook = (tr.match(/'Start at 1 and join the dots in order to find our hero\. Then colour him in!':\n\s+'([^']+)'/) || [])[1];
    t.ok(leadBook, `book's ${lang} lead found`);
    const firstPart = leadBook ? leadBook.replace(/\s*(Farvelæg|Mal|¡Luego).*$/, "") : "\u0000";
    t.ok(L.lead.startsWith(firstPart), `lead starts like the book's ${lang} text`);
    const DONE = {da: ["Forbind alle", "prikker"], de: ["Verbinde alle", "Punkte"], es: ["Une los", "puntos"]}[lang];
    t.ok(DONE && tr.includes(`${DONE[0]} {page_dots.n} ${DONE[1]}`), `book's ${lang} answer found`);
    t.ok(DONE && L.pics[0].includes(DONE[1]) && L.doneP(BOOK_N).includes(`${BOOK_N} ${DONE[1]}`), `the book's ${lang} word for dots is used`);
  }
  t.ok(P.bolt.pts.length > BOOK_N, "the lightning bolt has more dots (harder)");

  // the exact dots: page_dots() run on generator/cache/piggy_sil.png (approxPolyDP 9, split edges over 150,
  // drop dots closer than 70, start at the top-most), rounded to whole pixels
  const BOOK = [[214, 9], [144, 18], [84, 65], [44, 165], [40, 299], [104, 341], [35, 492], [9, 638], [15, 780], [64, 912],
    [136, 995], [240, 1053], [142, 1207], [115, 1317], [124, 1400], [169, 1459], [262, 1478], [302, 1701], [374, 1775], [447, 1790],
    [546, 1779], [615, 1725], [633, 1655], [741, 1655], [767, 1737], [865, 1788], [988, 1777], [1068, 1699], [1108, 1482], [1215, 1452],
    [1255, 1371], [1228, 1209], [1188, 1129], [1130, 1058], [1214, 1017], [1283, 952], [1337, 861], [1364, 762], [1370, 633], [1357, 534],
    [1321, 420], [1277, 346], [1335, 223], [1337, 136], [1268, 22], [1196, 11], [1122, 40], [1032, 113], [890, 62], [739, 42],
    [561, 53], [376, 113], [312, 53]];
  t.eq(P.piggy.pts, BOOK, "piggy's dots are the book's dots, in the book's order");

  // ---- every picture: dots well apart, numbers readable and outside each other, everything in the view box
  for (const [k, p] of Object.entries(P)) {
    const n = p.pts.length, [vx, vy, vw, vh] = p.vb;
    const boxes = p.lab.map((c, i) => q.labBox(i, c, p.font));
    t.eq(new Set(p.pts.map(x => x.join())).size, n, `${k}: no two dots in the same place`);
    for (let i = 0; i < n; i++) {
      t.ok(dist(p.pts[i], p.pts[(i + 1) % n]) >= 60, `${k}: dots ${i + 1} and ${(i + 1) % n + 1} are not crowded`);
      const [x, y] = p.pts[i];
      t.ok(x >= 0 && y >= 0 && x <= p.w && y <= p.h, `${k}: dot ${i + 1} inside the picture`);
      t.ok(x - p.hit >= vx && y - p.hit >= vy && x + p.hit <= vx + vw && y + p.hit <= vy + vh, `${k}: dot ${i + 1} in the view`);
      const [lx, ly, hw, hh] = boxes[i];
      t.ok(lx - hw >= vx && ly - hh >= vy && lx + hw <= vx + vw && ly + hh <= vy + vh, `${k}: number ${i + 1} fits in the view`);
      for (let j = 0; j < n; j++) {
        // a number never sits on a dot or on another number
        t.ok(Math.max(Math.abs(lx - p.pts[j][0]) - hw, Math.abs(ly - p.pts[j][1]) - hh) > p.r, `${k}: number ${i + 1} does not cover dot ${j + 1}`);
        if (j > i) t.ok(Math.max(Math.abs(lx - boxes[j][0]) - hw - boxes[j][2], Math.abs(ly - boxes[j][1]) - hh - boxes[j][3]) > 0, `${k}: numbers ${i + 1} and ${j + 1} do not overlap`);
        // the "fat finger" help (and the next dot's bigger tap area) only ever reach a dot's neighbours along the outline
        const d = Math.min((i - j + n) % n, (j - i + n) % n);
        if (d > 2) t.ok(dist(p.pts[i], p.pts[j]) > p.near, `${k}: dots ${i + 1} and ${j + 1} are far enough apart`);
      }
    }
    t.ok(p.hit * 1.5 < p.near, `${k}: the next dot's tap area never covers a far-away dot`);
    // numbers big enough to read on a 360px phone (about 268px of picture): at least 9.5px
    t.ok(p.font * 268 / vw >= 9.5, `${k}: numbers readable on a phone`);
    for (const f of [p.faint, "img/hero/piggy.webp"]) if (f) t.ok(fs.existsSync(path.join(ONLINE, f)), `${f} exists`);
  }
  // the lightning bolt dots lie on the bolt's corners
  for (const c of [[650, 0], [120, 1010], [515, 1010], [300, 1800], [530, 1800], [1130, 670], [745, 670], [1080, 0]])
    t.ok(P.bolt.pts.some(p => p[0] === c[0] && p[1] === c[1]), `bolt corner ${c} is a dot`);

  // ---- play Piggy like a child
  t.reset();
  let h = t.render();
  const esc = t.ctx().esc;
  t.ok(h.includes(esc(L.start)), "start message shown");
  let dots = t.acts(h, "dot");
  t.eq(dots.length, BOOK_N, "53 dots to tap");
  // the tap targets: one dot is focusable (the next one), all have labels
  t.eq((h.match(/tabindex="0"/g) || []).length, 1, "only the next dot is in the tab order");
  // a wrong tap first: far-away dot 30
  t.click("dot", {i: "29"});
  t.eq(t.state().joined, 0, "a wrong tap joins nothing");
  h = t.render();
  t.ok(h.includes(esc(L.wrong(30, 1))), "a gentle hint after a wrong tap");
  t.ok(/class="dtd-dot[^"]*wrong/.test(h), "the wrong dot shakes");
  t.ok(/class="dtd-dot next glow/.test(h), "the next dot glows");
  t.ok(!t.done(), "no bolt yet");
  for (let i = 0; i < BOOK_N; i++) {
    if (i === 10) { t.click("dot", {i: "40"}); t.eq(t.state().joined, 10, "wrong tap in the middle does not count"); }
    if (i === 20) { t.click("dot", {i: "3"}); t.eq(t.state().joined, 20, "tapping an old dot does nothing"); t.eq(t.state().wrong, null, "and is not a mistake"); }
    if (i === 15) { t.click("hint"); t.ok(t.render().includes("next glow"), "hint makes the next dot glow"); }
    if (i === BOOK_N - 1) { t.render(); t.ok(!t.done(), "no bolt until the very last dot is joined"); }
    if (i === 25) {   // halfway: switch language and back, the game goes on
      const other = lang === "en" ? "da" : "en";
      t.lang(other); const ho = t.render(); t.lang(lang);
      t.ok(ho.includes(t.LPQ.byId.dots.text[other].count(25, BOOK_N)), "switching language keeps the progress");
      t.eq(t.state().joined, 25, "still 25 dots joined");
    }
    // find the dot to tap by its number in the html, as a child reads it
    h = t.render();
    const m = h.match(new RegExp(`data-i="(\\d+)"[^>]*aria-label="[^"]*\\b${i + 1}"`));
    t.ok(m, `dot ${i + 1} is on the page`);
    t.click("dot", {i: m ? m[1] : String(i)});
    t.eq(t.state().joined, i + 1, `dot ${i + 1} joined`);
  }
  h = t.render();
  t.ok(t.done(), "bolt awarded after Piggy");
  t.eq(t.state().misses, 2, "two mistakes were counted, and forgiven");
  t.ok(h.includes(esc(L.doneP(BOOK_N))), "Piggy revealed message");
  t.ok(h.includes("<polygon"), "the outline is closed and filled");
  t.ok(h.includes('href="img/hero/piggy.webp"'), "Piggy's picture is revealed");
  t.eq(t.acts(h, "dot").length, 0, "no more dots to tap");
  t.ok(t.acts(h, "pic").some(a => a.v === "bolt"), "offers the harder picture");

  // ---- fat finger: tapping the dot right after the next one still joins the next one
  t.click("again");
  t.eq(t.state().joined, 0, "again starts over");
  t.click("dot", {i: "0"});
  const p = P.piggy.pts, nearOk = dist(p[1], p[2]) <= P.piggy.near;
  t.click("dot", {i: "2"});
  t.eq(t.state().joined, nearOk ? 2 : 1, "a tap on a neighbour close to the next dot is handled kindly");

  // ---- switching picture keeps each picture's progress; an unknown picture is ignored
  t.reset();
  for (let i = 0; i < 5; i++) t.click("dot", {i: String(i)});
  t.click("pic", {v: "bolt"});
  t.eq(t.state().joined, 0, "the bolt starts at dot 1");
  t.click("dot", {i: "0"});
  t.click("pic", {v: "piggy"});
  t.eq(t.state().joined, 5, "back to Piggy: the 5 dots are still joined");
  t.click("pic", {v: "nope"});
  t.eq(t.state().pic, "piggy", "unknown picture ignored");
  t.click("pic", {v: "bolt"});
  t.eq(t.state().joined, 1, "the bolt remembers its dot too");
  t.ok(!t.done(), "no bolt for a half-done picture");
  h = t.render();
  t.ok(/r="84"/.test(h), "the next dot has a bigger tap area");

  // ---- the lightning bolt, on a fresh start, solved straight through
  t.reset();
  t.click("pic", {v: "bolt"});
  h = t.render();
  const nb = P.bolt.pts.length;
  t.eq(t.acts(h, "dot").length, nb, "bolt dots shown");
  t.ok(h.includes(esc(L.count(0, nb))), "bolt counter");
  for (let i = 0; i < nb; i++) t.click("dot", {i: String(i)});
  h = t.render();
  t.ok(t.done(), "bolt awarded after the lightning bolt");
  t.ok(h.includes(esc(L.doneB(nb))), "bolt done message");
  t.ok(t.state().finished.bolt, "bolt picture marked finished");

  // ---- keyboard: Enter on the focused next dot joins it
  t.click("again");
  let prevented = false;
  const r = q.key({key: "Enter", target: {dataset: {act: "dot", i: "0"}}, preventDefault() { prevented = true; }}, t.ctx());
  t.ok(r === true && prevented && t.state().joined === 1, "Enter joins a dot");

  // ---- text sanity in this language
  for (const k of ["start", "lead", "leadBolt", "whyP", "whyB"]) t.ok(L[k].length > 10, `${k} text present`);
  t.ok(!/undefined|NaN/.test(L.wrong(3, 4) + L.next(5) + L.count(1, 2)), "text functions work");
  t.ok(lang === t.ctx().lang, "language set");
};
