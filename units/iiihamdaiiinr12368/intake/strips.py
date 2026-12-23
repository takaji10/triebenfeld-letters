# -*- coding: utf-8 -*-
"""Cut page images of III. HA MdA, III. Nr. 12368 into overlapping strips for the readers.

    python units/iiihamdaiiinr12368/intake/strips.py 0074_a2 0075_a1 ...

Writes review/iiihamdaiiinr12368/strips/<page>_s01.jpg ... (not in the repository).
Strips are 1000 px high with 130 px overlap, scaled to 1800 px wide (about five
a page, so that a reader of five or six pages stays under its image limit).
"""
import os
import sys

import holding
from PIL import Image

OUT = os.path.join(holding.ROOT, 'review', holding.SLUG, 'strips')
HIGH, OVERLAP, WIDE = 1000, 130, 1800


def strips(page):
    src = os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')
    im = Image.open(src).convert('RGB')
    w, h = im.size
    top, n = 0, 0
    while top < h - OVERLAP:
        n += 1
        s = im.crop((0, top, w, min(h, top + HIGH)))
        if w > WIDE:
            s = s.resize((WIDE, round(s.height * WIDE / w)), Image.LANCZOS)
        s.save(os.path.join(OUT, '%s_s%02d.jpg' % (page, n)), quality=90)
        top += HIGH - OVERLAP
    return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for page in sys.argv[1:]:
        print(page, strips(page))
