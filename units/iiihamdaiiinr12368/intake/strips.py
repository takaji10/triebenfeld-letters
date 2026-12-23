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


def strips(page, high=HIGH, overlap=OVERLAP, wide=WIDE):
    src = os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')
    im = Image.open(src).convert('RGB')
    w, h = im.size
    top, n = 0, 0
    while top < h - overlap:
        n += 1
        s = im.crop((0, top, w, min(h, top + high)))
        if w > wide:
            s = s.resize((wide, round(s.height * wide / w)), Image.LANCZOS)
        s.save(os.path.join(OUT, '%s_%s%02d.jpg' % (page, 's' if high == HIGH else 'h', n)), quality=90)
        top += high - overlap
    return n


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    # --halves: two large images a page (_h01, _h02), enough for the fair hands
    args = [a for a in sys.argv[1:] if a != '--halves']
    size = (2350, 200, 1500) if '--halves' in sys.argv else (HIGH, OVERLAP, WIDE)
    for page in args:
        print(page, strips(page, *size))
