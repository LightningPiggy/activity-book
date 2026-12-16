// How a Lightning Piggy Works: check the data against the book, then solve both parts by tapping like a child.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";

const ROOT = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "..", "..", "..");
const book = fs.readFileSync(path.join(ROOT, "generator", "book.py"), "utf8");
const LANGFILE = {};
for (const l of ["da", "de", "es"]) LANGFILE[l] = fs.readFileSync(path.join(ROOT, "generator", `lang_${l}.py`), "utf8");

// the translation of an English book string (lang_<lang>.py TR), or null when TR has none
function trIn(lang, en) {
  const e = en.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  for (const q of ["'", '"']) {
    const m = LANGFILE[lang].match(new RegExp(`${q}${e}${q}:\\s*\\n\\s*(['"])(.*)\\1,?\\s*$`, "m"));
    if (m) return m[2];
  }
  return null;
}

export default async (t, lang) => {
  const q = t.LPQ.byId.works, L = t.ctx().L, esc = t.ctx().esc;
  const tr = en => trIn(lang, en);
  t.eq(q.group, "bitcoin", "group"); t.eq(q.hero, "piggy", "hero"); t.eq(q.bolt, true, "bolt");

  // --- book data
  const pBlock = book.match(/\nPARTS = \[([\s\S]*?)\n\]/)[1];
  const PARTS = [...pBlock.matchAll(/\("([^"]*)", "([^"]*)"\)/g)].map(m => [m[1], m[2]]);
  t.eq(PARTS.length, 7, "book has 7 parts");
  const shown = JSON.parse(book.match(/PARTS_SHOWN = (\[[^\]]*\])/)[1]);
  t.eq(q.PARTS_SHOWN, shown, "PARTS_SHOWN matches book.py");
  const fBlock = book.match(/\nFLOW = \[([\s\S]*?)\]\n/)[1];
  const FLOW = [...fBlock.matchAll(/"([^"]*)"/g)].map(m => m[1]);
  t.eq(FLOW.length, 4, "book has 4 flow steps");
  const fshown = JSON.parse(book.match(/FLOW_SHOWN = (\[[^\]]*\])/)[1]);
  t.eq(q.FLOW_SHOWN, fshown, "FLOW_SHOWN matches book.py");

  t.eq(L.parts.length, 7, "7 parts in text"); t.eq(L.flow.length, 4, "4 steps in text");
  PARTS.forEach(([p, j], i) => {
    const wantP = lang === "en" ? p : (tr(p) ?? p), wantJ = lang === "en" ? j : tr(j);
    if (lang !== "en") t.ok(tr(j), `${lang} job ${i} found in lang_${lang}.py`);
    t.eq(L.parts[i][0], wantP, `part ${i} name`);
    t.eq(L.parts[i][1], wantJ, `part ${i} job`);
    t.ok(L.parts[i][2] && L.parts[i][2].length > 10, `part ${i} has an explanation`);
  });
  FLOW.forEach((f, k) => {
    const want = lang === "en" ? f : tr(f);
    t.ok(want, `flow ${k} text in book/lang_${lang}`);
    t.eq(L.flow[k], want, `flow step ${k} text`);
  });

  // answers_text(): "1) ESP32 board -> C, ..." and "2) 3, 1, 4, 2 (left to right)"
  const ans1 = PARTS.map(([p], i) => [p, "ABCDEFG"[shown.indexOf(i)]]);
  t.eq(ans1.map(a => a[1]).join(""), "CEGAFBD", "book answer letters, part 1");
  t.eq(q.bookAnswer1(L).map(a => a[1]), ans1.map(a => a[1]), "quest's part 1 answer matches answers_text()");
  t.eq(q.bookAnswer1(L).map(a => a[0]), L.parts.map(p => p[0]), "part 1 answer uses the part names");
  const ans2 = [0, 1, 2, 3].map(j => fshown[j] + 1);
  t.eq(ans2, [3, 1, 4, 2], "book answer part 2");
  t.eq(q.bookAnswer2(), ans2, "quest's part 2 answer matches answers_text()");

  // --- the rendered page: 7 parts, 7 jobs lettered A-G in the book's order, 4 flow boxes in the book's order
  let h = t.render();
  t.eq(t.acts(h, "part").map(a => +a.i), [0, 1, 2, 3, 4, 5, 6], "parts shown in book order");
  t.eq(t.acts(h, "job").map(a => +a.j), [0, 1, 2, 3, 4, 5, 6], "seven jobs shown");
  for (let j = 0; j < 7; j++) t.ok(h.includes(`<span class="wk-let">${"ABCDEFG"[j]}</span><span class="wk-txt">${esc(L.parts[shown[j]][1])}</span>`), `job ${"ABCDEFG"[j]} is the book's row ${j}`);
  t.eq(t.acts(h, "step").map(a => +a.k), fshown, "flow boxes in the book's order");
  t.ok(!t.done(), "no bolt at start");

  // --- part 1: a wrong match first, then every right match by tapping part then job (and job then part)
  t.click("part", {i: "0"});
  h = t.render();
  t.ok(h.includes(esc(L.pickJob(L.parts[0][0]))), "asks for a job after tapping a part");
  const wrongRow = shown.findIndex(pi => pi !== 0);
  t.click("job", {j: String(wrongRow)});
  h = t.render();
  t.ok(!t.state().matched[0], "wrong job does not match");
  t.ok(h.includes(esc(L.wrong(L.parts[0][0], L.parts[shown[wrongRow]][1]))), "kind try-again message for a wrong job");
  t.ok(h.includes("wk-b wk-part no") || h.includes("no\" data-act=\"part\"") || /wk-part[^"]*no/.test(h), "wrong part marked");
  for (let i = 0; i < 7; i++) {
    const row = "ABCDEFG".indexOf(ans1[i][1]);
    if (i % 2) { t.click("job", {j: String(row)}); t.click("part", {i: String(i)}); }
    else { t.click("part", {i: String(i)}); t.click("job", {j: String(row)}); }
    h = t.render();
    t.ok(t.state().matched[i], `part ${i} matched to ${ans1[i][1]}`);
    t.ok(h.includes(esc(L.parts[i][2])), `part ${i} explanation shown`);
  }
  t.ok(t.state().matched.every(Boolean), "all parts matched");
  t.ok(h.includes(esc(L.matchedAll)), "all-matched message");
  t.ok(!t.done(), "no bolt with only part 1 done");
  t.click("part", {i: "0"});
  t.eq(t.state().sel, null, "matched parts cannot be selected again");

  // --- part 2: check too early, a wrong order, take back, then the right order
  t.click("step", {k: String(fshown[0])});
  t.click("check");
  h = t.render();
  t.ok(h.includes(esc(L.need(3))), "asks to number all boxes first");
  t.ok(!t.state().checked, "not checked with boxes missing");
  t.click("step", {k: String(fshown[0])});
  t.eq(t.state().nums, [0, 0, 0, 0], "tapping a numbered box takes its number back");
  for (const k of fshown) t.click("step", {k: String(k)}); // book layout order, which is wrong
  t.click("check");
  h = t.render();
  t.ok(t.state().checked && !t.state().flowOk, "wrong order is not accepted");
  const wrongN = fshown.filter((k, pos) => k !== pos).length;
  t.ok(h.includes(esc(L.flowWrong(wrongN))), "explains how many boxes are wrong");
  t.eq((h.match(/wk-step on no/g) || []).length, wrongN, "wrong boxes marked red");
  t.ok(!t.done(), "no bolt for a wrong order");
  // taking back one wrong number must not renumber the other boxes
  const before = t.state().nums.slice();
  t.click("step", {k: String(fshown[1])});
  t.eq(t.state().nums, before.map((n, k) => k === fshown[1] ? 0 : n), "taking a number back keeps the other numbers");
  t.eq((t.render().match(/wk-step on no/g) || []).length, wrongN - 1, "other wrong boxes stay red after one is taken back");
  t.click("step", {k: String(fshown[1])});
  t.eq(t.state().nums, before, "re-tapping gives back the lowest free number");
  t.click("clear");
  t.eq(t.state().nums, [0, 0, 0, 0], "start over clears the numbers");
  for (const k of [0, 1, 2, 3]) t.click("step", {k: String(k)});
  // the boxes, left to right, now carry the book's answer numbers
  h = t.render();
  const nums = [...h.matchAll(/<span class="wk-num">(\d*)<\/span>/g)].map(m => +m[1]);
  t.eq(nums, ans2, "numbers in the boxes match the book's answer");
  t.click("check");
  h = t.render();
  t.ok(t.state().flowOk, "right order accepted");
  t.ok(t.done(), "bolt awarded when both parts are done");
  t.ok(h.includes(esc(L.win)), "win message");
  t.ok(h.includes(esc(L.book2(ans2.join(", ")))), "book answer for part 2 shown");
  t.ok(h.includes(esc(ans1.map((a, i) => `${L.parts[i][0]} = ${a[1]}`).join(", "))), "book answer for part 1 shown");
  t.click("step", {k: "0"});
  t.eq(t.state().nums, [1, 2, 3, 4], "boxes locked after solving");

  // --- play again: fresh state, bolt kept
  t.click("again");
  t.render();
  t.ok(!t.state().matched.some(Boolean) && t.state().nums.every(n => n === 0), "play again starts fresh");
  t.ok(t.done(), "bolt kept after play again");
};
