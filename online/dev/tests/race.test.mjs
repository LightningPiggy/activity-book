// Who Finds the Block?: the probability helpers match a full enumeration of the dice, the steady-pace rule
// is right, and a child can play 5 blocks through clicks (rolling, setting the difficulty, a wrong choice
// first) and answer the 3 questions to earn the bolt, whoever wins the rolls. Several seeds are played
// to check every race ends, ties are handled and every found block really is a winning roll.
export default async (t, lang) => {
  const q = t.LPQ.byId.race, L = t.ctx().L, en = q.text.en;

  // ---- pure helpers against enumeration of all outcomes
  const rolls = [];
  for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) rolls.push([a, b]);
  t.eq(rolls.length, 36, "36 ways to roll two dice");
  for (let tg = 2; tg <= 12; tg++) {
    const n = rolls.filter(([a, b]) => a + b <= tg).length;
    t.eq(q.ways(tg), n, `ways(${tg})`);
    t.eq(q.chance(tg, 1), [n, 36], `chance(${tg}, 1 pair)`);
    let two = 0;
    for (const r1 of rolls) for (const r2 of rolls) if (r1[0] + r1[1] <= tg || r2[0] + r2[1] <= tg) two++;
    t.eq(q.chance(tg, 2), [two, 1296], `chance(${tg}, 2 pairs) by enumeration`);
  }
  t.eq(q.ways(4), 6, "6 of 36 ways give 4 or less");
  t.eq(q.ways(3), 3, "3 of 36 ways give 3 or less");
  t.eq(q.chance(4, 2)[0] / 36, 11, "2 pairs: 11 in 36");
  t.ok(q.chance(4, 2)[0] / 1296 > q.chance(4, 1)[0] / 36, "2 pairs are more likely to win than 1");
  // the steady-pace rule
  t.eq(q.pace(1, 4), -1, "1 roll: harder");
  t.eq(q.pace(2, 4), 0, "2 rolls: keep");
  t.eq(q.pace(3, 4), 0, "3 rolls: keep");
  t.eq(q.pace(4, 4), 1, "4 rolls: easier");
  t.eq(q.pace(1, 2), 0, "smallest target: keep");
  t.eq(q.pace(9, 7), 0, "biggest target: keep");

  // ---- text: the quiz has the same answers in every language, and its numbers are the computed ones
  t.eq(L.quiz.map(x => x[2]), en.quiz.map(x => x[2]), "same quiz answers as English");
  t.ok(L.quiz[2][3].includes("11") && L.quiz[2][3].includes("6"), "quiz 3 explains 11 and 6 in 36");
  if (lang !== "en") for (const k of ["title", "lead", "start", "nobody", "whyHarder", "whyKeep", "whyEasier", "bitcoin", "done"]) t.ok(L[k] !== en[k], `${k} is translated`);
  t.ok(L.ways(6).includes("6") && L.ways(6).includes("36"), "ways text shows the numbers");

  // ---- play like a child
  const playBlock = (s0) => {
    let guard = 0, h = t.render();
    t.ok(t.acts(h, "roll").length === 1, "a Roll button");
    t.ok(h.includes(L.ways(q.ways(t.state().target))), "shows how many ways win");
    while (t.state().phase === "roll" && guard++ < 2000) {
      const before = t.state().alive.slice();
      t.click("roll");
      const s = t.state();
      for (const i of before) t.ok(s.dice[i].every(d => d >= 1 && d <= 6), "dice show 1 to 6");
      if (s.tie) { t.ok(s.alive.length > 1 && s.alive.every(i => before.includes(i)), "a tie keeps only the tied miners"); s0.ties++; }
      t.render();
    }
    const s = t.state();
    t.eq(s.phase, "found", "the block is found");
    const d = s.dice[s.winner];
    t.ok(d[0] + d[1] <= s.target, "the winning roll is at or under the target");
    t.eq(s.log[s.log.length - 1], {t: s.target, w: s.winner, n: s.rolls}, "the race table records it");
  };

  const playAll = (seed, wrongFirst) => {
    t.reset();
    if (seed) t.state().seed = seed;
    const stats = {ties: 0};
    for (let b = 1; b <= q.ROUNDS; b++) {
      t.eq(t.state().block, b, `block ${b}`);
      playBlock(stats);
      t.ok(!t.done(), "no bolt for finding blocks alone");
      if (b < q.ROUNDS) {
        const s = t.state(), right = q.pace(s.rolls, s.target);
        let h = t.render();
        const opts = t.acts(h, "pace").map(a => +a.v);
        t.eq(opts, [-1, 0, 1], "three difficulty choices");
        if (wrongFirst) {
          const wrong = [-1, 0, 1].find(v => v !== right && s.target + v >= 2 && s.target + v <= 7);
          t.click("pace", {v: String(wrong)});
          t.click("next");
          t.eq(t.state().block, b, "a wrong difficulty choice does not move on");
          h = t.render();
          t.ok(!h.includes('data-act="next"'), "no Next after a wrong choice");
        }
        const tg = s.target;
        t.click("pace", {v: String(right)});
        h = t.render();
        t.ok(t.acts(h, "next").length === 1, "Next after the right choice");
        t.click("next");
        t.eq(t.state().target, tg + right, "the target changes by the chosen step");
      } else {
        t.ok(t.acts(t.render(), "toquiz").length === 1, "questions after 5 blocks");
        t.click("toquiz");
      }
    }
    return stats;
  };

  playAll(0, true);
  t.eq(t.state().phase, "quiz", "the questions come after 5 blocks");
  for (let k = 0; k < L.quiz.length; k++) {
    const right = L.quiz[k][2];
    t.click("answer", {v: String((right + 1) % 3)});
    let h = t.render();
    t.ok(t.acts(h, "qnext").length === 0, "no Next after a wrong answer");
    t.click("answer", {v: String(right)});
    h = t.render();
    t.ok(t.acts(h, "qnext").length === 1, "Next after the right answer");
    t.ok(!t.done(), "no bolt before the last question");
    t.click("qnext");
  }
  const h = t.render();
  t.ok(t.done(), "bolt awarded after 5 blocks and 3 questions");
  t.ok(t.acts(h, "again").length === 1, "race again button");
  t.click("again");
  t.eq(t.state().phase, "roll", "a new race starts");
  t.ok(t.state().seed !== 2141, "the new race has a new seed");

  // many races (en only, to keep it quick): every one ends, and some have ties
  if (lang === "en") {
    let ties = 0;
    for (let seed = 1; seed <= 40; seed++) ties += playAll(seed * 7919, false).ties;
    t.ok(ties > 0, "ties happen and are handled");
  }
};
