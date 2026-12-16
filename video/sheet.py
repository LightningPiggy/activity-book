"""Contact sheets of the stills in work/stills/ (4 x 2 each) into work/sheet-<n>.jpg, to look at."""
import glob, os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
files = sorted(glob.glob(os.path.join(HERE, "work", "stills", "*.jpg")), key=lambda p: float(os.path.basename(p)[:-4].replace("_", ".")))
for n in range(0, len(files), 8):
    sheet = Image.new("RGB", (4 * 640 + 30, 2 * 360 + 10), "white")
    for i, f in enumerate(files[n:n + 8]):
        im = Image.open(f).resize((640, 360))
        ImageDraw.Draw(im).text((10, 8), os.path.basename(f)[:-4].replace("_", ".") + " s", fill="black")
        sheet.paste(im, ((i % 4) * 650, (i // 4) * 370))
    sheet.save(os.path.join(HERE, "work", f"sheet-{n // 8}.jpg"), quality=88)
    print(os.path.join(HERE, "work", f"sheet-{n // 8}.jpg"))
