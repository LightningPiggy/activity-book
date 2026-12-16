// Sort every item correctly and check the bolt is awarded; a wrong pick is marked wrong.
// Every language sorts the same things the same way, and da/de/es use the book's own wording
// (generator/lang_<lang>.py) for the buttons and the things to sort.
import {readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";

const book = (lang) => readFileSync(fileURLToPath(new URL(`../../../generator/lang_${lang}.py`, import.meta.url)), "utf8");
// The translation the book gives for an English string in TR (the line after the quoted key).
const tr = (src, en) => {
  const lines = src.split("\n"), i = lines.findIndex(l => l.trim() === `'${en}':` || l.trim() === `"${en}":`);
  if (i < 0) return null;
  const m = lines[i + 1].trim().match(/^(['"])(.*)\1,$/);
  return m ? m[2] : null;
};

export default async (t, lang) => {
  const items = t.ctx().L.items, L = t.ctx().L, en = t.LPQ.byId.privacy.text.en;
  t.eq(items.map(it => it[2]), en.items.map(it => it[2]), "same share/keep answers as English");
  if (lang !== "en") {
    const src = book(lang);
    t.eq(L.share, tr(src, "OK to share"), "share button uses the book's words");
    t.eq(L.keep, tr(src, "Keep secret!"), "keep button uses the book's words");
    for (const it of items) t.ok(src.includes(it[0]), `book has "${it[0]}"`);
    items.forEach((it, k) => t.ok(it[3] !== en.items[k][3] && (!it[1] || it[1] !== en.items[k][1]), `"${it[0]}" hint and reason are translated`));
    for (const k of ["title", "sub", "side", "h", "lead", "share", "keep", "next", "wrongShare", "wrongKeep", "tip"]) t.ok(L[k] && L[k] !== en[k], `${k} is translated`);
    t.ok(!L.done(3, 10).includes("sorted"), "done message is translated");
    if (lang === "de" || lang === "es") {
      t.eq(L.title, tr(src, "Privacy"), "title uses the book's word");
      t.eq(L.side, tr(src, "Hal the panther is a cypherpunk: someone who writes code to keep people private and free."), "side text is the book's sentence");
      // Where the book gives a hint (the English hint is in the book), use the book's words for it.
      items.forEach((it, k) => { if (src.includes(en.items[k][1]) && en.items[k][1]) t.ok(src.includes(it[1]), `book has hint "${it[1]}"`); });
    }
  }
  t.click("pick", {v: String(1 - items[0][2])});
  t.eq(t.state().answers, [false], "wrong first pick is recorded as wrong");
  t.reset();
  for (const it of items) { t.click("pick", {v: String(it[2])}); t.click("next"); }
  t.eq(t.state().answers.filter(Boolean).length, items.length, "all correct");
  const h = t.render();
  t.ok(t.done(), "bolt awarded at the end");
  t.ok(t.acts(h, "again").length === 1, "play again button shown");
};
