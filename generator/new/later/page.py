# ---------- Now or Later? (time preference: something now, or something better later)
LATER_EARN = 10            # sats Lightning Piggy earns from chores each week
LATER_SWEET = 10           # path A: a sweet costs this much
LATER_KITE = 40            # path B: the kite he really wants
LATER_WEEKS = 4            # stepping stones on path B
LATER_NUTS = (5, 6)        # squirrel: 5 nuts a day for 6 days
LATER_GOALS = [(5, 30), (20, 100)]  # worked rows: sats saved a week, goal


def later_totals():
    """Running total of path B after each week."""
    return [LATER_EARN * (w + 1) for w in range(LATER_WEEKS)]


def later_weeks(per, goal):
    """Weeks needed to reach goal saving per sats a week (rounded up)."""
    return -(-goal // per)


def later_lollipop(c, x, y, r):
    c.saveState()
    c.setLineWidth(2.2)
    c.setStrokeColor(INK)
    c.line(x, y - r, x, y - r * 2.4)
    c.setLineWidth(1.4)
    c.setFillColor(white)
    c.circle(x, y, r, stroke=1, fill=1)
    p = c.beginPath()
    for i in range(60):
        a = i * 0.32
        rr = r * 0.9 * i / 60
        px, py = x + rr * math.cos(a), y + rr * math.sin(a)
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()


def later_kite(c, x, y, h):
    """A kite (left white for colouring) centred at x, top at y."""
    w = h * 0.68
    c.saveState()
    c.setLineWidth(1.6)
    c.setStrokeColor(INK)
    c.setFillColor(white)
    p = c.beginPath()
    p.moveTo(x, y)
    p.lineTo(x + w / 2, y - h * 0.38)
    p.lineTo(x, y - h)
    p.lineTo(x - w / 2, y - h * 0.38)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.setLineWidth(1)
    c.line(x, y, x, y - h)
    c.line(x - w / 2, y - h * 0.38, x + w / 2, y - h * 0.38)
    # tail with bows
    c.setLineWidth(1.2)
    pts = [(x, y - h), (x + 9, y - h - 10), (x - 4, y - h - 20), (x + 8, y - h - 30)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        c.line(ax, ay, bx, by)
    for bx, by in pts[1:]:
        for s in (-1, 1):
            q = c.beginPath()
            q.moveTo(bx, by)
            q.lineTo(bx + s * 7, by + 4)
            q.lineTo(bx + s * 7, by - 4)
            q.close()
            c.drawPath(q, stroke=1, fill=1)
    c.restoreState()


def later_road(c, pts, width=16):
    c.saveState()
    c.setLineCap(1)
    c.setLineJoin(1)
    c.setStrokeColor(HexColor("#E9DDF7"))
    c.setLineWidth(width)
    p = c.beginPath()
    for i, (px, py) in enumerate(pts):
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    c.drawPath(p, stroke=1, fill=0)
    c.setStrokeColor(white)
    c.setLineWidth(1.6)
    c.setDash(5, 5)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()


def later_tick(c, x, y, r=6):
    c.setLineWidth(1.2)
    c.setStrokeColor(INK)
    c.setFillColor(white)
    c.circle(x, y, r, stroke=1, fill=1)


def page_later(c):
    y = header(c, "Now or Later?", level=1, kind="Saving",
               subtitle="Lightning Piggy earned 10 sats for chores. Spend them now, or save them for later?")
    y = section_title(c, "1. Two paths", y - 2)
    # ---- the path picture: piggy on the left, path A above, path B (stepping stones) below, kite on the right
    top = y + 2
    ph = 158
    bot = top - ph
    pcx = M + 50                      # piggy column centre
    mx0, mx1 = M + 112, W - M - 118   # middle column
    kx = W - M - 58                   # kite column centre
    a_top, a_h = top - 2, 58          # path A box
    st_w = (mx1 - mx0 - 3 * 8) / 4    # stepping stones
    st_h = 54
    st_y = bot + 4
    # roads first
    later_road(c, [(pcx + 30, bot + 84), (mx0 - 10, a_top - a_h / 2), (mx0 + 20, a_top - a_h / 2)])
    later_road(c, [(pcx + 30, bot + 70), (mx0 - 10, st_y + st_h / 2), (mx1 + 10, st_y + st_h / 2),
                   (kx, st_y + st_h / 2 + 30)])
    # piggy and his 10 sats
    hero_img(c, "piggy", M, bot + 26, 100, 104)
    coin(c, pcx - 18, bot + 12, 12, label=None, lw=1.2)
    c.setFont("BodyB", 12)
    c.setFillColor(INK)
    c.drawString(pcx - 1, bot + 8, "10 sats")
    c.setFont("BodyB", 10)
    c.setFillColor(GREY)
    c.drawCentredString(pcx, top - 10, "START")
    # path A
    label_box(c, mx0, a_top - a_h, mx1 - mx0, a_h, fill=LIGHTPINK, stroke=INK, r=12, lw=1.4)
    later_lollipop(c, mx0 + 24, a_top - 22, 12)
    c.setFont("Title", 13)
    c.setFillColor(PINK)
    c.drawString(mx0 + 48, a_top - 18, "Path A: Spend now")
    para(c, "He buys a sweet for 10 sats. Yum!", mx0 + 48, a_top - 22, mx1 - mx0 - 56, "Body", 11)
    c.setFont("BodyB", 11)
    c.setFillColor(INK)
    lt = "Sats left:"
    c.drawString(mx0 + 48, a_top - a_h + 9, lt)
    answer_box(c, mx0 + 54 + pdfmetrics.stringWidth(lt, "BodyB", 11), a_top - a_h + 4, 46, 19)
    # path B
    c.setFont("Title", 13)
    c.setFillColor(PURPLE)
    c.drawString(mx0 + 2, st_y + st_h + 20, "Path B: Save for later")
    fs = fit_size("He saves 10 sats every week.", "Body", 11, mx1 - mx0 - 4)
    c.setFont("Body", fs)
    c.setFillColor(INK)
    c.drawString(mx0 + 2, st_y + st_h + 6, "He saves 10 sats every week.")
    for i in range(LATER_WEEKS):
        sx = mx0 + i * (st_w + 8)
        label_box(c, sx, st_y, st_w, st_h, fill=LIGHTGOLD, stroke=INK, r=10, lw=1.4)
        c.setFont("BodyB", 10)
        c.setFillColor(PURPLE)
        wk = "Week" + " " + str(i + 1)
        c.drawCentredString(sx + st_w / 2, st_y + st_h - 14, wk)
        if i == 0:
            c.setFont("BodyB", 14)
            c.setFillColor(INK)
            c.drawCentredString(sx + st_w / 2, st_y + 19, str(later_totals()[0]))
        else:
            answer_box(c, sx + 8, st_y + 14, st_w - 16, 21)
        ss = "sats saved"
        c.setFont("Body", fit_size(ss, "Body", 9, st_w - 8))
        c.setFillColor(GREY)
        c.drawCentredString(sx + st_w / 2, st_y + 5, ss)
    # the kite
    later_kite(c, kx, top + 4, 64)
    c.setFont("BodyB", 11)
    c.setFillColor(INK)
    kt = "Kite: 40 sats"
    c.drawCentredString(kx, bot + 50, kt)
    iw = "In week"
    c.setFont("Body", fit_size(iw, "Body", 10, kx + 10 - (mx1 + 4)))
    c.drawRightString(kx + 10, bot + 22, iw)
    answer_box(c, kx + 14, bot + 15, 30, 22)
    c.setFont("Body", 9)
    c.setFillColor(GREY)
    c.drawCentredString(kx, bot + 3, "he can buy it!")
    y = bot - 8
    # ---- would you rather
    t2 = "2. Would you rather...?"
    y2 = section_title(c, t2, y)
    note = "There is no wrong answer! Tick one, then write why."
    nx = M + pdfmetrics.stringWidth(t2, "Title", 17) + 12
    c.setFont("Body", fit_size(note, "Body", 11, W - M - nx))
    c.setFillColor(GREY)
    c.drawString(nx, y - 16, note)
    y = y2
    wyr = [("1 sticker today", "3 stickers on Saturday"),
           ("Eat 1 sunflower seed now", "Plant it and grow a sunflower full of seeds"),
           ("1 biscuit now", "Bake a whole tray of biscuits together later")]
    gap = 10
    cw = (W - 2 * M - 2 * gap) / 3
    wfs = 10.5
    chh = max(sum(para_height(o, cw - 32, "Body", wfs) for o in ab) for ab in wyr) + 15 + 8 + 35
    for i, (a, b) in enumerate(wyr):
        cx = M + i * (cw + gap)
        label_box(c, cx, y - chh, cw, chh, fill=LIGHTPURPLE if i % 2 == 0 else LIGHTGOLD,
                  stroke=LIGHTPURPLE if i % 2 == 0 else LIGHTGOLD, r=12)
        yy = y - 8
        for j, opt in enumerate((a, b)):
            later_tick(c, cx + 14, yy - 7)
            yy = para(c, opt, cx + 26, yy, cw - 32, "Body", wfs)
            if j == 0:
                c.setFont("BodyB", 10)
                c.setFillColor(PURPLE)
                c.drawString(cx + 26, yy - 10, "or")
                yy -= 15
        c.setFont("BodyB", 10)
        c.setFillColor(INK)
        c.drawString(cx + 10, y - chh + 23, "Because...")
        c.setStrokeColor(INK)
        c.setLineWidth(0.8)
        c.line(cx + 10 + pdfmetrics.stringWidth("Because...", "BodyB", 10) + 4, y - chh + 22, cx + cw - 10,
               y - chh + 22)
        c.line(cx + 10, y - chh + 7, cx + cw - 10, y - chh + 7)
    y -= chh + 8
    # ---- the squirrel's story
    story = ("Every autumn, Lightning Squirrel finds lots of nuts. She eats some now, because she is hungry. "
             "She hides the rest in a hollow tree. When the snow comes, she has plenty to eat, and some to share!")
    tw = W - 2 * M - 104
    nq = "She hides 5 nuts a day for 6 days. How many nuts are in her tree?"
    sh = 30 + para_height(story, tw, "Body", 11) + para_height(nq, tw - 70, "BodyB", 11) + 10
    label_box(c, M, y - sh, W - 2 * M, sh, fill=LIGHTGOLD, stroke=INK, r=14, lw=1.4)
    c.setFont("Title", 15)
    c.setFillColor(PURPLE)
    c.drawString(M + 14, y - 22, "3. Lightning Squirrel's winter nuts")
    yy = para(c, story, M + 14, y - 28, tw, "Body", 11) - 2
    para(c, nq, M + 14, yy, tw - 70, "BodyB", 11)
    answer_box(c, M + 14 + tw - 56, y - sh + 10, 56, 24)
    hero_img(c, "squirrel", W - M - 88, y - sh + 6, 80, sh - 12, kind="line")
    y -= sh + 5
    # ---- savings goal table
    t4 = "4. My savings goal"
    y4 = section_title(c, t4, y)
    note = "Row c) is your own goal!"
    c.setFont("Body", 10)
    c.setFillColor(GREY)
    c.drawString(M + pdfmetrics.stringWidth(t4, "Title", 17) + 12, y - 16, note)
    y = y4 + 3
    pieces = ["If I save", "sats a week, I reach", "sats in", "weeks."]
    bws = [44, 56, 40]
    rows = [(str(p), str(g)) for p, g in LATER_GOALS] + [("", "")]
    fs = 12
    while fs > 8 and (sum(pdfmetrics.stringWidth(t, "Body", fs) for t in pieces) + sum(bws) + 6 * 7
                      + 26 > W - 2 * M):
        fs -= 0.5
    rh = 22
    for r, (per, goal) in enumerate(rows):
        ry = y - (r + 1) * rh
        if r == len(rows) - 1:
            label_box(c, M, ry, W - 2 * M, rh, fill=LIGHTPINK, stroke=LIGHTPINK, r=8)
        x = M + 6
        c.setFont("BodyB", fs)
        c.setFillColor(PURPLE)
        c.drawString(x, ry + 8, "abc"[r] + ")")
        x += 20
        for k, t in enumerate(pieces):
            c.setFont("Body", fs)
            c.setFillColor(INK)
            c.drawString(x, ry + 8, t)
            x += pdfmetrics.stringWidth(t, "Body", fs) + 6
            if k < 3:
                answer_box(c, x, ry + 2, bws[k], 20)
                val = (per, goal, "")[k]
                if val:
                    c.setFont("BodyB", 13)
                    c.setFillColor(INK)
                    c.drawCentredString(x + bws[k] / 2, ry + 8, val)
                x += bws[k] + 6
    y -= len(rows) * rh + 8
    tipt = "Patience is a superpower! But spending on things you need or love is fine too."
    y = tip(c, tipt, y, height=para_height(tipt, W - 2 * M - 70, "Body", 12) + 15) - 5
    yb = home_talk(c, "What is something worth waiting for? And what is worth having right now?", y)
    assert yb >= M + 14, yb  # never into the footer
    end_page(c)


def later_answer_values():
    t = later_totals()
    n, d = LATER_NUTS
    (p1, g1), (p2, g2) = LATER_GOALS
    return (LATER_EARN - LATER_SWEET, t[1], t[2], t[3], later_kite_week(), n, d, n * d,
            g1, p1, later_weeks(p1, g1), g2, p2, later_weeks(p2, g2))


def answers_later():
    return ("1) Path A: {} sats left. Path B: week 2 = {}, week 3 = {}, week 4 = {} sats, so he can buy the "
            "kite in week {}. Both paths are fine: it's your choice!  2) Any answer is right if you say why.  "
            "3) {} x {} = {} nuts  4) a) {} / {} = {} weeks  b) {} / {} = {} weeks").format(*later_answer_values())


def later_kite_week():
    return next(w + 1 for w, s in enumerate(later_totals()) if s >= LATER_KITE)


def check_later():
    t = later_totals()
    assert t == [10, 20, 30, 40], t
    assert LATER_EARN - LATER_SWEET == 0
    # the kite is reached exactly at the last stepping stone, and not before
    assert later_kite_week() == LATER_WEEKS == 4
    assert sum(1 for s in t if s >= LATER_KITE) == 1
    assert LATER_NUTS[0] * LATER_NUTS[1] == 30
    for per, goal in LATER_GOALS:
        w = later_weeks(per, goal)
        # exactly reached (whole weeks, so a 6-year-old can count up) and w is the smallest such number
        assert w * per == goal and (w - 1) * per < goal, (per, goal, w)
    assert [later_weeks(p, g) for p, g in LATER_GOALS] == [6, 5]
    assert later_weeks(15, 40) == 3 and later_weeks(40, 40) == 1  # rounding up, as in the online calculator
    assert later_answer_values() == (0, 20, 30, 40, 4, 5, 6, 30, 30, 5, 6, 100, 20, 5)
    assert answers_later().count("{") == 0
