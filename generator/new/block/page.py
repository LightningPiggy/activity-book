# ---------- Build a Block (right after "Who Finds the Block?")
# Part 1: the mempool. 8 waiting slips (letter, from, to, sats, fee); a block has room for 4.
BLOCK_SLIPS = [
    ("A", "Piggy", "Hodlnaut", 120, 5),
    ("B", "Schifty", "Craig", 900, 2),
    ("C", "Satoshi", "Hal", 50, 12),
    ("D", "Dino", "Lion", 300, 9),
    ("E", "Torogoz", "Piggy", 75, 15),
    ("F", "Llama", "Satoshi", 500, 3),
    ("G", "Hal", "Dino", 210, 8),
    ("H", "Lion", "Schifty", 40, 6),
]
BLOCK_ROOM = 4
# Part 2: a little chain. Each block remembers the toy fingerprint (all its sats added up) of the block before.
BLOCK_CHAIN = [
    [("Satoshi", "Hal", 120), ("Dino", "Lion", 45), ("Piggy", "Hodlnaut", 80)],
    [("Torogoz", "Dino", 60), ("Hal", "Craig", 90), ("Llama", "Piggy", 100)],
    [("Lion", "Satoshi", 25), ("Schifty", "Llama", 70), ("Hodlnaut", "Torogoz", 15)],
]
BLOCK_REMEMBERS = [None, 245, 190]  # what block 2 and block 3 wrote down about the block before them
BLOCK_TAMPER = (1, 1, 30)  # Craig changed block 2, slip 2: it said 30 sats before he made it 90
BLOCK_REWARDS = [50, 25, 12.5, 6.25]  # printed steps; the child adds the next two
BLOCK_DEC = "."
BLOCK_SATS = "sats"


def block_num(x):
    """A reward like 12.5 written with the language's decimal mark."""
    return ("%.10g" % x).replace(".", BLOCK_DEC)


def block_best():
    """The miner's pick: the BLOCK_ROOM slips with the highest fees, and their total fee."""
    best = sorted(BLOCK_SLIPS, key=lambda s: -s[4])[:BLOCK_ROOM]
    return sorted(s[0] for s in best), sum(s[4] for s in best)


def block_fp(b):
    return sum(s[2] for s in BLOCK_CHAIN[b])


def block_broken():
    """Indices k where block k+1 no longer matches block k (the broken links)."""
    return [k for k in range(len(BLOCK_CHAIN) - 1) if BLOCK_REMEMBERS[k + 1] != block_fp(k)]


def block_next_rewards(n=2):
    r, out = BLOCK_REWARDS[-1], []
    for _ in range(n):
        r = r / 2
        out.append(r)
    return out


def block_chain_link(c, x, y, w):
    """Two linked chain rings, centred at (x + w/2, y)."""
    c.saveState()
    c.setLineWidth(2.2)
    c.setStrokeColor(GREY)
    rw, rh = w * 0.42, 11
    cx = x + w / 2
    c.roundRect(cx - rw + 3, y - rh / 2, rw, rh, rh / 2, stroke=1, fill=0)
    c.roundRect(cx - 3, y - rh / 2, rw, rh, rh / 2, stroke=1, fill=0)
    c.restoreState()


def page_block(c):
    y = header(c, "Build a Block", level=2, kind="Be a miner")
    # ---- part 1: the mempool
    y = section_title(c, "1. Fill your block", y)
    txt = ("About every 10 minutes, a miner adds a new block of payments to the chain. Today YOU are the miner! "
           "8 slips wait in the mempool, the waiting room. Your block has room for 4. Miners keep the fees, "
           "and all slips are the same size, so they pick the highest fees. Circle your 4!")
    tw = W - 2 * M - 70
    para(c, txt, M, y, tw, "Body", 11)
    th = max(para_height(txt, tw, "Body", 11), 60)
    hero_img(c, "dino", W - M - 64, y - th, 64, th + 4)
    y -= th + 6
    gap = 8
    sw = (W - 2 * M - 3 * gap) / 4
    sh = 48
    for i, (letter, frm, to, sats, fee) in enumerate(BLOCK_SLIPS):
        sx = M + (i % 4) * (sw + gap)
        sy = y - sh - (i // 4) * (sh + 6)
        label_box(c, sx, sy, sw, sh, fill=LIGHTGOLD, r=8, lw=1.4)
        num_circle(c, sx + 12, sy + sh - 10.5, 8, letter, fill=white)
        line = "{0} pays {1}".format(frm, to)
        fs = fit_size(line, "Body", 10.5, sw - 32)
        c.setFont("Body", fs)
        c.setFillColor(INK)
        c.drawString(sx + 24, sy + sh - 14, line)
        c.setFont("BodyB", 13)
        c.drawString(sx + 10, sy + 18.5, "{0} sats".format(sats))
        coin(c, sx + sw - 16, sy + 23, 7.5, label=None, lw=0.9)
        label_box(c, sx + 5, sy + 3, sw - 10, 13, fill=LIGHTPINK, stroke=LIGHTPINK, r=5)
        flab = "fee: {0} sats".format(fee)
        c.setFont("BodyB", fit_size(flab, "BodyB", 10, sw - 20))
        c.setFillColor(PINK)
        c.drawCentredString(sx + sw / 2, sy + 6, flab)
    y -= 2 * sh + 6 + 8
    c.setFont("BodyB", 12)
    c.setFillColor(INK)
    lab = "My block holds slips:"
    c.drawString(M, y - 16, lab)
    bx = M + pdfmetrics.stringWidth(lab, "BodyB", 12) + 10
    for k in range(4):
        label_box(c, bx + k * 34, y - 24, 28, 26, fill=white, r=5, lw=1.3)
    lab2 = "Total fees:"
    bx2 = W - M - 132
    c.drawRightString(bx2 - 6, y - 16, lab2)
    label_box(c, bx2, y - 24, 80, 26, fill=white, r=5, lw=1.3)
    c.drawString(bx2 + 88, y - 16, BLOCK_SATS)
    y -= 30
    # ---- part 2: the chain
    y = section_title(c, "2. Who broke the chain?", y)
    txt2 = ("Each block writes down the fingerprint of the block before it: that links the blocks into a chain! "
            "Our toy fingerprint is easy: add up all the sats in the block. But Craig the trickster rat "
            "sneakily changed one slip in an old block, to get more sats...")
    y = para(c, txt2, M, y, W - 2 * M, "Body", 11) - 4
    lw_ = 34
    bw = (W - 2 * M - 2 * lw_) / 3
    bh = 112
    by = y - bh
    for b, slips in enumerate(BLOCK_CHAIN):
        bx = M + b * (bw + lw_)
        label_box(c, bx, by, bw, bh, fill=LIGHTPURPLE, stroke=PURPLE, r=10, lw=1.6)
        c.setFont("Title", 15)
        c.setFillColor(PURPLE)
        c.drawString(bx + 10, by + bh - 19, "Block {0}".format(b + 1))
        if BLOCK_REMEMBERS[b] is None:
            note = "The very first block!"
        else:
            note = "Fingerprint of block {0}: {1}".format(b, BLOCK_REMEMBERS[b])
        c.setFont("BodyB", fit_size(note, "BodyB", 10, bw - 16))
        c.setFillColor(INK)
        c.drawString(bx + 8, by + bh - 33, note)
        for j, (frm, to, sats) in enumerate(slips):
            sy = by + bh - 50 - j * 16
            label_box(c, bx + 6, sy, bw - 12, 15, fill=white, stroke=FAINT, r=4, lw=0.8)
            line = "{0} pays {1}".format(frm, to)
            c.setFont("Body", fit_size(line, "Body", 9.5, bw - 50))
            c.setFillColor(INK)
            c.drawString(bx + 10, sy + 4, line)
            c.setFont("BodyB", 10)
            c.drawRightString(bx + bw - 10, sy + 4, str(sats))
        fl = "Fingerprint:"
        c.setFont("BodyB", fit_size(fl, "BodyB", 11, bw - 72))
        c.setFillColor(INK)
        c.drawString(bx + 8, by + 11, fl)
        label_box(c, bx + bw - 60, by + 5, 52, 21, fill=white, r=5, lw=1.3)
        if b < len(BLOCK_CHAIN) - 1:
            block_chain_link(c, bx + bw, by + bh / 2, lw_)
    y = by - 6
    qs = ["a) Add up each block's sats: write its fingerprint in the box.  b) Circle the broken link!"]
    for q in qs:
        y = para(c, q, M, y, W - 2 * M, "Body", 11.5)
    c.setFont("Body", 11.5)
    c.setFillColor(INK)
    q3 = "c) Which slip did Craig change?"
    c.drawString(M, y - 14, q3)
    c.setLineWidth(1)
    c.setStrokeColor(INK)
    c.line(M + pdfmetrics.stringWidth(q3, "Body", 11.5) + 8, y - 16, W - M, y - 16)
    y -= 26
    # ---- part 3: bonus, the halving reward
    btxt = ("BONUS: The miner of a new block also gets brand-new bitcoin, the block reward, plus all the fees. "
            "The reward started at 50 bitcoin and halves every 210,000 blocks. Fill in the next two steps!")
    bth = para_height(btxt, W - 2 * M - 28, "Body", 11) + 44
    label_box(c, M, y - bth, W - 2 * M, bth, fill=LIGHTGOLD, stroke=GOLD, r=12, lw=1.6)
    para(c, btxt, M + 14, y - 8, W - 2 * M - 28, "Body", 11)
    steps = [block_num(r) for r in BLOCK_REWARDS] + ["", ""]
    stw = (W - 2 * M - 28 - 5 * 16) / 6
    sy = y - bth + 8
    for i, s in enumerate(steps):
        sx = M + 14 + i * (stw + 16)
        label_box(c, sx, sy, stw, 23, fill=white, r=6, lw=1.3)
        if s:
            c.setFont("BodyB", 13)
            c.setFillColor(INK)
            c.drawCentredString(sx + stw / 2, sy + 7, s)
        if i < len(steps) - 1:
            c.setFont("BodyB", 12)
            c.setFillColor(GREY)
            c.drawCentredString(sx + stw + 8, sy + 8, ">")
    y -= bth + 7
    y = home_talk(c, "When would you pay a bigger fee to get into the next block, and when could you wait?", y) - 5
    y = tip(c, "Change an old block and its fingerprint changes, so the next link breaks. Real fingerprints (hashes) also "
           "cover the note, so fixing that note breaks the link after it, all the way to the newest block. "
           "Thousands of computers check every link, so everyone would notice!",
        y, icon="satoshi")
    assert y >= M + 14, "page_block/overflow %.1f" % (M + 14 - y)
    end_page(c)


def answers_block():
    letters, total = block_best()
    best = [s for s in BLOCK_SLIPS if s[0] in letters]
    fees = " + ".join(str(s[4]) for s in sorted(best, key=lambda s: -s[4]))
    big = max(BLOCK_SLIPS, key=lambda s: s[3])
    tb, ts, old = BLOCK_TAMPER
    frm, to, sats = BLOCK_CHAIN[tb][ts]
    k = block_broken()[0]
    nxt = block_next_rewards()
    return ("1) Slips {0} (fees {1} = {2} sats). Slip {3} moves the most sats, but its fee is only {4}, so it "
            "waits for a later block.  2) a) {5}  b) The link between block {6} and block {7}: block {7} wrote "
            "down {8}, but block {6} now adds up to {9}.  c) Craig changed the slip \"{10} pays {11}\" in "
            "block {12}: it said {13} sats, and he made it {14}.  Bonus: {15} and {16}").format(
        ", ".join(letters), fees, total, big[0], big[4],
        ", ".join(str(block_fp(b)) for b in range(len(BLOCK_CHAIN))),
        k + 1, k + 2, BLOCK_REMEMBERS[k + 1], block_fp(k),
        frm, to, tb + 1, old, sats, block_num(nxt[0]), block_num(nxt[1]))


def check_block():
    # part 1: fees all different, so the best 4 are unique (no tie at the cut-off)
    fees = sorted((s[4] for s in BLOCK_SLIPS), reverse=True)
    assert len(BLOCK_SLIPS) == 8 and len(set(s[0] for s in BLOCK_SLIPS)) == 8
    assert fees[BLOCK_ROOM - 1] > fees[BLOCK_ROOM], "check_block/tie at the cut-off"
    assert block_best() == (["C", "D", "E", "G"], 44), block_best()
    big = max(BLOCK_SLIPS, key=lambda s: s[3])
    assert big[0] not in block_best()[0]  # the biggest payment does not get in: fees decide, not size
    # part 2: block 2 matches block 1; exactly one broken link, right after the block Craig changed
    tb, ts, old = BLOCK_TAMPER
    assert [block_fp(b) for b in range(3)] == [245, 250, 110]
    assert BLOCK_REMEMBERS[1] == block_fp(0)
    assert block_broken() == [tb], block_broken()
    honest = block_fp(tb) - BLOCK_CHAIN[tb][ts][2] + old
    assert BLOCK_REMEMBERS[tb + 1] == honest, "check_block/the next block remembers the honest fingerprint"
    pays_craig = [(b, j) for b, bl in enumerate(BLOCK_CHAIN) for j, s in enumerate(bl) if s[1] == "Craig"]
    assert pays_craig == [(tb, ts)], "check_block/the changed slip is the only one that pays Craig"
    # part 3: halving every 210,000 blocks
    assert BLOCK_REWARDS == [50 / 2 ** i for i in range(4)]
    assert block_next_rewards() == [3.125, 1.5625]
