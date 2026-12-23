# -*- coding: utf-8 -*-
"""One grid of small crops from pages of III. HA MdA, III. Nr. 12368, to settle single words.

    python units/iiihamdaiiinr12368/intake/words.py NAME 0062_a2:.55:.05:.55 ...

PAGE:Y:X0:X1 is a band 7% of the page high centred on Y, from X0 to X1 (all
fractions of the page); PAGE:Y takes the name and sum columns. Writes
review/iiihamdaiiinr12368/zoom/NAME.jpg, two crops a row.
"""
import os
import sys

import holding
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(holding.ROOT, 'review', holding.SLUG, 'zoom')


def main(name, wanted):
    font = ImageFont.truetype('arialbd.ttf', 24)
    crops = []
    for item in wanted:
        bits = item.split(':')
        page, y = bits[0], float(bits[1])
        x0, x1 = (float(bits[2]), float(bits[3])) if len(bits) > 3 else (.06, .66)
        im = Image.open(os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')).convert('RGB')
        w, h = im.size
        c = im.crop((int(w * x0), int(h * (y - .035)), int(w * x1), int(h * (y + .035))))
        c = c.resize((900, round(c.height * 900 / c.width)), Image.LANCZOS)
        d = ImageDraw.Draw(c)
        d.rectangle([0, 0, 200, 28], fill=(255, 255, 0))
        d.text((3, 1), item[:14], fill=(0, 0, 0), font=font)
        crops.append(c)
    cell = max(c.height for c in crops) + 8
    sheet = Image.new('RGB', (1808, cell * ((len(crops) + 1) // 2)), (255, 0, 255))
    for k, c in enumerate(crops):
        sheet.paste(c, ((k % 2) * 908, (k // 2) * cell))
    os.makedirs(OUT, exist_ok=True)
    sheet.save(os.path.join(OUT, name + '.jpg'), quality=92)
    print(os.path.join(OUT, name + '.jpg'), sheet.size)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
