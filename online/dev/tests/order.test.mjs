// Put the Story in Order: check the data against the book, then solve it by tapping like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..");
const book = fs.readFileSync(path.join(ROOT, "generator", "book.py"), "utf8");
const LANG_PY = Object.fromEntries(["da", "de", "es"].map(l => [l, fs.readFileSync(path.join(ROOT, "generator", `lang_${l}.py`), "utf8")]));
const TRY_AGAIN = {en: "Not quite", da: "Ikke helt", de: "Nicht ganz", es: "Casi"};

export default async (t, lang) => {
  const q = t.LPQ.byId.order, L = t.ctx().L;
  t.eq(q.group, "story", "group"); t.eq(q.hero, "rabbit", "hero"); t.eq(q.bolt, true, "bolt");

  // --- book data
  const shown = JSON.parse(book.match(/ORDER_SHOWN = (\[[^\]]*\])/)[1]);
  t.eq(q.ORDER_SHOWN, shown, "ORDER_SHOWN matches book.py");
  const storyLen = (book.match(/STORY = \[([\s\S]*?)\n\]/)[1].match(/^\s{4}\("/gm) || []).length;
  t.eq(storyLen, 9, "book STORY has 9 parts");
  t.ok(shown.every(i => i >= 0 && i < storyLen), "shown indices are inside STORY");
  // answers_text: order = {si: n for n, si in enumerate(sorted(ORDER_SHOWN), start=1)}
  const sorted = shown.slice().sort((a, b) => a - b);
  const expected = shown.map(si => sorted.indexOf(si) + 1);
  t.eq(expected, [5, 1, 6, 3, 4, 2], "book answer is 5, 1, 6, 3, 4, 2");
  t.eq(q.bookAnswer(), expected, "quest's book answer matches answers_text()");
  t.eq(q.RIGHT, sorted, "right order is the story order");

  // card texts are the book's ORDER_TEXT (English) and its TR translation (lang_<lang>.py)
  const otBlock = book.match(/ORDER_TEXT = \{([\s\S]*?)\n\}/)[1];
  const orderText = Object.fromEntries([...otBlock.matchAll(/(\d+): "([^"]*)"/g)].map(m => [m[1], m[2]]));
  t.eq(Object.keys(orderText).map(Number).sort((a, b) => a - b), sorted, "ORDER_TEXT has the six shown cards");
  for (const si of sorted) {
    const en = orderText[si];
    if (lang === "en") t.eq(L.cardsText[si], en, `card ${si} English text`);
    else {
      const esc = en.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      const m = LANG_PY[lang].match(new RegExp(`'${esc}':\\s*\\n\\s*'([^']*)'`));
      t.ok(m, `${lang} translation for card ${si} found in lang_${lang}.py`);
      if (m) t.eq(L.cardsText[si], m[1], `card ${si} ${lang} text`);
    }
  }

  // title is the book page's title (TR in lang_<lang>.py); no other language's text left behind
  if (lang !== "en") {
    const m = LANG_PY[lang].match(/'Put the Story in Order':\s*\n\s*'([^']*)'/);
    t.ok(m, `${lang} book title found`);
    if (m) t.eq(L.title, m[1], `${lang} title matches the book`);
    const all = t.LPQ.byId.order.text, mine = JSON.stringify(Object.entries(L).map(([k, v]) => typeof v === "function" ? v(2, 3) : v));
    for (const k of ["title", "yourStory", "cards", "newP", "win"])
      for (const other of Object.keys(all)) if (other !== lang) t.ok(!mine.includes(all[other][k]), `${lang} has no ${other} ${k}`);
    for (const k of Object.keys(all.en)) t.eq(typeof L[k], typeof all.en[k], `${lang} ${k} has the same kind as en`);
  }

  // --- every deal is a valid, mixed-up set of the six cards
  for (let seed = 0; seed < 40; seed++) {
    const d = q.deal(seed);
    t.eq(d.slice().sort((a, b) => a - b), sorted, `deal ${seed} has all six cards once`);
    t.ok(d.some((x, i) => x !== sorted[i]), `deal ${seed} is mixed up`);
  }
  t.eq(q.deal(0), shown, "first deal is the book's layout");

  // --- the rendered pile shows all six cards
  let h = t.render();
  let pile = t.acts(h, "put").map(a => +a.si);
  t.eq(pile.slice().sort((a, b) => a - b), sorted, "pile shows the six cards");
  t.eq(t.acts(h, "take").length, 0, "story starts empty");

  // --- a wrong attempt: place the pile as dealt (book order), check, get told which are wrong
  for (const si of pile) t.click("put", {si: String(si)});
  t.render();
  t.click("put", {si: String(pile[0])});
  t.eq(t.state().placed.length, 6, "a card cannot be placed twice");
  t.click("check");
  h = t.render();
  t.ok(!t.done(), "no bolt for a wrong order");
  t.ok(h.includes(TRY_AGAIN[lang]), "try-again feedback shown");
  const wrongIdx = shown.map((si, i) => si === sorted[i] ? -1 : i).filter(i => i >= 0);
  t.eq((h.match(/ord-card no/g) || []).length, wrongIdx.length, "every out-of-place card is marked red");
  t.ok(h.includes(t.ctx().esc(L.good(shown.length - wrongIdx.length))), "says how many cards are already right");
  t.eq(JSON.parse(JSON.stringify(t.state())), t.state(), "state is plain JSON");
  t.eq((h.match(/<li>/g) || []).length, wrongIdx.length, "every out-of-place card is explained");
  for (const i of wrongIdx) t.ok(h.includes(t.ctx().esc(L.moveIt(L.cardsText[shown[i]], i + 1))), `explains card at ${i + 1}`);

  // take back one card: it returns to the pile and the marks go away
  t.click("take", {si: String(shown[0])});
  h = t.render();
  t.eq(t.state().placed.length, 5, "take removes a card");
  t.ok(t.acts(h, "put").some(a => +a.si === shown[0]), "taken card is back in the pile");
  t.ok(!h.includes("ord-card no"), "marks cleared after a change");
  t.click("check");
  t.ok(!t.state().checked, "cannot check with a card missing");

  // --- solve it: start over and tap the cards in story order
  t.click("clear");
  h = t.render();
  t.eq(t.state().placed, [], "start over empties the story");
  for (const si of sorted) {
    t.ok(t.acts(h, "put").some(a => +a.si === si), `card ${si} is tappable in the pile`);
    t.click("put", {si: String(si)});
    h = t.render();
  }
  t.click("check");
  h = t.render();
  t.ok(t.done(), "bolt awarded for the right order");
  t.ok(h.includes(t.ctx().esc(L.win)), "win message shown");
  t.ok(h.includes(expected.join(", ")), "book answer shown after winning");
  t.eq(t.acts(h, "put").length + t.acts(h, "take").length, 0, "cards locked after winning");
  t.click("take", {si: String(sorted[0])});
  t.eq(t.state().placed, sorted, "a won story cannot be changed");
  t.ok(t.acts(h, "new").length === 1, "play again is offered");

  // --- play again with a new mix, solve every new deal through clicks
  for (let k = 0; k < 5; k++) {
    t.click("new");
    h = t.render();
    t.ok(!t.state().won && t.state().placed.length === 0, `new mix ${k} starts fresh`);
    pile = t.acts(h, "put").map(a => +a.si);
    t.eq(pile, q.deal(t.state().seed), `new mix ${k} shows its deal`);
    for (const si of sorted) t.click("put", {si: String(si)});
    t.click("check");
    t.ok(t.state().won, `new mix ${k} solved`);
  }
};
