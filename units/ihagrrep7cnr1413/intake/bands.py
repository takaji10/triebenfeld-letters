# Cut a page image into overlapping horizontal strips for reading.
# usage: python bands.py <folder of pages> <out folder> <page suffix> ...
import glob
import os
import sys
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for suffix in sys.argv[3:]:
    path = glob.glob('%s/*_%s.jpg' % (src, suffix))[0]
    im = Image.open(path).convert('RGB')
    w, h = im.size
    step, height, k, y = 420, 500, 1, 0
    while y < h - 80:
        band = im.crop((0, y, w, min(h, y + height)))
        band = band.resize((1600, round(band.height * 1600 / w)), Image.LANCZOS)
        band.save('%s/%s_%02d.jpg' % (out, suffix, k), quality=88)
        y += step
        k += 1
    print(suffix, k - 1, 'strips')
