// Spot the Scam: the messages match the book page (generator/new/scam/page.py and its tr_<lang>.py),
// every scam breaks exactly one rule and each rule once, the deal is a seeded shuffle of all 8,
// and a child can always earn the bolt: by sorting everything right first time, or by retrying wrong ones.
import {readFileSync, existsSync} from "node:fs";
import {fileURLToPath} from "node:url";

const gen = p => fileURLToPath(new URL(`../../../generator/${p}`, import.meta.url));
const read = p => existsSync(gen(p)) ? readFileSync(gen(p), "utf8") : null;

// Solve the message on screen the way a child who knows the rules would.
function solveOne(t, msgs) {
  const s = t.state(), m = msgs[s.queue[s.i]];
  let h = t.render();
  t.ok(t.acts(h, "pick").length === 2, "Safe and Scam buttons shown");
  t.click("pick", {v: String(m[3])});
  if (m[3]) {
    h = t.render();
    const opts = t.acts(h, "rule");
    t.eq(opts.map(o => o.v), ["1", "2", "3", "4", "5"], "five rule buttons");
    t.click("rule", {v: String(m[4])});
  }
  h = t.render();
  t.ok(t.state().fb.ok, "right answer is marked right: " + m[0]);
  t.ok(h.includes("feedback good"), "green feedback shown");
  t.click("next");
}

export default async (t, lang) => {
  const L = t.ctx().L, en = t.LPQ.byId.scam.text.en, msgs = L.msgs, q = t.LPQ.byId.scam;

  // ---- content checks
  t.eq(L.rules.length, 5, "5 rules");
  t.eq(msgs.length, 8, "8 messages");
  t.eq(msgs.filter(m => m[3] === 1).length, 5, "5 scams");
  t.eq(msgs.filter(m => m[3] === 1).map(m => m[4]).sort().join(), "1,2,3,4,5", "each rule is broken by exactly one scam");
  t.ok(msgs.filter(m => m[3] === 0).every(m => m[4] === 0), "safe messages break no rule");
  t.eq(msgs.map(m => [m[3], m[4]]), en.msgs.map(m => [m[3], m[4]]), "same answers in every language");
  t.ok(msgs.every(m => m[5].length > 20), "every message has a why");
  const doubled = msgs.find(m => m[4] === 2)[2].replace(/(\d)[.,](\d{3})/g, "$1$2").match(/\d+/g).map(Number);
  t.ok(doubled.length === 2 && doubled[1] === 2 * doubled[0], "too-good-to-be-true doubles the sats");
  t.eq(msgs.filter(m => /\.xyz\//.test(m[2])).map(m => m[4]), [5], "only the rule-5 scam has a link");

  // The same messages, answers and rules as the book page.
  const page = read("new/scam/page.py");
  if (page) {
    const book = [...page.matchAll(/(True|False), (\d)\),/g)].map(x => [x[1] === "True" ? 1 : 0, +x[2]]);
    t.eq(book, en.msgs.map(m => [m[3], m[4]]), "answers match the book page");
    if (lang === "en") {
      for (const m of msgs) t.ok(page.includes(m[2].replace(/"/g, "\\\"")), "book has message: " + m[2]);
      for (const r of L.rules) t.ok(page.includes(r), "book has rule: " + r);
    } else {
      const tr = read(`new/scam/tr_${lang}.py`) || "";
      for (const m of msgs) t.ok(tr.includes(m[2]), `book's ${lang} text has message: ${m[2]}`);
      for (const r of L.rules) t.ok(tr.includes(r), `book's ${lang} text has rule: ${r}`);
      for (const k of ["title", "safe", "scam", "think", "ask"]) t.ok(tr.includes(`"${L[k]}"`), `${k} uses the book's word: ${L[k]}`);
      for (const k of ["title", "sub", "side", "lead", "chat", "whichRule", "wrongSafe", "wrongScam", "next", "retryLead", "retry", "badgeT", "badgeTxt", "rulesH"])
        t.ok(L[k] !== en[k], `${k} is translated`);
      t.ok(L.wrongRule(3) !== en.wrongRule(3) && L.roundDone(3, 8) !== en.roundDone(3, 8) && L.of(1, 8) !== en.of(1, 8), "functions are translated");
      msgs.forEach((m, k) => t.ok(m[5] !== en.msgs[k][5] && m[2] !== en.msgs[k][2], "message and why are translated: " + m[0]));
    }
  }

  // ---- the deal is a seeded shuffle of all 8 messages
  for (let seed = 1; seed <= 30; seed++) {
    const d = q.deal([0, 1, 2, 3, 4, 5, 6, 7], seed);
    t.eq([...d].sort().join(), "0,1,2,3,4,5,6,7", "deal has every message once, seed " + seed);
    t.eq(d.join(), q.deal([0, 1, 2, 3, 4, 5, 6, 7], seed).join(), "same seed, same deal");
  }
  t.ok(q.deal([0, 1, 2, 3, 4, 5, 6, 7], 1).join() !== q.deal([0, 1, 2, 3, 4, 5, 6, 7], 2).join(), "new seed, new order");

  // ---- path 1: everything right first time
  for (let k = 0; k < 8; k++) solveOne(t, msgs);
  let h = t.render();
  t.ok(t.done(), "bolt awarded when all 8 are sorted right");
  t.ok(h.includes("scam-badge") && h.includes(L.badgeT), "safety badge shown");
  t.ok(t.acts(h, "again").length === 1, "play again button");
  t.click("again");
  t.eq(t.state().seed, 2, "play again uses a new seed");
  t.eq(t.state().i, 0, "play again starts over");

  // ---- path 2: mistakes, then retrying the wrong ones
  t.reset();
  let s = t.state();
  // first message: pick the wrong button
  const first = msgs[s.queue[0]];
  t.click("pick", {v: String(1 - first[3])});
  h = t.render();
  t.ok(!t.state().fb.ok && h.includes("feedback bad"), "wrong pick is marked wrong");
  t.ok(h.includes(t.ctx().esc(first[5])), "why is shown after a wrong pick");
  t.click("next");
  // the next scam: right button, wrong rule
  while (msgs[t.state().queue[t.state().i]][3] === 0) solveOne(t, msgs);
  const sc = msgs[t.state().queue[t.state().i]];
  t.click("pick", {v: "1"});
  t.click("rule", {v: String(sc[4] % 5 + 1)});
  h = t.render();
  t.ok(!t.state().fb.ok && h.includes(t.ctx().esc(L.wrongRule(sc[4]))), "wrong rule says which rule it really is");
  t.click("next");
  while (t.state().i < 8) solveOne(t, msgs);
  h = t.render();
  t.ok(!t.done(), "no bolt yet with 2 mistakes");
  t.eq(t.state().retry.length, 2, "2 messages to retry");
  t.ok(t.acts(h, "retry").length === 1, "retry button shown");
  t.click("retry");
  s = t.state();
  t.eq(s.queue.length, 2, "retry round has only the wrong ones");
  t.eq(s.round, 2, "round 2");
  while (t.state().i < t.state().queue.length) solveOne(t, msgs);
  h = t.render();
  t.ok(t.done(), "bolt awarded after retrying the wrong ones");
  t.ok(h.includes("scam-badge"), "badge shown after the retry round");
  t.eq(t.state().solved.slice().sort().join(), "0,1,2,3,4,5,6,7", "every message solved");
};
