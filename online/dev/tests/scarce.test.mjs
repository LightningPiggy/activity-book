// What Makes Good Money?: check the answer key and sums against the book page (generator/new/scarce/page.py
// and its tr_<lang>.py), then solve it like a child would: empty check, a wrong table, the explanations,
// fixing the boxes, the sticker question, wrong and right typed numbers in local style; then the bolt.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const PAGE_DIR = path.resolve(HERE, "../../../generator/new/scarce");
const PAGE = fs.readFileSync(path.join(PAGE_DIR, "page.py"), "utf8");
const TRF = l => fs.readFileSync(path.join(PAGE_DIR, `tr_${l}.py`), "utf8");
// the translation the book page gives for an English string (the line after the quoted key)
const tr = (src, en) => {
  const lines = src.split("\n"), i = lines.findIndex(l => l.trim() === `'${en}':` || l.trim() === `"${en}":`);
  if (i < 0) return null;
  const m = lines[i + 1].trim().match(/^(['"])(.*)\1,$/);
  return m ? m[2] : null;
};

export default async (t, lang) => {
  const q = t.LPQ.byId.scarce, L = t.ctx().L, G = t.ctx().G, en = q.text.en;

  // ---- the answer key is the book's (SCARCE_THINGS in page.py), and it is fair
  const rows = [...PAGE.matchAll(/\("([^"]+)", "(\w+)", \((\d), (\d), (\d), (\d)\),/g)].map(m => ({name: m[1], icon: m[2], key: m.slice(3, 7).map(Number)}));
  t.eq(rows.map(r => r.icon), q.THINGS, "same things, same order as the book");
  t.eq(rows.map(r => r.key), q.KEY, "same answer key as the book");
  t.eq(rows.map(r => r.name), en.things, "English names are the book's");
  const props = [...PAGE.matchAll(/^\s+\("([^"]+)", "(lock|hourglass|globe|pie)"\),$/gm)].map(m => m[1]);
  t.eq(props, en.props, "English properties are the book's");
  const K = Object.fromEntries(q.THINGS.map((k, i) => [k, q.KEY[i]]));
  t.eq(K.bitcoin, [1, 1, 1, 1], "bitcoin: fixed supply, lasts, quick to send, splits into sats");
  t.eq(K.apple[1], 0, "apples don't last");
  t.eq(K.sand[0], 0, "sand is not scarce");
  t.eq([K.gold[2], K.gold[3]], [0, 0], "gold is hard to send far and hard to split");
  t.eq(K.sticker[0], 0, "anyone can print stickers");
  t.eq(q.THINGS.filter(k => K[k].every(Boolean)), ["bitcoin"], "only bitcoin ticks every box");

  // ---- the sums
  t.eq(q.BTC, 21000000, "21 million bitcoin");
  t.eq(q.SATS, 100000000, "100,000,000 sats in a bitcoin");
  const A = Object.fromEntries(q.QS.map(x => [x.id, x.a]));
  t.eq(A.total, 2100000000000000, "21,000,000 x 100,000,000");
  t.ok(Number.isSafeInteger(A.total), "total is exact in JavaScript");
  t.eq(A.left, 21000000 - 19500000, "left to find");
  t.eq(A.leftSats, 1500000 * 100000000, "sats left to find");
  t.ok(PAGE.includes('SCARCE_MINED = "19,500,000"'), "same example number as the book");
  const m = PAGE.match(/SCARCE_MATHS = \(([\s\S]*?")\)\n/);
  const maths = m ? m[1].replace(/"\s*\n\s*"/g, "") : "";
  for (const x of q.QS) t.ok(maths.includes(t.LPQ.num(x.a, "en")), `book answer has ${t.LPQ.num(x.a, "en")}`);

  // ---- wording: lists line up, and da/de/es use the book page's translations
  t.eq(L.things.length, 6, "6 things");
  t.eq(L.ex.length, 6, "6 explanation rows");
  L.ex.forEach((r, i) => t.eq(r.length, 4, `row ${i} has 4 explanations`));
  if (lang !== "en") {
    const src = TRF(lang);
    en.things.forEach((e, i) => t.eq(L.things[i], tr(src, e), `thing ${i} is the book's word`));
    en.props.forEach((e, i) => t.eq(L.props[i], tr(src, e), `property ${i} is the book's word`));
    for (const k of ["story", "fact", "stickerQ"]) {
      const book = tr(src, k === "stickerQ" ? "If anyone could print more golden stickers, would they still be special? Why?" : en[k]);
      t.ok(book && (L[k] === book || book.startsWith(L[k].replace(/\?$/, ""))), `${k} is the book's text`);
    }
    t.eq(L.h, tr(src, "What Makes Good Money?"), "heading is the book's title");
    t.eq(L.s2.replace(/^2\. /, ""), tr(src, "Only 21 Million"), "section 2 is the book's heading");
    for (const k of ["title", "sub", "side", "lead", "how", "fill", "tableOk", "tableWhy", "stickerWrong", "stickerWhy", "done", "doneWhy"]) t.ok(L[k] && L[k] !== en[k], `${k} is translated`);
    L.ex.forEach((r, i) => r.forEach((x, c) => t.ok(x !== en.ex[i][c], `explanation ${i}/${c} is translated`)));
    t.ok(!/\b(the|and|boxes|need)\b/i.test(JSON.stringify(L) + L.wrongN(3) + L.progress(1, 5)), "no English words left");
  }
  const fmt = n => t.ctx().num(n);
  for (const x of q.QS) t.ok(L.qs[x.id][2].includes(fmt(x.a)), `${x.id}: explanation says ${fmt(x.a)}`);
  t.ok(L.qs.left[0].includes(fmt(q.MINED)), "question b) shows the example number");
  t.ok(L.ex[5][3].includes(fmt(q.SATS)), "bitcoin splits into 100,000,000 sats");

  // ---- number reading
  for (const [s, v] of [["2100000000000000", 2.1e15], ["2,100,000,000,000,000", 2.1e15], ["2.100.000.000.000.000", 2.1e15],
    ["2 100 000 000 000 000", 2.1e15], ["1500000", 1.5e6], ["1.500.000 bitcoin", 1.5e6], ["1,500,000 bitcoins", 1.5e6],
    ["150.000.000.000.000 Sats", 1.5e14], [" 150,000,000,000,000 ", 1.5e14]]) t.eq(q.parse(s), v, `parse ${s}`);
  t.ok(isNaN(q.parse("lots")), "words are not a number");

  // ---- play: the table
  let h = t.render();
  t.eq(t.acts(h, "cell").length, 24, "24 boxes to tap");
  t.ok(h.includes(L.props[2]) && h.includes(L.things[4]), "table shows the properties and things");
  t.click("check");
  t.eq(t.state().msg, "fill", "checking an empty table asks to fill it in");
  // a child who says YES everywhere: tap every box once
  for (const a of t.acts(t.render(), "cell")) t.click("cell", a);
  t.ok(Object.values(t.state().cells).every(v => v === 1), "one tap = yes");
  t.click("check");
  h = t.render();
  const nWrong = q.KEY.flat().filter(v => v === 0).length;
  t.eq(Object.values(t.state().marks).filter(v => v === false).length, nWrong, "every 'no' box is marked wrong");
  t.ok(h.includes(t.ctx().esc(L.wrongN(nWrong))), "says how many boxes need another look");
  t.ok(h.includes(t.ctx().esc(L.ex[0][0])) && !h.includes(t.ctx().esc(L.ex[5][0])), "explains the wrong boxes only");
  t.ok(!t.done(), "no bolt yet");
  // read the explanations and fix: tap the wrong boxes again (yes -> no)
  q.KEY.forEach((row, r) => row.forEach((v, c) => { if (v === 0) t.click("cell", {r: String(r), c: String(c)}); }));
  t.ok(!t.render().includes(t.ctx().esc(L.ex[0][0])), "a changed box loses its explanation");
  t.click("check");
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.tableOk)), "table all right");
  t.eq(t.acts(h, "check").length, 0, "no more check button for the table");
  t.ok(!t.done(), "no bolt before part 2");

  // ---- play: the sticker question
  t.click("sticker", {v: String(1 - q.STICKER)});
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.stickerWrong)), "wrong sticker answer gets a gentle hint");
  t.click("sticker", {v: String(q.STICKER)});
  t.ok(t.render().includes(t.ctx().esc(L.stickerWhy)), "sticker answer explained");

  // ---- play: the sums, typed like a child (a wrong try, an empty try, then local format)
  t.click("answer", {q: "total"});
  t.eq(t.state().last.total, "empty", "empty answer");
  t.ctx().s.typed.total = "21000000000000";
  t.click("answer", {q: "total"});
  t.eq(t.state().last.total, "wrong", "too few zeros is wrong");
  t.ok(t.render().includes(t.ctx().esc(L.qs.total[3])), "hint shown");
  for (const x of q.QS) {
    t.ctx().s.typed[x.id] = fmt(x.a) + (x.id === "left" ? " " + L.qs.left[1] : "");
    t.click("answer", {q: x.id});
    t.ok(t.state().ok[x.id], `${x.id} accepted as "${t.ctx().s.typed[x.id]}"`);
  }
  h = t.render();
  t.ok(t.done(), "bolt awarded at the end");
  t.ok(h.includes(t.ctx().esc(L.done)), "done message");
  t.eq(t.acts(h, "again").length, 1, "play again button");
  t.click("again");
  t.eq(Object.keys(t.state().cells).length, 0, "play again starts fresh");
};
