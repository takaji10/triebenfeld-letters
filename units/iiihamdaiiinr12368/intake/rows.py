# -*- coding: utf-8 -*-
"""One picture of chosen rows of the creditor table of III. HA MdA, III. Nr. 12368.

    python units/iiihamdaiiinr12368/intake/rows.py NAME 0062_a1:3 0065_a2:10 ...

PAGE:L is line L of reader r1's file. The row is found between the ruled lines
of the table; if the rules are not found, its place is estimated. Writes
review/iiihamdaiiinr12368/zoom/NAME.jpg.
"""
import io
import os
import sys

import holding
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(holding.ROOT, 'review', holding.SLUG, 'zoom')


def rules(im):
    """y of the horizontal ruled lines, by ink that runs most of the way across."""
    w, h = im.size
    g = im.crop((int(w * .1), 0, int(w * .9), h)).convert('L').resize((600, h // 3), Image.BOX)
    d = ImageChops.subtract(g.filter(ImageFilter.BoxBlur(6)), g).point(lambda v: 255 if v > 8 else 0)
    prof = list(d.resize((1, d.height), Image.BOX).getdata())
    ys, last = [], -100
    for y, v in enumerate(prof):
        if v > 120 and y - last > 12 and h * .04 < y * 3 < h * .97:
            ys.append(y * 3)
            last = y
    return ys


def main(name, wanted):
    font = ImageFont.truetype('arialbd.ttf', 26)
    crops = []
    for item in wanted:
        page, n = item.split(':')
        n = int(n)
        with io.open(os.path.join(HERE, 'readers', page + '_r1.txt'), encoding='utf-8-sig') as f:
            total = len([l for l in f.read().strip().split('\n') if not l.startswith('{')])
        im = Image.open(os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')).convert('RGB')
        h = im.height
        y = h * (.08 + .84 * (n - .5) / max(total, 1))
        ys = rules(im)
        above = [r for r in ys if r <= y]
        below = [r for r in ys if r > y]
        top = above[-2] if len(above) > 1 else y - h * .09
        bot = below[1] if len(below) > 1 else y + h * .09
        top, bot = max(0, min(top, y - h * .06)), min(h, max(bot, y + h * .06))
        c = im.crop((0, int(top), im.width, int(bot)))
        c = c.resize((1500, round(c.height * 1500 / c.width)), Image.LANCZOS)
        d = ImageDraw.Draw(c)
        d.rectangle([0, 0, 190, 32], fill=(255, 255, 0))
        d.text((4, 2), item, fill=(0, 0, 0), font=font)
        crops.append(c)
    sheet = Image.new('RGB', (1500, sum(c.height + 8 for c in crops)), (255, 0, 255))
    y = 0
    for c in crops:
        sheet.paste(c, (0, y))
        y += c.height + 8
    os.makedirs(OUT, exist_ok=True)
    sheet.save(os.path.join(OUT, name + '.jpg'), quality=90)
    print(os.path.join(OUT, name + '.jpg'), sheet.size)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
