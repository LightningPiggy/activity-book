// Read the story like a child (Next, Back, Next ... to the end), check the bolt, and check every
// scene's text against the book: generator/book.py STORY (English) and generator/lang_da.py, lang_de.py, lang_es.py TR (Danish, German, Spanish).
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const GEN = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "../../../generator");
const unq = s => s.replace(/\\(["'\\])/g, "$1");

function bookStory() {
  const src = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
  const block = src.slice(src.indexOf("STORY = ["), src.indexOf("\n]\n", src.indexOf("STORY = [")));
  const out = [];
  for (const m of block.matchAll(/\(\s*"([^"]+)",((?:\s*"(?:\\.|[^"\\])*")+)\s*\)/g)) {
    const text = [...m[2].matchAll(/"((?:\\.|[^"\\])*)"/g)].map(x => unq(x[1])).join("");
    out.push([m[1], text]);
  }
  return out;
}
function langTR(lang) {
  const src = fs.readFileSync(path.join(GEN, `lang_${lang}.py`), "utf8"), tr = {};
  for (const m of src.matchAll(/(['"])((?:\\.|(?!\1)[^\\])*)\1:\s*\n\s*(['"])((?:\\.|(?!\3)[^\\])*)\3/g)) tr[unq(m[2])] = unq(m[4]);
  return tr;
}

export default async (t, lang) => {
  const q = t.LPQ.byId.story;
  t.eq([q.group, q.hero, q.bolt], ["story", "piggy", true], "registration");
  const story = bookStory(), tr = lang === "en" ? {} : langTR(lang);
  t.ok(Object.keys(tr).length > 100 || lang === "en", `lang_${lang}.py TR read`);
  t.eq(story.length, 9, "book STORY has 9 scenes");
  t.eq(q.KEYS, story.map(x => x[0]), "scene keys match book STORY order");
  t.eq(q.PART1, 5, "part 1 is STORY[:5]");
  const L = t.ctx().L;
  t.eq(Object.keys(L).sort(), Object.keys(q.text.en).sort(), `${lang} has the same keys as en`);
  t.eq(typeof L.count, "function", "page counter is a function");
  if (lang !== "en") for (const k of Object.keys(q.text.en)) if (typeof L[k] === "string" && !["sub"].includes(k)) t.ok(L[k] !== q.text.en[k], `${lang} ${k} is translated`);
  t.eq(L.scenes.length, story.length, "one screen per scene");
  story.forEach(([key, en], k) => {
    const want = lang === "en" ? en : tr[en];
    t.ok(want, `scene ${k} (${key}): book text found${lang === "en" ? "" : ` in lang_${lang} TR`}`);
    t.eq(L.scenes[k][0], want, `scene ${k} (${key}) text is the book's`);
    t.ok(L.scenes[k][1].length > 3, `scene ${k} has alt text`);
  });
  const book = lang === "en" ? (s => s) : (s => tr[s]);
  for (const s of ["Lightning Piggy's Origin Story", "Once upon a time...", "The Beginning :)", "Read the original story at lightningpiggy.com/about/origin-story"]) t.ok(book(s), `book has ${lang} for "${s}"`);
  if (lang !== "en") t.eq(L.title, langTR(lang)["Story time"], "quest title is the book's 'Story time'");
  t.eq(L.h, book("Lightning Piggy's Origin Story"), "title is the book's");
  t.eq(L.kind, book("Once upon a time..."), "kicker is the book's");
  t.eq(L.end, book("The Beginning :)"), "ending is the book's");
  t.eq(L.more, book("Read the original story at lightningpiggy.com/about/origin-story"), "link line is the book's");

  // Read through like a child.
  t.reset();
  let h = t.render();
  t.eq(t.acts(h, "next").length, 1, "first page has Next");
  t.ok(/data-act="back" disabled/.test(h), "Back is disabled on page 1");
  t.ok(h.includes('src="img/hero/piggy.webp"'), "page 1 shows Piggy");
  t.ok(h.includes(L.part1), "page 1 says part 1");
  t.click("next"); t.click("back");
  t.eq(t.state().i, 0, "Back goes back");
  t.click("back");
  t.eq(t.state().i, 0, "cannot go before page 1");
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  for (let k = 0; k < story.length; k++) {
    h = t.render();
    t.eq(t.state().i, k, `on page ${k + 1}`);
    const key = story[k][0];
    t.ok(h.includes(esc(L.scenes[k][0])) || h.includes(L.scenes[k][0]), `page ${k + 1} shows the book text`);
    t.ok(h.includes(k < 5 ? L.part1 : L.part2), `page ${k + 1} shows the right part`);
    if (key === "storm" || key === "rabbithole") t.ok(h.includes("<svg") && h.includes('href="img/hero/piggy.webp"'), `page ${k + 1} draws the ${key} scene`);
    else for (const hk of key.split("+")) t.ok(h.includes(`src="img/hero/${hk}.webp"`), `page ${k + 1} shows ${hk}`);
    t.eq((h.match(/<i class="g"><\/i>/g) || []).length, k, `page ${k + 1}: ${k} dots filled`);
    const last = k === story.length - 1;
    t.eq(t.done(), last, `bolt ${last ? "given" : "not yet given"} on page ${k + 1}`);
    if (!last) { t.eq(t.acts(h, "next").length, 1, `page ${k + 1} has Next`); t.click("next"); }
    else {
      t.eq(t.acts(h, "next").length, 0, "no Next on the last page");
      t.ok(h.includes(esc(L.end)) || h.includes(L.end), "last page says The Beginning");
      t.eq(t.acts(h, "again").length, 1, "last page offers reading again");
    }
  }
  t.click("next");
  t.eq(t.state().i, story.length - 1, "Next on the last page stays");
  t.click("again");
  t.eq(t.state().i, 0, "Read again starts over");
  t.render();
  t.ok(t.done(), "bolt kept after reading again");

  // Keyboard arrows work too.
  const ctx = t.ctx();
  q.key({key: "ArrowRight"}, ctx); t.eq(t.state().i, 1, "right arrow = next");
  q.key({key: "ArrowLeft"}, ctx); t.eq(t.state().i, 0, "left arrow = back");
  q.key({key: "ArrowRight", target: {tagName: "INPUT"}}, ctx); t.eq(t.state().i, 0, "arrows typed in a text box do not turn the page");
  q.key({key: "ArrowRight", altKey: true}, ctx); t.eq(t.state().i, 0, "Alt+arrow (browser back/forward) is left alone");

  // Every picture has alt text; the two-hero picture names both heroes.
  t.reset();
  for (let k = 0; k < story.length; k++) {
    h = t.render();
    t.ok(!/<img [^>]*alt=""/.test(h), `page ${k + 1}: no picture without alt text`);
    if (story[k][0] === "satoshi+hal") t.ok(h.includes('alt="Satoshi"') && h.includes('alt="Hal"') && h.includes(`aria-label="${esc(L.scenes[k][1])}"`), "Satoshi and Hal both described");
    if (k < story.length - 1) t.click("next");
  }
  t.ok(!h.includes(t.ctx().G.right), "ending does not say 'that's right' (nothing was asked)");
};
