"""Turn the flat, black-outlined Lightning Piggy hero art into clean colouring-page line art."""
import numpy as np
import cv2
from PIL import Image

import os
_HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(_HERE, "repos/website/public/images/characters/")
HOLLOW_MIN = 1.8  # dark areas bigger than (stroke x this)^2 become outlines, so they can be coloured
HERO = os.path.join(_HERE, "repos/LightningPiggyApp/com.lightningpiggy.displaywallet/res/drawable-xhdpi/")


def load_rgba(path):
    """Return an RGBA image; yellow-background web art gets its background keyed out."""
    src = Image.open(path)
    has_alpha = src.mode in ("RGBA", "LA", "PA") or (src.mode == "P" and "transparency" in src.info)
    im = src.convert("RGBA")
    a = np.array(im).astype(np.int32)
    if not has_alpha:
        # key out the flat yellow background (flood from corners so yellow inside the hero stays)
        rgb = a[:, :, :3].astype(np.uint8)
        h, w = rgb.shape[:2]
        mask = np.zeros((h + 2, w + 2), np.uint8)
        flood = rgb.copy()
        for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
            cv2.floodFill(flood, mask, seed, (255, 0, 255), (40, 40, 40), (40, 40, 40),
                          cv2.FLOODFILL_FIXED_RANGE | 4 | (255 << 8))
        bg = mask[1:-1, 1:-1] > 0
        a[:, :, 3] = np.where(bg, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def crop_alpha(im, pad=4):
    bbox = im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        im = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))
    return im


def colour_version(path, target=1400):
    im = crop_alpha(load_rgba(path))
    s = target / max(im.size)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


def line_art(path, target=1800, dark=None):
    """Black-on-white line art (L mode) of a hero, plus its alpha silhouette."""
    im = crop_alpha(load_rgba(path))
    if dark is None:
        dark = 140 if max(im.size) < 300 else 95
    s = target / max(im.size)
    big = im.resize((round(im.width * s), round(im.height * s)), Image.BICUBIC)
    arr = np.array(big).astype(np.float32)
    alpha = arr[:, :, 3] / 255.0
    # composite on white
    rgb = arr[:, :, :3] * alpha[..., None] + 255 * (1 - alpha[..., None])
    gray = rgb.mean(axis=2)
    # darkness: near-black, low saturation
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    D = ((gray < dark) & (sat < 70)).astype(np.uint8)
    D = cv2.GaussianBlur(D.astype(np.float32), (0, 0), s * 0.45)
    D = (D > 0.45).astype(np.uint8)

    # estimate the typical outline stroke width from the ridge of the distance transform
    dt = cv2.distanceTransform(D, cv2.DIST_L2, 5)
    ridge = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8))) & (dt >= 1)
    stroke = 2 * float(np.percentile(dt[ridge], 50)) if ridge.any() else s * 2.2
    line_w = max(3, int(round(stroke)))
    # thick dark fills (panther fur, penguin back) -> keep only their outline
    ksz = int(stroke * 2.6) | 1
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (ksz, ksz))
    thick = cv2.morphologyEx(D, cv2.MORPH_OPEN, k)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(thick, 8)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] < (stroke * HOLLOW_MIN) ** 2:
            thick[lab == i] = 0
    if thick.sum() > 0:
        ke = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (line_w, line_w))
        inner = cv2.erode(thick, ke)
        D = np.where(inner > 0, 0, D).astype(np.uint8)

    if max(im.size) < 300:
        # tiny sprites: thin sign lettering (the "1" in 21,000) is lighter grey, so add back
        # small, separate marks found with a more generous threshold
        D2 = ((gray < dark + 35) & (sat < 70)).astype(np.float32)
        D2 = (cv2.GaussianBlur(D2, (0, 0), s * 0.45) > 0.45).astype(np.uint8)
        n, lab, stats, _ = cv2.connectedComponentsWithStats(D2, 8)
        small = np.zeros_like(D)
        for i in range(1, n):
            if (stats[i, cv2.CC_STAT_AREA] < (stroke * 3) ** 2
                    and max(stats[i, cv2.CC_STAT_WIDTH], stats[i, cv2.CC_STAT_HEIGHT]) < stroke * 6):
                small[lab == i] = 1
        # keep only the pixels away from lines we already have, so existing letters don't get bolder
        near = cv2.dilate(D, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(stroke * 0.8) | 1,) * 2))
        D = np.maximum(D, small & (1 - near))

    # silhouette outline so every hero has a closed outer edge
    sil = (alpha > 0.5).astype(np.uint8)
    ko = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (line_w, line_w))
    edge = sil - cv2.erode(sil, ko)
    D = np.maximum(D, edge)

    # remove specks
    n, lab, stats, _ = cv2.connectedComponentsWithStats(D, 8)
    min_area = max(20, (stroke * (0.5 if max(im.size) < 300 else 0.9)) ** 2)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] < min_area:
            D[lab == i] = 0

    soft = cv2.GaussianBlur(D.astype(np.float32), (0, 0), 1.2)
    out = (255 - np.clip(soft * 1.6, 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(out, "L"), Image.fromarray((sil * 255).astype(np.uint8), "L")


if __name__ == "__main__":
    import sys, os
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    tests = [WEB + "lightning-hal-384.webp", WEB + "lightning-hodlnaut-384.webp",
             HERO + "hero_lightningpenguin.png", HERO + "hero_lion.png", HERO + "hero_honey_badger.png",
             WEB + "lightning-torogoz-384.webp"]
    tiles = []
    for t in tests:
        la, _ = line_art(t)
        la.thumbnail((500, 500))
        tiles.append(la)
    W = Image.new("L", (500 * 3, 500 * 2), 255)
    for i, t in enumerate(tiles):
        W.paste(t, ((i % 3) * 500, (i // 3) * 500))
    W.save(os.path.join(out, "lineart_test.png"))
