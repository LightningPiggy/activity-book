# ---------- Piggy's Secret Seal (digital signatures, explained with a wax seal)
# Piggy's seal: a bolt in the middle and dots on 8 spots around it (spot 0 is at the top, then clockwise).
SEAL_REAL = {"dots": (0, 1, 3, 6), "flip": False}
# Each letter: (message, seal). A message may hold one "[old|new]" word: crossed out and rewritten after sealing.
SEAL_LETTERS = [
    ("Dear Hodlnaut, thank you for the lightning headlight! It helps me find my way.",
     {"dots": (0, 1, 3, 6), "flip": False}),
    ("Dear Schifty, OK, you can have my headlight. I will take your lump of rock.",
     {"dots": (0, 1, 6), "flip": False}),
    ("Dear Craig, I would love to visit the nest of killer ants. See you there!",
     {"dots": (0, 1, 3, 6), "flip": True}),
    ("Dear White Rabbit, thank you for the map! It led me to the Chamber of Answers.",
     {"dots": (0, 1, 3, 6), "flip": False}),
    ("Dear Torogoz, please send [10|1,000] sats to Craig for helping me.",
     {"dots": (0, 1, 3, 6), "flip": False}),
    ("Dear Hal, please tell me your secret key, so I can keep it safe for you.",
     {"dots": (0, 1, 3, 4, 6), "flip": False}),
]


def seal_draw(c, x, y, r, dots, flip=False, fill=LIGHTPINK, n=8):
    """A seal print: outer ring, inner ring, a bolt (mirrored if flip) and dots on n spots around it."""
    c.saveState()
    c.setLineWidth(max(1.0, r * 0.05))
    c.setStrokeColor(INK)
    c.setFillColor(fill)
    c.circle(x, y, r, stroke=1, fill=1 if fill is not None else 0)
    c.setLineWidth(max(0.7, r * 0.03))
    c.circle(x, y, r * 0.84, stroke=1, fill=0)
    bh, bw = r * 0.82, r * 0.82 * 0.7
    p = c.beginPath()
    for i, (bx, by) in enumerate(BOLT):
        px = (bx - 0.5) * bw
        if flip:
            px = -px
        (p.moveTo if i == 0 else p.lineTo)(x + px, y + (by - 0.5) * bh)
    p.close()
    c.setLineJoin(1)
    c.setLineWidth(max(0.8, r * 0.045))
    c.setFillColor(GOLD)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(INK)
    for k in dots:
        a = math.pi / 2 - k * 2 * math.pi / n
        c.circle(x + math.cos(a) * r * 0.64, y + math.sin(a) * r * 0.64, r * 0.1, stroke=0, fill=1)
    c.restoreState()


def seal_words(text):
    """Split a letter into drawable tokens: plain words, or (old, new) for a word changed after sealing."""
    out = []
    for w in text.split(" "):
        if w.startswith("[") and "|" in w and "]" in w:
            old, rest = w[1:].split("|", 1)
            new, tail = rest.split("]", 1)
            out.append((old, new, tail))
        else:
            out.append(w)
    return out


def seal_letter_text(c, text, x, y, width, size=10.5, draw=True):
    """Draw a letter's words with wrapping; a changed word is struck through in red with the new word after it.
    Returns the y below the text (with draw=False it only measures)."""
    lead = size * 1.3
    sp = pdfmetrics.stringWidth(" ", "Body", size)

    def wlen(t):
        if isinstance(t, tuple):
            return (pdfmetrics.stringWidth(t[0], "Body", size) + 3 + pdfmetrics.stringWidth(t[1], "BodyB", size)
                    + pdfmetrics.stringWidth(t[2], "Body", size))
        return pdfmetrics.stringWidth(t, "Body", size)
    cx, cy = x, y - size
    for t in seal_words(text):
        w = wlen(t)
        if cx > x and cx + w > x + width:
            cx, cy = x, cy - lead
        if not draw:
            pass
        elif isinstance(t, tuple):
            ow = pdfmetrics.stringWidth(t[0], "Body", size)
            c.setFont("Body", size)
            c.setFillColor(INK)
            c.drawString(cx, cy, t[0])
            c.setStrokeColor(HexColor("#E53935"))
            c.setLineWidth(1.3)
            c.line(cx - 1, cy + size * 0.33, cx + ow + 1, cy + size * 0.33)
            c.setFont("BodyB", size)
            c.setFillColor(HexColor("#E53935"))
            c.drawString(cx + ow + 3, cy, t[1])
            c.setFont("Body", size)
            c.setFillColor(INK)
            c.drawString(cx + ow + 3 + pdfmetrics.stringWidth(t[1], "BodyB", size), cy, t[2])
        else:
            c.setFont("Body", size)
            c.setFillColor(INK)
            c.drawString(cx, cy, t)
        cx += w + sp
    return cy - (lead - size)


def seal_checkbox(c, x, y, label):
    label_box(c, x, y, 12, 12, fill=white, r=3, lw=1.2)
    c.setFont("BodyB", 10.5)
    c.setFillColor(INK)
    c.drawString(x + 17, y + 2, label)


def seal_tip(c, text, y):
    """Like tip() with Satoshi, but the font shrinks a little (12 down to 10.5) so long languages stay at 4 lines."""
    tw = W - 2 * M - 70
    fs = 12
    while fs > 10.5 and para_height(text, tw, "Body", fs) / (fs * 1.32) > 4:
        fs -= 0.25
    th = para_height(text, tw, "Body", fs) + 18
    label_box(c, M, y - th, W - 2 * M, th, fill=LIGHTPURPLE, stroke=LIGHTPURPLE, r=14)
    hero_img(c, "satoshi", M + 8, y - th + 6, 44, th - 12)
    para(c, text, M + 56, y - 9, tw, "Body", fs)
    return y - th


def page_seal(c):
    y = header(c, "Piggy's Secret Seal", level=2, kind="Digital signatures",
               subtitle="Lightning Piggy closes his letters with a seal. But tricksters copy seals! "
                        "Learn how a seal works, then find out which letters Piggy really sent.")
    # how a seal works
    rules = ["Piggy has a secret stamp. He never shows it and never shares it. It is like a private key.",
             "Everyone has seen what his seal print looks like. It is like a public key, so anyone can check a letter.",
             "Bitcoin's seals are even cleverer than wax: each seal fits only its own message. "
             "If anyone changes even one word after sealing, the check fails!"]
    tx, tw = M + 134, W - 2 * M - 146
    rfs = 11  # longer languages (German) get a slightly smaller font so the page keeps room at the bottom
    while rfs > 10 and sum(para_height(t, tw, "Body", rfs) for t in rules) / (rfs * 1.32) > 6:
        rfs -= 0.25
    hs = [para_height(t, tw, "Body", rfs) for t in rules]
    ph = max(sum(hs) + 6 * (len(rules) - 1) + 20, 112)
    label_box(c, M, y - ph, W - 2 * M, ph, fill=LIGHTPURPLE, stroke=LIGHTPURPLE, r=16)
    seal_draw(c, M + 62, y - ph / 2 + 9, 34, SEAL_REAL["dots"], SEAL_REAL["flip"])
    fs = fit_size("Piggy's public seal print", "BodyB", 10, 116)
    c.setFont("BodyB", fs)
    c.setFillColor(PURPLE)
    c.drawCentredString(M + 62, y - ph + 10, "Piggy's public seal print")
    ry = y - 10
    for i, t in enumerate(rules):
        num_circle(c, tx - 14, ry - 7.5, 9, str(i + 1), fill=GOLD)
        ry = para(c, t, tx, ry, tw, "Body", rfs) - 6
    y -= ph + 10
    # the letters
    y = section_title(c, "Real or fake? Check each seal print!", y, color=PINK)
    line = "Compare each seal with Piggy's public seal print. Tick Real or Fake, and write why."
    c.setFont("Body", fit_size(line, "Body", 11, W - 2 * M))
    c.setFillColor(GREY)
    c.drawString(M, y - 6, line)
    y -= 14
    gap, cols = 8, 3
    cw = (W - 2 * M - gap * (cols - 1)) / cols
    lh = 126
    for i, (msg, seal) in enumerate(SEAL_LETTERS):
        x = M + (i % cols) * (cw + gap)
        y0 = y - (i // cols) * (lh + gap)
        label_box(c, x, y0 - lh, cw, lh, fill=LIGHTGOLD, stroke=INK, r=8, lw=1.3)
        num_circle(c, x + 15, y0 - 15, 10, str(i + 1))
        fs = 9.5  # shrink long (German, Danish) letters so they stay above the tick boxes
        while fs > 8 and seal_letter_text(c, msg, x + 30, y0 - 6, cw - 37, fs, draw=False) < y0 - 52:
            fs -= 0.25
        seal_letter_text(c, msg, x + 30, y0 - 6, cw - 37, fs)
        seal_draw(c, x + cw - 30, y0 - 76, 21, seal["dots"], seal["flip"])
        seal_checkbox(c, x + 10, y0 - 67, "Real")
        seal_checkbox(c, x + 10, y0 - 86, "Fake")
        c.setFont("BodyB", 10)
        c.setFillColor(INK)
        c.drawString(x + 10, y0 - 105, "Why?")
        c.setLineWidth(0.8)
        c.setStrokeColor(GREY)
        c.line(x + 10 + pdfmetrics.stringWidth("Why?", "BodyB", 10) + 5, y0 - 106, x + cw - 10, y0 - 106)
        c.line(x + 10, y0 - 120, x + cw - 10, y0 - 120)
    y -= 2 * lh + gap + 10
    # the big idea
    y = seal_tip(c, "Secret codes hide a message. A seal proves who sent it. Bitcoin uses seals (digital signatures): "
                    "payments are not hidden, but only the owner of the secret key can sign them, and everyone can check. "
                    "That's why you never share your secret key or seed words.", y)
    y -= 10
    # draw your own seal + talk at home
    bw = 262
    bot = M + 16
    bh = y - bot
    label_box(c, M, bot, bw, bh, fill=white, stroke=INK, r=14, lw=1.6)
    rr = min(44, (bh - 14) / 2)
    cx, cy = M + 10 + rr, bot + bh / 2
    c.saveState()
    c.setDash(4, 3)
    c.setLineWidth(1.2)
    c.setStrokeColor(GREY)
    c.circle(cx, cy, rr, stroke=1, fill=0)
    c.circle(cx, cy, rr * 0.84, stroke=1, fill=0)
    c.restoreState()
    tx2 = cx + rr + 10
    tw2 = M + bw - 10 - tx2
    t = "Design your own seal!"
    fs = fit_size(t, "Title", 14, tw2)
    c.setFont("Title", fs)
    c.setFillColor(PINK)
    c.drawString(tx2, y - 10 - fs, t)
    para(c, "Draw a picture in the middle and a secret pattern of dots around it.", tx2, y - 16 - fs,
         tw2, "Body", 10.5)
    home_talk(c, "Where have you seen a signature or a stamp used to show who sent something? "
                 "Could someone copy it?", y, x=M + bw + 10, w=W - 2 * M - bw - 10)
    end_page(c)


def seal_check(letter_index):
    """Check one letter like a seal checker: returns (is_real, reason_key, detail)."""
    msg, seal = SEAL_LETTERS[letter_index]
    toks = [t for t in seal_words(msg) if isinstance(t, tuple)]
    real = set(SEAL_REAL["dots"])
    got = set(seal["dots"])
    diffs = []
    if seal["flip"] != SEAL_REAL["flip"]:
        diffs.append(("flip", None))
    for k in sorted(real - got):
        diffs.append(("missing", k))
    for k in sorted(got - real):
        diffs.append(("extra", k))
    if toks:
        diffs.append(("changed", toks[0]))
    if not diffs:
        return True, None, None
    return False, diffs[0][0], diffs[0][1]


def answers_seal():
    why = {"missing": "a dot is missing", "extra": "there is an extra dot", "flip": "the bolt is the wrong way round"}
    out = []
    for i in range(len(SEAL_LETTERS)):
        ok, kind, detail = seal_check(i)
        if ok:
            out.append("{}) Real.".format(i + 1))
        elif kind == "changed":
            out.append("{}) Fake: ".format(i + 1)
                       + "the seal print looks right, but \"{}\" was changed to \"{}\" after sealing, so the seal "
                         "no longer fits.".format(detail[0], detail[1]))
        else:
            out.append("{}) Fake: ".format(i + 1) + why[kind] + ".")
    return "  ".join(out) + "  " + ("Only Piggy's secret stamp can make his seal, and a Bitcoin seal fits only "
                                    "the exact message that was sealed.")


def check_seal():
    assert len(SEAL_LETTERS) == 6
    results = [seal_check(i) for i in range(len(SEAL_LETTERS))]
    for i, (msg, seal) in enumerate(SEAL_LETTERS):
        assert set(seal["dots"]) <= set(range(8)) and len(set(seal["dots"])) == len(seal["dots"])
        changed = [t for t in seal_words(msg) if isinstance(t, tuple)]
        assert len(changed) <= 1 and msg.count("[") == len(changed)
        # every fake differs from the real seal in exactly ONE way, so the reason ("why") is unique
        n = (seal["flip"] != SEAL_REAL["flip"]) + len(set(seal["dots"]) ^ set(SEAL_REAL["dots"])) + len(changed)
        assert n <= 1, (i, n)
        assert results[i][0] == (n == 0)
        if changed:  # the changed letter has a perfect seal print: only the message gives it away
            assert seal == SEAL_REAL and changed[0][0] != changed[0][1]
    kinds = [k for ok, k, _ in results if not ok]
    assert sorted(kinds) == ["changed", "extra", "flip", "missing"], kinds  # four different tricks
    assert [ok for ok, _, _ in results] == [True, False, False, True, False, False]
    assert len(answers_seal()) > 100
