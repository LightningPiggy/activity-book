# ---------- spot the scam (Craig's tricky messages)
SCAM_RULES = [
    "Never share your seed words or private key!",
    "Too good to be true? It's a trick!",
    "Hurry, hurry? Slow down, it's a trick!",
    "No photos, address or school for strangers!",
    "Not sure? Don't click, ask a grown-up!",
]
# (sender nym, little note under the nym or "", message, is it a scam?, rule it breaks (1-5) or 0 if safe)
SCAM_MSGS = [
    ("PiggyAlert", "",
     "HURRY! Your piggy is LOCKED! Pay 500 sats in 5 minutes or lose ALL your sats!", True, 3),
    ("Mum", "",
     "Well done for tidying your room! I sent you 100 sats, just like we agreed.",
     False, 0),
    ("Lightning Support", "",
     "Lightning Piggy help team here! Please type your 12 seed words so we can check your wallet.",
     True, 1),
    ("WowVideos", "someone you don't know",
     "Haha, is this YOU in this video?? Tap here to see: piggy-vid.xyz/w0w", True, 5),
    ("SpaceCat7", "your best friend's nym",
     "Good game today! Your rocket was awesome. Shall we play again on Saturday?", False, 0),
    ("GameKing", "",
     "Send me 1,000 sats and I'll send you 2,000 back! I do it for everyone!", True, 2),
    ("Grandpa", "",
     "See you on Sunday! I'll scan your piggy's QR code and send your birthday sats, like I promised.", False, 0),
    ("NewPal88", "someone you have never met",
     "Hi! I'm new here. Which school do you go to? Send me a photo of you, please!", True, 4),
]
SCAM_RED = HexColor("#E53935")


def scam_stop_sign(c, cx, cy, r):
    """A red octagon STOP sign with THINK and ASK steps under it."""
    p = c.beginPath()
    for i in range(8):
        a = math.pi / 8 + i * math.pi / 4
        (p.moveTo if i == 0 else p.lineTo)(cx + r * math.cos(a), cy + r * math.sin(a))
    p.close()
    c.saveState()
    c.setLineJoin(1)
    c.setStrokeColor(INK)
    c.setLineWidth(1.6)
    c.setFillColor(SCAM_RED)
    c.drawPath(p, stroke=1, fill=1)
    c.setStrokeColor(white)
    c.setLineWidth(1.4)
    q = c.beginPath()
    for i in range(8):
        a = math.pi / 8 + i * math.pi / 4
        (q.moveTo if i == 0 else q.lineTo)(cx + r * 0.86 * math.cos(a), cy + r * 0.86 * math.sin(a))
    q.close()
    c.drawPath(q, stroke=1, fill=0)
    t = "STOP"
    fs = fit_size(t, "Title", r * 0.62, r * 1.5)
    c.setFillColor(white)
    c.setFont("Title", fs)
    c.drawCentredString(cx, cy - fs * 0.36, t)
    c.restoreState()
    # the two steps after STOP
    for k, (word, col) in enumerate([("THINK", ORANGE), ("ASK", GREEN)]):
        by = cy - r - 8 - (k + 1) * 26
        pw = 2 * r + 20
        label_box(c, cx - pw / 2, by, pw, 22, fill=col, stroke=INK, r=8, lw=1.3)
        fs = fit_size(word, "Title", 14, pw - 10)
        c.setFillColor(white)
        c.setFont("Title", fs)
        c.drawCentredString(cx, by + 11 - fs * 0.36, word)
    return cy - r - 8 - 2 * 26


def scam_bubble(c, n, msg, x, ytop, w, h, left_col, fs):
    sender, note, text, _, _ = msg
    fill = LIGHTPURPLE if left_col else LIGHTGOLD
    # chat bubble with a little tail
    c.saveState()
    c.setLineWidth(1.4)
    c.setStrokeColor(INK)
    c.setFillColor(fill)
    p = c.beginPath()
    tx = x + 34
    p.moveTo(tx, ytop - h + 1)
    p.lineTo(tx - 12, ytop - h - 9)
    p.lineTo(tx + 12, ytop - h + 1)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.roundRect(x, ytop - h, w, h, 12, stroke=1, fill=1)
    c.setStrokeColor(fill)
    c.setLineWidth(2.2)
    c.line(tx - 9, ytop - h + 0.4, tx + 10, ytop - h + 0.4)
    c.restoreState()
    # number, avatar with the first letter, nym and a little note
    num_circle(c, x + 2, ytop - 2, 10, str(n), fill=GOLD)
    ax, ay = x + 28, ytop - 16
    c.setFillColor(white)
    c.setStrokeColor(INK)
    c.setLineWidth(1.2)
    c.circle(ax, ay, 9, stroke=1, fill=1)
    c.setFillColor(PURPLE)
    c.setFont("BodyB", 10)
    c.drawCentredString(ax, ay - 3.5, sender[0].upper())
    c.setFillColor(INK)
    c.setFont("BodyB", 12)
    c.drawString(x + 43, ay - 4, sender)
    if note:
        nx = x + 43 + pdfmetrics.stringWidth(sender, "BodyB", 12) + 6
        nfs = fit_size("(" + note + ")", "Body", 9, x + w - 8 - nx)
        c.setFont("Body", nfs)
        c.setFillColor(GREY)
        c.drawString(nx, ay - 3.5, "(" + note + ")")
    para(c, text, x + 12, ytop - 27, w - 22, "Body", fs)
    # answer row: Safe / Scam tick boxes and the rule number
    ry = ytop - h + 8
    bx = x + 12
    for word in ("Safe", "Scam"):
        label_box(c, bx, ry, 14, 14, fill=white, r=3, lw=1.2)
        c.setFillColor(INK)
        c.setFont("BodyB", 10.5)
        c.drawString(bx + 19, ry + 3, word)
        bx += 19 + pdfmetrics.stringWidth(word, "BodyB", 10.5) + 14
    lab = "Rule:"
    c.setFont("BodyB", 10.5)
    c.setFillColor(INK)
    c.drawRightString(x + w - 42, ry + 3, lab)
    label_box(c, x + w - 36, ry - 3, 26, 20, fill=white, r=5, lw=1.2)


def page_scam(c):
    y = header(c, "Spot the Scam!", level=1, kind="Staying safe")
    y = para(c, "Craig the trickster rat hides behind fake nyms. Some messages below are his tricks, and some "
                "are from real family and friends. Tick Safe or Scam. For a scam, write the number of the rule "
                "it breaks.", M, y, W - 2 * M, "Body", 12.5) - 6
    # the five rules + the stop sign
    sign_w = 104
    bw = W - 2 * M - sign_w - 84
    tw = bw - 46
    bh = 32 + 5 * 16 + 4
    label_box(c, M, y - bh, bw, bh, fill=LIGHTPINK, stroke=PINK, r=14, lw=1.6)
    c.setFont("Title", 16)
    c.setFillColor(PINK)
    c.drawString(M + 14, y - 22, "5 Safety Rules")
    for i, rule in enumerate(SCAM_RULES):
        ry = y - 31 - i * 16
        num_circle(c, M + 24, ry - 7, 8, None, fill=white)
        c.setFont("BodyB", 9.5)
        c.setFillColor(INK)
        c.drawCentredString(M + 24, ry - 10.5, str(i + 1))
        c.setFont("BodyB", fit_size(rule, "BodyB", 12, tw))
        c.drawString(M + 38, ry - 11, rule)
    hero_img(c, "craig", M + bw + 4, y - bh + 2, 76, bh - 4)
    scam_stop_sign(c, W - M - sign_w / 2, y - 29, 29)
    y -= bh + 12
    # 8 chat bubbles in 2 columns
    gap = 14
    colw = (W - 2 * M - gap) / 2
    tip_text = ("Nobody real ever needs your seed words or private key: not a friend, not a helper, not a game, "
                "not a \"support team\". If a message asks for them, it is always a trick!")
    talk = "Which grown-ups can you always ask when a message feels strange?"
    tip_h = para_height(tip_text, W - 2 * M - 70, "Body", 12) + 18
    talk_h = para_height(talk, W - 2 * M - 58, "Body", 11.5) + 26
    room = y - (M + 16) - tip_h - 10 - talk_h - 6
    for fs in (10.5, 10, 9.5, 9):
        heights = [max(para_height(m[2], colw - 22, "Body", fs) for m in SCAM_MSGS[2 * r:2 * r + 2]) + 51
                   for r in range(4)]
        if sum(heights) + 4 * 13 <= room:
            break
    extra = max(0, min(14, (room - sum(heights) - 4 * 13) / 4))
    for r in range(4):
        h = heights[r] + extra
        for k in range(2):
            i = 2 * r + k
            scam_bubble(c, i + 1, SCAM_MSGS[i], M + k * (colw + gap), y - 4, colw, h, k == 0, fs)
        y -= h + 13
    y = tip(c, tip_text, y + 2, fill=LIGHTPURPLE, icon="satoshi") - 10
    home_talk(c, talk, y)
    end_page(c)


def answers_scam():
    parts = []
    for i, (_, _, _, bad, rule) in enumerate(SCAM_MSGS):
        parts.append(str(i + 1) + ") " + ("Scam (rule {})".format(rule) if bad else "Safe"))
    return (", ".join(parts) + ". " +
            "All five scams were Craig in disguise! The safe messages come from people you know, don't rush "
            "you and never ask for anything secret. Your piggy's QR code only lets people pay you.")


def check_scam():
    import re
    assert len(SCAM_RULES) == 5
    assert len(SCAM_MSGS) == 8
    scams = [m for m in SCAM_MSGS if m[3]]
    safe = [m for m in SCAM_MSGS if not m[3]]
    assert len(scams) == 5 and len(safe) == 3  # 5 scams, 3 safe messages
    # every scam breaks exactly one rule, and each rule is used exactly once, so every answer is unique
    assert sorted(m[4] for m in scams) == [1, 2, 3, 4, 5]
    assert all(m[4] == 0 for m in safe)
    # the rules are not printed in the same order as the messages
    assert [m[4] for m in scams] != [1, 2, 3, 4, 5]
    senders = [m[0] for m in SCAM_MSGS]
    assert len(set(senders)) == 8  # every sender is different
    digits = lambda s: re.sub(r"(?<=\d)[.,](?=\d{3})", "", s)  # 1,000 / 1.000 -> 1000
    by_rule = {m[4]: m for m in scams}
    # rule 2 (too good to be true): you get back more than you send
    nums = [int(x) for x in re.findall(r"\d+", digits(by_rule[2][2]))]
    assert len(nums) == 2 and nums[1] == 2 * nums[0], nums
    # rule 3 (hurry): a short countdown is in the message
    assert re.search(r"\d", by_rule[3][2])
    # rule 5 (strange link): the message holds a link; no other message does
    link = re.compile(r"\w+\.xyz/")
    assert link.search(by_rule[5][2]) and sum(bool(link.search(m[2])) for m in SCAM_MSGS) == 1
    # the "too good" numbers: only the rule-2 message promises more back
    for m in SCAM_MSGS:
        if m[4] != 2:
            n = [int(x) for x in re.findall(r"\d+", digits(m[2]))]
            assert not (len(n) == 2 and n[1] > n[0]), m
    # the answer text lists every message
    a = answers_scam()
    for i in range(8):
        assert (str(i + 1) + ") ") in a
