// Build a Block: every generated mempool has one unique best block (8 different fees, so no tie at the cut-off),
// the biggest payment pays the smallest fee, every generated chain has exactly one broken link right after the
// block Craig changed, and the halving steps are 3.125 and 1.5625. Then a child solves it through clicks.
export default async (t, lang) => {
  const q = t.LPQ.byId.block, en = q.text.en, L = t.ctx().L;

  for (let seed = 1; seed <= 300; seed++) {
    const slips = q.mempool(seed);
    t.eq(slips.length, 8, "8 slips");
    const fees = slips.map(s => s.fee).sort((a, b) => b - a);
    t.ok(new Set(fees).size === 8 && fees[3] > fees[4], `seed ${seed}: fees all different, no tie at the cut-off`);
    // brute force over all 70 ways to pick 4: exactly one has the highest total fee, and it is best()
    let top = -1, count = 0, which = null;
    for (let a = 0; a < 8; a++) for (let b = a + 1; b < 8; b++) for (let c = b + 1; c < 8; c++) for (let d = c + 1; d < 8; d++) {
      const tot = slips[a].fee + slips[b].fee + slips[c].fee + slips[d].fee;
      if (tot > top) { top = tot; count = 1; which = [a, b, c, d].map(i => slips[i].id).sort().join(); } else if (tot === top) count++;
    }
    t.ok(count === 1 && which === q.best(slips).join(), `seed ${seed}: one unique best block`);
    const big = slips.reduce((x, y) => (y.sats > x.sats ? y : x));
    t.ok(!q.best(slips).includes(big.id) && slips.filter(s => s.sats === big.sats).length === 1, `seed ${seed}: the biggest payment waits`);
    t.ok(slips.every(s => s.from !== s.to), `seed ${seed}: nobody pays themselves`);

    const ch = q.chain(seed);
    t.eq(q.broken(ch), [ch.t], `seed ${seed}: exactly one broken link, after the changed block`);
    t.ok(ch.t === 0 || ch.t === 1, "a changed block can be found (block 1 or 2)");
    t.eq(ch.fps, ch.blocks.map(b => b.reduce((a, s) => a + s.sats, 0)), "fingerprints are the sums");
    const craig = ch.blocks.flatMap((b, k) => b.map((s, j) => [k, j, s])).filter(([, , s]) => s.to === "Craig" || s.from === "Craig");
    t.ok(craig.length === 1 && craig[0][0] === ch.t && craig[0][1] === ch.j, `seed ${seed}: only the changed slip pays Craig`);
    t.ok(ch.notes[ch.t + 1] === ch.fps[ch.t] - ch.blocks[ch.t][ch.j].sats + ch.old, "the note is the honest fingerprint");
  }
  // halving: 50 / 2^4 and 50 / 2^5, and each question has exactly one right option
  t.eq(q.HALF_RIGHT, [50 / 16, 50 / 32], "halving steps");
  q.HALF.forEach((opts, k) => t.ok(opts.filter(v => v === q.HALF_RIGHT[k]).length === 1 && new Set(opts).size === 3, "one right halving option"));

  // translated
  if (lang !== "en") for (const k of ["title", "sub", "side", "lead1", "lead2", "lead3", "why1", "why2", "done"]) t.ok(L[k] !== en[k], `${k} is translated`);
  if (lang !== "en") t.ok(L.lead3.includes("210.000"), "thousands dot"); else t.ok(L.lead3.includes("210,000"), "thousands comma");

  // ---- a child plays
  let h = t.render();
  t.eq(t.acts(h, "slip").length, 8, "8 slip buttons");
  t.click("newpool");
  t.eq(t.state().seed, 2, "new mempool has a new seed");
  const slips = q.mempool(t.state().seed), right = q.best(slips);
  const wrong = slips.slice().sort((a, b) => a.fee - b.fee).slice(0, 4).map(s => s.id);
  wrong.forEach(id => t.click("slip", {id}));
  t.click("slip", {id: slips.find(s => !wrong.includes(s.id)).id}); // a 5th tap is ignored: the block is full
  t.eq(t.state().pick.length, 4, "block holds 4");
  h = t.render();
  t.ok(h.includes(L.total(t.ctx().num(slips.filter(s => wrong.includes(s.id)).reduce((a, s) => a + s.fee, 0)))), "live total of fees");
  t.click("check1");
  h = t.render();
  t.ok(t.state().ok1 === false && h.includes("feedback bad"), "a low-fee block is not the best");
  t.ok(!t.done(), "no bolt yet");
  wrong.forEach(id => t.click("slip", {id})); // tap again to take them out
  t.eq(t.state().pick.length, 0, "slips come out again");
  right.forEach(id => t.click("slip", {id}));
  t.click("check1");
  h = t.render();
  t.ok(t.state().ok1 === true && h.includes("feedback good"), "the best block is accepted");
  t.click("next");
  h = t.render();
  t.eq(t.acts(h, "blk").length, 3, "3 blocks to tap");
  const ch = q.chain(t.state().chainSeed);
  t.click("blk", {b: String(ch.t + 1)});
  h = t.render();
  t.ok(h.includes("feedback bad"), "the block after the changed one is not the answer");
  t.click("blk", {b: String(ch.t)});
  h = t.render();
  t.ok(h.includes("feedback good") && h.includes("craig"), "Craig is caught");
  t.click("next");
  h = t.render();
  t.click("half", {v: String(q.HALF[0].indexOf(3.25))});
  h = t.render();
  t.ok(h.includes("feedback bad") && !t.done(), "wrong halving step");
  t.click("half", {v: String(q.HALF[0].indexOf(3.125))});
  t.click("half", {v: String(q.HALF[1].indexOf(1.5625))});
  h = t.render();
  t.ok(t.done(), "bolt after the halving staircase");
  t.ok(h.includes(t.ctx().num(1.5625)), "1.5625 shown in the language's format");
  if (lang !== "en") t.ok(h.includes("1,5625"), "decimal comma");
  t.click("again");
  t.eq(t.state().step, 0, "play again starts over");
  t.eq(t.state().seed, 3, "with a new mempool");
};
