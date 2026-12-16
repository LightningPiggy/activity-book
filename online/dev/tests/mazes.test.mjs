// Mazes: the generator must match the book (generator/puzzles.py make_maze with Python's random), every generated
// maze must be perfect, and a child must be able to walk Piggy to the finish with arrow buttons, cell taps and keys.
import fs from "node:fs";
import path from "node:path";
import url from "node:url";
const GEN = path.resolve(path.dirname(url.fileURLToPath(import.meta.url)), "../../../generator");
const PY = {en: "book.py", da: "lang_da.py", de: "lang_de.py", es: "lang_es.py"};
// the book's own text in a language: TR's translation of an English string from book.py (English: the string itself)
function bookText(lang) {
  const src = fs.readFileSync(path.join(GEN, PY[lang]), "utf8");
  if (lang === "en") return en => (src.includes(JSON.stringify(en).slice(1, -1)) || src.includes(en)) ? en : null;
  const lit = String.raw`('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")`;
  const re = new RegExp(String.raw`^\s*${lit}:\s*\n?\s*${lit},`, "gm"), tr = {};
  const unq = q => q.slice(1, -1).replace(/\\(.)/g, "$1");
  for (const m of src.matchAll(re)) tr[unq(m[1])] = unq(m[2]);
  return en => tr[en] ?? null;
}
// Book data below: open-side masks per cell (hex digit, N=1 E=2 S=4 W=8, row by row), dumped from puzzles.make_maze.
const BOOK = {
  easy: {cols: 8, rows: 9, seed: 4, pathLen: 22,
    enc: "46ac6ac4394552b96a9556ac56c53bc57953ac153c3ec56d456915517956a93c383baaa9"},
  hard: {cols: 16, rows: 19, seed: 12, pathLen: 112,
    enc: "2aac6aaac2aaaaac2ec3968696aeaaa969546ba947c16c6c52b93c46b93c539556aac553ac4396857968397aabd2e96d547aac546c3a96915796c3b9556ac7ac51693aaa957c53c55692aaae85553c5553aaac69691545153c6ac53c56a953c5455693c5392ed43d7953aa97aae93d6952bc6869683c69543aa95696bac53c3d6c6c79296c53c385539556ac557c56c53a83b92b93913939"}
};
// first "New maze" of each level, also dumped from puzzles.make_maze (seeds 1001 and 1501)
const NEW1 = {
  easy: "446aeac453b852b956ac56ac3969554546969555796babd53c56c295691556c53aa93939",
  hard: "46aaac46aec6aaac396c453b8553ac696e9793c6a93ac554552d6c3946e8553d53c157ac553a93c5543a952b956aae9153aec3ac6916c3ac3aa93ac396c53aad2ec6e83ac5396e856d153aaa97c293e951696ac6a93aac545692f83d6c6c695553ac16c395153c557a83c5546969693d7aec5553bc3c52e956913956c3ad3c3c53aae85556c385453c2c5695553aa9552ba93ba9392aaab9"
};
const PY_U32 = {4: [1013818839, 1302657532, 443094727], 12: [2038265566, 1155324522, 2823822892], 1001: [3421589840, 3988255189, 251797747]};
const enc = m => m.open.map(v => v.toString(16)).join("");
const STEP = {N: [0, -1], S: [0, 1], E: [1, 0], W: [-1, 0]}, BIT = {N: 1, E: 2, S: 4, W: 8}, OPP = {N: "S", S: "N", E: "W", W: "E"};

function checkPerfect(t, m, label) {
  const {cols, rows, open} = m, n = cols * rows;
  let openings = 0, consistent = true;
  for (let i = 0; i < n; i++) for (const d of "NESW") {
    if (!(open[i] & BIT[d])) continue;
    const x = i % cols + STEP[d][0], y = Math.floor(i / cols) + STEP[d][1];
    if (x < 0 || y < 0 || x >= cols || y >= rows) { consistent = false; continue; }
    if (!(open[y * cols + x] & BIT[OPP[d]])) consistent = false;
    openings++;
  }
  t.ok(consistent, `${label}: walls agree on both sides and never open to the outside`);
  t.eq(openings / 2, n - 1, `${label}: exactly cells-1 openings`);
  const seen = new Set([0]), q = [0];
  while (q.length) { const c = q.shift(); for (const d of "NESW") if (open[c] & BIT[d]) { const nb = c + STEP[d][0] + STEP[d][1] * cols; if (!seen.has(nb)) { seen.add(nb); q.push(nb); } } }
  t.eq(seen.size, n, `${label}: every cell reachable`);
}
const dirOf = (cols, a, b) => b === a - cols ? "N" : b === a + cols ? "S" : b === a + 1 ? "E" : "W";

export default async (t, lang = "en") => {
  const q = t.LPQ.byId.mazes;
  t.ok(q.bolt === true && q.group === "puzzles" && q.hero === "craig", "registration");

  // headings, intros, Craig's warning and the finish label are the book's own words (book.py / lang_xx.py TR)
  const L0 = q.text[lang], tr = bookText(lang);
  for (const [k, en] of [["hEasy", "Down the Rabbit Hole"], ["hHard", "The Deep, Deep Tunnels"], ["chamber", "Chamber of Answers"],
    ["leadEasy", "Help Lightning Piggy find his way through the rabbit hole to the Chamber of Answers."],
    ["leadHard", "The rabbit hole goes very deep indeed! Can you find the only path to the Chamber of Answers?"], ["finish", "FINISH"]]) {
    t.ok(tr(en) !== null, `${lang}: book has "${en}"`);
    t.eq(L0[k], tr(en), `${lang}: ${k} is the book's text`);
  }
  const c1 = tr("Don't listen to Craig:"), c2 = tr("there's only ONE way through!");
  t.ok(c1 && c2, `${lang}: book has Craig's warning`);
  t.eq(L0.craig, `${c1} ${c2}`, `${lang}: Craig's warning is the book's`);
  if (lang === "es") t.eq(L0.start, tr("START"), "es: START is the book's");
  // nothing left untranslated: no string equal to the English or Danish one (START is the same word in da and de)
  if (lang !== "en") for (const [k, v] of Object.entries(L0)) if (typeof v === "string" && k !== "start") {
    t.ok(v !== q.text.en[k], `${lang}: ${k} is translated`);
    if (lang !== "da") t.ok(v !== q.text.da[k], `${lang}: ${k} is not Danish`);
  }
  if (lang !== "en") t.ok(Object.values(L0.dirs).every((v, i) => v !== Object.values(q.text.en.dirs)[i]), `${lang}: arrow labels translated`);
  if (lang !== "en") t.ok(!/ steps\b| shortest /.test(L0.wonWhy(21, 21) + L0.wonWhy(30, 21)), `${lang}: win message translated`);

  // Python-compatible random
  for (const [seed, want] of Object.entries(PY_U32)) { const r = q.pyRandom(+seed); t.eq([r.u32(), r.u32(), r.u32()], want, `MT19937 seed ${seed} matches Python`); }

  // the book's mazes, exactly
  for (const [mode, b] of Object.entries(BOOK)) {
    t.eq(q.LEVELS[mode], {cols: b.cols, rows: b.rows, book: b.seed}, `${mode}: level size and seed as in book.py`);
    const m = q.makeMaze(b.cols, b.rows, b.seed);
    t.eq(enc(m), b.enc, `${mode}: maze identical to the book`);
    t.eq(q.solve(m, 0, b.cols * b.rows - 1).length, b.pathLen, `${mode}: answer path as long as in the book's answers`);
    checkPerfect(t, m, `${mode} book maze`);
  }

  // many generated mazes are perfect
  for (const mode of ["easy", "hard"]) for (let k = 0; k < 40; k++) {
    const {cols, rows} = q.LEVELS[mode], m = q.makeMaze(cols, rows, 1001 + k * 37);
    checkPerfect(t, m, `${mode} seed ${1001 + k * 37}`);
  }

  // play: book maze + two new mazes per level, solved by arrow buttons, by tapping cells, and by keys
  const ways = ["buttons", "taps", "keys"];
  for (const mode of ["easy", "hard"]) for (let round = 0; round < 3; round++) {
    const how = ways[round];
    t.reset();
    if (mode === "hard") t.click("mode", {v: "hard"});
    for (let k = 0; k < round; k++) t.click("new");
    let h = t.render();
    const m = q.maze(t.ctx()), s = t.state(), end = m.cols * m.rows - 1;
    t.eq(s.seed === q.LEVELS[mode].book, round === 0, `${mode}/${round}: first maze is the book's`);
    if (round === 1) t.eq(enc(m), NEW1[mode], `${mode}: first new maze matches puzzles.py`);
    checkPerfect(t, m, `${mode}/${round} shown maze`);
    t.eq(t.acts(h, "cell").length, m.cols * m.rows, `${mode}/${round}: one tap target per cell`);
    t.eq(t.acts(h, "move").map(a => a.d).sort(), ["E", "N", "S", "W"], `${mode}/${round}: four arrow buttons`);
    t.ok(!t.done(), `${mode}/${round}: no bolt before finishing`);

    // walls block: find a closed side at the start and bump into it
    const closed = "NESW".split("").find(d => !(m.open[0] & BIT[d]));
    t.click("move", {d: closed});
    t.eq(t.state().pos, 0, `${mode}/${round}: a wall stops Piggy`);
    t.eq(t.state().msg, "bump", `${mode}/${round}: kind bump message`);
    h = t.render();
    t.ok(h.includes(t.ctx().L.bump), `${mode}/${round}: bump message shown`);
    // a diagonal tap does nothing
    t.click("cell", {i: String(m.cols + 1)});
    t.eq(t.state().pos, 0, `${mode}/${round}: diagonal tap doesn't move`);

    // one wrong turn and back, to check the trail follows the real path
    const path = q.solve(m, 0, end);
    const wrong = "NESW".split("").find(d => (m.open[0] & BIT[d]) && 0 + STEP[d][0] + STEP[d][1] * m.cols !== path[1] && d !== "N" && d !== "W");
    if (wrong) { t.click("move", {d: wrong}); t.click("move", {d: OPP[wrong]}); t.eq(t.state().trail, [0], `${mode}/${round}: trail shrinks when going back`); }

    for (let i = 1; i < path.length; i++) {
      const d = dirOf(m.cols, path[i - 1], path[i]);
      if (how === "buttons") t.click("move", {d});
      else if (how === "taps") t.click("cell", {i: String(path[i])});
      else { const e = {key: {N: "ArrowUp", S: "ArrowDown", E: "ArrowRight", W: "ArrowLeft"}[d], target: {tagName: "BUTTON"}, preventDefault() {}}; t.ok(q.key(e, t.ctx()) === true, "arrow key handled"); }
      t.eq(t.state().pos, path[i], `${mode}/${round}/${how}: step ${i} moves Piggy`);
      if (t.state().pos !== path[i]) break;
    }
    t.eq(t.state().pos, end, `${mode}/${round}: Piggy reached the finish`);
    t.eq(t.state().trail, path, `${mode}/${round}: trail is the solution path`);
    h = t.render();
    t.ok(t.done(), `${mode}/${round}: bolt awarded`);
    t.ok(t.state().won[mode], `${mode}/${round}: level marked won`);
    t.ok(h.includes(t.ctx().L.won), `${mode}/${round}: win message shown`);
  }

  // sliding along a straight tunnel with one tap, and "Show the way"
  t.reset(); t.render();
  const m = q.maze(t.ctx());
  let i = 0; while (m.open[i] & BIT.E) i++;
  if (i > 1) { t.click("cell", {i: String(i)}); t.eq(t.state().pos, i, "tap further along an open tunnel slides there"); t.eq(t.state().steps, i, "slide counts every square"); }
  t.click("help"); const h = t.render();
  t.ok(h.includes("mz-help"), "show the way draws the path");
  t.click("restart"); t.eq(t.state().pos, 0, "start again");
  // "New maze" never repeats after switching level and back, and the book maze comes back with the level switch
  t.reset(); t.click("new"); const s1 = t.state().seed; t.click("mode", {v: "hard"}); t.click("mode", {v: "easy"});
  t.eq(t.state().seed, q.LEVELS.easy.book, "switching level shows the book maze again");
  t.click("new"); t.ok(t.state().seed !== s1 && t.state().seed !== q.LEVELS.easy.book, "next new maze is a different one");
  // caps lock W/A/S/D still work
  t.reset(); t.render();
  const m0 = q.maze(t.ctx()), firstOpen = "SE".split("").find(d => m0.open[0] & BIT[d]);
  t.ok(q.key({key: firstOpen === "S" ? "S" : "D", target: {tagName: "BODY"}, preventDefault() {}}, t.ctx()) === true && t.state().pos !== 0, "upper-case WASD moves Piggy");
  // keys typed in a text box are ignored
  t.ok(q.key({key: "ArrowDown", target: {tagName: "INPUT"}}, t.ctx()) === false, "typing in a box doesn't move Piggy");
};
