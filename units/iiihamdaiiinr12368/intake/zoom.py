# -*- coding: utf-8 -*-
"""Enlarge a region of a page of III. HA MdA, III. Nr. 12368 to settle a reading.

    python units/iiihamdaiiinr12368/intake/zoom.py 0076_a2 x0 y0 x1 y1 [name]

The box is given in fractions of the page. Writes review/iiihamdaiiinr12368/zoom/<name>.jpg.
"""
import os
import sys

import holding
from PIL import Image

OUT = os.path.join(holding.ROOT, 'review', holding.SLUG, 'zoom')

if __name__ == '__main__':
    page = sys.argv[1]
    x0, y0, x1, y1 = map(float, sys.argv[2:6])
    name = sys.argv[6] if len(sys.argv) > 6 else page
    os.makedirs(OUT, exist_ok=True)
    im = Image.open(os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')).convert('RGB')
    w, h = im.size
    c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    k = max(1.0, 1200 / c.width)
    c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS).save(os.path.join(OUT, name + '.jpg'), quality=92)
    print(os.path.join(OUT, name + '.jpg'))
