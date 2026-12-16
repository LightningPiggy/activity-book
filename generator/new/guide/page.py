# ---------- For Grown-ups & Teachers (guide page, goes right after page_belongs)
GUIDE_ROWS = [
    (["The story and colouring pages", "Meet the Lightning Heroes"],
     "Meet the heroes, read together, relax and colour. A calm start for every age.",
     "6+", "10-20 min"),
    (["Dot-to-dot, matching, counting, mazes, word searches, sudoku, crossword, spot the difference, treasure map"],
     "Focus, counting, patience, logic, spelling and map reading.",
     "6-14", "10-30 min"),
    (["Sats Maths: Count & Add", "Sats Maths: Chores for Sats", "Sats Maths: Big Numbers"],
     "Counting and adding with sats, earning sats by helping at home, and big numbers: "
     "1 bitcoin = 100,000,000 sats.",
     "6-14", "15-30 min"),
    (["Swap Shop: The Trading Chain"],
     "Swapping things is tricky when nobody wants what you have. Money makes trading easy.",
     "6+", "20-30 min"),
    (["Now or Later?"],
     "Patience and saving goals: sometimes waiting gets you something bigger.",
     "6+", "15-20 min"),
    (["What Makes Good Money?", "Only 21 Million"],
     "What makes something work well as money, and scarcity: there will only ever be 21 million bitcoin.",
     "9+", "20-30 min"),
    (["Satoshi's Secret Codes", "Piggy Pips: Randomness Lab", "Piggy's Secret Seal"],
     "Codes hide messages, and good keys come from real randomness. A digital signature, made with a "
     "private key that is never shared, proves who sent a message.",
     "9+", "20-30 min"),
    (["Cypherpunk Privacy Quest", "Spot the Scam!"],
     "Online safety: use a nym, keep personal details private, never share seed words or keys.",
     "6+", "15-25 min"),
    (["Bitcoin's Magic Numbers", "Who Finds the Block?", "Build a Block"],
     "How the network agrees and stays safe: a new block about every 10 minutes, miners, fees "
     "and the halving.",
     "9-14", "20-40 min"),
    (["Invent Your Own Lightning Hero", "Smart Saver Quiz", "My Sats Savings Tracker", "Smart Saver certificate"],
     "Creativity, a quiz to look back on what they learnt, a real saving goal to track at home, and a "
     "certificate to celebrate.",
     "6-14", "10-20 min"),
]

GUIDE_CLASS = [
    "Print single pages: every activity works on its own.",
    "The dice race (Who Finds the Block?) works best in groups of 3-4. Every miner needs two dice.",
    "The TALK ABOUT IT AT HOME boxes make good homework conversation starters.",
    "The answers are at the back of the book.",
]

GUIDE_SAFETY = ("We never ask children to buy, hold or send real bitcoin. Every activity uses play money and "
                "pretend keys only. A real wallet is only for later, set up together with a trusted grown-up.")


GUIDE_SIZES = [10.5 - 0.25 * i for i in range(11)]


def guide_dice(c, x, y, s):
    """Two little dice (for the classroom box)."""
    for i, n in enumerate((3, 5)):
        dx = x + i * (s + 4)
        c.saveState()
        c.setLineWidth(1.2)
        c.setStrokeColor(INK)
        c.setFillColor(white)
        c.roundRect(dx, y, s, s, s * 0.2, stroke=1, fill=1)
        c.setFillColor(INK)
        pips = {3: [(0.25, 0.75), (0.5, 0.5), (0.75, 0.25)],
                5: [(0.25, 0.25), (0.25, 0.75), (0.5, 0.5), (0.75, 0.25), (0.75, 0.75)]}[n]
        for px, py in pips:
            c.circle(dx + px * s, y + py * s, s * 0.09, stroke=0, fill=1)
        c.restoreState()


def guide_layout(c, top, s, draw):
    """Lay out the page below the header from y=top with table font size s. Returns the lowest y used."""
    y = top
    # intro, with Satoshi the owl on the right
    intro = ("Lightning Piggy's Colour, Puzzle & Learn Book mixes colouring, puzzles and gentle learning about "
             "money and Bitcoin for smart savers aged 6-14. The heroes explain saving, trading, secret codes and how "
             "Bitcoin works through stories and games. Every page stands on its own: smart savers can start "
             "anywhere, alone or with a grown-up. The book explains how things work: it does not "
             "tell anyone what to think about money.")
    iw = W - 2 * M - 92
    isz = s + 1.5
    ih = para_height(intro, iw, "Body", isz)
    if draw:
        para(c, intro, M + 4, y, iw, "Body", isz)
        hero_img(c, "satoshi", W - M - 84, y - max(ih, 72), 84, 72)
    y -= max(ih, 72) + 8
    # reassurance strip
    big = "No money, no accounts, no devices needed."
    small = ("Pencils, crayons and some dice are all you need. Nothing asks for a name or "
             "personal details: the heroes use a nym.")
    sw = W - 2 * M - 64
    bs = fit_size(big, "BodyB", 13.5, sw)
    sh = bs + 6 + para_height(small, sw, "Body", s + 0.5) + 14
    if draw:
        label_box(c, M, y - sh, W - 2 * M, sh, fill=LIGHTGOLD, stroke=GOLD, r=12, lw=1.6)
        coin(c, M + 30, y - sh / 2, 17, fill=white, label=None, lw=1.4)
        c.saveState()
        c.setStrokeColor(PINK)
        c.setLineWidth(3)
        c.line(M + 19, y - sh / 2 - 11, M + 41, y - sh / 2 + 11)
        c.restoreState()
        c.setFont("BodyB", bs)
        c.setFillColor(INK)
        c.drawString(M + 56, y - 8 - bs, big)
        para(c, small, M + 56, y - 12 - bs, sw, "Body", s + 0.5)
    y -= sh + 10
    # table
    head = "What each part teaches"
    if draw:
        section_title(c, head, y, size=16)
    y -= 16 + 6
    cols = [188, 265, W - 2 * M - 188 - 265]
    xs = [M]
    for w_ in cols[:-1]:
        xs.append(xs[-1] + w_)
    pad = 5
    lead = s * 1.25
    hdr = ["Pages", "What smart savers learn", "Age · time"]
    hh = s + 11
    rows = []
    for titles, learn, ages, mins in GUIDE_ROWS:
        h1 = para_height(" · ".join(titles), cols[0] - 2 * pad, "BodyB", s, lead)
        h2 = para_height(learn, cols[1] - 2 * pad, "Body", s, lead)
        h3 = 2 * lead
        rows.append(max(h1, h2, h3) + 5)
    th = hh + sum(rows)
    if draw:
        label_box(c, M, y - th, W - 2 * M, th, fill=white, stroke=INK, r=10, lw=1.4)
        c.saveState()
        p = c.beginPath()
        p.roundRect(M, y - th, W - 2 * M, th, 10)
        c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(PURPLE)
        c.rect(M, y - hh, W - 2 * M, hh, stroke=0, fill=1)
        ry = y - hh
        for i, rh in enumerate(rows):
            if i % 2 == 0:
                c.setFillColor(LIGHTPURPLE)
                c.rect(M, ry - rh, W - 2 * M, rh, stroke=0, fill=1)
            ry -= rh
        c.restoreState()
        c.setFillColor(white)
        for x_, w_, t in zip(xs, cols, hdr):
            c.setFont("BodyB", fit_size(t, "BodyB", s, w_ - 2 * pad))
            c.drawString(x_ + pad, y - hh + 6, t)
        ry = y - hh
        for (titles, learn, ages, mins), rh in zip(GUIDE_ROWS, rows):
            para(c, " · ".join(titles), xs[0] + pad, ry - 3, cols[0] - 2 * pad, "BodyB", s, lead, color=PURPLE)
            para(c, learn, xs[1] + pad, ry - 3, cols[1] - 2 * pad, "Body", s, lead)
            para(c, ages, xs[2] + pad, ry - 3, cols[2] - 2 * pad, "BodyB", s, lead)
            para(c, mins, xs[2] + pad, ry - 3 - lead, cols[2] - 2 * pad, "Body", s, lead)
            ry -= rh
            c.setStrokeColor(FAINT)
            c.setLineWidth(0.6)
            if ry > y - th + 1:
                c.line(M, ry, W - M, ry)
        c.setStrokeColor(FAINT)
        for x_ in xs[1:]:
            c.line(x_, y - hh, x_, y - th)
    y -= th + 12
    # two boxes: in class / safety
    gap = 12
    bw = (W - 2 * M - gap) * 0.57
    bw2 = W - 2 * M - gap - bw
    tw = bw2 - 24
    bsz = s + 0.5
    t1, t2 = "Using it in class", "A note on safety"
    h_class = sum(para_height(b, bw - 36, "Body", bsz) + 3 for b in GUIDE_CLASS)
    h_safe = para_height(GUIDE_SAFETY, tw, "Body", bsz)
    bh = 34 + max(h_class, h_safe) + 8
    if draw:
        for i, (t, fill, stroke) in enumerate([(t1, LIGHTPINK, PINK), (t2, LIGHTGOLD, GOLD)]):
            bx = M + i * (bw + gap)
            w_ = bw if i == 0 else bw2
            label_box(c, bx, y - bh, w_, bh, fill=fill, stroke=stroke, r=12, lw=1.6)
            fs = fit_size(t, "Title", 15, w_ - 70)
            c.setFont("Title", fs)
            c.setFillColor(PURPLE if i == 0 else INK)
            c.drawString(bx + 12, y - 12 - fs, t)
        guide_dice(c, M + bw - 48, y - 30, 17)
        key_icon(c, W - M - 30, y - 18, 30)
        by = y - 34
        for b in GUIDE_CLASS:
            bolt(c, M + 17, by - bsz * 0.55, 10, lw=0.8)
            by = para(c, b, M + 26, by, bw - 36, "Body", bsz) - 3
        para(c, GUIDE_SAFETY, M + bw + gap + 12, y - 34, tw, "Body", bsz)
    y -= bh
    return y


def page_guide(c):
    top = header(c, "For Grown-ups & Teachers", kind="A note before you start") - 2
    for s in GUIDE_SIZES:
        if guide_layout(c, top, s, False) >= M + 16:
            break
    guide_layout(c, top, s, True)
    end_page(c)


def check_guide():
    c = canvas.Canvas(os.devnull, pagesize=A4)
    top = header(c, "For Grown-ups & Teachers", kind="A note before you start") - 2
    sizes = [s for s in GUIDE_SIZES if guide_layout(c, top, s, False) >= M + 16]
    assert sizes and sizes[0] >= 9, sizes[:1]  # fits on the page with table text of 9pt or more
    assert len(GUIDE_ROWS) == 10 and len(GUIDE_CLASS) == 4
