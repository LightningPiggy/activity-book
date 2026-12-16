"""Builds the book to a temporary file and checks every puzzle and answer for consistency.

Run:  ./venv/bin/python check_answers.py        (English book)
      ./venv/bin/python check_answers.py --da   (Danish book)
      ./venv/bin/python check_answers.py --lang de   (any translated book: da, de, es)
"""
import os
import sys
import tempfile

LANG = "da" if "--da" in sys.argv else (sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else "en")
sys.argv = [sys.argv[0], os.path.join(tempfile.gettempdir(), "lightning-piggy-check.pdf")]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import puzzles as PZ  # noqa: E402

if LANG != "en":
    import importlib.util
    import build_lang
    spec = importlib.util.spec_from_file_location("book_" + LANG, build_lang.main(LANG))
    B = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(B)
else:
    import book as B  # noqa: E402
SEP = "." if LANG != "en" else ","


def num(v):
    return f"{v:,}".replace(",", SEP)


B.build()
problems = []


def check(ok, msg):
    if not ok:
        problems.append(msg)


DIRS8 = [(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (1, -1), (-1, -1), (-1, 1)]

# word searches: every word occurs exactly once (in any of the 8 directions)
for name, (grid, placed, n) in B.WS.items():
    for w in placed:
        hits = 0
        for y in range(n):
            for x in range(n):
                for dx, dy in DIRS8:
                    ex, ey = x + dx * (len(w) - 1), y + dy * (len(w) - 1)
                    if 0 <= ex < n and 0 <= ey < n and all(grid[y + dy * i][x + dx * i] == ch for i, ch in enumerate(w)):
                        hits += 1
        if len(w) > 1 and w == w[::-1]:
            hits //= 2
        check(hits == 1, f"word search {name}: {w} found {hits} times")
    if name == "easy":  # easy puzzle only uses right and down
        check(all((dx, dy) in [(1, 0), (0, 1)] for _, _, dx, dy in placed.values()), "easy word search uses hard directions")

# sudoku: solution valid, consistent with givens, unique
for name, (puz, sol, n) in B.SUDOKU.items():
    br, bc = (2, 2) if n == 4 else (2, 3)
    full = set(range(1, n + 1))
    check(all(set(r) == full for r in sol), f"{name}: bad row")
    check(all({sol[r][c] for r in range(n)} == full for c in range(n)), f"{name}: bad column")
    for r0 in range(0, n, br):
        for c0 in range(0, n, bc):
            check({sol[r][c] for r in range(r0, r0 + br) for c in range(c0, c0 + bc)} == full, f"{name}: bad box")
    check(all(puz[r][c] in (0, sol[r][c]) for r in range(n) for c in range(n)), f"{name}: givens differ")
    check(PZ._count_solutions([row[:] for row in puz], n) == 1, f"{name}: not unique")

# crossword: every across/down run of 2+ letters is exactly one of the clue words
layout, gw, gh = B.CW["layout"]
cells = {}
for w, x, y, h in layout:
    for i, ch in enumerate(w):
        k = (x + i, y) if h else (x, y + i)
        check(cells.get(k, ch) == ch, f"crossword clash at {k}")
        cells[k] = ch
words = {(w, x, y, h) for w, x, y, h in layout}
check(len(layout) == len(B.CW_CLUES), "crossword is missing words")
for h in (True, False):
    for (x, y) in cells:
        prev = (x - 1, y) if h else (x, y - 1)
        if prev in cells:
            continue
        run, cx, cy = "", x, y
        while (cx, cy) in cells:
            run += cells[(cx, cy)]
            cx, cy = (cx + 1, cy) if h else (cx, cy + 1)
        if len(run) > 1:
            check((run, x, y, h) in words, f"crossword has an unintended word {run}")

# mazes: solution path is connected through open walls and goes start -> finish
for name, (opened, cols, rows, path) in B.MAZES.items():
    check(path[0] == (0, 0) and path[-1] == (cols - 1, rows - 1), f"maze {name}: wrong ends")
    step = {(0, -1): "N", (0, 1): "S", (1, 0): "E", (-1, 0): "W"}
    for a, b in zip(path, path[1:]):
        check(step.get((b[0] - a[0], b[1] - a[1])) in opened[a], f"maze {name}: path goes through a wall")

# secret codes
check(B.shift(B.shift(B.MSG2, 3), -3) == B.MSG2, "shift code does not round-trip")
check(all(ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ ,." for ch in B.MSG1 + B.MSG2), "codes may only use A-Z")
check("".join(chr(64 + n) for n in [ord(c) - 64 for c in B.MSG1.replace(" ", "")]) == B.MSG1.replace(" ", ""), "number code")

# maths (the printed answers in answers_text must agree)
A = B.answers_text()
tidy, cat, homework, dishes = (v for _, v in B.CHORES)  # same order in every language
expect_mid = [tidy + cat, 3 * homework, 400 - 150, 7 * dishes, 240 // 2]
for v in expect_mid:
    check(f"{v} sats" in A["maths2"].lower(), f"chores answer {v} missing")
check(2 * tidy == 5 * cat, "chores e) is no longer a tie")
big = [50_000_000, 100_000, 210_000, 500, 21, 21_000_000 * 100_000_000 // 8_000_000_000]
for v in big:
    check(f"{num(v)} sats" in A["maths3"].lower(), f"big numbers answer {v:,} missing")
check(21_000 // 1_500 == 14 and "d) 14 " in A["maths3"], "weeks answer")

# map
check(len(B.MAP_TREES) == len(set(B.MAP_TREES)), "duplicate tree squares")
occupied = set(B.MAP_TREES) | set(B.MAP_MOUNT) | set(B.MAP_ITEMS)
check(not (set(B.PIGLETS) & occupied), "a piglet square is already occupied")
check(B.MAP_ITEMS.get("D3") == "hodlnaut" and B.MAP_ITEMS.get("E5") == "hole", "map walk answer")
check(f"5) {len(B.MAP_TREES)} " in A["map"], "tree count")

# quiz answers are what the answer page prints
check(A["quiz"] == "  ".join(f"{i + 1}) {'abc'[q[2]]}" for i, q in enumerate(B.QUIZ)), "quiz answers")

# the newer pages check their own puzzles
for _n in ['guide', 'trade', 'later', 'scarce', 'seal', 'scam', 'race', 'block']:
    _f = getattr(B, 'check_' + _n, None)
    if _f:
        try:
            _f()
        except AssertionError as e:
            problems.append(f'{_n}: {e}')

# pictures go into the PDF by their pixels (the drawImage wrapper near book.py's imports): none may be named
# after a hash of its file's path on this computer, as ReportLab names a picture given by its file name
import hashlib  # noqa: E402
import re  # noqa: E402
_here = os.path.dirname(os.path.abspath(__file__))
_pics = [os.path.join(d, f) for d, _, fs in os.walk(_here) if "venv" not in os.path.relpath(d, _here).split(os.sep)
         for f in fs if f.lower().endswith((".png", ".jpg", ".jpeg"))]
_hashes = {hashlib.md5(f"{p}{m}".encode()).hexdigest() for p in _pics for m in ("auto", "None")}
with open(B.OUT, "rb") as _f:
    _names = set(re.findall(rb"/FormXob\.([0-9a-f]{32})", _f.read()))
check(_names and not any(n.decode() in _hashes for n in _names),
      "a picture in the PDF is named after its file's path: keep the drawImage wrapper in book.py")

print("All puzzle checks passed." if not problems else "PROBLEMS:\n- " + "\n- ".join(problems))
sys.exit(1 if problems else 0)
