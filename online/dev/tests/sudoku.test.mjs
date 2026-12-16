// Hero Sudoku: the book's puzzles are reproduced exactly, every generated puzzle has one unique solution,
// givens are locked, Check marks mistakes, and solving through taps awards the bolt in both sizes.
export default async (t, lang) => {
  const q = t.LPQ.byId.sudoku;
  // The book's puzzles (generator/puzzles.py make_sudoku(4, 11, 10) / (6, 5, 21)) and their answers (answers page).
  const BOOK = {
    4: {puz: [[1, 0, 3, 0], [0, 3, 4, 0], [4, 1, 0, 0], [0, 0, 0, 0]], sol: [[1, 4, 3, 2], [2, 3, 4, 1], [4, 1, 2, 3], [3, 2, 1, 4]]},
    6: {puz: [[2, 0, 4, 0, 1, 3], [0, 0, 1, 4, 0, 6], [6, 4, 0, 0, 0, 0], [5, 0, 0, 0, 0, 0], [4, 0, 0, 0, 0, 5], [0, 0, 0, 2, 6, 4]],
        sol: [[2, 6, 4, 5, 1, 3], [3, 5, 1, 4, 2, 6], [6, 4, 2, 3, 5, 1], [5, 1, 3, 6, 4, 2], [4, 2, 6, 1, 3, 5], [1, 3, 5, 2, 6, 4]]}
  };
  // SUD_LETTERS of the book in this language (generator/book.py; lang_da.py / lang_de.py / lang_es.py change the rabbit's letter)
  const letters = {en: ["P", "H", "R", "S", "T", "D"], da: ["P", "H", "K", "S", "T", "D"],
    de: ["P", "H", "K", "S", "T", "D"], es: ["P", "H", "C", "S", "T", "D"]}[lang];
  t.ok(Array.isArray(letters), `hero letters known for ${lang}`);
  const L = t.ctx().L;
  t.eq(L.letters6, letters, "hero letters match the book (SUD_LETTERS)");
  t.eq(L.letters4, letters.slice(0, 4), "4x4 letters are the first four heroes");
  t.eq(q.ICONS[6], ["piggy", "hodlnaut", "rabbit", "satoshi", "torogoz", "dino"], "heroes match the book (SUD_ICONS)");

  for (const n of [4, 6]) {
    const b = q.makeSudoku(n, 1);
    t.eq(b.puz, BOOK[n].puz, `${n}x${n}: puzzle 1 is the book's puzzle`);
    t.eq(b.sol, BOOK[n].sol, `${n}x${n}: answer matches the book's answer`);
    t.eq(q.countSolutions(b.puz), 1, `${n}x${n}: book puzzle has a unique solution`);
    t.eq(q.solve(b.puz), BOOK[n].sol, `${n}x${n}: solver finds the book's answer`);
    t.ok(q.validFull(b.sol), `${n}x${n}: book answer follows the rules`);
    const blanks = BOOK[n].puz.flat().filter(v => !v).length;
    for (let seed = 1; seed <= 25; seed++) {
      const p = q.makeSudoku(n, seed), tag = `${n}x${n} seed ${seed}`;
      t.ok(q.validFull(p.sol), `${tag}: solution follows the rules`);
      t.ok(p.puz.every((row, r) => row.every((v, c) => !v || v === p.sol[r][c])), `${tag}: clues agree with the solution`);
      t.eq(q.countSolutions(p.puz), 1, `${tag}: exactly one solution`);
      t.eq(q.solve(p.puz), p.sol, `${tag}: solver finds the stored solution`);
      t.eq(p.puz.flat().filter(v => !v).length, blanks, `${tag}: as many empty squares as the book`);
      t.eq(q.makeSudoku(n, seed), p, `${tag}: same seed gives same puzzle`);
    }
    t.ok(JSON.stringify(q.makeSudoku(n, 2)) !== JSON.stringify(q.makeSudoku(n, 3)), `${n}x${n}: new puzzles differ`);
  }

  // Solve like a child: tap a square, tap a hero. Easy (book), then a generated hard one.
  const solveByTaps = (tag, wrongFirst) => {
    let h = t.render();
    const p = q.puzzle(t.ctx()), n = p.n;
    const cells = t.acts(h, "cell");
    t.eq(cells.length, n * n, `${tag}: ${n * n} squares`);
    t.eq(t.acts(h, "put").length, n + 1, `${tag}: picker has ${n} heroes and clear`);
    // a given is locked
    const gi = p.puz.flat().findIndex(Boolean);
    t.click("cell", {i: String(gi)}); t.click("put", {v: String(p.puz.flat()[gi] % n + 1)});
    t.eq(t.state().grid.flat()[gi], p.puz.flat()[gi], `${tag}: given cannot be changed`);
    const empties = p.puz.flat().map((v, i) => v ? -1 : i).filter(i => i >= 0);
    if (wrongFirst) {
      const i = empties[0], right = p.sol[Math.floor(i / n)][i % n];
      t.click("cell", {i: String(i)}); t.click("put", {v: String(right % n + 1)});
      t.click("check");
      h = t.render();
      const badCells = t.acts(h, "cell").length && [...h.matchAll(/<button data-act="cell" data-i="(\d+)" class="[^"]*\bbad\b/g)].map(m => +m[1]);
      t.eq(badCells, [i], `${tag}: Check marks exactly the wrong square in red`);
      t.ok(h.includes(t.ctx().L.bad(1)), `${tag}: Check says 1 square needs another look`);
      t.ok(!t.done() || tag !== "easy", `${tag}: no bolt for a wrong grid`);
      t.click("cell", {i: String(i)}); t.click("put", {v: "0"});
      t.eq(t.state().grid.flat()[i], 0, `${tag}: Clear empties the square`);
    }
    for (const i of empties) {
      t.click("cell", {i: String(i)});
      h = t.render();
      t.ok(t.acts(h, "put").length === n + 1 && !/data-act="put"[^>]*disabled/.test(h), `${tag}: picker enabled after tapping an empty square`);
      t.click("put", {v: String(p.sol[Math.floor(i / n)][i % n])});
    }
    t.eq(t.state().grid, p.sol, `${tag}: grid solved`);
    h = t.render();
    t.ok(h.includes(t.ctx().L.solved), `${tag}: solved message shown`);
    t.ok(t.done(), `${tag}: bolt awarded`);
    t.ok(t.state().solved[t.state().mode], `${tag}: mode marked solved`);
    // a solved grid cannot be messed up by taps or keys
    const e0 = empties[0];
    t.click("cell", {i: String(e0)}); t.click("put", {v: String(p.sol[Math.floor(e0 / n)][e0 % n] % n + 1)});
    q.key({key: "Backspace", target: {tagName: "BUTTON"}}, t.ctx());
    t.eq(t.state().grid, p.sol, `${tag}: solved grid stays solved`);
  };

  // A bolt must not come from a full grid that breaks the rules
  t.reset();
  { const p = q.puzzle(t.ctx()), n = p.n;
    p.puz.flat().forEach((v, i) => { if (!v) { t.click("cell", {i: String(i)}); t.click("put", {v: "1"}); } });
    t.render();
    t.ok(!t.done(), "a full but wrong grid gives no bolt"); }

  t.reset();
  t.ok(!t.done(), "no bolt at start");
  solveByTaps("easy", true);

  t.reset();
  t.click("mode", {v: "hard"}); t.click("new"); t.click("show", {v: "letters"});
  t.eq(t.state().seed.hard, 2, "new puzzle bumps the seed");
  let h = t.render();
  const gridHtml = h.slice(h.indexOf("sdk-grid"), h.indexOf("sdk-pick"));
  t.ok(!gridHtml.includes("<img") && gridHtml.includes(`>${letters[q.puzzle(t.ctx()).puz.flat().find(Boolean) - 1]}<`), "letters mode shows letters, not pictures, in the grid");
  t.click("show", {v: "pics"}); h = t.render();
  t.ok(h.slice(h.indexOf("sdk-grid"), h.indexOf("sdk-pick")).includes("img/hero/"), "pictures mode shows hero pictures in the grid");
  t.click("show", {v: "letters"});
  t.ok(!t.done(), "no bolt before hard puzzle solved");
  solveByTaps("hard", true);

  // Clear wipes only the child's entries; switching mode keeps the page tidy
  t.click("clear");
  t.eq(t.state().grid, q.puzzle(t.ctx()).puz, "start over restores the clues");
  t.click("mode", {v: "easy"});
  t.eq(t.state().grid, q.makeSudoku(4, 1).puz, "back to the book's 4x4");

  // Switching size keeps the child's work on the other puzzle; a new puzzle starts clean
  t.reset();
  const e4 = q.makeSudoku(4, 1).puz.flat().findIndex(v => !v);
  t.click("cell", {i: String(e4)}); t.click("put", {v: "2"});
  t.click("mode", {v: "hard"}); t.click("mode", {v: "easy"});
  t.eq(t.state().grid.flat()[e4], 2, "work on the 4x4 is kept after visiting the 6x6");
  t.click("new");
  t.eq(t.state().grid, q.makeSudoku(4, 2).puz, "new puzzle starts with only its clues");

  // Keyboard: typing in the nym box is ignored; arrows pick a square; letters (of this language) and numbers fill it
  t.reset(); t.render();
  q.key({key: "P", target: {tagName: "INPUT"}}, t.ctx());
  t.eq(t.state().grid, q.makeSudoku(4, 1).puz, "typing a nym does not touch the grid");
  t.eq(q.key({key: "ArrowRight", target: {tagName: "BUTTON"}}, t.ctx()), true, "arrow key re-renders");
  const k0 = t.state().sel;
  t.eq(k0, e4, "first arrow press selects the first empty square");
  q.key({key: letters[3].toLowerCase(), target: {tagName: "BUTTON"}}, t.ctx());
  t.eq(t.state().grid.flat()[k0], 4, "typing a hero letter fills the square");
  q.key({key: "Backspace", target: {tagName: "BUTTON"}}, t.ctx());
  t.eq(t.state().grid.flat()[k0], 0, "Backspace empties it");
  q.key({key: "3", target: {tagName: "BUTTON"}}, t.ctx());
  t.eq(t.state().grid.flat()[k0], 3, "a number fills the square");
  q.key({key: "ArrowRight", target: {tagName: "BUTTON"}}, t.ctx());
  t.ok(!q.makeSudoku(4, 1).puz.flat()[t.state().sel], "arrows skip the locked clue squares");
  t.render();
};
