"""Build the Lightning Piggy Colour, Puzzle & Learn Book (A4 PDF)."""
import os
import sys
import random
import math

import numpy as np
import cv2
from PIL import Image, ImageOps

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, black, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit, ImageReader
from reportlab import rl_config

# Pictures and fonts go into the PDF as binary streams, not ASCII85 text, which is a quarter bigger.
rl_config.useA85 = 0

# Pictures go into the PDF by their pixels, not their file names: given a file name, ReportLab names the
# picture after a hash of its full path on this computer, and that name would sit in every PDF.
# (check_answers.py checks it.)
if not getattr(canvas.Canvas.drawImage, "by_pixels", False):
    _draw_image = canvas.Canvas.drawImage

    def _draw_image_by_pixels(self, image, *args, **kw):
        if isinstance(image, (str, os.PathLike)):
            image = ImageReader(os.fspath(image))
        return _draw_image(self, image, *args, **kw)

    _draw_image_by_pixels.by_pixels = True
    canvas.Canvas.drawImage = _draw_image_by_pixels

sys.path.insert(0, os.path.dirname(__file__))
import lineart as LA
import puzzles as PZ

SCR = os.path.dirname(os.path.abspath(__file__))  # the generator folder
CACHE = os.path.join(SCR, "cache")
os.makedirs(CACHE, exist_ok=True)
REPO = os.path.join(SCR, "repos")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(SCR), "Lightning Piggy - Colour, Puzzle & Learn Book.pdf")

W, H = A4
M = 36

PINK = HexColor("#FF2D95")
PURPLE = HexColor("#9B40FF")
GOLD = HexColor("#FFD700")
ORANGE = HexColor("#FF9F1C")
BLUE = HexColor("#2EA8FF")
GREEN = HexColor("#4CAF50")
INK = HexColor("#1E1630")
GREY = HexColor("#6B6478")
LIGHTPINK = HexColor("#FFE6F3")
LIGHTPURPLE = HexColor("#F1E6FF")
LIGHTGOLD = HexColor("#FFF6CC")
FAINT = HexColor("#D9D3E3")

pdfmetrics.registerFont(TTFont("Title", os.path.join(SCR, "fonts", "LuckiestGuy-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Body", os.path.join(SCR, "fonts", "Andika-Regular.ttf")))
pdfmetrics.registerFont(TTFont("BodyB", os.path.join(SCR, "fonts", "Andika-Bold.ttf")))

# ------------------------------------------------------------------ heroes
WEBC = os.path.join(REPO, "website/public/images/characters/")
HX = os.path.join(REPO, "LightningPiggyApp/com.lightningpiggy.displaywallet/res/drawable-xhdpi/")
HEROES = {
    "piggy": ("Lightning Piggy", os.path.join(REPO, "website/public/images/mascot.png")),
    "hodlnaut": ("Hodlnaut", WEBC + "lightning-hodlnaut-384.webp"),
    "schifty": ("Schifty", WEBC + "lightning-schifty-384.webp"),
    "craig": ("Craig", WEBC + "lightning-craig-384.webp"),
    "rabbit": ("The White Rabbit", WEBC + "lightning-white-rabbit-384.webp"),
    "satoshi": ("Satoshi", WEBC + "lightning-satoshi-384.webp"),
    "hal": ("Hal", WEBC + "lightning-hal-384.webp"),
    "torogoz": ("Torogoz", WEBC + "lightning-torogoz-384.webp"),
    "chicken": ("Lightning Chicken", HX + "hero_chicken.png"),
    "dino": ("Lightning Dino", HX + "hero_dino.png"),
    "dog": ("Lightning Dog", HX + "hero_dog.png"),
    "badger": ("Lightning Honey Badger", HX + "hero_honey_badger.png"),
    "lion": ("Lightning Lion", HX + "hero_lion.png"),
    "llama": ("Lightning Llama", HX + "hero_llama.png"),
    "penguin": ("Lightning Penguin", HX + "hero_lightningpenguin.png"),
    "squirrel": ("Lightning Squirrel", HX + "hero_squirrel.png"),
    "kiki": ("Kiki", HX + "hero_kiki.png"),
    "rufus": ("Rufus", HX + "hero_rufus.png"),
    "toby": ("Toby", HX + "hero_toby.png"),
    "ubel": ("Ubel Owl", HX + "hero_ubel_owl.png"),
    "mcpiggy": ("McPiggy", HX + "hero_mcpiggy.png"),
    "love": ("Lightning Piggy Love", HX + "hero_lightningpiggy_love.png"),
}
_assets = {}


def hero(key):
    """Paths to colour / line / silhouette / mirrored-colour PNGs for a hero (cached)."""
    if key in _assets:
        return _assets[key]
    name, src = HEROES[key]
    p = {k: os.path.join(CACHE, f"{key}_{k}.png") for k in ("colour", "line", "sil", "shadow", "mirror")}
    if not all(os.path.exists(v) for v in p.values()):
        col = LA.colour_version(src, 560)
        col.save(p["colour"])
        ImageOps.mirror(col).save(p["mirror"])
        line, sil = LA.line_art(src, 1800)
        line.save(p["line"])
        sil.save(p["sil"])
        a = np.array(sil.resize(col.size, Image.LANCZOS))
        sh = np.zeros((a.shape[0], a.shape[1], 4), np.uint8)
        sh[..., 0], sh[..., 1], sh[..., 2] = 0x3A, 0x2D, 0x4F
        sh[..., 3] = a
        Image.fromarray(sh, "RGBA").save(p["shadow"])
    im = Image.open(p["colour"])
    p["aspect"] = im.width / im.height
    p["name"] = name
    _assets[key] = p
    return p


# ------------------------------------------------------------------ drawing helpers
def fit_rect(aspect, x, y, w, h):
    if w / h > aspect:
        nw, nh = h * aspect, h
    else:
        nw, nh = w, w / aspect
    return x + (w - nw) / 2, y + (h - nh) / 2, nw, nh


def img(c, path, x, y, w, h, aspect=None):
    if aspect is None:
        im = Image.open(path)
        aspect = im.width / im.height
    r = fit_rect(aspect, x, y, w, h)
    c.drawImage(path, *r, mask="auto")
    return r


def hero_img(c, key, x, y, w, h, kind="colour"):
    a = hero(key)
    return img(c, a[kind], x, y, w, h, a["aspect"] if kind != "line" else None)


def gradient_rrect(c, x, y, w, h, r, c1=PINK, c2=PURPLE, horizontal=True):
    c.saveState()
    p = c.beginPath()
    p.roundRect(x, y, w, h, r)
    c.clipPath(p, stroke=0, fill=0)
    if horizontal:
        c.linearGradient(x, y, x + w, y, (c1, c2), extend=True)
    else:
        c.linearGradient(x, y + h, x, y, (c1, c2), extend=True)
    c.restoreState()


BOLT = [(0.62, 1.0), (0.12, 0.42), (0.46, 0.42), (0.32, 0.0), (0.9, 0.6), (0.55, 0.6), (0.78, 1.0)]


def bolt(c, x, y, h, fill=GOLD, stroke=INK, lw=1.6):
    w = h * 0.7
    p = c.beginPath()
    for i, (bx, by) in enumerate(BOLT):
        px, py = x + bx * w - w / 2, y + by * h - h / 2
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    p.close()
    c.saveState()
    c.setLineJoin(1)
    c.setLineWidth(lw)
    c.setStrokeColor(stroke)
    if fill is not None:
        c.setFillColor(fill)
    c.drawPath(p, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    c.restoreState()


def coin(c, x, y, r, fill=GOLD, stroke=INK, label="sats", lw=1.6):
    c.saveState()
    c.setLineWidth(lw)
    c.setStrokeColor(stroke)
    if fill is not None:
        c.setFillColor(fill)
    c.circle(x, y, r, stroke=1, fill=1 if fill is not None else 0)
    c.circle(x, y, r * 0.78, stroke=1, fill=0)
    if label and r >= 9:
        c.setFillColor(stroke)
        fs = r * 0.55
        c.setFont("BodyB", fs)
        c.drawCentredString(x, y - fs * 0.35, label)
    c.restoreState()


def star(c, x, y, r, fill=GOLD, stroke=INK, lw=1.5, points=5):
    p = c.beginPath()
    for i in range(points * 2):
        ang = math.pi / 2 + i * math.pi / points
        rr = r if i % 2 == 0 else r * 0.45
        px, py = x + rr * math.cos(ang), y + rr * math.sin(ang)
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    p.close()
    c.saveState()
    c.setLineJoin(1)
    c.setLineWidth(lw)
    c.setStrokeColor(stroke)
    if fill is not None:
        c.setFillColor(fill)
    c.drawPath(p, stroke=1, fill=1 if fill is not None else 0)
    c.restoreState()


def key_icon(c, x, y, s, fill=HexColor("#C0C7D6"), stroke=INK):
    c.saveState()
    c.setLineWidth(1.5)
    c.setStrokeColor(stroke)
    c.setFillColor(fill)
    c.translate(x, y)
    c.rotate(-35)
    c.circle(-s * 0.45, 0, s * 0.32, stroke=1, fill=1)
    c.setFillColor(white)
    c.circle(-s * 0.45, 0, s * 0.12, stroke=1, fill=1)
    c.setFillColor(fill)
    c.rect(-s * 0.15, -s * 0.08, s * 0.75, s * 0.16, stroke=1, fill=1)
    c.rect(s * 0.38, -s * 0.3, s * 0.1, s * 0.22, stroke=1, fill=1)
    c.rect(s * 0.52, -s * 0.24, s * 0.08, s * 0.16, stroke=1, fill=1)
    c.restoreState()


def cloud(c, x, y, s, fill=white, stroke=INK):
    c.saveState()
    c.setLineWidth(1.5)
    c.setStrokeColor(stroke)
    c.setFillColor(fill)
    for dx, dy, r in [(-0.5, 0, 0.35), (0, 0.15, 0.48), (0.5, 0, 0.35)]:
        c.circle(x + dx * s, y + dy * s, r * s, stroke=1, fill=1)
    c.setStrokeColor(fill)
    c.rect(x - 0.5 * s, y - 0.33 * s, s, 0.3 * s, stroke=0, fill=1)
    c.setStrokeColor(stroke)
    c.line(x - 0.5 * s, y - 0.35 * s, x + 0.5 * s, y - 0.35 * s)
    c.restoreState()


def tree(c, x, y, s, canopy=GREEN):
    c.saveState()
    c.setLineWidth(1.5)
    c.setStrokeColor(INK)
    c.setFillColor(HexColor("#8B5A2B"))
    c.rect(x - s * 0.1, y, s * 0.2, s * 0.6, stroke=1, fill=1)
    c.setFillColor(canopy)
    c.circle(x, y + s * 0.85, s * 0.42, stroke=1, fill=1)
    c.restoreState()


def flower(c, x, y, s, col=PINK):
    c.saveState()
    c.setLineWidth(1.4)
    c.setStrokeColor(INK)
    c.line(x, y, x, y + s)
    c.setFillColor(col)
    for i in range(5):
        a = i * 2 * math.pi / 5
        c.circle(x + math.cos(a) * s * 0.25, y + s + math.sin(a) * s * 0.25, s * 0.18, stroke=1, fill=1)
    c.setFillColor(GOLD)
    c.circle(x, y + s, s * 0.15, stroke=1, fill=1)
    c.restoreState()


def para(c, text, x, y, width, font="Body", size=13, leading=None, color=INK, align="left"):
    leading = leading or size * 1.32
    c.setFillColor(color)
    for raw in text.split("\n"):
        lines = simpleSplit(raw, font, size, width) or [""]
        for ln in lines:
            c.setFont(font, size)
            if align == "center":
                c.drawCentredString(x + width / 2, y - size, ln)
            else:
                c.drawString(x, y - size, ln)
            y -= leading
    return y


def para_height(text, width, font="Body", size=13, leading=None):
    leading = leading or size * 1.32
    n = sum(len(simpleSplit(raw, font, size, width) or [""]) for raw in text.split("\n"))
    return n * leading


def fit_size(text, font, size, maxw):
    while pdfmetrics.stringWidth(text, font, size) > maxw and size > 6:
        size -= 0.5
    return size


LEVEL_AGE = {1: "Age 6+", 2: "Age 9+", 3: "Age 12+"}


def header(c, title, level=None, subtitle=None, kind=None):
    bh = 64
    by = H - M - bh
    gradient_rrect(c, M, by, W - 2 * M, bh, 18)
    # sparkle bolts
    bolt(c, M + 22, by + bh / 2, 34, fill=GOLD, stroke=INK, lw=1.4)
    tx = M + 44
    maxw = W - 2 * M - 64 - (120 if level else 20)
    fs = fit_size(title, "Title", 28, maxw)
    c.setFillColor(white)
    c.setFont("Title", fs)
    c.drawString(tx, by + bh / 2 - fs * 0.36, title)
    if kind:
        c.setFont("BodyB", 9)
        c.setFillColor(HexColor("#FFE3F4"))
        c.drawString(tx, by + bh - 14, kind.upper())
    if level:
        pw, ph = 104, 40
        px, py = W - M - pw - 12, by + (bh - ph) / 2
        c.setFillColor(white)
        c.roundRect(px, py, pw, ph, 12, stroke=0, fill=1)
        for i in range(3):
            bolt(c, px + 18 + i * 17, py + ph / 2 + 5, 18, fill=GOLD if i < level else HexColor("#EEE8F5"),
                 stroke=INK if i < level else HexColor("#CFC6DC"), lw=1)
        c.setFillColor(INK)
        c.setFont("BodyB", 10)
        c.drawCentredString(px + 34, py + 5, LEVEL_AGE[level])
        c.setFont("Body", 8)
        c.setFillColor(GREY)
        c.drawString(px + 68, py + ph / 2 + 1, "level")
    y = by - 12
    if subtitle:
        y = para(c, subtitle, M + 6, y, W - 2 * M - 12, "Body", 13, color=INK)
        y -= 4
    return y


def footer(c):
    n = c.getPageNumber()
    c.setFont("Body", 9)
    c.setFillColor(GREY)
    c.drawString(M, M - 14, "Lightning Piggy · Colour, Puzzle & Learn Book")
    c.drawRightString(W - M, M - 14, f"{n}")
    bolt(c, W - M - 16 - pdfmetrics.stringWidth(str(n), "Body", 9), M - 10, 10, lw=0.6)


def end_page(c):
    footer(c)
    c.showPage()


def label_box(c, x, y, w, h, fill=white, stroke=INK, r=8, lw=1.6):
    c.saveState()
    c.setLineWidth(lw)
    c.setStrokeColor(stroke)
    c.setFillColor(fill)
    c.roundRect(x, y, w, h, r, stroke=1, fill=1)
    c.restoreState()


def answer_box(c, x, y, w=70, h=26, prefix=None):
    if prefix:
        c.setFont("BodyB", 12)
        c.setFillColor(INK)
        c.drawRightString(x - 6, y + h / 2 - 4, prefix)
    label_box(c, x, y, w, h, fill=white, r=6, lw=1.3)


def tip(c, text, y, fill=LIGHTPINK, icon="bolt", height=None):
    tw = W - 2 * M - 70
    th = height or para_height(text, tw, "Body", 12) + 18
    label_box(c, M, y - th, W - 2 * M, th, fill=fill, stroke=fill, r=14)
    if icon == "bolt":
        bolt(c, M + 28, y - th / 2, 28)
    else:
        hero_img(c, icon, M + 8, y - th + 6, 44, th - 12)
    para(c, text, M + 56, y - 9, tw, "Body", 12)
    return y - th



def home_talk(c, text, y, x=M, w=None):
    """A small 'talk about it at home' box: a little house, then one question for the family. Returns its bottom y."""
    w = w or W - 2 * M
    tw = w - 58
    th = para_height(text, tw, "Body", 11.5) + 26
    c.saveState()
    c.setDash(4, 3)
    label_box(c, x, y - th, w, th, fill=white, stroke=PURPLE, r=10, lw=1.2)
    c.restoreState()
    hx, hy = x + 14, y - th / 2 - 11  # house: square body and a roof
    c.setLineWidth(1.3)
    c.setStrokeColor(INK)
    c.setFillColor(LIGHTGOLD)
    c.rect(hx + 3, hy, 20, 15, stroke=1, fill=1)
    p = c.beginPath()
    p.moveTo(hx - 1, hy + 14)
    p.lineTo(hx + 13, hy + 26)
    p.lineTo(hx + 27, hy + 14)
    p.close()
    c.setFillColor(PINK)
    c.drawPath(p, stroke=1, fill=1)
    c.setFillColor(INK)
    c.rect(hx + 10, hy, 6, 8, stroke=1, fill=1)
    c.setFont("BodyB", 9)
    c.setFillColor(PURPLE)
    c.drawString(x + 48, y - 13, "TALK ABOUT IT AT HOME")
    para(c, text, x + 48, y - 16, tw, "Body", 11.5)
    return y - th

# ------------------------------------------------------------------ pages
def page_cover(c):
    c.saveState()
    c.linearGradient(0, H, W, 0, (PINK, PURPLE), extend=True)
    c.restoreState()
    rnd = random.Random(7)
    for _ in range(26):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(20, H - 20)
        if 70 < y < 560:
            continue
        if rnd.random() < 0.5:
            star(c, x, y, rnd.uniform(4, 9), fill=HexColor("#FFFFFF"), stroke=None if False else HexColor("#FFFFFF"), lw=0.5)
        else:
            bolt(c, x, y, rnd.uniform(14, 26), fill=GOLD, stroke=INK, lw=1)
    c.setFillColor(white)
    c.setFont("Title", 64)
    c.drawCentredString(W / 2, H - 140, "LIGHTNING")
    c.drawCentredString(W / 2, H - 205, "PIGGY")
    bolt(c, W / 2 + 150, H - 180, 70, lw=2.4)
    bolt(c, W / 2 - 150, H - 180, 70, lw=2.4)
    c.setFillColor(GOLD)
    c.setFont("Title", 30)
    c.drawCentredString(W / 2, H - 252, "Colour, Puzzle & Learn Book")
    # panel with the origin-story cast
    px, py, pw, ph = M, 250, W - 2 * M, 300
    label_box(c, px, py, pw, ph, fill=white, stroke=INK, r=26, lw=3)
    img(c, cover_cast(), px + 14, py + 12, pw - 28, ph - 24)
    c.setFillColor(white)
    c.setFont("BodyB", 17)
    c.drawCentredString(W / 2, 205, "Colouring pages · Mazes · Word searches · Sats maths")
    c.drawCentredString(W / 2, 181, "Secret codes · Sudoku · A treasure map · and more!")
    # age pill
    label_box(c, W / 2 - 190, 100, 380, 52, fill=GOLD, stroke=INK, r=26, lw=2.5)
    c.setFillColor(INK)
    fs = fit_size("For smart savers aged 6-14", "Title", 24, 340)
    c.setFont("Title", fs)
    c.drawCentredString(W / 2, 126 - fs * 0.36, "For smart savers aged 6-14")
    c.setFont("Body", 10)
    c.setFillColor(white)
    c.drawCentredString(W / 2, 60, "Starring the heroes of lightningpiggy.com")
    c.showPage()


def cover_cast():
    out = os.path.join(CACHE, "cover_cast.png")
    if not os.path.exists(out):
        im = Image.open(WEBC + "lightning-piggy-origin-story-1600.webp").convert("RGB")
        a = np.array(im)
        a[455:, 540:1010] = 255  # hide the printed title, keep the characters
        Image.fromarray(a[:515]).save(out)
    return out


def page_belongs(c):
    y = header(c, "This book belongs to...", kind="Hello, hero!")
    # name card
    label_box(c, M, y - 150, W - 2 * M, 150, fill=LIGHTGOLD, stroke=INK, r=18, lw=2)
    c.setFillColor(INK)
    c.setFont("BodyB", 16)
    c.drawString(M + 24, y - 38, "My nym:")
    c.drawString(M + 24, y - 96, "My favourite hero:")
    c.setLineWidth(1.2)
    c.line(M + 100, y - 40, W - M - 170, y - 40)
    c.line(M + 180, y - 98, W - M - 170, y - 98)
    c.setFont("Body", 10.5)
    c.setFillColor(GREY)
    c.drawString(M + 24, y - 58, "A nym is a made-up name for the internet: no real name needed!")
    c.drawString(M + 24, y - 122, "Nym idea: colour + animal + lucky number, like PinkPanther21.")
    c.drawString(M + 24, y - 137, "Keep your real name, school, address and birthday out of it.")
    hero_img(c, "piggy", W - M - 150, y - 140, 130, 128)
    y -= 170
    c.setFont("Title", 20)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 20, "What is Lightning Piggy?")
    y = para(c, "Lightning Piggy is a real piggy bank for the digital age! It is a little screen that shows how many "
                "sats you have saved. Sats are tiny pieces of a bitcoin, and you can earn them from pocket money, "
                "homework and chores. Lightning Piggy is open source: it is built by friendly volunteers, and families "
                "can even build their own one together.", M, y - 30, W - 2 * M - 10, "Body", 13)
    y -= 12
    c.setFont("Title", 20)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 20, "How to use this book")
    y = para(c, "Colour the heroes, solve the puzzles and learn about saving. Every puzzle shows how tricky it is:",
             M, y - 30, W - 2 * M, "Body", 13)
    y -= 6
    for lv, txt in [(1, "Easy-peasy: great for ages 6 and up"),
                    (2, "Getting tricky: great for ages 9 and up"),
                    (3, "Brain-buster: great for ages 12 and up")]:
        for i in range(3):
            bolt(c, M + 20 + i * 20, y - 12, 20, fill=GOLD if i < lv else HexColor("#EEE8F5"),
                 stroke=INK if i < lv else HexColor("#CFC6DC"), lw=1)
        c.setFont("Body", 13)
        c.setFillColor(INK)
        c.drawString(M + 82, y - 17, txt)
        y -= 30
    y -= 4
    y = para(c, "Younger heroes can team up with a big brother, sister or grown-up for the harder ones. "
                "The answers are at the back of the book... but no peeking until you've tried!",
             M, y, W - 2 * M, "Body", 13)
    y -= 14
    # draw yourself
    bh = y - (M + 10)
    label_box(c, M, M + 10, W - 2 * M, bh, fill=white, stroke=INK, r=18, lw=2)
    c.setFont("Title", 18)
    c.setFillColor(PINK)
    c.drawString(M + 18, M + 10 + bh - 30, "Draw your Lightning hero avatar!")
    c.setFont("Body", 11)
    c.setFillColor(GREY)
    c.drawString(M + 18, M + 10 + bh - 48, "Online, cypherpunks use a cartoon avatar, not a photo of their face.")
    bolt(c, W - M - 40, M + 10 + bh - 30, 30, fill=None)
    end_page(c)


STORY = [
    ("piggy", "Lightning Piggy was born on a huge, crowded farm. He and his family were packed in tight, "
              "with no room to run and play, and they were never free."),
    ("storm", "One night, as a truck carried him away, a massive thunderstorm rolled in. CRACK! Lightning struck "
              "the truck! The little pig ran free, and the farmer chased him into a dark forest."),
    ("rabbithole", "To escape, he dived down a rabbit hole. He heard voices outside, so he kept on running, deeper "
                   "and deeper. It turned out the hole was very deep indeed!"),
    ("hodlnaut", "Down in the dark he saw a floating figure: a space cat called Hodlnaut! Hodlnaut gave him a "
                 "headlight in the shape of a lightning bolt, so that he could find the way."),
    ("schifty", "Next he met a golden monkey called Schifty, who tried to swap the light for a dumb lump of rock. "
                "The piggy politely said \"No, thank you!\" and Schifty swung away on the tree roots."),
    ("craig", "Lost, hungry and scared, the piggy met a rat called Craig. Craig sent him the wrong way: "
              "straight towards a nest of killer ants! Uh-oh!"),
    ("rabbit", "Luckily, an orange-eyed white rabbit who knew the hole well jumped to the rescue. She gave the "
               "piggy a map with a route to the secret Chamber of Answers."),
    ("satoshi+hal", "Following the map, he found the Chamber of Answers, where two cypherpunks, Satoshi the owl "
                    "and Hal the panther, were busy writing code."),
    ("torogoz", "They gave Lightning Piggy a brightly coloured songbird called Torogoz, to lead him out to a new "
                "world, where everyone is free to live their lives and save for their family's future."),
]


def story_pic(c, key, x, y, w, h):
    if key == "storm":
        label_box(c, x, y, w, h, fill=HexColor("#3B2E5A"), stroke=INK, r=14, lw=2)
        cloud(c, x + w * 0.35, y + h * 0.78, w * 0.28, fill=HexColor("#B9B3C9"))
        cloud(c, x + w * 0.68, y + h * 0.82, w * 0.22, fill=HexColor("#B9B3C9"))
        bolt(c, x + w * 0.5, y + h * 0.48, h * 0.42)
        hero_img(c, "piggy", x + w * 0.05, y + 6, w * 0.45, h * 0.45)
    elif key == "rabbithole":
        label_box(c, x, y, w, h, fill=HexColor("#7DC95E"), stroke=INK, r=14, lw=2)
        c.setFillColor(HexColor("#2A1D12"))
        c.setStrokeColor(INK)
        c.ellipse(x + w * 0.2, y + h * 0.12, x + w * 0.8, y + h * 0.42, stroke=1, fill=1)
        hero_img(c, "piggy", x + w * 0.3, y + h * 0.3, w * 0.4, h * 0.55)
    elif key == "satoshi+hal":
        hero_img(c, "satoshi", x, y, w * 0.5, h)
        hero_img(c, "hal", x + w * 0.5, y, w * 0.5, h)
    else:
        hero_img(c, key, x, y, w, h)


def page_story(c, part):
    items = STORY[:5] if part == 1 else STORY[5:]
    title = "Lightning Piggy's Origin Story" + (" (part 1)" if part == 1 else " (part 2)")
    y = header(c, title, kind="Once upon a time...")
    y -= 4
    pic = 100
    gap = 14
    avail = y - (M + 8) - (60 if part == 2 else 0)
    row_h = (avail - gap * (len(items) - 1)) / len(items)
    for i, (key, text) in enumerate(items):
        ry = y - row_h
        left = (i % 2 == 0)
        bw = W - 2 * M
        label_box(c, M, ry, bw, row_h, fill=LIGHTPURPLE if left else LIGHTGOLD, stroke=LIGHTPURPLE if left else LIGHTGOLD, r=16)
        px = M + 10 if left else W - M - pic - 10
        story_pic(c, key, px, ry + 8, pic, row_h - 16)
        tx = M + pic + 26 if left else M + 18
        tw = bw - pic - 46
        th = para_height(text, tw, "Body", 14)
        para(c, text, tx, ry + row_h / 2 + th / 2 + 2, tw, "Body", 14)
        y = ry - gap
    if part == 2:
        c.setFillColor(PINK)
        c.setFont("Title", 26)
        c.drawCentredString(W / 2, M + 30, "The Beginning :)")
        c.setFont("Body", 9.5)
        c.setFillColor(GREY)
        c.drawCentredString(W / 2, M + 12, "Read the original story at lightningpiggy.com/about/origin-story")
    end_page(c)


def page_meet(c):
    y = header(c, "Meet the Lightning Heroes", kind="Who's who")
    groups = [
        ("The Origin Story crew", ["piggy", "hodlnaut", "schifty", "craig", "rabbit", "satoshi", "hal", "torogoz"]),
        ("The Lightning Family", ["chicken", "dino", "dog", "badger", "lion", "llama", "penguin", "squirrel"]),
        ("Friends of the Piggy", ["kiki", "rufus", "toby", "ubel", "mcpiggy", "love"]),
    ]
    cols = 8
    cw = (W - 2 * M) / cols
    for gname, keys in groups:
        c.setFillColor(PURPLE)
        c.setFont("Title", 17)
        c.drawString(M, y - 20, gname)
        y -= 28
        ch = 118
        label_box(c, M, y - ch, W - 2 * M, ch, fill=LIGHTPINK, stroke=LIGHTPINK, r=14)
        off = (W - 2 * M - cw * len(keys)) / 2
        for i, k in enumerate(keys):
            x = M + off + i * cw
            hero_img(c, k, x + 4, y - ch + 28, cw - 8, ch - 34)
            name = HEROES[k][0] if k == "piggy" else HEROES[k][0].replace("Lightning ", "")
            if k == "love":
                name = "Piggy Love"
            if k == "rabbit":
                name = "White Rabbit"
            fs = fit_size(name, "BodyB", 9.5, cw - 4)
            c.setFont("BodyB", fs)
            c.setFillColor(INK)
            c.drawCentredString(x + cw / 2, y - ch + 12, name)
        y -= ch + 14
    y = para(c, "Every hero has a lightning bolt and a sign that says 21,000 sats. You can pick any of them to "
                "show on the screen of a real Lightning Piggy! (Kiki, Rufus, Toby and Ubel Owl come from our "
                "friends at Ubel Owl Studios.)", M, y, W - 2 * M, "Body", 12.5)
    y -= 8
    tip(c, "Spot the odd one out: one hero in the Origin Story crew is a bit of a trickster. Who is it, and what "
           "did he do? (Hint: read part 2 of the story.)", y, fill=LIGHTGOLD, icon="craig")
    end_page(c)


def colouring_page(c, key, title, fact, seed=1):
    y = header(c, title, kind="Colouring page")
    a = hero(key)
    rib_h = 74
    area_x, area_y = M, M + rib_h + 16
    area_w, area_h = W - 2 * M, y - area_y - 6
    sil = Image.open(a["sil"])
    asp = sil.width / sil.height
    ih = area_h * 0.86
    iw = ih * asp
    if iw > area_w * 0.86:
        iw = area_w * 0.86
        ih = iw / asp
    ix, iy = area_x + (area_w - iw) / 2, area_y + 4
    c.drawImage(a["line"], ix, iy, iw, ih)
    # decorations that avoid the hero
    m = np.array(sil.resize((200, max(1, int(200 / asp)))))
    m = cv2.dilate((m > 100).astype(np.uint8), np.ones((15, 15), np.uint8))
    rnd = random.Random(seed)
    placed = []
    # ground line
    c.setStrokeColor(INK)
    c.setLineWidth(2)
    c.line(area_x + 10, iy + 2, area_x + area_w - 10, iy + 2)
    tries = 0
    while len(placed) < 9 and tries < 600:
        tries += 1
        r = rnd.uniform(14, 24)
        px = rnd.uniform(area_x + r + 4, area_x + area_w - r - 4)
        py = rnd.uniform(iy + r + 6, area_y + area_h - r - 4)
        if any((px - qx) ** 2 + (py - qy) ** 2 < (r + qr + 10) ** 2 for qx, qy, qr in placed):
            continue
        # check overlap with hero silhouette
        hit = False
        if ix - r < px < ix + iw + r and iy - r < py < iy + ih + r:
            for sx, sy in [(px, py), (px - r, py), (px + r, py), (px, py - r), (px, py + r)]:
                u = int((sx - ix) / iw * m.shape[1])
                v = int((1 - (sy - iy) / ih) * m.shape[0])
                if 0 <= u < m.shape[1] and 0 <= v < m.shape[0] and m[v, u]:
                    hit = True
                    break
        if hit:
            continue
        placed.append((px, py, r))
        kind = rnd.choice(["bolt", "coin", "star", "bolt", "star"])
        if py < iy + 40:
            kind = "coin"
        if kind == "bolt":
            bolt(c, px, py, r * 2, fill=white, lw=2)
        elif kind == "coin":
            coin(c, px, py, r * 0.8, fill=white, lw=2)
        else:
            star(c, px, py, r, fill=white, lw=2)
    # fact ribbon with colour guide
    label_box(c, M, M + 6, W - 2 * M, rib_h, fill=LIGHTPINK, stroke=LIGHTPINK, r=16)
    label_box(c, W - M - 82, M + 12, 74, rib_h - 12, fill=white, stroke=FAINT, r=10, lw=1)
    hero_img(c, key, W - M - 78, M + 24, 66, rib_h - 30)
    c.setFont("Body", 7.5)
    c.setFillColor(GREY)
    c.drawCentredString(W - M - 45, M + 15, "colour guide")
    tw = W - 2 * M - 120
    th = para_height(fact, tw, "Body", 13)
    para(c, fact, M + 18, M + 6 + rib_h / 2 + th / 2 + 1, tw, "Body", 13)
    end_page(c)


def colouring_quad(c, keys, title, facts):
    y = header(c, title, kind="Colouring page")
    cw = (W - 2 * M - 14) / 2
    ch = (y - M - 10 - 14) / 2
    for i, k in enumerate(keys):
        x = M + (i % 2) * (cw + 14)
        yy = y - (i // 2 + 1) * ch - (i // 2) * 14
        label_box(c, x, yy, cw, ch, fill=white, stroke=INK, r=16, lw=1.6)
        c.setFont("Title", 15)
        c.setFillColor(PURPLE)
        c.drawString(x + 12, yy + ch - 24, HEROES[k][0])
        hero_img(c, k, x + cw - 50, yy + ch - 54, 42, 46)
        para(c, facts[i], x + 12, yy + ch - 30, cw - 72, "Body", 9.5)
        c.drawImage(hero(k)["line"], *fit_rect(Image.open(hero(k)["line"]).width / Image.open(hero(k)["line"]).height,
                                                x + 14, yy + 10, cw - 28, ch - 78))
    end_page(c)


# ---------- dot to dot
def page_dots(c):
    y = header(c, "Dot-to-dot Piggy", level=1, kind="Join the dots",
                subtitle="Start at 1 and join the dots in order to find our hero. Then colour him in!")
    a = hero("piggy")
    sil = np.array(Image.open(a["sil"]))
    line = np.array(Image.open(a["line"]))
    sm = (sil > 127).astype(np.uint8)
    cnts, _ = cv2.findContours(sm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cnt = max(cnts, key=cv2.contourArea)
    approx = cv2.approxPolyDP(cnt, 9, True)[:, 0, :]
    # densify long segments so there are enough dots
    pts = []
    for i in range(len(approx)):
        p0, p1 = approx[i], approx[(i + 1) % len(approx)]
        d = np.linalg.norm(p1 - p0)
        n = max(1, int(d / 150))
        for k in range(n):
            pts.append(p0 + (p1 - p0) * k / n)
    # drop dots that crowd their neighbour, so numbers never overlap
    thin = [pts[0]]
    for p in pts[1:]:
        if np.linalg.norm(p - thin[-1]) >= 70:
            thin.append(p)
    if np.linalg.norm(thin[-1] - thin[0]) < 70:
        thin.pop()
    pts = np.array(thin)
    # start at the top-most point
    s = int(np.argmin(pts[:, 1]))
    pts = np.roll(pts, -s, axis=0)
    # faint inner details
    inner = cv2.erode(sm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (121, 121)))
    faint = np.where(inner > 0, 255 - (255 - line) * 0.35, 255).astype(np.uint8)
    fp = os.path.join(CACHE, "piggy_faint.png")
    Image.fromarray(faint).save(fp)
    hh, ww = sm.shape
    area_h = y - M - 20
    area_w = W - 2 * M - 40
    sc = min(area_h / hh, area_w / ww) * 0.92
    ox = (W - ww * sc) / 2
    oy = M + 14 + (area_h - hh * sc) / 2
    c.drawImage(fp, ox, oy, ww * sc, hh * sc)
    cx, cy = pts[:, 0].mean(), pts[:, 1].mean()
    c.setFillColor(INK)
    for i, (px, py) in enumerate(pts):
        X, Y = ox + px * sc, oy + (hh - py) * sc
        c.circle(X, Y, 2.6, stroke=0, fill=1)
        vx, vy = px - cx, -(py - cy)
        L = math.hypot(vx, vy) or 1
        c.setFont("BodyB", 9)
        c.drawCentredString(X + vx / L * 11, Y + vy / L * 11 - 3, str(i + 1))
    page_dots.n = len(pts)
    end_page(c)


# ---------- maze
MAZES = {}


def draw_maze(c, opened, cols, rows, x, y, cell, lw=2.4, path=None):
    c.saveState()
    c.setLineCap(1)
    c.setStrokeColor(INK)
    c.setLineWidth(lw)
    top = y + rows * cell
    for (cx, cy), op in opened.items():
        x0, y0 = x + cx * cell, top - cy * cell
        if "N" not in op and not (cx == 0 and cy == 0):
            c.line(x0, y0, x0 + cell, y0)
        if "W" not in op:
            c.line(x0, y0, x0, y0 - cell)
        if cy == rows - 1 and not (cx == cols - 1):
            c.line(x0, y0 - cell, x0 + cell, y0 - cell)
        if cx == cols - 1:
            c.line(x0 + cell, y0, x0 + cell, y0 - cell)
    if path:
        c.setStrokeColor(PINK)
        c.setLineWidth(max(1.5, cell * 0.3))
        p = c.beginPath()
        for i, (cx, cy) in enumerate(path):
            px, py = x + (cx + 0.5) * cell, top - (cy + 0.5) * cell
            (p.moveTo if i == 0 else p.lineTo)(px, py)
        c.drawPath(p, stroke=1, fill=0)
    c.restoreState()


def page_maze(c, name, cols, rows, seed, level, title, subtitle):
    y = header(c, title, level=level, kind="Maze", subtitle=subtitle)
    opened = PZ.make_maze(cols, rows, seed)
    path = PZ.solve_maze(opened, (0, 0), (cols - 1, rows - 1))
    MAZES[name] = (opened, cols, rows, path)
    top_pad, bot_pad = 70, 86
    aw, ah = W - 2 * M - 20, y - M - top_pad - bot_pad
    cell = min(aw / cols, ah / rows)
    mw, mh = cols * cell, rows * cell
    mx = (W - mw) / 2
    my = M + bot_pad + (ah - mh) / 2
    label_box(c, mx - 10, my - 10, mw + 20, mh + 20, fill=LIGHTGOLD, stroke=LIGHTGOLD, r=12)
    draw_maze(c, opened, cols, rows, mx, my, cell, lw=2.6 if cell > 30 else 2)
    # start
    hero_img(c, "piggy", mx - 20, my + mh + 6, 64, 60)
    c.setFont("Title", 14)
    c.setFillColor(PINK)
    c.drawString(mx + 46, my + mh + 26, "START")
    c.setFillColor(INK)
    c.setStrokeColor(INK)
    # end
    ex = mx + mw - cell / 2
    hero_img(c, "satoshi", ex - 70, my - 82, 62, 70)
    hero_img(c, "hal", ex - 6, my - 82, 62, 70)
    c.setFont("Title", 13)
    c.setFillColor(PURPLE)
    c.drawRightString(ex - 76, my - 40, "Chamber of Answers")
    c.setFont("Body", 10)
    c.setFillColor(GREY)
    c.drawRightString(ex - 76, my - 54, "FINISH")
    if level >= 2:
        hero_img(c, "craig", M, my - 82, 56, 66)
        c.setFont("Body", 10)
        c.setFillColor(INK)
        c.drawString(M + 60, my - 40, "Don't listen to Craig:")
        c.drawString(M + 60, my - 53, "there's only ONE way through!")
    end_page(c)


# ---------- shadow match
SHADOW_LEFT = ["piggy", "hodlnaut", "torogoz", "satoshi", "rabbit"]
SHADOW_RIGHT = ["rabbit", "satoshi", "piggy", "torogoz", "hodlnaut"]


def page_shadows(c):
    y = header(c, "Match the Shadows", level=1, kind="Matching",
                subtitle="Each hero has lost their shadow! Draw a line from each hero to the shadow that matches.")
    n = len(SHADOW_LEFT)
    rh = (y - M - 20) / n
    for i in range(n):
        ry = y - (i + 1) * rh
        hero_img(c, SHADOW_LEFT[i], M + 20, ry + 8, 130, rh - 16)
        c.setFillColor(INK)
        c.circle(M + 190, ry + rh / 2, 6, stroke=0, fill=1)
        hero_img(c, SHADOW_RIGHT[i], W - M - 150, ry + 8, 130, rh - 16, kind="shadow")
        c.circle(W - M - 190, ry + rh / 2, 6, stroke=0, fill=1)
    end_page(c)


# ---------- word search
WS = {}


def page_wordsearch(c, name, words, size, dirs, seed, level, title, subtitle, pics=None):
    y = header(c, title, level=level, kind="Word search", subtitle=subtitle)
    grid, placed = PZ.make_wordsearch(words, size, seed, dirs)
    WS[name] = (grid, placed, size)
    list_h = 130 if len(words) > 10 else 110
    gw = min(W - 2 * M - 40, y - M - list_h - 30)
    cell = gw / size
    gx = (W - gw) / 2
    gy = y - gw - 12
    label_box(c, gx - 10, gy - 10, gw + 20, gw + 20, fill=LIGHTPURPLE, stroke=INK, r=14, lw=2)
    fs = cell * 0.58
    c.setFillColor(INK)
    c.setFont("BodyB", fs)
    for r in range(size):
        for col in range(size):
            c.drawCentredString(gx + (col + 0.5) * cell, gy + gw - (r + 0.5) * cell - fs * 0.35, grid[r][col])
    # word list
    ly = gy - 26
    ncol = 5 if len(words) > 10 else 5
    colw = (W - 2 * M) / ncol
    for i, w in enumerate(words):
        cx = M + (i % ncol) * colw + 8
        cy = ly - (i // ncol) * 28
        label_box(c, cx, cy - 16, 13, 13, fill=white, r=3, lw=1.2)
        c.setFont("BodyB", fit_size(w, "BodyB", 13, colw - 26))
        c.setFillColor(INK)
        c.drawString(cx + 18, cy - 14, w)
    end_page(c)


def draw_ws_answer(c, name, x, y, size_pt):
    grid, placed, n = WS[name]
    cell = size_pt / n
    label_box(c, x, y, size_pt, size_pt, fill=white, stroke=INK, r=6, lw=1)
    c.saveState()
    c.setStrokeColor(Color(1, 0.18, 0.58, 0.45))
    c.setLineCap(1)
    c.setLineWidth(cell * 0.72)
    for w, (wx, wy, dx, dy) in placed.items():
        x0, y0 = x + (wx + 0.5) * cell, y + size_pt - (wy + 0.5) * cell
        x1 = x + (wx + dx * (len(w) - 1) + 0.5) * cell
        y1 = y + size_pt - (wy + dy * (len(w) - 1) + 0.5) * cell
        c.line(x0, y0, x1, y1)
    c.restoreState()
    fs = cell * 0.6
    c.setFont("BodyB", fs)
    c.setFillColor(INK)
    for r in range(n):
        for col in range(n):
            c.drawCentredString(x + (col + 0.5) * cell, y + size_pt - (r + 0.5) * cell - fs * 0.35, grid[r][col])


# ---------- story order
ORDER_SHOWN = [6, 1, 8, 3, 5, 2]  # STORY indices in the order they are printed
ORDER_TEXT = {
    1: "CRACK! Lightning strikes the truck and the piggy runs free.",
    2: "The piggy dives down a very deep rabbit hole.",
    3: "Hodlnaut the space cat gives him a lightning-bolt headlight.",
    5: "Craig the rat sends him the wrong way, towards the killer ants.",
    6: "The white rabbit gives him a map to the Chamber of Answers.",
    8: "Torogoz leads him out to a new, free world.",
}


def page_order(c):
    y = header(c, "Put the Story in Order", level=1, kind="Story time",
                subtitle="Oh no, the story got mixed up! Write 1 to 6 in the boxes to put the pictures in the "
                         "right order. Need help? Read the story at the start of the book.")
    cw = (W - 2 * M - 16) / 2
    ch = (y - M - 10 - 32) / 3
    for i, si in enumerate(ORDER_SHOWN):
        x = M + (i % 2) * (cw + 16)
        yy = y - (i // 2 + 1) * ch - (i // 2) * 16
        label_box(c, x, yy, cw, ch, fill=LIGHTGOLD if i % 3 else LIGHTPINK, stroke=INK, r=14, lw=1.6)
        story_pic(c, STORY[si][0], x + cw / 2 - 70, yy + 60, 140, ch - 70)
        label_box(c, x + 10, yy + ch - 44, 34, 34, fill=white, stroke=INK, r=6, lw=2)
        para(c, ORDER_TEXT[si], x + 12, yy + 52, cw - 24, "Body", 11.5, align="center")
    end_page(c)


# ---------- spot the difference
DIFFS = [
    ("sun", 0.85, 0.80), ("cloud", 0.52, 0.90), ("small tree", 0.05, 0.47), ("coin", 0.80, 0.08),
    ("bolt", 0.33, 0.78), ("tree", 0.90, 0.58), ("flower", 0.66, 0.18),
]


def draw_scene(c, x, y, w, h, variant):
    c.saveState()
    p = c.beginPath()
    p.roundRect(x, y, w, h, 14)
    c.clipPath(p, stroke=0, fill=0)
    c.setFillColor(HexColor("#CFEAFF"))
    c.rect(x, y, w, h, stroke=0, fill=1)
    c.setFillColor(HexColor("#8ED46B"))
    c.rect(x, y, w, h * 0.3, stroke=0, fill=1)
    c.restoreState()
    c.setStrokeColor(INK)
    c.setLineWidth(1.6)
    c.setFillColor(GOLD if variant == 0 else ORANGE)
    c.circle(x + w * 0.85, y + h * 0.80, h * 0.09, stroke=1, fill=1)
    cloud(c, x + w * 0.22, y + h * 0.86, w * 0.13)
    if variant == 0:
        cloud(c, x + w * 0.52, y + h * 0.88, w * 0.11)
    bolt(c, x + w * 0.12, y + h * 0.66, h * 0.14)
    if variant == 1:
        bolt(c, x + w * 0.33, y + h * 0.78, h * 0.12)
    tree(c, x + w * 0.9, y + h * 0.26, h * 0.38, canopy=GREEN if variant == 0 else PINK)
    if variant == 0:
        tree(c, x + w * 0.05, y + h * 0.26, h * 0.3)
    hero_img(c, "piggy", x + w * 0.38, y + h * 0.10, w * 0.26, h * 0.62)
    hero_img(c, "rabbit", x + w * 0.08, y + h * 0.10, w * 0.2, h * 0.5, kind="colour")
    hero_img(c, "torogoz", x + w * 0.64, y + h * 0.48, w * 0.16, h * 0.32)
    for i, cx in enumerate([0.32, 0.36, 0.72, 0.80]):
        if variant == 1 and i == 3:
            continue
        coin(c, x + w * cx, y + h * 0.08, h * 0.04, label=None, lw=1.2)
    if variant == 0:
        flower(c, x + w * 0.66, y + h * 0.1, h * 0.09)
    flower(c, x + w * 0.27, y + h * 0.1, h * 0.09, col=BLUE)
    c.setStrokeColor(INK)
    c.setLineWidth(2)
    c.roundRect(x, y, w, h, 14, stroke=1, fill=0)


def page_spot(c):
    y = header(c, "Spot the 7 Differences", level=2, kind="Look closely",
                subtitle="These two pictures look the same... but they're not! Find 7 differences in the "
                         "bottom picture and circle them.")
    sh = (y - M - 30) / 2
    sw = W - 2 * M
    draw_scene(c, M, y - sh - 4, sw, sh, 0)
    draw_scene(c, M, M + 8, sw, sh, 1)
    end_page(c)


# ---------- count and find
COUNTS = {"bolt": 7, "coin": 9, "key": 5, "piggy": 6, "star": 8}


def page_count(c):
    y = header(c, "Count & Find", level=1, kind="Counting",
                subtitle="Lightning Piggy dropped his things everywhere! Count each kind and write the number in the box.")
    bx, by, bw, bh = M, M + 120, W - 2 * M, y - M - 132
    label_box(c, bx, by, bw, bh, fill=LIGHTPURPLE, stroke=INK, r=16, lw=2)
    rnd = random.Random(21)
    items = []
    for k, n in COUNTS.items():
        items += [k] * n
    rnd.shuffle(items)
    placed = []
    for k in items:
        for _ in range(2000):
            r = 22
            px = rnd.uniform(bx + r + 6, bx + bw - r - 6)
            py = rnd.uniform(by + r + 6, by + bh - r - 6)
            if all((px - qx) ** 2 + (py - qy) ** 2 > (2 * r + 6) ** 2 for qx, qy in placed):
                placed.append((px, py))
                break
        if k == "bolt":
            bolt(c, px, py, 38)
        elif k == "coin":
            coin(c, px, py, 17)
        elif k == "key":
            key_icon(c, px, py, 36)
        elif k == "star":
            star(c, px, py, 18, fill=HexColor("#FF8AD0"))
        else:
            hero_img(c, "piggy", px - 20, py - 20, 40, 40)
    # answer row
    keys = ["bolt", "coin", "key", "piggy", "star"]
    labels = ["bolts", "coins", "keys", "piggies", "stars"]
    cw = (W - 2 * M) / 5
    for i, k in enumerate(keys):
        cx = M + i * cw + cw / 2
        iy = M + 72
        if k == "bolt":
            bolt(c, cx - 26, iy, 30)
        elif k == "coin":
            coin(c, cx - 26, iy, 14)
        elif k == "key":
            key_icon(c, cx - 26, iy, 30)
        elif k == "star":
            star(c, cx - 26, iy, 15, fill=HexColor("#FF8AD0"))
        else:
            hero_img(c, "piggy", cx - 42, iy - 16, 32, 32)
        label_box(c, cx - 4, iy - 17, 40, 34, fill=white, r=6, lw=1.6)
        c.setFont("Body", 10)
        c.setFillColor(INK)
        c.drawCentredString(cx - 6, M + 28, labels[i])
    end_page(c)


# ---------- sudoku
SUDOKU = {}
SUD_ICONS = {4: ["piggy", "hodlnaut", "rabbit", "satoshi"],
             6: ["piggy", "hodlnaut", "rabbit", "satoshi", "torogoz", "dino"]}
SUD_LETTERS = {"piggy": "P", "hodlnaut": "H", "rabbit": "R", "satoshi": "S", "torogoz": "T", "dino": "D"}


def draw_sudoku(c, name, x, y, size_pt, solved=False, pictures=True):
    puz, sol, n = SUDOKU[name]
    cell = size_pt / n
    br, bc = (2, 2) if n == 4 else (2, 3)
    label_box(c, x, y, size_pt, size_pt, fill=white, stroke=INK, r=4, lw=1)
    icons = SUD_ICONS[n]
    for r in range(n):
        for col in range(n):
            v = puz[r][col]
            cx, cy = x + col * cell, y + size_pt - (r + 1) * cell
            if v:
                c.setFillColor(LIGHTGOLD)
                c.rect(cx, cy, cell, cell, stroke=0, fill=1)
                if pictures:
                    hero_img(c, icons[v - 1], cx + cell * 0.1, cy + cell * 0.1, cell * 0.8, cell * 0.8)
                else:
                    c.setFont("BodyB", cell * 0.55)
                    c.setFillColor(INK)
                    c.drawCentredString(cx + cell / 2, cy + cell * 0.3, SUD_LETTERS[icons[v - 1]])
            elif solved:
                c.setFont("BodyB", cell * 0.55)
                c.setFillColor(PINK)
                c.drawCentredString(cx + cell / 2, cy + cell * 0.3, SUD_LETTERS[icons[sol[r][col] - 1]])
    c.setStrokeColor(INK)
    for i in range(n + 1):
        c.setLineWidth(2.6 if i % bc == 0 else 0.8)
        c.line(x + i * cell, y, x + i * cell, y + size_pt)
        c.setLineWidth(2.6 if i % br == 0 else 0.8)
        c.line(x, y + i * cell, x + size_pt, y + i * cell)


def page_sudoku(c):
    SUDOKU["s4"] = (*PZ.make_sudoku(4, 11, 10), 4)
    SUDOKU["s6"] = (*PZ.make_sudoku(6, 5, 21), 6)
    y = header(c, "Hero Sudoku", level=2, kind="Logic puzzle")
    y = para(c, "Every row, every column and every thick-lined box must have each hero exactly once. "
                "Draw the missing heroes, or just write their first letter.", M, y, W - 2 * M, "Body", 12.5)
    # legend
    y -= 4
    for i, k in enumerate(SUD_ICONS[6]):
        lx = M + i * 87
        hero_img(c, k, lx, y - 40, 34, 38)
        c.setFont("BodyB", 14)
        c.setFillColor(INK)
        c.drawString(lx + 38, y - 26, "= " + SUD_LETTERS[k])
    y -= 52
    # 4x4
    c.setFont("Title", 16)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 16, "Warm-up: 4 x 4")
    bolt(c, M + 140, y - 10, 16)
    draw_sudoku(c, "s4", M, y - 26 - 200, 200)
    c.setFont("Body", 11)
    c.setFillColor(INK)
    para(c, "Uses only Piggy, Hodlnaut, the White Rabbit and Satoshi.\n\nTip: look for a row or column that is "
            "missing just one hero!", M + 220, y - 40, W - 2 * M - 220, "Body", 12)
    y -= 26 + 200 + 20
    c.setFont("Title", 16)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 16, "Challenge: 6 x 6")
    for i in range(3):
        bolt(c, M + 148 + i * 16, y - 10, 16)
    s = min(y - 26 - M - 10, W - 2 * M - 160)
    draw_sudoku(c, "s6", M, y - 26 - s, s)
    para(c, "Uses all six heroes. The thick boxes are 2 rows tall and 3 columns wide.", M + s + 20, y - 40,
         W - 2 * M - s - 20, "Body", 12)
    end_page(c)


# ---------- sats maths
def page_math_easy(c):
    y = header(c, "Sats Maths: Count & Add", level=1, kind="Maths",
                subtitle="A sat is a tiny piece of a bitcoin. On this page, each coin is worth 1 sat.")
    c.setFont("Title", 17)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 18, "1. How many sats in each piggy bank?")
    y -= 30
    cw = (W - 2 * M - 20) / 3
    for i, (k, n) in enumerate([("piggy", 3), ("penguin", 6), ("lion", 8)]):
        x = M + i * (cw + 10)
        label_box(c, x, y - 170, cw, 170, fill=LIGHTGOLD, stroke=INK, r=14, lw=1.6)
        hero_img(c, k, x + 8, y - 120, 64, 110)
        rr = 11
        for j in range(n):
            coin(c, x + 90 + (j % 3) * 26, y - 22 - (j // 3) * 26, rr, label=None, lw=1.2)
        answer_box(c, x + cw - 82, y - 160, 70, 28)
        c.setFont("Body", 10)
        c.setFillColor(INK)
        c.drawString(x + 12, y - 152, "sats:")
    y -= 192
    c.setFont("Title", 17)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 18, "2. Story sums")
    y -= 28
    qs = [("piggy", "Lightning Piggy has 5 sats. Hodlnaut gives him 3 more. How many sats does he have now?"),
          ("rabbit", "The White Rabbit had 9 sats. She spent 4 sats on a carrot. How many sats are left?"),
          ("torogoz", "Torogoz saves 2 sats every day. How many sats has she saved after 5 days?"),
          ("dino", "Lightning Dino found 10 sats and shared them equally with Lightning Lion. "
                   "How many sats did each one get?")]
    rh = (y - M - 10) / len(qs)
    for i, (k, q) in enumerate(qs):
        ry = y - (i + 1) * rh
        label_box(c, M, ry + 4, W - 2 * M, rh - 8, fill=LIGHTPINK if i % 2 == 0 else LIGHTPURPLE,
                  stroke=LIGHTPINK if i % 2 == 0 else LIGHTPURPLE, r=14)
        hero_img(c, k, M + 8, ry + 10, 70, rh - 20)
        th = para_height(q, W - 2 * M - 200, "Body", 13.5)
        para(c, q, M + 88, ry + rh / 2 + th / 2, W - 2 * M - 200, "Body", 13.5)
        answer_box(c, W - M - 96, ry + rh / 2 - 15, 80, 30)
    end_page(c)


CHORES = [("Tidy your room", 50), ("Feed the cat", 20), ("Do your homework", 100), ("Wash the dishes", 30)]


def page_math_mid(c):
    y = header(c, "Sats Maths: Chores for Sats", level=2, kind="Maths",
                subtitle="Lots of families use Lightning Piggy to pay sats for helping at home. Here is the "
                         "Lightning Piggy family's chore list:")
    tw = W - 2 * M - 140
    label_box(c, M, y - 30 - 34 * len(CHORES), tw, 30 + 34 * len(CHORES), fill=LIGHTGOLD, stroke=INK, r=14, lw=1.8)
    c.setFont("BodyB", 14)
    c.setFillColor(INK)
    c.drawString(M + 18, y - 22, "Chore")
    c.drawRightString(M + tw - 18, y - 22, "Reward")
    for i, (ch, s) in enumerate(CHORES):
        ry = y - 30 - (i + 1) * 34
        c.setStrokeColor(FAINT)
        c.setLineWidth(1)
        c.line(M + 12, ry + 32, M + tw - 12, ry + 32)
        c.setFont("Body", 14)
        c.setFillColor(INK)
        c.drawString(M + 18, ry + 11, ch)
        c.setFont("BodyB", 14)
        c.drawRightString(M + tw - 40, ry + 11, f"{s} sats")
        coin(c, M + tw - 24, ry + 16, 9, label=None, lw=1)
    hero_img(c, "piggy", W - M - 130, y - 30 - 34 * len(CHORES), 130, 30 + 34 * len(CHORES))
    y -= 30 + 34 * len(CHORES) + 18
    qs = [
        "a) Lightning Piggy tidied his room and fed the cat. How many sats did he earn?",
        "b) Lightning Penguin did her homework 3 times this week. How many sats is that?",
        "c) Lightning Lion wants a book that costs 400 sats. He has 150 sats. How many more does he need?",
        "d) The White Rabbit washed the dishes every day for a whole week. How many sats did she earn?",
        "e) Which earns more: tidying your room 2 times, or feeding the cat 5 times? Explain!",
        "f) Hodlnaut earned 240 sats and saved half of them. How many sats did Hodlnaut save?",
    ]
    rh = (y - M - 6) / len(qs)
    for i, q in enumerate(qs):
        ry = y - (i + 1) * rh
        th = para_height(q, W - 2 * M - 130, "Body", 13)
        para(c, q, M + 6, ry + rh / 2 + th / 2, W - 2 * M - 130, "Body", 13)
        answer_box(c, W - M - 110, ry + rh / 2 - 15, 104, 30)
    end_page(c)


def page_math_hard(c):
    y = header(c, "Sats Maths: Big Numbers", level=3, kind="Maths",
                subtitle="Bitcoin can be split into 100,000,000 tiny pieces called sats (short for satoshis, "
                         "named after Bitcoin's mysterious creator, who used the nym Satoshi Nakamoto).")
    label_box(c, M, y - 56, W - 2 * M, 50, fill=LIGHTGOLD, stroke=INK, r=14, lw=2)
    c.setFont("Title", 22)
    c.setFillColor(INK)
    c.drawCentredString(W / 2, y - 39, "1 bitcoin = 100,000,000 sats")
    coin(c, M + 36, y - 31, 16, label=None)
    coin(c, W - M - 36, y - 31, 16, label=None)
    y -= 74
    qs = [
        "a) How many sats are in half a bitcoin (0.5 BTC)?",
        "b) How many sats are in 0.001 BTC?",
        "c) Every hero's sign says 21,000 sats. If 10 heroes put their sats together, how many sats is that? "
        "How much is it in BTC?",
        "d) Lightning Llama saves 1,500 sats every week. How many weeks until she has 21,000 sats?",
        "e) Lightning Piggy gets 2,500 sats of pocket money and saves 20% of it. How many sats does he save?",
        "f) Imagine sending sats costs 1 sat for every 1,000 sats you send. What would it cost to send 21,000 sats?",
        "g) Only 21,000,000 bitcoin will ever exist. If they were shared equally between 8,000,000,000 people, "
        "how many sats would each person get?",
    ]
    rh = (y - M - 6) / len(qs)
    for i, q in enumerate(qs):
        ry = y - (i + 1) * rh
        th = para_height(q, W - 2 * M - 170, "Body", 12.5)
        para(c, q, M + 6, ry + rh / 2 + th / 2, W - 2 * M - 170, "Body", 12.5)
        answer_box(c, W - M - 150, ry + rh / 2 - 15, 144, 30)
    end_page(c)


# ---------- secret codes
MSG1 = "SAVE YOUR SATS"
MSG2 = "NOT YOUR KEYS, NOT YOUR COINS"


def shift(s, k):
    return "".join(chr((ord(ch) - 65 + k) % 26 + 65) if ch.isalpha() else ch for ch in s)


def code_line(c, items, x, y, box, gap, show):
    """items: list of (top_label or None for space)."""
    cx = x
    for lab in items:
        if lab is None:
            cx += box * 0.6
            continue
        if lab == ",":
            c.setFont("BodyB", 18)
            c.setFillColor(INK)
            c.drawString(cx - gap + 1, y - box - 16, ",")
            cx += 8
            continue
        c.setFont("BodyB", 12)
        c.setFillColor(PURPLE)
        c.drawCentredString(cx + box / 2, y - 12, str(lab))
        label_box(c, cx, y - box - 18, box, box, fill=white, r=4, lw=1.2)
        cx += box + gap
    return cx


def page_codes(c):
    y = header(c, "Satoshi's Secret Codes", level=2, kind="Code breaking")
    hero_img(c, "satoshi", W - M - 62, y - 70, 60, 70)
    y = para(c, "Satoshi the owl loves codes and puzzles. Crack the codes to read the secret messages!",
             M, y, W - 2 * M - 90, "Body", 13)
    y -= 4
    # code 1
    c.setFont("Title", 17)
    c.setFillColor(PINK)
    c.drawString(M, y - 18, "Code 1: Number code")
    bolt(c, M + 184, y - 12, 16)
    y -= 30
    bw = (W - 2 * M) / 13
    for i in range(26):
        x = M + (i % 13) * bw
        yy = y - (i // 13) * 44
        label_box(c, x + 2, yy - 40, bw - 4, 40, fill=LIGHTPURPLE, stroke=INK, r=4, lw=1)
        c.setFont("BodyB", 14)
        c.setFillColor(INK)
        c.drawCentredString(x + bw / 2, yy - 18, chr(65 + i))
        c.setFont("Body", 11)
        c.setFillColor(PURPLE)
        c.drawCentredString(x + bw / 2, yy - 34, str(i + 1))
    y -= 100
    items = [None if ch == " " else ord(ch) - 64 for ch in MSG1]
    code_line(c, items, M + 6, y, 33, 4, False)
    y -= 78
    # code 2
    c.setFont("Title", 17)
    c.setFillColor(PINK)
    c.drawString(M, y - 18, "Code 2: Satoshi's shift code")
    for i in range(3):
        bolt(c, M + 262 + i * 16, y - 12, 16)
    y -= 26
    y = para(c, "Cypherpunks use secret codes (cryptography) to keep messages private. Bitcoin uses "
                "cryptography as a seal that proves who sent a payment (turn the page!). Here is an easy code: Satoshi moved every letter 3 steps forward in the alphabet (A became D, B became E...). "
                "To decode, find each code letter in the top row and write the letter underneath it.",
             M, y, W - 2 * M, "Body", 12)
    y -= 4
    bw2 = (W - 2 * M) / 26
    for i in range(26):
        x = M + i * bw2
        label_box(c, x + 1, y - 46, bw2 - 2, 46, fill=LIGHTGOLD, stroke=INK, r=3, lw=0.8)
        c.setFont("BodyB", 11)
        c.setFillColor(PURPLE)
        c.drawCentredString(x + bw2 / 2, y - 17, chr(65 + (i + 3) % 26))
        c.setFillColor(INK)
        c.drawCentredString(x + bw2 / 2, y - 38, chr(65 + i))
    c.setFont("Body", 9)
    c.setFillColor(GREY)
    c.drawString(M, y - 58, "code letter (top)  ->  real letter (bottom)")
    y -= 80
    enc = shift(MSG2, 3)
    words = enc.split(" ")
    box, gap = 30, 4
    line1 = " ".join(words[:3])
    line2 = " ".join(words[3:])
    for ln in (line1, line2):
        items = []
        for ch in ln:
            items.append(None if ch == " " else ("," if ch == "," else ch))
        code_line(c, items, M + 10, y, box, gap, False)
        y -= 70
    para(c, "What do you think this message means? Talk about it with a grown-up!", M, y, W - 2 * M,
         "Body", 11.5, color=GREY)
    tip(c, "Did you know? The very first bitcoin payment ever was sent by Satoshi Nakamoto to a "
           "cypherpunk called Hal Finney, in January 2009. Can you guess who Hal the panther "
           "is named after?", M + 70, fill=LIGHTPURPLE, icon="hal", height=64)
    end_page(c)


# ---------- privacy
SHARE_ITEMS = [
    ("Your nym", True),
    ("Your private key (nsec)", False),
    ("Your home address", False),
    ("Your favourite hero", True),
    ("Your password", False),
    ("Your npub (your public Nostr key)", True),
    ("Your seed phrase (a wallet's 12 or 24 secret words)", False),
    ("A Lightning invoice QR code, so a friend can pay you", True),
    ("Your real name and your school", False),
    ("A photo of your face", False),
]


def page_privacy(c):
    y = header(c, "Cypherpunk Privacy Quest", level=1, kind="Privacy")
    # what is a cypherpunk
    text = ("Cypherpunks write code to protect people's privacy and freedom, just like Satoshi and Hal in our "
            "story. In 1993 a cypherpunk called Eric Hughes wrote: \"Privacy is the power to selectively reveal "
            "oneself to the world.\" That means YOU choose what to share, and who to share it with.")
    tw = W - 2 * M - 130
    th = para_height(text, tw, "Body", 12.5) + 40
    label_box(c, M, y - th, W - 2 * M, th, fill=LIGHTPURPLE, stroke=LIGHTPURPLE, r=16)
    c.setFont("Title", 17)
    c.setFillColor(PURPLE)
    c.drawString(M + 16, y - 26, "What is a cypherpunk?")
    para(c, text, M + 16, y - 34, tw, "Body", 12.5)
    hero_img(c, "satoshi", W - M - 116, y - th + 8, 52, th - 16)
    hero_img(c, "hal", W - M - 62, y - th + 8, 52, th - 16)
    y -= th + 16
    # share or keep secret
    c.setFont("Title", 17)
    c.setFillColor(PINK)
    c.drawString(M, y - 16, "Online: share it or keep it secret?")
    y = para(c, "Tick one box for each. When in doubt, keep it secret and ask a grown-up!", M, y - 22,
             W - 2 * M, "Body", 12) - 6
    rh = 27
    col1 = W - 2 * M - 200
    label_box(c, M, y - rh * (len(SHARE_ITEMS) + 1), W - 2 * M, rh * (len(SHARE_ITEMS) + 1), fill=white,
              stroke=INK, r=10, lw=1.6)
    c.setFont("BodyB", 12)
    c.setFillColor(INK)
    c.drawCentredString(M + col1 + 50, y - 18, "OK to share")
    c.drawCentredString(M + col1 + 150, y - 18, "Keep secret!")
    for i, (item, _) in enumerate(SHARE_ITEMS):
        ry = y - (i + 2) * rh
        if i % 2 == 0:
            c.setFillColor(LIGHTGOLD)
            c.rect(M + 1, ry, W - 2 * M - 2, rh, stroke=0, fill=1)
        c.setFillColor(INK)
        c.setFont("Body", 12)
        c.drawString(M + 14, ry + 9, item)
        label_box(c, M + col1 + 43, ry + 7, 14, 14, fill=white, r=3, lw=1.2)
        label_box(c, M + col1 + 143, ry + 7, 14, 14, fill=white, r=3, lw=1.2)
    c.setStrokeColor(FAINT)
    c.setLineWidth(1)
    c.line(M + col1, y, M + col1, y - rh * (len(SHARE_ITEMS) + 1))
    c.line(M + col1 + 100, y, M + col1 + 100, y - rh * (len(SHARE_ITEMS) + 1))
    y -= rh * (len(SHARE_ITEMS) + 1) + 16
    # keys explained
    text2 = ("Nostr is how people chat and post in the Lightning Piggy app. You don't need an email address or "
             "phone number: you get two keys instead. Your npub is like your letterbox: anyone can know it and "
             "send you notes. Your nsec is the key that opens it. Never share it with anyone! If you lose it, you "
             "cannot get your account back, so a grown-up should help you keep a backup somewhere safe.")
    th2 = para_height(text2, W - 2 * M - 110, "Body", 12) + 38
    th2 = min(th2, y - M - 4)
    label_box(c, M, y - th2, W - 2 * M, th2, fill=LIGHTPINK, stroke=LIGHTPINK, r=16)
    c.setFont("Title", 17)
    c.setFillColor(PURPLE)
    c.drawString(M + 16, y - 24, "Your keys, explained")
    para(c, text2, M + 16, y - 30, W - 2 * M - 110, "Body", 12)
    key_icon(c, W - M - 48, y - th2 / 2, 44)
    end_page(c)


# ---------- workshop pages (from lightningpiggy.com/community/educators)
PARTS = [
    ("ESP32 board", "The tiny computer: the piggy's brain"),
    ("Screen", "Shows how many sats you have saved"),
    ("USB-C cable", "Gives the piggy power"),
    ("WiFi", "Connects the piggy to the internet"),
    ("Wallet", "Where the sats really live (the piggy only watches it)"),
    ("Case", "Keeps the parts safe, and makes it look like a pig!"),
    ("Lightning Address or QR code", "Lets family and friends send you sats"),
]
PARTS_SHOWN = [3, 5, 0, 6, 1, 4, 2]  # job printed in row j is PARTS[PARTS_SHOWN[j]]
FLOW = ["A friend scans your piggy's QR code", "Sats zoom across the Lightning Network",
        "The sats land in your wallet", "Your piggy's screen shows the new total"]
FLOW_SHOWN = [2, 0, 3, 1]


def num_circle(c, x, y, r=11, text=None, fill=white):
    c.setFillColor(fill)
    c.setStrokeColor(INK)
    c.setLineWidth(1.3)
    c.circle(x, y, r, stroke=1, fill=1)
    if text:
        c.setFillColor(INK)
        c.setFont("BodyB", 11)
        c.drawCentredString(x, y - 4, text)


def section_title(c, text, y, color=PURPLE, size=17):
    c.setFont("Title", size)
    c.setFillColor(color)
    c.drawString(M, y - size, text)
    return y - size - 8


def page_how_it_works(c):
    y = header(c, "How a Lightning Piggy Works", level=2, kind="Build workshop",
                subtitle="A Lightning Piggy is a tiny computer that watches a wallet and shows the sats inside. "
                         "At a Group Build Workshop, builders put one together in about an hour!")
    y = section_title(c, "1. Match each part to its job", y - 6)
    c.setFont("Body", 11)
    c.setFillColor(GREY)
    c.drawString(M, y - 8, "Draw a line from each part to the job it does.")
    y -= 22
    rh = 40
    lw, rx = 190, M + 260
    rw = W - M - rx
    for i, (part, _) in enumerate(PARTS):
        ry = y - (i + 1) * rh + 6
        label_box(c, M, ry, lw, rh - 10, fill=LIGHTGOLD, r=8, lw=1.3)
        c.setFont("BodyB", fit_size(part, "BodyB", 12, lw - 20))
        c.setFillColor(INK)
        c.drawString(M + 10, ry + (rh - 10) / 2 - 4, part)
        c.setFillColor(INK)
        c.circle(M + lw + 10, ry + (rh - 10) / 2, 3.5, stroke=0, fill=1)
        job = PARTS[PARTS_SHOWN[i]][1]
        label_box(c, rx, ry, rw, rh - 10, fill=LIGHTPURPLE, r=8, lw=1.3)
        c.circle(rx - 10, ry + (rh - 10) / 2, 3.5, stroke=0, fill=1)
        c.setFillColor(INK)
        c.setFont("BodyB", 11.5)
        c.setFillColor(PURPLE)
        c.drawString(rx + 10, ry + (rh - 10) / 2 - 4, "ABCDEFG"[i])
        c.setFillColor(INK)
        c.setFont("Body", fit_size(job, "Body", 11.5, rw - 40))
        c.drawString(rx + 28, ry + (rh - 10) / 2 - 4, job)
    y -= len(PARTS) * rh + 18
    y = section_title(c, "2. Follow the sats!", y)
    c.setFont("Body", 11)
    c.setFillColor(GREY)
    c.drawString(M, y - 8, "Number the boxes 1 to 4 to show how sats travel to your piggy.")
    y -= 22
    bw = (W - 2 * M - 3 * 12) / 4
    bh = 78
    for j, k in enumerate(FLOW_SHOWN):
        bx = M + j * (bw + 12)
        label_box(c, bx, y - bh, bw, bh, fill=white, r=12, lw=1.6)
        num_circle(c, bx + bw - 16, y - 16)
        para(c, FLOW[k], bx + 10, y - 30, bw - 20, "Body", 11)
    y -= bh + 16
    y = tip(c, "Lightning Piggy is open source: anyone can read its code, build one and help make it better. "
               "Ask a grown-up if there is a build workshop or maker space near you!", y, icon="piggy")
    end_page(c)


def page_build_challenge(c):
    y = header(c, "Piggy Build Challenge", level=2, kind="Design & build",
                subtitle="Design a piggy bank case for a Lightning Piggy device. You can build it from "
                         "cardboard, clay or recycled things. Plan it here first!")
    gap = 14
    bw = (W - 2 * M - gap) / 2
    bh = 250
    for i, t in enumerate(["Front view", "Side view"]):
        bx = M + i * (bw + gap)
        label_box(c, bx, y - bh, bw, bh, fill=white, r=16, lw=2)
        c.setFont("Title", 15)
        c.setFillColor(PINK)
        c.drawString(bx + 14, y - 24, t)
    bolt(c, M + bw - 24, y - 22, 22, fill=None)
    y -= bh + 16
    c.setFont("BodyB", 13)
    c.setFillColor(INK)
    c.drawString(M, y - 12, "My case is called:")
    c.setLineWidth(1)
    c.line(M + 130, y - 14, W - M, y - 14)
    y -= 34
    cols = [("My materials", ["Cardboard", "Clay", "Recycled boxes or bottles", "Tape and glue", "Paint",
                              "Something else: ____________"]),
            ("Designer checklist", ["A window, so you can see the screen", "A hole for the USB-C cable",
                                    "A way to open it, to fix things", "Strong enough to carry",
                                    "A lightning bolt somewhere!", "It looks like a hero"])]
    for i, (t, items) in enumerate(cols):
        cx = M + i * (bw + gap)
        c.setFont("Title", 15)
        c.setFillColor(PURPLE)
        c.drawString(cx, y - 15, t)
        for j, it in enumerate(items):
            iy = y - 40 - j * 24
            label_box(c, cx, iy - 2, 13, 13, fill=white, r=3, lw=1.2)
            c.setFont("Body", 12)
            c.setFillColor(INK)
            c.drawString(cx + 20, iy, it)
    y -= 40 + 6 * 24 + 10
    tip(c, "Ask a grown-up to help with scissors and glue. If you share a photo of your build online, show the "
           "piggy, not your face or your home!", y, icon="hodlnaut")
    end_page(c)


PIP_WORDS = ["PIGGY", "BOLT", "COIN", "OWL", "MOON", "ZAP", "ACORN", "STORM",
             "HOLE", "MAP", "CAT", "RABBIT", "TREE", "KEY", "STAR", "NUT"]


def page_randomness(c):
    y = header(c, "Piggy Pips: Randomness Lab", level=2, kind="Bitcoin keys",
                subtitle="A Bitcoin key starts with a secret number that nobody can guess. At the Piggy Pips "
                         "workshop, smart savers make one by drawing words from a bowl. Let's try with a coin!")
    y = section_title(c, "1. Flip a coin 24 times", y - 4)
    c.setFont("Body", 11)
    c.setFillColor(GREY)
    c.drawString(M, y - 8, "Write H for heads or T for tails. Never pick the side you like: let the coin decide!")
    y -= 20
    box = (W - 2 * M) / 12
    for i in range(24):
        bx = M + (i % 12) * box
        by = y - 30 - (i // 12) * 34
        label_box(c, bx + 3, by, box - 6, 28, fill=LIGHTGOLD, r=5, lw=1.1)
    y -= 30 + 34 + 12
    c.setFont("BodyB", 12)
    c.setFillColor(INK)
    c.drawString(M, y - 12, "Heads:")
    c.drawString(M + 140, y - 12, "Tails:")
    c.line(M + 50, y - 14, M + 110, y - 14)
    c.line(M + 186, y - 14, M + 246, y - 14)
    c.setFont("Body", 11)
    c.drawString(M + 270, y - 12, "Did you get exactly 12 each? Why not?")
    y -= 34
    y = section_title(c, "2. Make a practice secret", y)
    y = para(c, "Flip 4 times for each word. Heads scores the number above the box; tails scores 0. Add up "
                "your score and find your word in the list.", M, y, W - 2 * M, "Body", 11.5) - 6
    # word list 4 x 4
    cw = (W - 2 * M) / 8
    for i, wd in enumerate(PIP_WORDS):
        cx = M + (i % 8) * cw
        cy = y - 22 - (i // 8) * 24
        label_box(c, cx + 2, cy, cw - 4, 21, fill=LIGHTPURPLE, stroke=LIGHTPURPLE, r=5)
        c.setFont("BodyB", 10)
        c.setFillColor(PURPLE)
        c.drawString(cx + 7, cy + 6.5, str(i))
        c.setFillColor(INK)
        c.setFont("Body", 10)
        c.drawString(cx + 24, cy + 6.5, wd)
    y -= 2 * 24 + 14
    for r in range(3):
        ry = y - 28 - r * 36
        c.setFont("BodyB", 12)
        c.setFillColor(INK)
        c.drawString(M, ry + 8, f"Word {r + 1}:")
        for k, v in enumerate([8, 4, 2, 1]):
            bx = M + 70 + k * 44
            label_box(c, bx, ry, 34, 26, fill=white, r=5, lw=1.2)
            if r == 0:
                c.setFont("Body", 9)
                c.setFillColor(GREY)
                c.drawCentredString(bx + 17, ry + 30, str(v))
        c.setFont("BodyB", 13)
        c.setFillColor(INK)
        c.drawString(M + 252, ry + 8, "=")
        label_box(c, M + 268, ry, 40, 26, fill=white, r=5, lw=1.2)
        c.drawString(M + 318, ry + 8, "->")
        c.setLineWidth(1)
        c.line(M + 342, ry + 4, W - M, ry + 4)
    y -= 28 + 2 * 36 + 18
    warn = ("PRACTICE ONLY! This is a game. Never use words from this book, or words made while other people "
            "are watching, for a real wallet. A real Bitcoin seed is made alone, with a trusted grown-up, and is "
            "never typed into a phone, a computer or a website.")
    th = para_height(warn, W - 2 * M - 70, "BodyB", 11.5) + 18
    label_box(c, M, y - th, W - 2 * M, th, fill=HexColor("#FFE3E3"), stroke=HexColor("#E53935"), r=12, lw=1.6)
    key_icon(c, M + 30, y - th / 2, 34)
    para(c, warn, M + 58, y - 9, W - 2 * M - 70, "BodyB", 11.5, color=HexColor("#B71C1C"))
    y -= th + 14
    y = section_title(c, "3. Mind-blowing maths", y)
    qs = ["a) With 16 words, how many different 2-word secrets can you make? (16 x 16)",
          "b) How many different 3-word secrets?",
          "c) Each real Bitcoin word is like 11 coin flips. How many flips for 11 words?"]
    for i, q in enumerate(qs):
        qy = y - 10 - i * 28
        c.setFont("Body", 11.5)
        c.setFillColor(INK)
        c.drawString(M, qy - 8, q)
        label_box(c, W - M - 60, qy - 14, 60, 22, fill=white, r=5, lw=1.2)
    end_page(c)


def page_magic_numbers(c):
    y = header(c, "Bitcoin's Magic Numbers", level=3, kind="Maths",
                subtitle="Bitcoin runs on a few clever numbers that never change. Nobody is in charge of them: "
                         "not a king, not a bank, not a president. Work them out!")
    y = section_title(c, "1. Bitcoin's heartbeat", y - 4)
    y = para(c, "All over the world, a new block of Bitcoin payments is added about every 10 minutes, "
                "day and night.", M, y, W - 2 * M - 10, "Body", 12) - 4
    qs = [("a) How many blocks in one hour?", "blocks"), ("b) How many blocks in one day? (24 hours)", "blocks"),
          ("c) How many blocks in two weeks? (14 days)", "blocks")]
    for i, (q, unit) in enumerate(qs):
        qy = y - 8 - i * 30
        c.setFont("Body", 12)
        c.setFillColor(INK)
        c.drawString(M + 6, qy - 10, q)
        answer_box(c, W - M - 150, qy - 16, 90, 24)
        c.drawString(W - M - 52, qy - 10, unit)
    y -= 3 * 30 + 6
    y = para(c, "Your answer to c) is special: every two weeks, Bitcoin checks itself and makes its puzzle "
                "harder or easier, to keep the heartbeat steady. A thermostat with nobody's hand on the dial!",
             M + 6, y, W - 2 * M - 12, "Body", 11, color=GREY) - 10
    y = section_title(c, "2. The halving staircase", y)
    y = para(c, "Miners who add a block earn new bitcoin. Every 210,000 blocks (about 4 years) that reward is "
                "cut in half. Fill in the steps!", M, y, W - 2 * M - 10, "Body", 12) - 6
    steps = ["50", "25", "", "", ""]
    sw, sh, step = 92, 30, 16
    base = y - (sh + 4 * step) - 4
    for i, s in enumerate(steps):
        sx = M + 10 + i * (sw + 10)
        hgt = sh + (4 - i) * step
        label_box(c, sx, base, sw, hgt, fill=LIGHTGOLD if s else white, r=6, lw=1.4)
        if s:
            c.setFont("BodyB", 14)
            c.setFillColor(INK)
            c.drawCentredString(sx + sw / 2, base + hgt - 20, s)
        c.setFont("Body", 9)
        c.setFillColor(GREY)
        c.drawCentredString(sx + sw / 2, base - 12, f"Era {i + 1}")
    y = base - 26
    y = section_title(c, "3. Where does 21 million come from?", y)
    y = para(c, "Add up the staircase forever (50 + 25 + 12.5 + ...) and you get closer and closer to 100, "
                "but never past it. Each era has 210,000 blocks.", M, y, W - 2 * M - 10, "Body", 12) - 4
    c.setFont("BodyB", 13)
    c.setFillColor(INK)
    c.drawString(M + 6, y - 18, "100  x  210,000  =")
    answer_box(c, M + 150, y - 26, 130, 26)
    c.drawString(M + 290, y - 18, "bitcoin, and not one more!")
    y -= 44
    y = section_title(c, "4. The shrinking treasure", y)
    y = para(c, "In era 1, miners dug up 10,500,000 bitcoin. Each era digs up half as much as the one before.",
             M, y, W - 2 * M - 10, "Body", 12) - 4
    for i, q in enumerate(["a) Era 2:", "b) Era 3:"]):
        qy = y - 8 - i * 30
        c.setFont("Body", 12)
        c.setFillColor(INK)
        c.drawString(M + 6, qy - 10, q)
        answer_box(c, M + 80, qy - 16, 130, 24)
        c.drawString(M + 220, qy - 10, "bitcoin")
    y -= 2 * 30 + 10
    tip(c, "Did you know? A well-shuffled pack of cards is almost certainly in an order that has never existed "
           "before! Huge random numbers keep Bitcoin keys safe.", y + 4, icon="satoshi")
    end_page(c)


# ---------- treasure map
MAP_N = 8
MAP_TREES = ["A1", "B1", "A2", "G6", "H6", "G7", "C8", "D8", "H1"]
MAP_MOUNT = ["E1", "F1", "F2"]
MAP_ITEMS = {"E5": "hole", "G2": "satoshi", "D3": "hodlnaut", "B7": "rabbit", "H8": "chest"}
PIGLETS = ["C2", "F4", "A5", "E7"]


def cell_xy(code, x0, y0, cell):
    col = ord(code[0]) - 65
    row = int(code[1:]) - 1
    return x0 + col * cell, y0 + (MAP_N - 1 - row) * cell


def draw_map(c, x0, y0, cell, answers=False):
    size = cell * MAP_N
    label_box(c, x0, y0, size, size, fill=HexColor("#F6E7C1"), stroke=INK, r=4, lw=2)
    # river
    c.saveState()
    c.setStrokeColor(HexColor("#7CC6F2"))
    c.setLineWidth(cell * 0.45)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(x0, y0 + size * 0.38)
    p.curveTo(x0 + size * 0.3, y0 + size * 0.55, x0 + size * 0.5, y0 + size * 0.12, x0 + size, y0 + size * 0.3)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()
    for t in MAP_TREES:
        x, y = cell_xy(t, x0, y0, cell)
        tree(c, x + cell / 2, y + cell * 0.08, cell * 0.66)
    for mnt in MAP_MOUNT:
        x, y = cell_xy(mnt, x0, y0, cell)
        p = c.beginPath()
        p.moveTo(x + cell * 0.1, y + cell * 0.15)
        p.lineTo(x + cell * 0.5, y + cell * 0.9)
        p.lineTo(x + cell * 0.9, y + cell * 0.15)
        p.close()
        c.setFillColor(HexColor("#A79BB8"))
        c.setStrokeColor(INK)
        c.setLineWidth(1.4)
        c.drawPath(p, stroke=1, fill=1)
    for code, what in MAP_ITEMS.items():
        x, y = cell_xy(code, x0, y0, cell)
        if what == "hole":
            c.setFillColor(HexColor("#2A1D12"))
            c.ellipse(x + cell * 0.12, y + cell * 0.25, x + cell * 0.88, y + cell * 0.7, stroke=1, fill=1)
        elif what == "chest":
            c.setFillColor(HexColor("#B8742A"))
            c.rect(x + cell * 0.15, y + cell * 0.2, cell * 0.7, cell * 0.45, stroke=1, fill=1)
            c.setFillColor(GOLD)
            c.rect(x + cell * 0.42, y + cell * 0.36, cell * 0.16, cell * 0.14, stroke=1, fill=1)
        else:
            hero_img(c, what, x + 3, y + 3, cell - 6, cell - 6)
    if answers:
        for code in PIGLETS:
            x, y = cell_xy(code, x0, y0, cell)
            hero_img(c, "piggy", x + 3, y + 3, cell - 6, cell - 6)
    c.setStrokeColor(HexColor("#8C7A5B"))
    c.setLineWidth(0.6)
    for i in range(1, MAP_N):
        c.line(x0 + i * cell, y0, x0 + i * cell, y0 + size)
        c.line(x0, y0 + i * cell, x0 + size, y0 + i * cell)
    c.setFillColor(INK)
    fs = max(6, cell * 0.32)
    c.setFont("BodyB", fs)
    for i in range(MAP_N):
        c.drawCentredString(x0 + (i + 0.5) * cell, y0 + size + 4, chr(65 + i))
        c.drawRightString(x0 - 4, y0 + (MAP_N - 1 - i + 0.5) * cell - fs * 0.35, str(i + 1))


def page_map(c):
    y = header(c, "Piglet Treasure Map", level=2, kind="Map reading")
    y = para(c, "In real life, Piglets are hidden treasure tags you can hunt for with the Lightning Piggy app. "
                "Some even hold real sats! Use the letters across the top and the numbers down the side to "
                "find each square. (C2 means column C, row 2.)", M, y, W - 2 * M, "Body", 12)
    cell = 42
    x0 = (W - cell * MAP_N) / 2
    y0 = y - 24 - cell * MAP_N
    draw_map(c, x0, y0, cell)
    colw = (W - 2 * M - 24) / 2
    qy0 = y0 - 14
    qs = [
        "1. Draw a little piglet in each of these squares: C2, F4, A5 and E7.",
        "2. Which square is the rabbit hole in?",
        "3. Who is waiting for you in square G2?",
        "4. Start at the rabbit hole. Go 2 squares up and 1 square left. Who do you meet?",
        "5. How many trees can you count on the map?",
        "6. Which square is the treasure chest in?",
    ]
    for i, q in enumerate(qs):
        qx = M + (i // 3) * (colw + 24)
        if i % 3 == 0:
            qy = qy0
        qy = para(c, q, qx, qy, colw, "Body", 12)
        if not q.startswith("1."):
            label_box(c, qx, qy - 26, 110, 24, fill=white, r=5, lw=1.2)
            qy -= 30
        qy -= 10
    tip(c, "Treasure hunting in real life? Always go with a grown-up, stay safe near roads and water, and never "
           "post where you live.",
        M + 56, fill=LIGHTGOLD, icon="rabbit", height=50)
    end_page(c)


# ---------- crossword
CW_CLUES = {
    "PIGGY": "Our pink hero who saves sats",
    "SATOSHI": "The wise owl in the Chamber of Answers",
    "HAL": "The panther who writes code with Satoshi",
    "TOROGOZ": "Colourful songbird that leads Piggy to a new world",
    "HODLNAUT": "Space cat who gives Piggy a lightning-bolt headlight",
    "RABBIT": "Orange-eyed and white, it knows the hole very well",
    "MAP": "What the rabbit gives Piggy to find the way",
    "SATS": "Tiny pieces of a bitcoin",
    "LIGHTNING": "It struck the truck during the big storm",
    "WALLET": "Where your bitcoin are kept safe",
    "SCHIFTY": "Golden monkey who wanted to swap for a lump of rock",
    "ANTS": "Craig sent Piggy towards a nest of killer ...",
    "CODE": "Satoshi and Hal are busy writing this",
    "NYM": "A made-up name you use online instead of your real name",
}
CW = {}


def crossword_numbers(layout):
    starts = {}
    for w, x, y, h in layout:
        starts.setdefault((x, y), []).append((w, h))
    nums = {}
    n = 0
    for (x, y) in sorted(starts, key=lambda p: (p[1], p[0])):
        n += 1
        nums[(x, y)] = n
    return nums


def draw_crossword(c, x0, ytop, cell, solved=False):
    layout, gw, gh = CW["layout"]
    nums = crossword_numbers(layout)
    cells = {}
    for w, x, y, h in layout:
        for i, ch in enumerate(w):
            cells[(x + i, y) if h else (x, y + i)] = ch
    for (cx, cy), ch in cells.items():
        px, py = x0 + cx * cell, ytop - (cy + 1) * cell
        c.setFillColor(white)
        c.setStrokeColor(INK)
        c.setLineWidth(1.3)
        c.rect(px, py, cell, cell, stroke=1, fill=1)
        if (cx, cy) in nums:
            c.setFillColor(PURPLE)
            c.setFont("BodyB", max(5, cell * 0.3))
            c.drawString(px + 1.5, py + cell - cell * 0.32, str(nums[(cx, cy)]))
        if solved:
            c.setFillColor(PINK)
            c.setFont("BodyB", cell * 0.6)
            c.drawCentredString(px + cell / 2, py + cell * 0.2, ch)
    return nums


def page_crossword(c):
    CW["layout"] = PZ.make_crossword(list(CW_CLUES), 3)
    layout, gw, gh = CW["layout"]
    y = header(c, "Lightning Crossword", level=3, kind="Crossword",
                subtitle="Use the clues to fill in the grid. Most of the answers are in the origin story!")
    cell = min((W - 2 * M) / gw, (y - M - 230) / gh, 34)
    x0 = (W - cell * gw) / 2
    nums = draw_crossword(c, x0, y - 6, cell)
    y -= gh * cell + 22
    across = sorted([(nums[(x, yy)], w) for w, x, yy, h in layout if h])
    down = sorted([(nums[(x, yy)], w) for w, x, yy, h in layout if not h])
    colw = (W - 2 * M - 20) / 2
    for ci, (name, lst) in enumerate([("Across", across), ("Down", down)]):
        cx = M + ci * (colw + 20)
        cy = y
        c.setFont("Title", 16)
        c.setFillColor(PINK)
        c.drawString(cx, cy - 16, name)
        cy -= 24
        for n, w in lst:
            cy = para(c, f"{n}. {CW_CLUES[w]} ({len(w)})", cx, cy, colw, "Body", 11, leading=13.5)
            cy -= 3
    end_page(c)


# ---------- quiz
QUIZ = [
    ("How many sats are in 1 bitcoin?", ["100", "1,000,000", "100,000,000"], 2),
    ("How many bitcoin will there ever be?", ["21 million", "As many as people want", "1 billion"], 0),
    ("Who created Bitcoin?", ["Someone using the nym Satoshi Nakamoto", "A big bank", "Schifty the monkey"], 0),
    ("Where are the bitcoin of a Lightning Piggy really kept?",
     ["Inside the piggy's tummy", "In the wallet it is connected to", "Under the bed"], 1),
    ("\"Not your keys, not your coins\" means...",
     ["If someone else holds your keys, they really control your coins", "Keys are made of coins",
      "Never lose your house keys"], 0),
    ("What is a nym?",
     ["A made-up name you use online, so you don't have to share your real name", "A kind of sandwich",
      "Your password"], 0),
    ("Who should you share your private key (nsec) or seed phrase with?",
     ["Nobody, not even your best friend", "Your best friend", "Anyone who asks nicely"], 0),
    ("On Nostr, who is in charge of your account?",
     ["You are, because you hold the keys", "The company that made the app", "Whoever has the most followers"], 0),
    ("Lightning Piggy is \"open source\". That means...",
     ["Anyone can see, learn from and improve its code", "Its lid is always open", "It's only open on Sundays"], 0),
]


def page_quiz(c):
    y = header(c, "Smart Saver Quiz", level=3, kind="Quiz",
                subtitle="Tick the right answer. Some of these were in the book... and some you might need to "
                         "ask a grown-up about!")
    rh = (y - M - 4) / len(QUIZ)
    for i, (q, opts, _) in enumerate(QUIZ):
        ry = y - (i + 1) * rh
        label_box(c, M, ry + 3, W - 2 * M, rh - 6, fill=LIGHTPURPLE if i % 2 == 0 else LIGHTGOLD,
                  stroke=LIGHTPURPLE if i % 2 == 0 else LIGHTGOLD, r=12)
        c.setFont("BodyB", 12.5)
        c.setFillColor(INK)
        c.drawString(M + 12, ry + rh - 22, f"{i + 1}. {q}")
        fs = 10.5
        total = sum(pdfmetrics.stringWidth(o, "Body", fs) + 40 for o in opts)
        stacked = total > W - 2 * M - 20
        ox = M + 14
        for j, o in enumerate(opts):
            oy = ry + rh - 40 - j * 13.5 if stacked else ry + 12
            label_box(c, ox, oy, 11, 11, fill=white, r=3, lw=1.1)
            c.setFont("Body", fs)
            c.setFillColor(INK)
            c.drawString(ox + 17, oy + 1.5, o)
            if not stacked:
                ox += pdfmetrics.stringWidth(o, "Body", fs) + 40
    end_page(c)


# ---------- creative pages
def page_draw_hero(c):
    y = header(c, "Invent Your Own Lightning Hero", level=1, kind="Character Design Challenge",
                subtitle="Lightning Piggy escaped down a rabbit hole and found freedom. Invent a new hero for his "
                         "story! Give it a lightning bolt, big friendly eyes and a sign that shows its sats.")
    box_h = y - M - 150
    label_box(c, M, M + 140, W - 2 * M, box_h, fill=white, stroke=INK, r=18, lw=2.2)
    # sats sign template in the middle bottom
    sx, sy = W / 2 - 50, M + 175
    label_box(c, sx, sy, 100, 54, fill=white, stroke=INK, r=8, lw=2)
    c.setFont("BodyB", 18)
    c.setFillColor(INK)
    c.drawCentredString(W / 2, sy + 30, "21,000")
    c.setFont("BodyB", 13)
    c.drawCentredString(W / 2, sy + 12, "sats")
    bolt(c, W / 2, M + 140 + box_h - 60, 60, fill=None, lw=2)
    c.setFont("Body", 10)
    c.setFillColor(GREY)
    c.drawCentredString(W / 2, sy - 16, "Draw your hero holding this sign!")
    fields = ["My hero's nym:", "What animal is it?", "Its superpower:", "What is it saving sats for?"]
    for i, f in enumerate(fields):
        fx = M + (i % 2) * ((W - 2 * M) / 2)
        fy = M + 100 - (i // 2) * 44
        c.setFont("BodyB", 12)
        c.setFillColor(INK)
        c.drawString(fx, fy, f)
        c.setLineWidth(1)
        c.line(fx, fy - 20, fx + (W - 2 * M) / 2 - 20, fy - 20)
    end_page(c)


CARD_ART = ["lightning-bee.png", "lightning-whale.png", "wise-owl.png", "lightning-cat.png"]
CARD_GRAD = [("#FFB300", "#FF6F00"), ("#00B4DB", "#0083B0"), ("#3A2D8F", "#1B1446"), ("#FF2D95", "#9B40FF")]


def page_card(c):
    y = header(c, "Design a Wallet Card", level=2, kind="Design",
                subtitle="In the Lightning Piggy phone app, every wallet gets its own card design, like the "
                         "Bee, the Whale and the Wise Owl. Now it's your turn to be the designer!")
    # examples
    ew = (W - 2 * M - 30) / 4
    eh = ew * 200 / 360
    for i, f in enumerate(CARD_ART):
        x = M + i * (ew + 10)
        gradient_rrect(c, x, y - eh, ew, eh, 8, HexColor(CARD_GRAD[i][0]), HexColor(CARD_GRAD[i][1]))
        p = os.path.join(CACHE, "card_" + f)
        if not os.path.exists(p):
            src = Image.open(os.path.join(REPO, "lightning-piggy-mobile/assets/images", f)).convert("RGBA")
            src.thumbnail((480, 480), Image.LANCZOS)
            src.save(p)
        im = Image.open(p)
        ah = eh
        aw = ah * im.width / im.height
        c.saveState()
        pp = c.beginPath()
        pp.roundRect(x, y - eh, ew, eh, 8)
        c.clipPath(pp, stroke=0, fill=0)
        c.drawImage(p, x + ew - aw * 0.85, y - eh, aw, ah, mask="auto")
        c.restoreState()
        c.setFillColor(white)
        c.setFont("BodyB", 8)
        c.drawString(x + 6, y - 14, "My Wallet")
        c.setFont("BodyB", 11)
        c.drawString(x + 6, y - 30, "21,000 sats")
    y -= eh + 16
    y = para(c, "Designer rules: put your character on the RIGHT, so the balance on the left is easy to read. "
                "Use bold black outlines, big eyes and lots of colourful paint splatters!", M, y, W - 2 * M,
             "Body", 12)
    y -= 10
    cw = W - 2 * M
    ch = cw * 200 / 360
    for k in range(2):
        if y - ch < M + 10:
            ch = y - M - 10
            cw = ch * 360 / 200
        cx = (W - cw) / 2
        label_box(c, cx, y - ch, cw, ch, fill=white, stroke=INK, r=20, lw=2.4)
        c.setFillColor(GREY)
        c.setFont("BodyB", 14)
        c.drawString(cx + 20, y - 34, "Card name: ____________")
        c.setFont("Title", 26)
        c.setFillColor(FAINT)
        c.drawString(cx + 20, y - 74, "21,000 sats")
        y -= ch + 14
        if y - 120 < M:
            break
    end_page(c)


def page_tracker(c):
    y = header(c, "My Sats Savings Tracker", level=1, kind="Saving",
                subtitle="Saving is a superpower! Pick a goal, then colour in one coin each time you save.")
    c.setFont("BodyB", 13)
    c.setFillColor(INK)
    c.drawString(M, y - 16, "I'm saving for:")
    c.line(M + 104, y - 18, W - M, y - 18)
    c.drawString(M, y - 44, "Each coin =")
    c.line(M + 84, y - 46, M + 150, y - 46)
    c.drawString(M + 156, y - 44, "sats")
    c.drawString(M + 240, y - 44, "My goal:")
    c.line(M + 300, y - 46, M + 400, y - 46)
    c.drawString(M + 406, y - 44, "sats")
    y -= 62
    gs = min(W - 2 * M - 150, y - M - 240)
    gx = M
    label_box(c, gx, y - gs, gs, gs, fill=LIGHTGOLD, stroke=INK, r=14, lw=1.8)
    cell = (gs - 16) / 10
    n = 0
    for r in range(10):
        for col in range(10):
            n += 1
            cx = gx + 8 + (col + 0.5) * cell
            cy = y - 8 - (r + 0.5) * cell
            coin(c, cx, cy, cell * 0.4, fill=white, label=None, lw=1)
            if n % 10 == 0:
                c.setFont("BodyB", 7)
                c.setFillColor(GREY)
                c.drawCentredString(cx, cy - 3, str(n))
    hero_img(c, "piggy", gx + gs + 10, y - gs * 0.55, W - M - gx - gs - 10, gs * 0.55)
    para(c, "Every coin brings you closer to your goal!", gx + gs + 14, y - gs * 0.6, W - M - gx - gs - 16,
         "BodyB", 12, align="center")
    y -= gs + 16
    # chore chart
    c.setFont("Title", 17)
    c.setFillColor(PURPLE)
    c.drawString(M, y - 16, "My chore chart")
    y -= 24
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    rows = 5
    rh = (y - M - 6) / (rows + 1)
    first = 160
    dw = (W - 2 * M - first) / len(days)
    label_box(c, M, y - rh * (rows + 1), W - 2 * M, rh * (rows + 1), fill=white, stroke=INK, r=8, lw=1.6)
    c.setFont("BodyB", 11)
    c.setFillColor(INK)
    c.drawString(M + 10, y - rh + 8, "Chore (and sats)")
    for i, d in enumerate(days):
        c.drawCentredString(M + first + (i + 0.5) * dw, y - rh + 8, d)
    c.setLineWidth(0.8)
    for r in range(1, rows + 1):
        c.line(M, y - r * rh, W - M, y - r * rh)
    for i in range(len(days)):
        c.line(M + first + i * dw, y, M + first + i * dw, y - rh * (rows + 1))
    end_page(c)


def page_certificate(c):
    c.saveState()
    c.linearGradient(0, H, W, 0, (PINK, PURPLE), extend=True)
    c.restoreState()
    label_box(c, M - 6, M - 6, W - 2 * M + 12, H - 2 * M + 12, fill=white, stroke=INK, r=26, lw=3)
    label_box(c, M + 8, M + 8, W - 2 * M - 16, H - 2 * M - 16, fill=white, stroke=GOLD, r=20, lw=3)
    for x, y in [(M + 40, H - M - 40), (W - M - 40, H - M - 40), (M + 40, M + 40), (W - M - 40, M + 40)]:
        bolt(c, x, y, 40)
    c.setFillColor(PINK)
    c.setFont("Title", 40)
    c.drawCentredString(W / 2, H - 130, "Smart Saver")
    c.setFillColor(PURPLE)
    c.drawCentredString(W / 2, H - 175, "Certificate")
    c.setFillColor(INK)
    c.setFont("Body", 15)
    c.drawCentredString(W / 2, H - 225, "This certificate is proudly awarded to the Lightning Hero known as")
    c.setLineWidth(1.5)
    c.line(M + 80, H - 285, W - M - 80, H - 285)
    c.setFont("Body", 10)
    c.setFillColor(GREY)
    c.drawCentredString(W / 2, H - 300, "(write your nym here, not your real name)")
    c.setFillColor(INK)
    para(c, "for finishing the Lightning Piggy Colour, Puzzle & Learn Book. You are now an official "
            "Lightning Hero: a smart saver who knows that every sat counts!",
         M + 70, H - 320, W - 2 * M - 140, "Body", 14, align="center")
    img(c, cover_cast(), M + 40, 230, W - 2 * M - 80, 220)
    c.setFont("Body", 12)
    c.line(M + 60, 170, M + 220, 170)
    c.line(W - M - 220, 170, W - M - 60, 170)
    c.drawCentredString(M + 140, 152, "Date (or block height!)")
    c.drawCentredString(W - M - 140, 152, "Signed with your nym")
    hero_img(c, "piggy", W / 2 - 40, 100, 80, 90)
    c.setFont("Body", 9)
    c.setFillColor(GREY)
    c.drawCentredString(W / 2, 80, "lightningpiggy.com")
    c.showPage()


# ---------- answers
def answers_text():
    a = {}
    a["count"] = ", ".join(f"{v} {k if k != 'piggy' else 'piggie'}s" for k, v in COUNTS.items())
    a["maths1"] = ("1) Piggy 3, Penguin 6, Lion 8.  2) 5 + 3 = 8 sats; 9 - 4 = 5 sats; "
                   "2 x 5 = 10 sats; 10 / 2 = 5 sats each.")
    a["maths2"] = ("a) 50 + 20 = 70 sats  b) 3 x 100 = 300 sats  c) 400 - 150 = 250 sats  d) 7 x 30 = 210 sats  "
                   "e) Neither! Both earn 100 sats (2 x 50 = 5 x 20).  f) 240 / 2 = 120 sats")
    a["maths3"] = ("a) 50,000,000 sats  b) 100,000 sats  c) 210,000 sats = 0.0021 BTC  d) 14 weeks  "
                   "e) 500 sats  f) 21 sats  g) 21,000,000 x 100,000,000 / 8,000,000,000 = 262,500 sats each")
    a["codes"] = f"Code 1: {MSG1}.  Code 2: {MSG2}. It means: if someone else holds the keys to your " \
                 f"bitcoin, they control it. Holding your own keys keeps your coins truly yours."
    a["map"] = ("1) See the map.  2) E5  3) Satoshi  4) Hodlnaut (E5 -> E3 -> D3)  "
                f"5) {len(MAP_TREES)} trees  6) H8")
    order = {si: n for n, si in enumerate(sorted(ORDER_SHOWN), start=1)}
    a["order"] = "Top-left to bottom-right: " + ", ".join(str(order[si]) for si in ORDER_SHOWN)
    a["shadow"] = "Piggy -> 3rd shadow, Hodlnaut -> 5th, Torogoz -> 4th, Satoshi -> 2nd, White Rabbit -> 1st."
    a["spot"] = ("The sun is orange; a cloud is missing; the small tree by the rabbit is gone; a coin is missing; "
                 "there is an extra lightning bolt; the big tree is pink; the pink flower is gone.")
    letters = "abc"
    a["quiz"] = "  ".join(f"{i + 1}) {letters[q[2]]}" for i, q in enumerate(QUIZ))
    a["privacy"] = ("OK to share: " + ", ".join(t for t, ok in SHARE_ITEMS if ok) + ".  Keep secret: "
                    + ", ".join(t for t, ok in SHARE_ITEMS if not ok) + ".")
    a["works"] = ("1) " + ", ".join(f"{p} -> {'ABCDEFG'[PARTS_SHOWN.index(i)]}" for i, (p, _) in
                                     enumerate(PARTS)) + ".  2) "
                  + ", ".join(str(FLOW_SHOWN[j] + 1) for j in range(4)) + " (left to right).")
    a["pips"] = (f"1) Any answer is right! Random flips are rarely exactly half and half.  "
                 f"3) a) {16 * 16} b) {16 ** 3:,} c) {11 * 11} flips")
    a["magic"] = (f"1) a) {60 // 10} b) {6 * 24} c) {6 * 24 * 14:,} blocks  2) 50, 25, 12.5, 6.25, 3.125  "
                  f"3) {100 * 210_000:,}  4) a) {10_500_000 // 2:,} b) {10_500_000 // 4:,} bitcoin")
    a["meet"] = "Craig the rat: he sent the piggy the wrong way, towards the killer ants."
    return a


def ans_title(c, x, y, t):
    c.setFont("Title", 14)
    c.setFillColor(PURPLE)
    c.drawString(x, y - 14, t)
    return y - 20


def page_answers(c):
    A = answers_text()
    # page 1: mazes, word searches, sudoku
    y = header(c, "Answers (part 1)", kind="No peeking... unless you're done!")
    colw = (W - 2 * M - 20) / 2
    for i, name in enumerate(["easy", "hard"]):
        opened, cols, rows, path = MAZES[name]
        x = M + i * (colw + 20)
        yy = ans_title(c, x, y, "Maze: " + ("the rabbit hole" if name == "easy" else "the deep tunnels"))
        cell = min(colw / cols, 200 / rows)
        draw_maze(c, opened, cols, rows, x, yy - rows * cell - 4, cell, lw=1, path=path)
    y -= 240
    for i, name in enumerate(["easy", "hard"]):
        x = M + i * (colw + 20)
        yy = ans_title(c, x, y, "Word search: " + ("easy" if name == "easy" else "tricky"))
        draw_ws_answer(c, name, x, yy - 200 - 4, 200)
    y -= 240
    yy = ans_title(c, M, y, "Hero Sudoku")
    s = min(y - 30 - M, 170)
    draw_sudoku(c, "s4", M, yy - 4 - s * 0.8, s * 0.8, solved=True, pictures=False)
    draw_sudoku(c, "s6", M + s * 0.8 + 30, yy - 4 - s, s, solved=True, pictures=False)
    x = M + s * 1.8 + 60
    ans_title(c, x, y, "Dot-to-dot")
    para(c, f"Join all {page_dots.n} dots to reveal Lightning Piggy!", x, yy - 4, W - M - x, "Body", 11)
    ans_title(c, x, yy - 50, "Who's the trickster?")
    para(c, A["meet"], x, yy - 74, W - M - x, "Body", 11)
    end_page(c)
    # page 2: crossword, map, spot the difference
    y = header(c, "Answers (part 2)", kind="Great work, Lightning hero!")
    layout, gw, gh = CW["layout"]
    yy = ans_title(c, M, y, "Lightning Crossword")
    cell = min(colw / gw, 220 / gh)
    draw_crossword(c, M, yy - 4, cell, solved=True)
    x = M + colw + 20
    yy2 = ans_title(c, x, y, "Piglet Treasure Map")
    mc = min(colw / (MAP_N + 0.6), 220 / (MAP_N + 0.6))
    draw_map(c, x + 14, yy2 - 4 - mc * MAP_N - 10, mc, answers=True)
    yb = min(yy - 4 - gh * cell, yy2 - 14 - mc * MAP_N) - 14
    para(c, A["map"], x, yb, colw, "Body", 10.5)
    y = yb - 44
    yy = ans_title(c, M, y, "Spot the 7 Differences")
    sw = W - 2 * M
    shh = (H - M - 64 - 30) / 2 - 30  # same proportions as the puzzle page
    if yy - 4 - shh - 50 < M:
        f = (yy - 4 - 50 - M) / shh
        sw, shh = sw * f, shh * f
    sx = (W - sw) / 2
    draw_scene(c, sx, yy - 4 - shh, sw, shh, 1)
    c.setStrokeColor(HexColor("#E53935"))
    c.setLineWidth(2.5)
    for _, fx, fy in DIFFS:
        c.circle(sx + fx * sw, yy - 4 - shh + fy * shh, shh * 0.1, stroke=1, fill=0)
    para(c, A["spot"], M, yy - 12 - shh, W - 2 * M, "Body", 11)
    end_page(c)
    # page 3: text answers
    y = header(c, "Answers (part 3)", kind="You did it!")
    blocks = [
        ("Match the Shadows", A["shadow"]),
        ("Put the Story in Order", A["order"]),
        ("Count & Find", A["count"]),
        ("Sats Maths: Count & Add", A["maths1"]),
        ("Sats Maths: Chores for Sats", A["maths2"]),
        ("Sats Maths: Big Numbers", A["maths3"]),
        ("Satoshi's Secret Codes", A["codes"]),
        ("Cypherpunk Privacy Quest", A["privacy"]),
        ("How a Lightning Piggy Works", A["works"]),
        ("Piggy Pips: Randomness Lab", A["pips"]),
        ("Bitcoin's Magic Numbers", A["magic"]),
        ("Smart Saver Quiz", A["quiz"]),
    ]
    for t, txt in blocks:
        y = ans_title(c, M, y, t)
        y = para(c, txt, M, y, W - 2 * M, "Body", 11.5) - 8
    end_page(c)
    # page 4: the newer pages
    y = header(c, "Answers (part 4)", kind="Super-smart, Lightning hero!")
    NEW_ANSWERS = [
        ('Swap Shop: The Trading Chain', answers_trade),
        ('Now or Later?', answers_later),
        ('What Makes Good Money?', answers_scarce),
        ("Piggy's Secret Seal", answers_seal),
        ('Spot the Scam!', answers_scam),
        ('Who Finds the Block?', answers_race),
        ('Build a Block', answers_block),
    ]
    fs = 11.5  # shrink the text until every answer fits above the footer
    while fs > 8 and sum(20 + para_height(f(), W - 2 * M, "Body", fs) + 6 for _, f in NEW_ANSWERS) > y - M - 10:
        fs -= 0.25
    for t, f in NEW_ANSWERS:
        y = ans_title(c, M, y, t)
        y = para(c, f(), M, y, W - 2 * M, "Body", fs) - 6
    end_page(c)


# ---------- new page: guide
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


# ---------- new page: trade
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


# ---------- new page: later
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
    a_top, a_h = top - 2, 62          # path A box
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
    c.drawString(mx0 + 48, a_top - a_h + 8, lt)
    answer_box(c, mx0 + 54 + pdfmetrics.stringWidth(lt, "BodyB", 11), a_top - a_h + 3.5, 46, 17)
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


# ---------- new page: scarce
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


# ---------- new page: seal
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


# ---------- new page: scam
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


# ---------- new page: race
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


# ---------- new page: block
# ---------- Build a Block (right after "Who Finds the Block?")
# Part 1: the mempool. 8 waiting slips (letter, from, to, sats, fee); a block has room for 4.
BLOCK_SLIPS = [
    ("A", "Piggy", "Hodlnaut", 120, 5),
    ("B", "Schifty", "Craig", 900, 2),
    ("C", "Satoshi", "Hal", 50, 12),
    ("D", "Kiki", "Toby", 300, 9),
    ("E", "Torogoz", "Piggy", 75, 15),
    ("F", "Rufus", "Satoshi", 500, 3),
    ("G", "Hal", "Kiki", 210, 8),
    ("H", "Toby", "Schifty", 40, 6),
]
BLOCK_ROOM = 4
# Part 2: a little chain. Each block remembers the toy fingerprint (all its sats added up) of the block before.
BLOCK_CHAIN = [
    [("Satoshi", "Hal", 120), ("Kiki", "Toby", 45), ("Piggy", "Hodlnaut", 80)],
    [("Torogoz", "Kiki", 60), ("Hal", "Craig", 90), ("Rufus", "Piggy", 100)],
    [("Toby", "Satoshi", 25), ("Schifty", "Rufus", 70), ("Hodlnaut", "Torogoz", 15)],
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


# ------------------------------------------------------------------ assemble
def build():
    c = canvas.Canvas(OUT, pagesize=A4)
    c.setTitle("Lightning Piggy: Colour, Puzzle & Learn Book")
    c.setAuthor("Made with the Lightning Piggy heroes")
    c.setSubject("A colouring and activity book for smart savers aged 6-14")

    page_cover(c)
    page_belongs(c)
    page_guide(c)
    page_story(c, 1)
    page_story(c, 2)
    page_meet(c)

    colouring_page(c, "piggy", "Colour Lightning Piggy!",
                   "Lightning Piggy is a Bitcoin piggy bank. His screen shows how many sats you have saved!", 1)
    page_dots(c)
    colouring_page(c, "hodlnaut", "Colour Hodlnaut!",
                   "Hodlnaut the space cat floats deep in the rabbit hole and gave Piggy a lightning-bolt "
                   "headlight to find the way.", 2)
    page_maze(c, "easy", 8, 9, 4, 1, "Down the Rabbit Hole",
              "Help Lightning Piggy find his way through the rabbit hole to the Chamber of Answers.")
    colouring_page(c, "schifty", "Colour Schifty!",
                   "Schifty the golden monkey wanted to swap Piggy's light for a lump of rock. "
                   "Piggy politely said: \"No, thank you!\"", 3)
    page_shadows(c)
    colouring_page(c, "rabbit", "Colour the White Rabbit!",
                   "The orange-eyed white rabbit knows every tunnel of the rabbit hole. She gave Piggy a map!", 4)
    page_wordsearch(c, "easy", ["PIGGY", "SATS", "SAVE", "OWL", "RABBIT", "BOLT", "ZAP", "COIN", "NYM", "MAP"],
                    10, [(1, 0), (0, 1)], 8, 1, "Word Search: Easy",
                    "Find the 10 words. They go across (left to right) or down (top to bottom). "
                    "Tick each word when you find it!")
    colouring_page(c, "satoshi", "Colour Satoshi!",
                   "Satoshi the wise owl writes code in the Chamber of Answers. Bitcoin's creator used the nym "
                   "Satoshi Nakamoto, and to this day nobody knows who they really are!", 5)
    page_order(c)
    colouring_page(c, "hal", "Colour Hal!",
                   "Hal the panther is a cypherpunk: someone who writes code to keep people private and free.", 6)
    page_maze(c, "hard", 16, 19, 12, 3, "The Deep, Deep Tunnels",
              "The rabbit hole goes very deep indeed! Can you find the only path to the Chamber of Answers?")
    colouring_page(c, "torogoz", "Colour Torogoz!",
                   "Torogoz is a real bird too! It's the national bird of El Salvador, and it led Piggy out to "
                   "a new, free world.", 7)
    page_count(c)
    page_spot(c)
    colouring_page(c, "penguin", "Colour Lightning Penguin!",
                   "Lightning Penguin was one of the very first heroes you could choose to show on a Lightning "
                   "Piggy screen.", 8)
    page_math_easy(c)
    page_trade(c)
    colouring_page(c, "dino", "Colour Lightning Dino!",
                   "Secret tip: tap the little lightning bolt on a Lightning Piggy screen 3 times fast, and a "
                   "hidden jumping game appears!", 9)
    page_sudoku(c)
    colouring_page(c, "lion", "Colour Lightning Lion!",
                   "Lightning Lion is brave! It takes courage to save your sats instead of spending them "
                   "straight away.", 10)
    page_codes(c)
    page_seal(c)
    page_privacy(c)
    page_scam(c)
    page_randomness(c)
    colouring_page(c, "llama", "Colour Lightning Llama!",
                   "Lightning Llama is calm and patient. Saving a little bit every week really adds up!", 11)
    page_wordsearch(c, "hard", ["LIGHTNING", "BITCOIN", "HODLNAUT", "SATOSHI", "TOROGOZ", "SCHIFTY", "PANTHER",
                                "WALLET", "NOSTR", "PIGLET", "SAVINGS", "KEYS", "PRIVACY", "FREEDOM", "TREASURE"],
                    14, [(1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (1, -1), (-1, -1), (-1, 1)], 31, 3,
                    "Word Search: Brain-Buster",
                    "Find the 15 words. They can go across, down, diagonally... and even backwards!")
    colouring_page(c, "badger", "Colour Lightning Honey Badger!",
                   "Honey badgers are famous for never giving up. Bitcoiners love them!", 12)
    page_math_mid(c)
    page_later(c)
    page_map(c)
    colouring_quad(c, ["chicken", "dog", "squirrel", "mcpiggy"], "Colour the Lightning Family!",
                   ["Cluck! The chicken is a hero of the Lightning Family.",
                    "A loyal friend who always guards the piggy bank.",
                    "Squirrels save nuts for winter. That's saving!",
                    "McPiggy is Lightning Piggy in his work cap."])
    page_crossword(c)
    colouring_quad(c, ["kiki", "rufus", "toby", "ubel"], "Colour the Friends!",
                   ["Kiki is a friend from Ubel Owl Studios.",
                    "Rufus is Kiki's pal from Ubel Owl Studios.",
                    "Toby is ready for an adventure!",
                    "Ubel Owl gives the studio its name."])
    page_math_hard(c)
    page_scarce(c)
    page_magic_numbers(c)
    page_race(c)
    page_block(c)
    page_quiz(c)
    page_draw_hero(c)
    page_build_challenge(c)
    page_how_it_works(c)
    page_card(c)
    page_tracker(c)
    colouring_page(c, "love", "Colour Lightning Piggy Love!",
                   "Thank you for colouring, puzzling and learning with the Lightning heroes. We love you!", 13)
    page_certificate(c)
    page_answers(c)
    c.save()
    print("wrote", OUT, c.getPageNumber() - 1, "pages")


if __name__ == "__main__":
    build()
