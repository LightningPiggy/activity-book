import sys, os
import pymupdf
from PIL import Image

pdf, out = sys.argv[1], sys.argv[2]
pages = [int(p) for p in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[3] else None
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(pdf)
for i, page in enumerate(doc):
    if pages and (i + 1) not in pages:
        continue
    pix = page.get_pixmap(dpi=int(sys.argv[4]) if len(sys.argv) > 4 else 80)
    pix.save(os.path.join(out, f"p{i + 1:02d}.png"))
# contact sheets of 6
files = sorted(f for f in os.listdir(out) if f.startswith("p") and f.endswith(".png"))
for s in range(0, len(files), 6):
    ims = [Image.open(os.path.join(out, f)) for f in files[s:s + 6]]
    w, h = ims[0].size
    sheet = Image.new("RGB", (w * 3 + 20, h * 2 + 10), "grey")
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % 3) * (w + 10), (j // 3) * (h + 10)))
    sheet.save(os.path.join(out, f"sheet{s // 6 + 1}.png"))
