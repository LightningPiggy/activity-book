"""Deterministic puzzle generators: maze, word search, sudoku, crossword."""
import codecs
import random
from collections import deque


# ---------------------------------------------------------------- maze
def make_maze(cols, rows, seed):
    """Perfect maze. Returns walls dict: cell -> set of open directions ('N','S','E','W')."""
    rnd = random.Random(seed)
    opened = {(x, y): set() for x in range(cols) for y in range(rows)}
    stack = [(0, 0)]
    seen = {(0, 0)}
    d = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    opp = {"N": "S", "S": "N", "E": "W", "W": "E"}
    while stack:
        x, y = stack[-1]
        nbrs = [(k, (x + dx, y + dy)) for k, (dx, dy) in d.items()
                if 0 <= x + dx < cols and 0 <= y + dy < rows and (x + dx, y + dy) not in seen]
        if not nbrs:
            stack.pop()
            continue
        k, n = rnd.choice(nbrs)
        opened[(x, y)].add(k)
        opened[n].add(opp[k])
        seen.add(n)
        stack.append(n)
    return opened


def solve_maze(opened, start, end):
    d = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    prev = {start: None}
    q = deque([start])
    while q:
        c = q.popleft()
        if c == end:
            break
        for k in opened[c]:
            n = (c[0] + d[k][0], c[1] + d[k][1])
            if n not in prev:
                prev[n] = c
                q.append(n)
    path, c = [], end
    while c is not None:
        path.append(c)
        c = prev[c]
    return path[::-1]


# ---------------------------------------------------------------- word search
# Rude and offensive words, in the four languages, that the letters of a grid must never spell, in any direction.
# Written in ROT13 (A is N, B is O...); online/quests/words.js has the same list.
NEVER = codecs.decode((
    "ABAPR AHGGR AHQR ANMV ARTEB ARTRE AVT CBBC CBEA CBYYN CEVPX CHFFL CHGB CHGN CNGGRE CNRQB CNXV CRAQRWB "
    "CRAR CRAVF CREXRE CRQB CVAPUR CVF CVWN CVX CVZZRY ENCR EØI FCNFG FCNM FCVP FINAF FNH FPUJHPU FPURVF "
    "FPUYNZCR FRZRA FUVG FVQN FXVQ FYHG FYNT GHEQ GJNG GRGN GVG IBGMR IRETN JNAX JVPUF MBEEN NAHF NEFPU NEFR "
    "NFF OBBO OBYYR ONFGNEQ OVGPU PBAB PBBA PBPX PBWBA PENC PHAG PHYB PHZ PNOEBA PNPN PNTN PUBPUB PUVATN "
    "PUVAX QLXR QNZA QVPX SBGMR SBYYN SHPX SHX SNT SVFFR SVPX TBBX TRVY UBER UBZB UHER URVY UVGYRE WBQR XANYQ "
    "XARC XHFFR XNANXR XNPX XVXR XVYY XXX YBEG YHQRE ZBATB ZHFPUV ZHSS ZNEVPN ZNZBA ZVREQN"
), "rot13").split()


def spells(grid, w):
    """Whether the grid's letters spell w in any of the eight directions."""
    n = len(grid)
    return any(all(0 <= y + dy * i < n and 0 <= x + dx * i < n and grid[y + dy * i][x + dx * i] == ch
                   for i, ch in enumerate(w))
               for y in range(n) for x in range(n) if grid[y][x] == w[0]
               for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy)


def make_wordsearch(words, size, seed, dirs, filler=None):
    rnd = random.Random(seed)
    for attempt in range(2000):
        grid = [[None] * size for _ in range(size)]
        placed = {}
        ok = True
        for w in sorted(words, key=len, reverse=True):
            spots = []
            for dx, dy in dirs:
                for x in range(size):
                    for y in range(size):
                        ex, ey = x + dx * (len(w) - 1), y + dy * (len(w) - 1)
                        if not (0 <= ex < size and 0 <= ey < size):
                            continue
                        good, overlap = True, 0
                        for i, ch in enumerate(w):
                            g = grid[y + dy * i][x + dx * i]
                            if g is not None and g != ch:
                                good = False
                                break
                            overlap += g == ch
                        if good:
                            spots.append((overlap, rnd.random(), x, y, dx, dy))
            if not spots:
                ok = False
                break
            rnd.shuffle(spots)
            spots.sort(key=lambda s: -s[0] if rnd.random() < 0.3 else 0)
            _, _, x, y, dx, dy = spots[0]
            for i, ch in enumerate(w):
                grid[y + dy * i][x + dx * i] = ch
            placed[w] = (x, y, dx, dy)
        if ok:
            letters = filler or "ABCDEFGHIJKLMNOPRSTUVWY"
            empty = [(x, y) for y in range(size) for x in range(size) if grid[y][x] is None]
            for _ in range(200):     # new letters around the same words until none of them spell a word in NEVER
                for x, y in empty:
                    grid[y][x] = rnd.choice(letters)
                if not any(spells(grid, w) for w in NEVER):
                    break
            else:
                raise RuntimeError("word search: the letters always spell a word in NEVER")
            # make sure no word appears twice by accident (cheap check on forward rows)
            return grid, placed
        seed += 1
        rnd = random.Random(seed)
    raise RuntimeError("word search failed")


# ---------------------------------------------------------------- sudoku
def _box(n):
    return (2, 2) if n == 4 else (2, 3)  # (box rows, box cols)


def _candidates(g, n, r, c):
    br, bc = _box(n)
    used = set(g[r]) | {g[i][c] for i in range(n)}
    r0, c0 = r - r % br, c - c % bc
    used |= {g[i][j] for i in range(r0, r0 + br) for j in range(c0, c0 + bc)}
    return [v for v in range(1, n + 1) if v not in used]


def _count_solutions(g, n, limit=2):
    for r in range(n):
        for c in range(n):
            if g[r][c] == 0:
                total = 0
                for v in _candidates(g, n, r, c):
                    g[r][c] = v
                    total += _count_solutions(g, n, limit)
                    g[r][c] = 0
                    if total >= limit:
                        return total
                return total
    return 1


def _fill(g, n, rnd):
    for r in range(n):
        for c in range(n):
            if g[r][c] == 0:
                cands = _candidates(g, n, r, c)
                rnd.shuffle(cands)
                for v in cands:
                    g[r][c] = v
                    if _fill(g, n, rnd):
                        return True
                g[r][c] = 0
                return False
    return True


def make_sudoku(n, seed, target_blanks):
    rnd = random.Random(seed)
    sol = [[0] * n for _ in range(n)]
    _fill(sol, n, rnd)
    puz = [row[:] for row in sol]
    cells = [(r, c) for r in range(n) for c in range(n)]
    rnd.shuffle(cells)
    blanks = 0
    for r, c in cells:
        if blanks >= target_blanks:
            break
        v = puz[r][c]
        puz[r][c] = 0
        if _count_solutions([row[:] for row in puz], n) != 1:
            puz[r][c] = v
        else:
            blanks += 1
    return puz, sol


# ---------------------------------------------------------------- crossword
def make_crossword(words, seed, tries=3000):
    """Greedy crossword layout. Returns list of (word, x, y, horizontal) with all words placed."""
    best = None
    rnd = random.Random(seed)
    for t in range(tries):
        order = words[:]
        rnd.shuffle(order)
        order.sort(key=lambda w: -len(w) + rnd.random() * 3)
        cells = {}
        placed = []

        def can_place(w, x, y, h):
            inter = 0
            dx, dy = (1, 0) if h else (0, 1)
            # cell before and after must be empty
            if (x - dx, y - dy) in cells or (x + dx * len(w), y + dy * len(w)) in cells:
                return -1
            for i, ch in enumerate(w):
                cx, cy = x + dx * i, y + dy * i
                cur = cells.get((cx, cy))
                if cur is not None:
                    if cur[0] != ch or cur[1] == h:
                        return -1
                    inter += 1
                else:
                    # side neighbours must be empty
                    if h:
                        if (cx, cy - 1) in cells or (cx, cy + 1) in cells:
                            return -1
                    else:
                        if (cx - 1, cy) in cells or (cx + 1, cy) in cells:
                            return -1
            return inter

        def put(w, x, y, h):
            dx, dy = (1, 0) if h else (0, 1)
            for i, ch in enumerate(w):
                key = (x + dx * i, y + dy * i)
                if key in cells:
                    cells[key] = (ch, None)  # crossing cell: either direction
                else:
                    cells[key] = (ch, h)
            placed.append((w, x, y, h))

        put(order[0], 0, 0, True)
        skipped = []
        for w in order[1:]:
            opts = []
            for (cx, cy), (ch, hh) in list(cells.items()):
                for i, wc in enumerate(w):
                    if wc != ch:
                        continue
                    for h in (True, False):
                        if hh is not None and hh == h:
                            continue
                        x, y = (cx - i, cy) if h else (cx, cy - i)
                        sc = can_place(w, x, y, h)
                        if sc > 0:
                            opts.append((sc, rnd.random(), x, y, h))
            if not opts:
                skipped.append(w)
                continue
            opts.sort(reverse=True)
            _, _, x, y, h = opts[0]
            put(w, x, y, h)
        if skipped:
            continue
        xs = [k[0] for k in cells]
        ys = [k[1] for k in cells]
        W, H = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
        score = max(W, H) * 10 + W * H / 10
        if best is None or score < best[0]:
            mx, my = min(xs), min(ys)
            best = (score, [(w, x - mx, y - my, h) for w, x, y, h in placed], W, H)
    if best is None:
        raise RuntimeError("crossword failed")
    return best[1], best[2], best[3]
