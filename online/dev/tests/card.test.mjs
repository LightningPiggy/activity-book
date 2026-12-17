// Design a wallet card like a child: pick each card (and "draw my own"), name it with a nym, finish it.
// Checks the card designs and colours against generator/book.py, the book's text against generator/lang_da/de/es.py,
// that every image used exists, that nym ideas are valid, and that personal-looking names are refused kindly.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const ONLINE = path.resolve(HERE, "..", "..");
const GEN = path.resolve(ONLINE, "..", "generator");
const book = fs.readFileSync(path.join(GEN, "book.py"), "utf8");
const LANGFILE = {};
for (const l of ["da", "de", "es"]) LANGFILE[l] = fs.readFileSync(path.join(GEN, `lang_${l}.py`), "utf8");

// TR entry: English key line followed by its translated value line (in lang_<l>.py)
const tr = (en, l) => {
  const lines = LANGFILE[l].split("\n");
  for (let i = 0; i < lines.length - 1; i++) {
    const k = lines[i].trim();
    if (k === `'${en}':` || k === `"${en}":`) return lines[i + 1].trim().replace(/^['"]|['"],$/g, "");
  }
  return null;
};

export default async (t, lang) => {
  const q = t.LPQ.byId.card, L = t.ctx().L, EN = q.text.en;
  t.eq(q.bolt, false, "creative quest has no bolt");
  t.eq(q.group, "create", "group");
  t.eq(q.hero, "penguin", "hero");

  // card designs and colours match the book's CARD_ART / CARD_GRAD, in order
  const art = JSON.parse(book.match(/CARD_ART = (\[.*\])/)[1].replace(/'/g, '"'));
  const grad = [...book.match(/CARD_GRAD = \[(.*)\]/)[1].matchAll(/\("(#[0-9A-F]{6})", "(#[0-9A-F]{6})"\)/g)].map(m => [m[1], m[2]]);
  t.eq(q.DESIGNS.map(d => path.basename(d.img, ".webp")), art.map(f => f.replace(".png", "")), "card art matches book CARD_ART");
  t.eq(q.DESIGNS.map(d => d.grad), grad, "card colours match book CARD_GRAD");
  for (const d of q.DESIGNS) t.ok(fs.existsSync(path.join(ONLINE, d.img)), "image exists: " + d.img);

  // book text: English is the book's, Danish/German/Spanish are the book's translations
  const NYM1 = "A nym is a made-up name for the internet: no real name needed!", NYM2 = "Nym idea: colour + animal + lucky number, like PinkPanther21.";
  for (const k of ["h", "lead", "rules"]) {
    for (const l of ["da", "de", "es"]) t.ok(tr(EN[k], l) !== null, `book (${l}) has the English text for ${k}`);
    if (lang !== "en") t.eq(L[k], tr(EN[k], lang), `${lang} ${k} is the book's translation`);
  }
  t.ok(book.includes('"Design a Wallet Card"'), "book page title");
  t.ok(book.includes(NYM2), "nym idea in the English book");
  t.eq(L.nymTip, lang === "en" ? NYM1 + " " + NYM2 : tr(NYM1, lang) + " " + tr(NYM2, lang), "nym tip text from the book");
  const sats = t.ctx().num(21000) + " " + L.balance;
  t.eq(sats, lang === "en" ? "21,000 sats" : tr("21,000 sats", lang), "balance as in the book");

  // no pick yet: only the picker and the safety text, finish not offered
  let h = t.render();
  t.eq(t.acts(h, "pick").map(a => a.v), ["bee", "whale", "owl", "cat", "own"], "five choices");
  t.eq(t.acts(h, "finish").length, 0, "no finish button before picking");
  t.ok(h.includes(L.safe) || h.includes(t.ctx().esc(L.safe)), "safety message shown");
  t.eq(t.click("finish"), false, "finish without a pick does nothing");

  const imgsOk = html => { for (const m of html.matchAll(/src="([^"]+)"/g)) t.ok(fs.existsSync(path.join(ONLINE, m[1])), "image exists: " + m[1]); };
  imgsOk(h);

  // each ready-made card: pick, try to finish without a name, type a nym, finish
  for (const [i, d] of q.DESIGNS.entries()) {
    localStorageClear(t); t.reset();
    t.click("pick", {v: d.k});
    h = t.render();
    t.ok(h.includes(d.img), `${d.k}: card art shown`);
    t.ok(h.includes(t.ctx().esc(L.names[i])), `${d.k}: name shown`);
    t.ok(h.includes(sats), `${d.k}: balance shown`);
    imgsOk(h);
    t.click("finish");
    t.eq(t.state().warn, "empty", `${d.k}: empty name refused`);
    h = t.render(); t.ok(h.includes(t.ctx().esc(L.noName)), `${d.k}: kind empty-name message`);
    t.LPQ.byId.card.input({dataset: {in: "name"}, value: "kid@mail.com", closest: () => null}, t.ctx());
    t.eq(t.state().warn, "", "typing clears the warning");
    t.click("finish");
    t.eq(t.state().warn, "personal", `${d.k}: email refused`);
    q.input({dataset: {in: "name"}, value: "Golden" + d.k + "7", closest: () => null}, t.ctx());
    t.click("finish");
    t.ok(t.state().finished, `${d.k}: card finished`);
    h = t.render();
    t.ok(h.includes("Golden" + d.k + "7"), `${d.k}: nym on the card`);
    t.ok(h.includes(t.ctx().esc(L.ready)), `${d.k}: ready message`);
    t.eq(t.ctx().load("card", null), {pick: d.k, grad: 0, name: "Golden" + d.k + "7"}, `${d.k}: saved on this device`);
    t.ok(!t.done(), `${d.k}: no bolt for a creative quest`);
    // coming back later shows the saved card
    delete t.LPQ.S.states.card;
    t.ok(t.state().finished && t.state().pick === d.k, `${d.k}: saved card restored`);
    t.click("edit"); t.ok(!t.state().finished && t.state().name === "Golden" + d.k + "7", "edit keeps the card");
    t.click("again"); t.ok(t.state().pick === null && t.state().name === "", "start again clears");
  }

  // draw my own: every background colour gives its own pad with that gradient
  localStorageClear(t); t.reset();
  t.click("pick", {v: "own"});
  h = t.render();
  t.eq(t.acts(h, "grad").length, q.GRADS.length, "all background colours offered");
  t.eq(q.GRADS.slice(0, 4), grad, "drawing backgrounds are the book's card colours");
  t.eq(L.bgNames.length, q.GRADS.length, "a name for every background");
  t.ok(h.includes(t.ctx().esc(L.rules)), "designer rules shown");
  for (let g = 0; g < q.GRADS.length; g++) {
    t.click("grad", {v: String(g)});
    h = t.render();
    t.ok(h.includes(`data-pad="card-own-${g}"`), `pad for colour ${g}`);
    const bg = decodeURIComponent(h.match(/data-bg="data:image\/svg\+xml,([^"]+)"/)[1]);
    t.ok(bg.includes(q.GRADS[g][0]) && bg.includes(q.GRADS[g][1]), `pad background ${g} uses the gradient`);
    t.ok(h.includes('width="720" height="400"'), "card-shaped pad 360:200 like the book");
  }
  t.click("grad", {v: "99"}); t.eq(t.state().grad, q.GRADS.length - 1, "bad colour ignored");

  // nym ideas: many seeds, all valid, never personal, short enough
  const seen = new Set();
  for (let k = 0; k < 60; k++) {
    t.click("idea");
    const n = t.state().name;
    seen.add(n);
    const m = n.match(/^(\D+?)(\d+)$/);
    t.ok(m && +m[2] >= 1 && +m[2] <= 99, "idea ends in a lucky number: " + n);
    const [first, last] = lang === "es" ? [L.animals, L.colours] : [L.colours, L.animals];
    t.ok(m && first.some(c => m[1].startsWith(c)) && last.some(a => m[1].endsWith(a)), "idea is colour + animal in this language's order: " + n);
    t.ok(n.length <= q.MAXLEN, "idea fits: " + n);
    t.ok(!q.looksPersonal(n), "idea is not personal: " + n);
  }
  t.ok(seen.size > 20, "ideas vary");
  t.eq(L.colours.length, q.text.en.colours.length, "same colour list length");
  // every possible idea fits, and the book's own example can be made from the lists
  for (const c of L.colours) for (const a of L.animals) t.ok((c + a + "99").length <= q.MAXLEN, `longest idea fits: ${c}${a}99`);
  const example = L.nymTip.match(/(\S+?)21\.$/)[1];
  t.ok(L.colours.some(c => L.animals.some(a => (lang === "es" ? a + c : c + a) === example)), "book's nym example is colour + animal: " + example);

  // use my nym from the page header
  t.LPQ.S.nym = "  PinkPanther21 ";
  h = t.render();
  t.eq(t.acts(h, "nym").length, 1, "use-my-nym button when a nym is set");
  t.click("nym"); t.eq(t.state().name, "PinkPanther21", "header nym used");
  t.click("finish");
  t.ok(t.state().finished, "own card finished");
  t.ok(!t.done(), "still no bolt");
  t.LPQ.S.nym = "";
  t.click("again");
  t.eq(t.acts(t.render(), "nym").length, 0, "no nym button without a nym");

  // personal checks
  for (const bad of ["a@b.dk", "12345678", "+45 12 34 56 78", "www.me.dk", "https://x"]) t.ok(q.looksPersonal(bad), "personal: " + bad);
  for (const good of ["PinkPanther21", "LyserødPanter21", "GrünEichhörnchen7", "PingüinoRubí99", "Bee 2024", "My Wallet"]) t.ok(!q.looksPersonal(good), "not personal: " + good);
  // name is limited in length
  t.click("pick", {v: "bee"});
  q.input({dataset: {in: "name"}, value: "x".repeat(50), closest: () => null}, t.ctx());
  t.eq(t.state().name.length, q.MAXLEN, "name trimmed to max length");
  // escaping
  q.input({dataset: {in: "name"}, value: "<b>Zap", closest: () => null}, t.ctx());
  h = t.render(); t.ok(!h.includes("<b>Zap") && h.includes("&lt;b&gt;Zap"), "name is escaped");

  // own card: finish with a colour, edit keeps the colour and the drawing pad, the saved card comes back
  localStorageClear(t); t.reset();
  t.click("pick", {v: "own"}); t.click("grad", {v: "2"});
  q.input({dataset: {in: "name"}, value: "  NightOwl5 ", closest: () => null}, t.ctx());
  t.click("finish");
  t.ok(t.state().finished, "own card finished with a colour");
  t.eq(t.ctx().load("card", null), {pick: "own", grad: 2, name: "NightOwl5"}, "own card saved trimmed with its colour");
  h = t.render(); t.ok(h.includes('data-pad="card-own-2"'), "finished own card keeps its drawing");
  delete t.LPQ.S.states.card;
  t.eq([t.state().pick, t.state().grad, t.state().finished], ["own", 2, true], "own card restored");
  t.click("edit"); t.eq(t.state().grad, 2, "edit keeps colour");
  // whitespace-only name is empty, not a card
  q.input({dataset: {in: "name"}, value: "   ", closest: () => null}, t.ctx());
  t.click("finish"); t.eq(t.state().warn, "empty", "blank name refused");
  // a phone number is refused
  q.input({dataset: {in: "name"}, value: "+45 12 34 56 78", closest: () => null}, t.ctx());
  t.click("finish"); t.eq(t.state().warn, "personal", "phone number refused");
  t.ok(!t.state().finished, "not finished with a personal name");

  // switching language keeps the card and shows the other language
  q.input({dataset: {in: "name"}, value: "NightOwl5", closest: () => null}, t.ctx());
  t.click("finish");
  const other = lang === "en" ? "da" : "en";
  t.lang(other);
  h = t.render();
  t.ok(h.includes(t.ctx().esc(q.text[other].ready)) && h.includes("NightOwl5"), "card survives a language change");
  t.ok(h.includes(t.ctx().num(21000) + " " + q.text[other].balance), "balance in the new language");
  t.lang(lang);

  // mobile: picker never needs more than the screen width, no block elements inside buttons
  t.ok(q.css.includes("minmax(min(130px,100%),1fr)"), "picker grid shrinks on narrow screens");
  t.click("again"); t.click("pick", {v: "bee"});
  h = t.render();
  for (const m of h.matchAll(/<button[^>]*>([\s\S]*?)<\/button>/g)) t.ok(!/<(div|p|h\d)\b/.test(m[1]), "only inline content inside buttons");
  t.ok(!/width:\s*(3[7-9]\d|[4-9]\d\d|\d{4,})px/.test(q.css.replace(/max-width:[^;}]+/g, "")), "no fixed width over 360px");
};

function localStorageClear(t) { try { t.ctx().save("card", null); } catch (e) { /* ignore */ } }
