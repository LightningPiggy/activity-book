# ---------- what makes good money? / only 21 million
SCARCE_PROPS = [
    ("Hard to make more", "lock"),
    ("Lasts a long time", "hourglass"),
    ("Quick to send far away", "globe"),
    ("Splits into small bits", "pie"),
]
# (thing, icon, answers for the 4 properties: 1 = yes, 0 = no, why for the answer key)
SCARCE_THINGS = [
    ("Apples", "apple", (0, 0, 0, 0),
     "trees grow more every year, apples go rotten, they are heavy to send, and cut pieces go brown"),
    ("Sand", "sand", (0, 1, 0, 1),
     "it lasts and splits into tiny grains, but beaches are full of it, so anyone can get more"),
    ("Seashells", "shell", (0, 1, 0, 0),
     "they last, but the sea keeps washing up more, and a broken shell is just broken"),
    ("Gold", "gold", (1, 1, 0, 0),
     "hard to dig up and it never rusts, but it is heavy to send far and hard to cut into exact tiny bits"),
    ("Paper stickers anyone can print", "sticker", (0, 0, 0, 0),
     "anyone can print more, paper tears and fades, and a cut sticker is just a ruined sticker"),
    ("Bitcoin", "bitcoin", (1, 1, 1, 1),
     "only 21 million ever, kept on thousands of computers, sent around the world in minutes, "
     "and splits into 100,000,000 sats"),
]
SCARCE_YN = ("no", "yes")  # translated with SRC, so no bare 'no'/'yes' TR keys
SCARCE_UNITS = ("sats", "bitcoin", "sats")  # unit labels after the three answer boxes (SRC per language)
SCARCE_MINED = "19,500,000"  # an example number for question b), not a claim about today
SCARCE_MATHS = ("a) 21,000,000 x 100,000,000 = 2,100,000,000,000,000 sats  "
                "b) 21,000,000 - 19,500,000 = 1,500,000 bitcoin  "
                "c) 1,500,000 x 100,000,000 = 150,000,000,000,000 sats")


def scarce_icon(c, kind, x, y, s):
    """Small kid-style icons, centred on (x, y), about s points big."""
    c.saveState()
    c.setLineWidth(1.2)
    c.setStrokeColor(INK)
    c.setLineJoin(1)
    if kind == "apple":
        c.setFillColor(HexColor("#E53935"))
        c.circle(x - s * 0.13, y - s * 0.06, s * 0.3, stroke=1, fill=1)
        c.circle(x + s * 0.13, y - s * 0.06, s * 0.3, stroke=1, fill=1)
        c.setStrokeColor(HexColor("#E53935"))
        c.circle(x, y - s * 0.08, s * 0.2, stroke=0, fill=1)
        c.setStrokeColor(INK)
        c.setLineWidth(1.6)
        c.line(x, y + s * 0.18, x + s * 0.05, y + s * 0.42)
        c.setLineWidth(1.1)
        c.setFillColor(GREEN)
        c.ellipse(x + s * 0.06, y + s * 0.22, x + s * 0.4, y + s * 0.38, stroke=1, fill=1)
    elif kind == "sand":
        c.setFillColor(HexColor("#F2D16B"))
        p = c.beginPath()
        p.moveTo(x - s * 0.48, y - s * 0.3)
        p.curveTo(x - s * 0.3, y + s * 0.05, x - s * 0.1, y + s * 0.32, x, y + s * 0.32)
        p.curveTo(x + s * 0.1, y + s * 0.32, x + s * 0.3, y + s * 0.05, x + s * 0.48, y - s * 0.3)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(HexColor("#B8860B"))
        for dx, dy in [(-0.2, -0.15), (0.05, 0.1), (0.2, -0.18), (-0.05, -0.05), (0.1, -0.22), (-0.28, -0.25)]:
            c.circle(x + dx * s, y + dy * s, s * 0.03, stroke=0, fill=1)
    elif kind == "shell":
        c.setFillColor(HexColor("#FFC9DE"))
        bx, by, r = x, y - s * 0.32, s * 0.6
        c.wedge(bx - r, by - r, bx + r, by + r, 25, 130, stroke=1, fill=1)
        for k in range(1, 5):
            a = math.radians(25 + k * 26)
            c.line(bx, by, bx + r * math.cos(a), by + r * math.sin(a))
        c.rect(bx - s * 0.1, by - s * 0.08, s * 0.2, s * 0.1, stroke=1, fill=1)
    elif kind == "gold":
        c.setFillColor(GOLD)
        p = c.beginPath()
        p.moveTo(x - s * 0.48, y - s * 0.22)
        p.lineTo(x + s * 0.48, y - s * 0.22)
        p.lineTo(x + s * 0.3, y + s * 0.2)
        p.lineTo(x - s * 0.3, y + s * 0.2)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.setStrokeColor(white)
        c.setLineWidth(1.4)
        c.line(x - s * 0.2, y + s * 0.1, x + s * 0.05, y + s * 0.1)
    elif kind == "sticker":
        c.setFillColor(white)
        p = c.beginPath()
        h = s * 0.42
        p.moveTo(x - h, y - h)
        p.lineTo(x + h * 0.4, y - h)
        p.lineTo(x + h, y - h * 0.4)
        p.lineTo(x + h, y + h)
        p.lineTo(x - h, y + h)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(LIGHTPURPLE)
        p = c.beginPath()
        p.moveTo(x + h * 0.4, y - h)
        p.lineTo(x + h * 0.4, y - h * 0.4)
        p.lineTo(x + h, y - h * 0.4)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.restoreState()
        star(c, x - s * 0.04, y + s * 0.04, s * 0.27, lw=1)
        return
    elif kind == "bitcoin":
        c.setFillColor(ORANGE)
        c.circle(x, y, s * 0.42, stroke=1, fill=1)
        c.setFillColor(white)
        c.setFont("BodyB", s * 0.55)
        c.drawCentredString(x, y - s * 0.2, "₿")
    elif kind == "lock":
        c.setLineWidth(2.2)
        c.arc(x - s * 0.22, y - s * 0.05, x + s * 0.22, y + s * 0.42, 0, 180)
        c.line(x - s * 0.22, y + s * 0.18, x - s * 0.22, y + s * 0.02)
        c.line(x + s * 0.22, y + s * 0.18, x + s * 0.22, y + s * 0.02)
        c.setLineWidth(1.2)
        c.setFillColor(GOLD)
        c.roundRect(x - s * 0.36, y - s * 0.42, s * 0.72, s * 0.48, s * 0.08, stroke=1, fill=1)
        c.setFillColor(INK)
        c.circle(x, y - s * 0.16, s * 0.07, stroke=0, fill=1)
    elif kind == "hourglass":
        c.setFillColor(LIGHTGOLD)
        p = c.beginPath()
        p.moveTo(x - s * 0.3, y + s * 0.4)
        p.lineTo(x + s * 0.3, y + s * 0.4)
        p.lineTo(x + s * 0.04, y)
        p.lineTo(x + s * 0.3, y - s * 0.4)
        p.lineTo(x - s * 0.3, y - s * 0.4)
        p.lineTo(x - s * 0.04, y)
        p.close()
        c.drawPath(p, stroke=1, fill=1)
        c.setFillColor(HexColor("#F2D16B"))
        p = c.beginPath()
        p.moveTo(x - s * 0.22, y - s * 0.36)
        p.lineTo(x + s * 0.22, y - s * 0.36)
        p.lineTo(x, y - s * 0.12)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
        c.setLineWidth(2)
        c.line(x - s * 0.38, y + s * 0.42, x + s * 0.38, y + s * 0.42)
        c.line(x - s * 0.38, y - s * 0.42, x + s * 0.38, y - s * 0.42)
    elif kind == "globe":
        c.setFillColor(HexColor("#BFE6FF"))
        c.circle(x - s * 0.08, y, s * 0.36, stroke=1, fill=1)
        c.ellipse(x - s * 0.22, y - s * 0.36, x + s * 0.06, y + s * 0.36, stroke=1, fill=0)
        c.line(x - s * 0.44, y, x + s * 0.28, y)
        c.restoreState()
        bolt(c, x + s * 0.3, y + s * 0.12, s * 0.55, lw=1)
        return
    elif kind == "pie":
        r = s * 0.36
        for k, col in enumerate([PINK, PURPLE, BLUE, GREEN]):
            off = 0.07 * s if k == 0 else 0
            a = math.radians(k * 90 + 45)
            dx, dy = off * math.cos(a), off * math.sin(a)
            c.setFillColor(col)
            c.wedge(x + dx - r, y + dy - r, x + dx + r, y + dy + r, k * 90, 90, stroke=1, fill=1)
    c.restoreState()


def page_scarce(c):
    y = header(c, "What Makes Good Money?", level=2, kind="Money",
               subtitle="People have used shells, salt and even giant stones as money. Which things work best? "
                        "Put a tick (✓) in a box for YES, or a cross (X) for NO.")
    y -= 2
    # the good money test table
    w0 = 176
    cw = (W - 2 * M - w0) / 4
    hh, rh = 52, 25
    th = hh + rh * len(SCARCE_THINGS)
    label_box(c, M, y - th, W - 2 * M, th, fill=white, stroke=INK, r=12, lw=1.8)
    for i, (name, icon, _, _) in enumerate(SCARCE_THINGS):
        ry = y - hh - (i + 1) * rh
        if i % 2 == 0:
            c.setFillColor(LIGHTGOLD)
            c.rect(M + 1, ry, W - 2 * M - 2, rh, stroke=0, fill=1)
        scarce_icon(c, icon, M + 22, ry + rh / 2, 23)
        fs = 12 if para_height(name, w0 - 50, "BodyB", 12) < 20 else 10
        while para_height(name, w0 - 50, "BodyB", fs, fs * 1.15) > 2 * fs * 1.15 and fs > 7:
            fs -= 0.5
        tth = para_height(name, w0 - 50, "BodyB", fs, fs * 1.15)
        para(c, name, M + 42, ry + rh / 2 + tth / 2 + 1, w0 - 50, "BodyB", fs, fs * 1.15)
        for k in range(4):
            label_box(c, M + w0 + k * cw + cw / 2 - 11, ry + rh / 2 - 10, 20, 20, fill=white, r=4, lw=1.3)
    c.setStrokeColor(FAINT)
    c.setLineWidth(1)
    for k in range(4):
        cx = M + w0 + k * cw
        c.line(cx, y - 2, cx, y - th + 2)
        label, icon = SCARCE_PROPS[k]
        scarce_icon(c, icon, cx + cw / 2, y - 13, 19)
        fs = 10
        while para_height(label, cw - 8, "BodyB", fs, fs * 1.1) > 2 * fs * 1.1 and fs > 7:
            fs -= 0.5
        para(c, label, cx + 4, y - 25, cw - 8, "BodyB", fs, fs * 1.1, color=PURPLE, align="center")
    c.setStrokeColor(INK)
    c.setLineWidth(1.2)
    c.line(M, y - hh, W - M, y - hh)
    c.setFont("Title", 15)
    c.setFillColor(PINK)
    c.drawCentredString(M + w0 / 2, y - hh / 2 - 6, "The Money Test")
    y -= th + 12
    # part 2: only 21 million
    y = section_title(c, "Only 21 Million", y, color=PINK)
    story = ("Lightning Lion's class earns golden stickers for being kind. Everyone loves them, because "
             "they are hard to get. Then Craig the trickster rat finds the sticker printer and prints "
             "10,000 more!")
    sw = W - 2 * M - 100
    sh = para_height(story, sw, "Body", 11.5)
    para(c, story, M, y, sw, "Body", 11.5)
    hero_img(c, "craig", W - M - 92, y - sh - 60, 92, sh + 56)
    y -= sh + 4
    q = "If anyone could print more golden stickers, would they still be special? Why?"
    y = para(c, q, M, y, sw, "BodyB", 12) - 4
    c.setStrokeColor(GREY)
    c.setLineWidth(0.8)
    for k in range(2):
        c.line(M + 4, y - 17 - k * 19, W - M - 104, y - 17 - k * 19)
    y -= 17 + 19 + 8
    fact = ("Bitcoin is different: there will only ever be 21 million bitcoin, and nobody can print more, "
            "not even Satoshi! Thousands of computers all over the world check the rules.")
    y = tip(c, fact, y, fill=LIGHTPURPLE, icon="lion") - 8
    qs = [
        "a) 1 bitcoin = 100,000,000 sats. How many sats will there ever be? (21,000,000 x 100,000,000)",
        "b) Imagine {} bitcoin have been found so far. How many are still left to find?".format(SCARCE_MINED),
        "c) How many sats are in the bitcoin still left to find?",
    ]
    bw, bh = 250, 27  # room for 2,100,000,000,000,000 written by hand
    c.setFont("BodyB", 12)
    uw = max(c.stringWidth(u, "BodyB", 12) for u in SCARCE_UNITS) + 8
    qw = W - 2 * M - bw - uw - 12
    for qt, unit in zip(qs, SCARCE_UNITS):
        qh = para_height(qt, qw, "Body", 11, 13)
        rowh = max(qh, bh) + 3
        para(c, qt, M, y - (rowh - qh) / 2 + 1, qw, "Body", 11, 13)
        bx = W - M - uw - bw
        answer_box(c, bx, y - rowh / 2 - bh / 2, bw, bh)
        c.setFont("BodyB", 12)
        c.setFillColor(INK)
        c.drawString(bx + bw + 6, y - rowh / 2 - 4, unit)
        y -= rowh + 3
    y -= 4
    y = home_talk(c, "If you were stuck on a desert island, what would you use as money? Which boxes of the "
                     "Money Test would it tick?", y)
    end_page(c)


def answers_scarce():
    rows = []
    for name, _, ans, why in SCARCE_THINGS:
        rows.append(name + ": " + ", ".join(SCARCE_YN[a] for a in ans) + " (" + why + ")")
    return ("1) The boxes in order: hard to make more / lasts a long time / quick to send far / splits into small bits. "
            + "; ".join(rows) + ".  " + "Some boxes are tricky: if you can explain a different answer, that counts too. "
            "The reasons matter most!" + "  2) Any honest answer is good! If anyone can print more, they stop being special.  "
            + SCARCE_MATHS)


def check_scarce():
    import re
    # the money test: every row has 4 yes/no answers, and the facts the page teaches hold
    assert len(SCARCE_PROPS) == 4 and all(len(t[2]) == 4 and set(t[2]) <= {0, 1} for t in SCARCE_THINGS)
    ans = {t[1]: t[2] for t in SCARCE_THINGS}
    assert ans["bitcoin"] == (1, 1, 1, 1)                 # fixed supply, lasts, quick to send, 100,000,000 sats
    assert ans["apple"][1] == 0 and ans["sand"][0] == 0   # apples rot, sand is not scarce
    assert ans["gold"] == (1, 1, 0, 0)                     # scarce and lasts; hard to send far and to split
    assert ans["sticker"][0] == 0                          # anyone can print more
    assert [k for k, v in ans.items() if v[2]] == ["bitcoin"]  # only bitcoin is quick to send far away
    assert sum(1 for v in ans.values() if v == (1, 1, 1, 1)) == 1
    # the maths: parse each sum in the answer text and check it, in any language's number format
    num = lambda s: int(re.sub(r"[.,]", "", s))  # noqa: E731
    sums = re.findall(r"([\d.,]*\d) ([x-]) ([\d.,]*\d) = ([\d.,]*\d)", SCARCE_MATHS)
    assert len(sums) == 3, sums
    for a, op, b, r in sums:
        a, b, r = num(a), num(b), num(r)
        assert r == (a * b if op == "x" else a - b), (a, op, b, r)
    total, left, left_sats = (num(s[3]) for s in sums)
    assert total == 21_000_000 * 100_000_000 == 2_100_000_000_000_000
    assert num(SCARCE_MINED) == 19_500_000 and left == 21_000_000 - num(SCARCE_MINED) == 1_500_000
    assert left_sats == left * 100_000_000 == 150_000_000_000_000
    assert num(sums[1][0]) == 21_000_000 and num(sums[1][2]) == num(SCARCE_MINED)
