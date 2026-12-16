import {readFileSync} from "node:fs";
import {fileURLToPath} from "node:url";

// The book's own answers (generator/book.py QUIZ) and the online-only answer order.
const RIGHT = [2, 0, 0, 1, 0, 0, 0, 0, 0];

export default async (t, lang) => {
  const qs = t.ctx().L.quiz;
  t.eq(qs.length, 9, "9 questions");
  t.eq(qs.map(q => q[2]).join(), RIGHT.join(), "right answers match the book");
  t.eq(qs[0][1][2].replace(/[.,]/g, ""), "100000000", "1 bitcoin = 100,000,000 sats");
  if (lang && lang !== "en") {
    // Questions come from the book's translation (TR in generator/lang_<lang>.py).
    const py = readFileSync(fileURLToPath(new URL(`../../../generator/lang_${lang}.py`, import.meta.url)), "utf8");
    for (const q of qs) t.ok(py.includes(q[0].replace(/"/g, "\\\"")) || py.includes(q[0]), `question is the book's ${lang} wording: ${q[0]}`);
    const inPy = x => py.includes(`'${x}'`) || py.includes(`"${x.replace(/"/g, "\\\"")}"`) || py.includes(`"${x}"`);
    const L = t.ctx().L, en = t.LPQ.byId[t.id].text.en;
    t.ok(inPy(L.title), `title is the book's ${lang} wording: ${L.title}`);
    for (const q of qs) for (const o of q[1]) t.ok(/^[\d.]+$/.test(o) || inPy(o), `option is the book's ${lang} wording: ${o}`);
    // Nothing left in English: every own string differs from en.
    for (const k of ["title", "sub", "side", "next"]) t.ok(L[k] !== en[k], `${k} is translated`);
    t.ok(L.of(1, 9) !== en.of(1, 9) && L.done(3, 9) !== en.done(3, 9), "of/done are translated");
    qs.forEach((q, i) => { t.ok(q[3] !== en.quiz[i][3], "explanation is translated: " + q[3]); t.ok(q[1].every((o, j) => /^\d+$/.test(o) || o !== en.quiz[i][1][j]), "options are translated: " + q[0]); });
    // Thousands dot like the book (1.000.000), not the English comma.
    t.eq(qs[0][1][1], "1.000.000", "1.000.000 with a thousands dot");
  }
  for (const q of qs) {
    t.ok(q[1].length === 3 && q[2] >= 0 && q[2] < 3, "question has 3 options and a valid answer: " + q[0]);
    t.ok(new Set(q[1]).size === 3 && q[3].length > 0, "distinct options and an explanation: " + q[0]);
    t.click("pick", {v: String(q[2])}); t.render(); t.click("next");
  }
  t.render();
  t.ok(t.done(), "bolt after all questions");
  t.eq(t.state().answers.every(Boolean), true, "all answers right");
};
