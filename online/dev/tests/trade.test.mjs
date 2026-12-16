// Swap Shop: the book's market equals the book page (TRADE_MARKET, TRADE_SATS, TRADE_PRICE) and has exactly one
// working chain; every generated market has exactly one chain (the shortest), a dead end and a fair sats question.
// Then a child plays: wrong taps, a dead end, start again, the right chain, buying with sats, the sats-left question,
// and the same again on a "new market".
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const GEN = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..", "generator");
const bookSrc = () => {
  for (const f of [path.join(GEN, "book.py"), path.join(GEN, "new", "trade", "page.py")]) {
    if (fs.existsSync(f)) { const s = fs.readFileSync(f, "utf8"); if (s.includes("TRADE_MARKET = [")) return s; }
  }
  return "";
};

// breadth-first search over (item, used heroes): length and number of shortest chains
function shortest(m) {
  let level = [[m.start, []]], steps = 0;
  while (level.length) {
    const done = level.filter(([it]) => it === m.goal);
    if (done.length) return [steps, done.length];
    level = level.flatMap(([it, u]) => m.heroes.map((x, i) => i).filter(i => m.heroes[i].wants === it && !u.includes(i)).map(i => [m.heroes[i].has, u.concat([i])]));
    steps++;
  }
  return [null, 0];
}

function checkMarket(t, q, m, label) {
  t.eq(m.heroes.length, 6, label + ": 6 heroes");
  t.eq(new Set(m.heroes.map(x => x.h)).size, 6, label + ": different heroes");
  t.eq(new Set(m.heroes.map(x => x.has)).size, 6, label + ": every hero has a different thing");
  t.ok(m.heroes.every(x => x.has !== x.wants && q.ITEMS.includes(x.has) && q.ITEMS.includes(x.wants)), label + ": items valid");
  t.ok(!m.heroes.some(x => x.has === m.start) && m.heroes.some(x => x.has === m.goal), label + ": start not on sale, goal is");
  const p = q.paths(m), [len, nShort] = shortest(m);
  t.eq(p.found.length, 1, label + ": exactly one chain reaches the goal");
  t.ok(nShort === 1 && len === p.found[0].length && len >= 3, label + ": the chain is the unique shortest one, 3+ swaps");
  t.ok(p.dead.length >= 1, label + ": there is a dead end to learn from");
  const left = m.sats - m.price, o = q.options(m);
  t.ok(left > 0 && m.price > 0, label + ": sats left is positive");
  t.ok(o.length === 3 && new Set(o).size === 3 && o.filter(v => v === left).length === 1, label + ": 3 different options, one right");
}

// play a market like a child, through clicks; returns the html at the end
function play(t, q, L, lang, label) {
  const m = q.makeMarket(t.state().seed), chain = q.paths(m).found[0];
  // a wrong tap: someone who does not want what Piggy has
  const wrong = m.heroes.findIndex(x => x.wants !== m.start);
  t.click("trade", {h: String(wrong)});
  t.eq(t.state().has, m.start, label + ": a hero who doesn't want it won't swap");
  t.ok(t.render().includes(t.ctx().esc(L.noHead)), label + ": feedback says no swap");
  // the dead end: follow swaps that leave the chain until nobody wants Piggy's thing
  const dead = q.paths(m).dead[0];
  for (const i of dead) t.click("trade", {h: String(i)});
  let h = t.render();
  t.ok(h.includes(t.ctx().esc(L.deadHead)) && t.acts(h, "restart").length === 1, label + ": dead end explained, start again offered");
  t.click("restart");
  t.eq([t.state().has, t.state().log.length], [m.start, 0], label + ": started again");
  // the right chain, tapped in the order shown by the cards' data-h
  for (const [k, i] of chain.entries()) {
    h = t.render();
    t.ok(t.acts(h, "trade").some(a => a.h === String(i)), label + ": hero card is tappable");
    t.click("trade", {h: String(i)});
    if (k === 0) { t.click("trade", {h: String(i)}); t.ok(t.state().log.length === 1, label + ": a hero swaps only once"); }
  }
  t.eq(t.state().phase, "won", label + ": reached the goal");
  h = t.render();
  t.ok(h.includes(t.ctx().esc(L.wonHead(chain.length))), label + ": swap count shown");
  t.ok(!t.done() || label !== "book", label + ": no bolt yet for bartering alone");
  t.click("sats");
  const seller = m.heroes.findIndex(x => x.has === m.goal);
  t.click("buy", {h: String((seller + 1) % 6)});
  t.eq(t.state().phase, "sats", label + ": buying the wrong thing does nothing");
  t.click("buy", {h: String(seller)});
  t.eq(t.state().phase, "quiz", label + ": one tap buys the goal");
  h = t.render();
  const opts = t.acts(h, "answer").map(a => +a.v), left = m.sats - m.price;
  t.ok(opts.includes(left), label + ": right answer offered");
  t.click("answer", {v: String(opts.find(v => v !== left))});
  t.ok(!t.done() || label !== "book", label + ": wrong answer gives no bolt");
  t.click("answer", {v: String(left)});
  t.ok(t.done(), label + ": bolt awarded");
  return t.render();
}

export default async (t, lang) => {
  const q = t.LPQ.byId.trade, L = q.text[lang], en = q.text.en;
  // the book's market
  const src = bookSrc();
  t.ok(src, "book page source with TRADE_MARKET found");
  if (src) {
    const mk = src.match(/TRADE_MARKET = \[([\s\S]*?)\]\n/);
    const rows = mk ? [...mk[1].matchAll(/\("(\w+)", "i_(\w+)", "i_(\w+)"\)/g)].map(r => ({h: r[1], has: r[2], wants: r[3]})) : [];
    t.eq(q.BOOK.heroes, rows, "quest market equals the book's TRADE_MARKET");
    const sp = src.match(/TRADE_SATS, TRADE_PRICE, TRADE_SELL = (\d+), (\d+), (\d+)/);
    t.ok(sp && +sp[1] === q.BOOK.sats && +sp[2] === q.BOOK.price, "sats and price equal the book");
    t.ok(src.includes('TRADE_START, TRADE_GOAL = "i_acorn", "i_kite"'), "start and goal equal the book");
  }
  checkMarket(t, q, q.BOOK, "book");
  t.eq(q.paths(q.BOOK).found[0].map(i => q.BOOK.heroes[i].h), ["squirrel", "rabbit", "dino", "schifty"], "book chain");
  for (let seed = 1; seed <= 400; seed++) { const m = q.makeMarket(seed); t.ok(m !== q.BOOK, "seed " + seed + ": generated"); checkMarket(t, q, m, "seed " + seed); }
  // every item has a picture and a name in this language
  for (const k of q.ITEMS) t.ok(q.ICON[k] && L.items[k] && L.items[k][0] && L.items[k][1], "item " + k);
  if (lang !== "en") {
    for (const k of ["title", "sub", "side", "h", "lead", "tip", "wonWhy", "satsH", "q", "newMarket", "toSats"]) t.ok(L[k] !== en[k], k + " is translated");
    t.ok(q.ITEMS.filter(k => k !== "banana").every(k => L.items[k][1] !== en.items[k][1]), "items are translated");
  }
  // play the book's market, then a new market
  t.reset();
  let h = play(t, q, L, lang, "book");
  t.ok(h.includes(t.ctx().esc(L.tip)), "tip shown at the end");
  t.ok(t.acts(h, "new").length === 1, "new market button");
  t.click("new");
  const s1 = t.state().seed;
  t.ok(s1 > 0 && t.state().phase === "barter" && t.state().log.length === 0, "new market starts fresh");
  delete t.LPQ.S.done.trade;
  h = play(t, q, L, lang, "new market");
  t.click("new");
  t.ok(t.state().seed !== s1, "another new market is different");
  t.click("book");
  t.eq(t.state().seed, 0, "back to the book's market");
};
