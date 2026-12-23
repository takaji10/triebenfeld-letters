# -*- coding: utf-8 -*-
"""One picture of chosen lines of chosen pages of III. HA MdA, III. Nr. 12368, to settle readings.

    python units/iiihamdaiiinr12368/intake/lines.py NAME 0074_a2:16 0076_a2:23 ...

Text lines are found by their ink; line N is the N-th line of reader r1's file.
Each crop shows that line with one line above and below, so that a slip of one
in the count still shows it. Writes review/iiihamdaiiinr12368/zoom/NAME.jpg.
"""
import io
import os
import sys

import holding
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(holding.ROOT, 'review', holding.SLUG, 'zoom')


def text_rows(im):
    """[(top, bottom)] of the text lines of a page, by ink in its right two thirds."""
    w, h = im.size
    g = im.crop((int(w * .3), 0, int(w * .92), h)).convert('L').resize((300, h // 4), Image.BOX)
    d = ImageChops.subtract(g.filter(ImageFilter.BoxBlur(12)), g).point(lambda v: 255 if v > 30 else 0)
    prof = list(d.resize((1, d.height), Image.BOX).getdata())
    rows, start = [], None
    for y, v in enumerate(prof + [0]):
        if v > 6 and start is None:
            start = y
        elif v <= 6 and start is not None:
            if y - start > 8 and int(h * .03) < start * 4 < int(h * .95):
                rows.append((start * 4, y * 4))
            start = None
    return rows


def main(name, wanted):
    font = ImageFont.truetype('arialbd.ttf', 26)
    crops = []
    for item in wanted:
        page, n = item.split(':')
        n = int(n)
        im = Image.open(os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')).convert('RGB')
        rows = text_rows(im)
        k = min(max(n - 1, 0), len(rows) - 1)
        step = (rows[-1][0] - rows[0][0]) / max(1, len(rows) - 1)
        mid = (rows[k][0] + rows[k][1]) / 2
        c = im.crop((0, max(0, int(mid - 1.6 * step)), im.width, min(im.height, int(mid + 1.6 * step))))
        c = c.resize((1800, round(c.height * 1800 / c.width)), Image.LANCZOS)
        d = ImageDraw.Draw(c)
        d.rectangle([0, 0, 190, 34], fill=(255, 255, 0))
        d.text((4, 3), item, fill=(0, 0, 0), font=font)
        crops.append(c)
        print(item, 'lines found on the page:', len(rows))
    sheet = Image.new('RGB', (1800, sum(c.height + 8 for c in crops)), (255, 0, 255))
    y = 0
    for c in crops:
        sheet.paste(c, (0, y))
        y += c.height + 8
    os.makedirs(OUT, exist_ok=True)
    sheet.save(os.path.join(OUT, name + '.jpg'), quality=90)
    print(os.path.join(OUT, name + '.jpg'), sheet.size)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
