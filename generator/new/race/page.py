# ---------- who finds the block? (a proof-of-work dice race)
RACE_TARGET = 4      # the starting target: a total of 4 or less wins
RACE_EASIER = 3      # question d): the target made smaller
RACE_ROUNDS = 5      # rows in the race table
RACE_CRAIG = (5, 2)  # question f): Craig's roll
RACE_PIPS = {1: [(0.5, 0.5)], 2: [(0.27, 0.73), (0.73, 0.27)], 3: [(0.27, 0.73), (0.5, 0.5), (0.73, 0.27)],
             4: [(0.27, 0.27), (0.27, 0.73), (0.73, 0.27), (0.73, 0.73)],
             5: [(0.27, 0.27), (0.27, 0.73), (0.5, 0.5), (0.73, 0.27), (0.73, 0.73)],
             6: [(0.27, 0.24), (0.27, 0.5), (0.27, 0.76), (0.73, 0.24), (0.73, 0.5), (0.73, 0.76)]}


def race_rolls():
    """All 36 ways two dice can land."""
    return [(a, b) for a in range(1, 7) for b in range(1, 7)]


def race_wins(target):
    """The rolls whose total is at or under the target."""
    return [r for r in race_rolls() if sum(r) <= target]


def race_two_pairs(target):
    """Out of 36, the chance that at least one of two pairs of dice wins (counted over all 36 x 36 outcomes)."""
    rolls = race_rolls()
    n = sum(1 for r1 in rolls for r2 in rolls if sum(r1) <= target or sum(r2) <= target)
    assert n % 36 == 0
    return n // 36


def race_die(c, x, y, s, n, fill=white):
    label_box(c, x, y, s, s, fill=fill, r=s * 0.18, lw=1.2)
    c.setFillColor(INK)
    for px, py in RACE_PIPS[n]:
        c.circle(x + px * s, y + py * s, s * 0.09, stroke=0, fill=1)


def page_race(c):
    y = header(c, "Who Finds the Block?", level=2, kind="Bitcoin game",
               subtitle="Miners race to add the next block of payments. Nobody can work out the winning number: "
                        "they just keep trying. Race like a miner, with dice!")
    t1 = "1. How to play (2 or more miners)"
    y = section_title(c, t1, y - 2, size=16)
    # a winning roll, at the end of the title line
    dx = W - M - 150
    race_die(c, dx, y + 5, 19, 1, fill=LIGHTGOLD)
    race_die(c, dx + 24, y + 5, 19, 3, fill=LIGHTGOLD)
    c.setFont("BodyB", 12)
    c.setFillColor(INK)
    c.drawString(dx + 50, y + 10, "= 4")
    c.setFillColor(PINK)
    c.setFont("Title", 14)
    c.drawString(dx + 78, y + 9, "Block!")
    rules = [
        "Every miner needs two dice and a miner name: a hero or a nym.",
        "Shout \"Roll!\" All miners roll both dice at the same time. Each roll is one try, like a lottery ticket.",
        "Is your total at or under the target (start with 4 or less)? You found the block! Everyone checks "
        "your dice with one quick look.",
        "Nobody found it? All roll again. Two winners at once? Only they keep rolling until one of them wins alone.",
        "The winner adds the block and earns the reward. Fill in the race table!",
        "Keep a steady pace! Blocks found on the first roll again and again? Make the target 1 smaller (not "
        "below 2). A block took more than 8 rolls? Make it 1 bigger. Bitcoin does this too, every 2,016 blocks.",
    ]
    qs = [
        "a) How many different ways can two dice land? (6 x 6)",
        "b) How many of those ways give a total of 4 or less? Colour them in the grid!",
        "c) So about 1 roll in how many wins the block?",
        "d) The target changes to 3 or less. How many winning ways now? Do blocks come faster or slower?",
        "e) Hodlnaut rolls 2 pairs of dice every time, Piggy rolls 1 pair. Who is more likely to find "
        "the block? Can Piggy still win?",
        "f) Craig shouts \"Block!\" with a 5 and a 2. The target is 4 or less. Is his block OK?",
    ]
    bw = 84
    qw = W - 2 * M - bw - 10
    rw = W - 2 * M - 28
    # the biggest text size (11.5 down to 9.5) that lets the rules and questions fit on the page
    tip_t = ("Real miners' computers make trillions of tries every second. The first to find a winning number "
             "adds the block. Checking it takes one quick look!")
    talk_t = "How could everyone tell that the winner was not cheating?"
    # bigger grid cells (easier to colour) when the text still fits at 11pt or more
    for cell in (17, 16, 15):
        fixed = (6 + 12 + 7 * cell + 10 + 24 + para_height(tip_t, W - 2 * M - 70, "Body", 12) + 18 + 12
                 + para_height(talk_t, W - 2 * M - 58, "Body", 11.5) + 26)
        fs = 11.5
        while fs > 9.5 and (y - fixed - sum(para_height(r, rw, "Body", fs) + 3 for r in rules)
                            - sum(max(para_height(q, qw, "Body", fs), 22) + 5 for q in qs)) < M + 16:
            fs -= 0.5
        if fs >= 11:
            break
    for i, r in enumerate(rules):
        num_circle(c, M + 11, y - fs * 0.7, min(10, fs * 0.8), str(i + 1), fill=LIGHTGOLD if i < 5 else LIGHTPURPLE)
        y = para(c, r, M + 28, y, rw, "Body", fs, color=INK if i < 5 else PURPLE) - 3
    y -= 6
    # the race table (left) and the grid of all 36 rolls (right)
    gx = W - M - 7 * cell
    tw = gx - M - 14
    cols = [("Block", 44), ("Target", 74), ("Who found it? (nym or hero)", tw - 44 - 74 - 92), ("Rolls it took", 92)]
    hh = 21
    rh = (12 + 7 * cell - hh) / RACE_ROUNDS
    th = hh + rh * RACE_ROUNDS
    c.saveState()
    p = c.beginPath()
    p.roundRect(M, y - th, tw, th, 10)
    c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(white)
    c.rect(M, y - th, tw, th, stroke=0, fill=1)
    c.setFillColor(LIGHTGOLD)
    c.rect(M, y - hh, tw, hh, stroke=0, fill=1)
    c.restoreState()
    cx = M
    for k, (name, w) in enumerate(cols):
        c.setFont("BodyB", fit_size(name, "BodyB", 11, w - 8))
        c.setFillColor(INK)
        c.drawCentredString(cx + w / 2, y - 15, name)
        if k:
            c.setStrokeColor(FAINT)
            c.setLineWidth(1)
            c.line(cx, y, cx, y - th)
        cx += w
    for r in range(RACE_ROUNDS):
        ry = y - hh - r * rh
        c.setStrokeColor(FAINT if r else INK)
        c.setLineWidth(1)
        c.line(M, ry, M + tw, ry)
        c.setFont("BodyB", 11)
        c.setFillColor(INK)
        c.drawCentredString(M + 22, ry - rh / 2 - 4, str(r + 1))
        if r == 0:
            lab = "4 or less"
            c.setFont("Body", fit_size(lab, "Body", 11, 68))
            c.setFillColor(GREY)
            c.drawCentredString(M + 44 + 37, ry - rh / 2 - 4, lab)
    c.setStrokeColor(INK)
    c.setLineWidth(1.5)
    c.roundRect(M, y - th, tw, th, 10, stroke=1, fill=0)
    gl = "The 36 ways to roll two dice"
    c.setFont("BodyB", fit_size(gl, "BodyB", 9, 7 * cell + 10))
    c.setFillColor(PURPLE)
    c.drawCentredString(gx + 3.5 * cell, y - 8, gl)
    g0 = y - 12
    c.setFillColor(INK)
    c.setFont("BodyB", 11)
    c.drawCentredString(gx + cell / 2, g0 - cell + 5, "+")
    for i in range(6):
        race_die(c, gx + (i + 1) * cell + 2, g0 - cell + 2, cell - 4, i + 1, fill=LIGHTGOLD)
        race_die(c, gx + 2, g0 - (i + 2) * cell + 2, cell - 4, i + 1, fill=LIGHTGOLD)
        for j in range(6):
            label_box(c, gx + (j + 1) * cell, g0 - (i + 2) * cell, cell, cell, fill=white, r=2, lw=0.9)
    y -= th + 10
    # dice detective
    y = section_title(c, "2. Dice detective", y, size=16)
    for q in qs:
        hq = max(para_height(q, qw, "Body", fs), 22)
        para(c, q, M, y - (hq - para_height(q, qw, "Body", fs)) / 2, qw, "Body", fs)
        answer_box(c, W - M - bw, y - hq / 2 - 11, bw, 22)
        y -= hq + 5
    y = tip(c, tip_t, y - 4,
            icon="badger") - 8
    y = home_talk(c, talk_t, y)
    assert y >= M + 14  # never into the footer
    end_page(c)


def answers_race():
    w4, w3 = len(race_wins(RACE_TARGET)), len(race_wins(RACE_EASIER))
    ways = ", ".join("{}+{}".format(a, b) for a, b in race_wins(RACE_TARGET))
    return ("1) Every race is different, so any table is right!  2) a) {} ways  b) {} ({}): the top-left corner "
            "of the grid  c) about 1 in {}  d) {} ways, so blocks come slower  e) Hodlnaut, because he makes 2 "
            "tries every time (an {} in 36 chance, Piggy's is {} in 36). But Piggy can still win: every single "
            "roll can be a winner!  f) No! {} + {} = {}, more than {}. One quick look shows it.").format(
        len(race_rolls()), w4, ways, len(race_rolls()) // w4, w3, race_two_pairs(RACE_TARGET), w4,
        RACE_CRAIG[0], RACE_CRAIG[1], sum(RACE_CRAIG), RACE_TARGET)


def check_race():
    from fractions import Fraction as F
    rolls = race_rolls()
    assert (RACE_TARGET, RACE_EASIER, RACE_CRAIG) == (4, 3, (5, 2))  # the page's text says 4, 3, 5 and 2
    # the winners really are the top-left corner of the grid (rows = first die, columns = second die)
    assert all(a + b <= 5 for a, b in race_wins(RACE_TARGET))
    assert len(rolls) == 36 and len(set(rolls)) == 36
    wins = race_wins(RACE_TARGET)
    assert len(wins) == 6 and sorted(wins) == sorted([(1, 1), (1, 2), (2, 1), (1, 3), (3, 1), (2, 2)])
    p = F(len(wins), 36)
    assert p == F(1, 6) and 1 / p == 6                        # c) about 1 roll in 6
    p3 = F(len(race_wins(RACE_EASIER)), 36)
    assert len(race_wins(RACE_EASIER)) == 3 and p3 < p           # d) fewer ways: slower
    # e) exact chance that at least one of Hodlnaut's two pairs wins, by enumerating all 36 x 36 outcomes
    two = F(sum(1 for r1 in rolls for r2 in rolls if sum(r1) <= RACE_TARGET or sum(r2) <= RACE_TARGET), 36 * 36)
    assert two == 1 - (1 - p) ** 2 == F(11, 36) and two > p > 0  # Hodlnaut more likely, Piggy can still win
    # in a round where both roll, Piggy alone finds it with chance p * (Hodlnaut misses both)
    assert p * (1 - p) ** 2 > 0
    assert sum(RACE_CRAIG) == 7 > RACE_TARGET                    # f) not a valid block
    # the answer text uses these numbers
    a = answers_race()
    assert str(race_two_pairs(RACE_TARGET)) in a and "5 + 2 = 7" in a and "{}+{}".format(*wins[0]) in a, a
    # the difficulty rule moves the target in the right direction: smaller target -> fewer winning rolls
    counts = [len(race_wins(t)) for t in range(2, 13)]
    assert counts == sorted(counts) and counts[0] == 1 and counts[-1] == 36
