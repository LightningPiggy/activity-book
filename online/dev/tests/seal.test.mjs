// Piggy's Secret Seal.
// 1. Every generated round (many seeds) is valid: 6 letters, 2-3 real, exactly 1 changed after sealing, and every
//    fake seal is visibly different from Piggy's (one trick each, all tricks different).
// 2. The toy seal: all messages a child can make have different dot patterns, so changing a word ALWAYS breaks the check.
// 3. Piggy's seal and the key texts match the book page (generator/new/seal or book.py once merged).
// 4. A child solves it by clicks: guessing everything wrong gives no bolt; checking the seals properly earns it.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const HERE = path.dirname(url.fileURLToPath(import.meta.url));
const GEN = path.resolve(HERE, "..", "..", "..", "generator");
const read = f => fs.existsSync(f) ? fs.readFileSync(f, "utf8") : "";

export default async (t, lang) => {
  const q = t.LPQ.byId.seal, L = t.ctx().L, en = q.text.en;

  // 1. generated rounds
  for (let seed = 1; seed <= 400; seed++) {
    const r = q.makeRound(seed, L.letters.length, L.changed.length);
    const kinds = r.map(l => l.kind), fakes = kinds.filter(k => !["real", "changed"].includes(k));
    const nReal = kinds.filter(k => k === "real").length;
    if (!t.ok(r.length === 6 && nReal >= 2 && nReal <= 3 && kinds.filter(k => k === "changed").length === 1, `seed ${seed}: round shape ${kinds}`)) break;
    t.ok(new Set(fakes).size === fakes.length, `seed ${seed}: each fake uses a different trick`);
    const plain = r.filter(l => l.kind !== "changed").map(l => l.msg);
    t.ok(new Set(plain).size === plain.length && plain.every(m => m >= 0 && m < L.letters.length), `seed ${seed}: different letters`);
    for (const l of r) {
      t.ok(l.dots.every(d => Number.isInteger(d) && d >= 0 && d < 8) && new Set(l.dots).size === l.dots.length, `seed ${seed}: valid dots`);
      t.ok(q.isReal(l) === (l.kind === "real"), `seed ${seed}: ${l.kind} checks as ${q.isReal(l) ? "real" : "fake"}`);
      if (l.kind === "real" || l.kind === "changed") t.ok(q.sameSeal(l), `seed ${seed}: ${l.kind} letter has Piggy's exact seal`);
      else {
        const diff = l.dots.filter(d => !q.REAL.dots.includes(d)).length + q.REAL.dots.filter(d => !l.dots.includes(d)).length + (l.flip ? 1 : 0);
        t.ok(diff >= 1 && diff <= 2, `seed ${seed}: ${l.kind} fake is visibly different (${diff})`);
      }
    }
  }
  t.ok(L.changed.every(c => c.length === 4 && c[1] !== c[2]), "changed letters really change a word");

  // 2. toy seal: every message has its own pattern (XOR with the secret keeps them apart)
  const msgs = [], hashes = new Set();
  L.signA.forEach((_, a) => L.signB.forEach((_, b) => { const m = q.signMsg(L, a, b); msgs.push(m); hashes.add(q.msgHash(m)); }));
  t.eq(new Set(msgs).size, 16, "16 different messages");
  t.eq(hashes.size, 16, "16 different seal patterns");
  for (const secret of [1, 77, 2048, 4094]) t.ok(new Set(msgs.map(m => q.toySeal(secret, m))).size === 16, `secret ${secret}: still all different`);

  // 3. the book page
  const page = read(path.join(GEN, "book.py")).includes("SEAL_REAL") ? read(path.join(GEN, "book.py")) : read(path.join(GEN, "new", "seal", "page.py"));
  const m = page.match(/SEAL_REAL = \{"dots": \(([\d, ]+)\), "flip": (True|False)\}/);
  t.ok(m && m[1].split(",").map(Number).join() === q.REAL.dots.join() && (m[2] === "True") === q.REAL.flip, "Piggy's seal is the book's seal");
  const big = "Secret codes hide a message. A seal proves who sent it.";
  if (lang === "en") {
    t.ok(page.includes(`"${L.h}"`), "title is the book's title");
    t.ok(L.big.startsWith(big) && page.replace(/"\s*\n\s*"/g, "").includes(L.big), "key message is the book's");
  } else {
    const tr = read(path.join(GEN, `lang_${lang}.py`)) + read(path.join(GEN, "new", "seal", `tr_${lang}.py`));
    const trOf = key => { const i = tr.indexOf(key + ":\n"); if (i < 0) return null; const mm = tr.slice(i).split("\n")[1].trim().match(/^(['"])(.*)\1,$/); return mm && mm[2]; };
    t.eq(L.h, trOf(`"Piggy's Secret Seal"`), "title is the book's translation");
    t.eq(L.big, trOf(`"${en.big}"`), "key message is the book's translation");
    for (const k of ["title", "sub", "side", "lead", "q", "next", "oops", "pass", "retry", "p2h", "craig", "fits", "fails", "failWhy", "toy"]) t.ok(L[k] !== en[k], `${k} is translated`);
    t.ok(L.letters.every((x, i) => x !== en.letters[i]), "letters are translated");
  }

  // 4a. guessing wrong every time: no bolt, no part 2, but new letters can be tried
  let h = t.render();
  t.ok(t.acts(h, "pick").length === 2, "Real and Fake buttons");
  t.ok((h.match(/class="sl-seal"/g) || []).length === 2, "public seal and letter seal shown side by side");
  for (let i = 0; i < 6; i++) {
    const l = q.makeRound(t.state().seed, L.letters.length, L.changed.length)[i];
    t.click("pick", {v: q.isReal(l) ? "0" : "1"}); t.click("next");
  }
  h = t.render();
  t.ok(!t.done() && t.acts(h, "sign").length === 0, "all wrong: no bolt and no part 2");
  t.ok(t.acts(h, "new").length === 1, "new letters button");
  t.click("new");
  t.eq(t.state().seed, 2, "new letters use a new seed");
  t.eq(t.state().i, 0, "new letters start again");

  // 4b. check every seal properly
  for (let i = 0; i < 6; i++) {
    const l = q.makeRound(t.state().seed, L.letters.length, L.changed.length)[i];
    h = t.render();
    if (l.kind === "changed") t.ok(h.includes("<s>") && h.includes("sl-new"), "changed letter shows the crossed-out word");
    t.click("pick", {v: q.isReal(l) ? "1" : "0"});
    t.ok(t.render().includes(L.why[l.kind].slice(0, 20).replace(/'/g, "&#39;")), `why is explained (${l.kind})`);
    t.click("next");
  }
  t.eq(t.state().answers, [true, true, true, true, true, true], "all checked right");
  h = t.render();
  t.ok(!t.done(), "no bolt before part 2");
  t.ok(t.acts(h, "sign").length === 1, "part 2 opens");
  t.eq(t.acts(h, "word").length, 8, "word buttons");
  t.click("word", {k: "a", v: "2"}); t.click("word", {k: "b", v: "1"});
  t.click("sign");
  h = t.render();
  t.ok(h.includes(t.LPQ.esc(L.fits)), "freshly sealed letter: the seal fits");
  t.click("word", {k: "b", v: "3"});
  h = t.render();
  t.ok(t.acts(h, "predict").length === 2, "after changing a word: predict");
  t.click("predict", {v: "0"});
  h = t.render();
  t.ok(h.includes(t.LPQ.esc(L.fails)) && h.includes(t.LPQ.esc(L.predRight)), "the check fails");
  t.ok(t.done(), "bolt awarded");
  t.click("word", {k: "b", v: "1"});
  t.ok(t.render().includes(t.LPQ.esc(L.fits)), "changing the word back: the seal fits again");
  t.click("reseal");
  t.ok(t.acts(t.render(), "sign").length === 1, "seal a new letter");
};
