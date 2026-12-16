# ---------- swap shop: the trading chain (barter, then sats)
TRADE_ITEMS = {"i_acorn": "acorns", "i_kite": "kite", "i_carrot": "carrot", "i_ball": "ball",
               "i_banana": "banana", "i_fish": "fish", "i_rock": "moon rock"}
TRADE_START, TRADE_GOAL = "i_acorn", "i_kite"
# (hero, has, wants), in the order printed on the page
TRADE_MARKET = [
    ("penguin", "i_fish", "i_ball"),
    ("schifty", "i_kite", "i_banana"),
    ("squirrel", "i_carrot", "i_acorn"),
    ("hodlnaut", "i_rock", "i_fish"),
    ("dino", "i_banana", "i_ball"),
    ("rabbit", "i_ball", "i_carrot"),
]
TRADE_SATS, TRADE_PRICE, TRADE_SELL = 50, 30, 15  # Piggy's sats, the kite's price, what the squirrel pays


def trade_paths(market=TRADE_MARKET, start=TRADE_START, goal=TRADE_GOAL):
    """Every chain of swaps (hero indices) that turns start into goal. A hero swaps only if they want what
    Piggy holds, and each hero swaps once. Also returns the dead ends (chains where nobody wants Piggy's item)."""
    found, dead = [], []

    def walk(item, used):
        if item == goal:
            found.append(used)
            return
        nxt = [i for i, (_, _, want) in enumerate(market) if want == item and i not in used]
        if not nxt:
            dead.append(used)
        for i in nxt:
            walk(market[i][1], used + [i])
    walk(start, [])
    return found, dead


def trade_shortest(market=TRADE_MARKET, start=TRADE_START, goal=TRADE_GOAL):
    """Breadth-first search: number of shortest chains and their length."""
    level, steps = [(start, ())], 0
    while level:
        done = [u for it, u in level if it == goal]
        if done:
            return steps, done
        level = [(market[i][1], u + (i,)) for it, u in level for i, (_, _, w) in enumerate(market)
                 if w == it and i not in u]
        steps += 1
    return None, []


def trade_icon(c, kind, x, y, s):
    """A small picture of a market item, centred on x, y, about s points across."""
    c.saveState()
    c.setLineWidth(1.1)
    c.setStrokeColor(INK)
    c.setLineJoin(1)
    if kind == "i_acorn":
        for dx in (-0.18, 0.18):
            cx = x + dx * s
            c.setFillColor(HexColor("#C68B4E"))
            c.ellipse(cx - 0.17 * s, y - 0.4 * s, cx + 0.17 * s, y + 0.08 * s, stroke=1, fill=1)
            c.setFillColor(HexColor("#7A4A1E"))
            c.ellipse(cx - 0.21 * s, y - 0.02 * s, cx + 0.21 * s, y + 0.24 * s, stroke=1, fill=1)
            c.line(cx, y + 0.24 * s, cx + 0.04 * s, y + 0.36 * s)
    elif kind == "i_kite":
        p = c.beginPath()
        p.moveTo(x, y + 0.45 * s)
        p.lineTo(x + 0.3 * s, y + 0.08 * s)
        p.lineTo(x, y - 0.3 * s)
        p.lineTo(x - 0.3 * s, y + 0.08 * s)
        p.close()
        c.setFillColor(PINK)
        c.drawPath(p, stroke=1, fill=1)
        c.line(x, y + 0.45 * s, x, y - 0.3 * s)
        c.line(x - 0.3 * s, y + 0.08 * s, x + 0.3 * s, y + 0.08 * s)
        p = c.beginPath()
        p.moveTo(x, y - 0.3 * s)
        p.curveTo(x - 0.15 * s, y - 0.4 * s, x + 0.15 * s, y - 0.45 * s, x - 0.05 * s, y - 0.55 * s)
        c.drawPath(p, stroke=1, fill=0)
        c.setFillColor(GOLD)
        c.circle(x - 0.02 * s, y - 0.43 * s, 0.05 * s, stroke=1, fill=1)
    elif kind == "i_carrot":
        c.setFillColor(GREEN)
        for a in (-0.12, 0, 0.12):
            c.ellipse(x + a * s - 0.05 * s, y + 0.18 * s, x + a * s + 0.05 * s, y + 0.45 * s, stroke=1, fill=1)
        p = c.beginPath()
        p.moveTo(x - 0.18 * s, y + 0.22 * s)
        p.lineTo(x + 0.18 * s, y + 0.22 * s)
        p.lineTo(x, y - 0.48 * s)
        p.close()
        c.setFillColor(ORANGE)
        c.drawPath(p, stroke=1, fill=1)
        c.line(x - 0.08 * s, y, x + 0.02 * s, y)
        c.line(x - 0.02 * s, y - 0.18 * s, x + 0.06 * s, y - 0.18 * s)
    elif kind == "i_ball":
        c.setFillColor(BLUE)
        c.circle(x, y, 0.36 * s, stroke=1, fill=1)
        c.setStrokeColor(white)
        c.setLineWidth(2)
        p = c.beginPath()
        p.moveTo(x - 0.34 * s, y + 0.1 * s)
        p.curveTo(x - 0.1 * s, y - 0.08 * s, x + 0.1 * s, y - 0.08 * s, x + 0.34 * s, y + 0.1 * s)
        c.drawPath(p, stroke=1, fill=0)
        c.setStrokeColor(INK)
        c.setLineWidth(1.1)
        c.circle(x, y, 0.36 * s, stroke=1, fill=0)
    elif kind == "i_banana":
        p = c.beginPath()
        p.moveTo(x - 0.4 * s, y + 0.12 * s)
        p.curveTo(x - 0.2 * s, y - 0.4 * s, x + 0.3 * s, y - 0.35 * s, x + 0.42 * s, y + 0.2 * s)
        p.curveTo(x + 0.2 * s, y - 0.12 * s, x - 0.18 * s, y - 0.14 * s, x - 0.4 * s, y + 0.12 * s)
        p.close()
        c.setFillColor(GOLD)
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(HexColor("#7A4A1E"))
        c.circle(x + 0.42 * s, y + 0.2 * s, 0.04 * s, stroke=1, fill=1)
    elif kind == "i_fish":
        p = c.beginPath()
        p.moveTo(x + 0.18 * s, y)
        p.lineTo(x + 0.45 * s, y + 0.2 * s)
        p.lineTo(x + 0.45 * s, y - 0.2 * s)
        p.close()
        c.setFillColor(BLUE)
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(HexColor("#7FDBFF"))
        c.ellipse(x - 0.4 * s, y - 0.2 * s, x + 0.25 * s, y + 0.2 * s, stroke=1, fill=1)
        c.setFillColor(INK)
        c.circle(x - 0.24 * s, y + 0.05 * s, 0.035 * s, stroke=0, fill=1)
    elif kind == "i_rock":
        pts = [(-0.38, -0.1), (-0.25, 0.25), (0.05, 0.36), (0.33, 0.2), (0.4, -0.12), (0.15, -0.34), (-0.2, -0.32)]
        p = c.beginPath()
        for i, (px, py) in enumerate(pts):
            (p.moveTo if i == 0 else p.lineTo)(x + px * s, y + py * s)
        p.close()
        c.setFillColor(HexColor("#B8B2C4"))
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(HexColor("#8E879C"))
        for cx, cy, r in [(-0.12, 0.08, 0.08), (0.16, -0.08, 0.1), (0.06, 0.2, 0.05)]:
            c.circle(x + cx * s, y + cy * s, r * s, stroke=0, fill=1)
    c.restoreState()


def trade_bubble(c, x, y, w, h, label, item, fill):
    """A rounded 'has' / 'wants' tag: small label, the item picture and its name."""
    label_box(c, x, y, w, h, fill=fill, stroke=INK, r=7, lw=1)
    c.setFont("BodyB", 7.5)
    c.setFillColor(GREY)
    c.drawString(x + 5, y + h - 9, label.upper())
    trade_icon(c, item, x + 14, y + (h - 9) / 2, 20)
    name = TRADE_ITEMS[item]
    fs = fit_size(name, "BodyB", 11, w - 32)
    c.setFont("BodyB", fs)
    c.setFillColor(INK)
    c.drawString(x + 27, y + (h - 9) / 2 - fs * 0.35, name)


def trade_arrow(c, x, y, w=12):
    c.saveState()
    c.setStrokeColor(PURPLE)
    c.setFillColor(PURPLE)
    c.setLineWidth(2)
    c.line(x, y, x + w - 5, y)
    p = c.beginPath()
    p.moveTo(x + w, y)
    p.lineTo(x + w - 6, y + 4)
    p.lineTo(x + w - 6, y - 4)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def page_trade(c):
    y = header(c, "Swap Shop: The Trading Chain", level=1, kind="Maths",
                subtitle="Lightning Piggy has a bag of acorns, but he really wants a kite! At the Swap Shop "
                         "there is no money. A hero will only swap if they WANT what Piggy HAS.")
    y = section_title(c, "1. Meet the market", y - 2)
    # market: 3 x 2 hero cards
    gap = 9
    cw, ch = (W - 2 * M - 2 * gap) / 3, 86
    for i, (k, has, want) in enumerate(TRADE_MARKET):
        x = M + (i % 3) * (cw + gap)
        yb = y - (i // 3 + 1) * ch - (i // 3) * gap
        label_box(c, x, yb, cw, ch, fill=LIGHTPURPLE, stroke=LIGHTPURPLE, r=12)
        hero_img(c, k, x + 4, yb + 6, 50, ch - 24)
        name = hero(k)["name"]
        fs = fit_size(name, "BodyB", 10, cw - 10)
        c.setFont("BodyB", fs)
        c.setFillColor(INK)
        c.drawCentredString(x + cw / 2, yb + ch - 13, name)
        bw = cw - 62
        trade_bubble(c, x + 56, yb + 39, bw, 31, "has", has, LIGHTGOLD)
        trade_bubble(c, x + 56, yb + 5, bw, 31, "wants", want, LIGHTPINK)
    y -= 2 * ch + gap + 10
    # the chain
    y = section_title(c, "2. Find the trading chain", y)
    y = para(c, "Write who Piggy swaps with, in order, and what he gets each time. Clever trick: start at "
                "the kite and work backwards! Who has the kite? What do they want?",
             M, y, W - 2 * M, "Body", 11.5) - 6
    bh = 80
    sw = 50
    n = 4
    ag = 18
    bw = (W - 2 * M - 2 * sw - (n + 1) * ag) / n
    yb = y - bh
    label_box(c, M, yb, sw, bh, fill=LIGHTGOLD, stroke=INK, r=10, lw=1.2)
    hero_img(c, "piggy", M + 4, yb + 26, sw - 8, bh - 30)
    trade_icon(c, TRADE_START, M + sw / 2, yb + 14, 22)
    x = M + sw
    for i in range(n):
        trade_arrow(c, x + 3, yb + bh / 2, ag - 6)
        x += ag
        label_box(c, x, yb, bw, bh, fill=white, stroke=INK, r=10, lw=1.4)
        num_circle(c, x + 13, yb + bh - 13, 9, str(i + 1), fill=GOLD)
        c.setFont("Body", 9)
        c.setFillColor(GREY)
        c.drawString(x + 26, yb + bh - 16, "Swap with:")
        c.drawString(x + 8, yb + 29, "Piggy gets:")
        c.setStrokeColor(FAINT)
        c.setLineWidth(1)
        c.line(x + 8, yb + 41, x + bw - 8, yb + 41)
        c.line(x + 8, yb + 7, x + bw - 8, yb + 7)
        x += bw
    trade_arrow(c, x + 3, yb + bh / 2, ag - 6)
    x += ag
    label_box(c, x, yb, sw, bh, fill=LIGHTGOLD, stroke=INK, r=10, lw=1.2)
    trade_icon(c, TRADE_GOAL, x + sw / 2, yb + bh / 2 + 2, 44)
    star(c, x + sw - 9, yb + bh - 9, 6)
    y = yb - 8
    c.setFont("BodyB", 12)
    c.setFillColor(INK)
    c.drawString(M, y - 14, "How many swaps did Piggy need?")
    answer_box(c, W - M - 90, y - 22, 84, 26)
    y -= 32
    # with sats
    y = section_title(c, "3. Now the market uses sats!", y)
    y = para(c, "Everyone in the market now buys and sells for sats. Lightning Piggy has 50 sats in his "
                "piggy bank, and Schifty sells the kite for 30 sats.", M, y, W - 2 * M - 60, "Body", 11.5) - 2
    coin(c, W - M - 24, y + 18, 18)
    qs = ["a) How many trades does Piggy need now to get the kite?",
          "b) Piggy buys the kite. How many sats does he have left?",
          "c) Then Lightning Squirrel buys Piggy's acorns for 15 sats. How many sats does Piggy have now?"]
    for q in qs:
        th = para_height(q, W - 2 * M - 110, "Body", 11.5)
        rh = max(th, 26) + 3
        para(c, q, M + 6, y - (rh - th) / 2 + 1, W - 2 * M - 110, "Body", 11.5)
        answer_box(c, W - M - 90, y - rh + 2, 84, 26)
        y -= rh
    y -= 6
    y = tip(c, "Swapping only works when BOTH of you want what the other one has, and that is rare! "
               "Sats are something everyone accepts, so one step is enough.",
            y, icon="schifty") - 8
    home_talk(c, "If there was no money, what could your family swap to get a loaf of bread?", y)
    end_page(c)


def answers_trade():
    chain = trade_paths()[0][0]
    item = TRADE_START
    steps = []
    for n, i in enumerate(chain, start=1):
        k, has, _ = TRADE_MARKET[i]
        steps.append("{}. {} ({} -> {})".format(n, hero(k)["name"], TRADE_ITEMS[item], TRADE_ITEMS[has]))
        item = has
    left = TRADE_SATS - TRADE_PRICE
    return ("2) {chain}. That is {n} swaps. Lightning Penguin is a dead end: her fish only gets Hodlnaut's "
            "moon rock, and nobody wants a moon rock.  3) a) Just 1 trade: Piggy pays with sats.  "
            "b) {s} - {p} = {l} sats  c) {l} + {q} = {t} sats").format(
        chain="  ".join(steps), n=len(chain), s=TRADE_SATS, p=TRADE_PRICE, l=left, q=TRADE_SELL,
        t=left + TRADE_SELL)


def check_trade():
    found, dead = trade_paths()
    assert len(found) == 1, f"trade: {len(found)} chains reach the goal, need exactly 1"
    steps, short = trade_shortest()
    assert len(short) == 1 and steps == len(found[0]) == 4, (steps, short, found)
    assert [TRADE_MARKET[i][0] for i in found[0]] == ["squirrel", "rabbit", "dino", "schifty"], found
    # every hero has a different item, the items are all known, nobody wants what they already have
    assert len({h for _, h, _ in TRADE_MARKET}) == len(TRADE_MARKET)
    assert all(h in TRADE_ITEMS and w in TRADE_ITEMS and h != w for _, h, w in TRADE_MARKET)
    assert TRADE_START not in [h for _, h, _ in TRADE_MARKET]
    # the dead end the answers mention: acorns -> carrot -> ball -> penguin (fish) -> hodlnaut (rock) -> nobody
    pen = [k for k, _, _ in TRADE_MARKET].index("penguin")
    hod = [k for k, _, _ in TRADE_MARKET].index("hodlnaut")
    assert any(u[-2:] == [pen, hod] for u in dead), dead
    assert not any(w == "i_rock" for _, _, w in TRADE_MARKET)
    # the sats maths
    assert TRADE_SATS - TRADE_PRICE == 20 and TRADE_SATS - TRADE_PRICE + TRADE_SELL == 35
    a = answers_trade()
    for s in ("20", "35", "50", "30", "15"):
        assert s in a, s
