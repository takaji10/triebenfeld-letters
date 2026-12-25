# -*- coding: utf-8 -*-
"""Coded images of the draft pages of III. HA MdA, III. Nr. 12368 (see sealed.py for why).

    python units/iiihamdaiiinr12368/intake/draft_seal.py make 0080_a2 ...   # margin + column strips, coded
    python units/iiihamdaiiinr12368/intake/draft_seal.py take 0080_a2 ...   # check codes, copy to readers/

Image 1 of a page is the margin (left half), images 2 and on the writing column
top to bottom. Each carries three characters above and three below. A reader
writes intake/sealed/draft/<page>_<r1|r2>.txt, first line "{codes} <code of
image 1> <code of image 2> ..."; "take" copies an accepted reading, without that
line, to intake/readers/. The codes are kept outside the repository, in the file
named by NR12368_KEYS.
"""
import io
import json
import os
import secrets
import sys

import holding
import sealed
from PIL import Image, ImageDraw, ImageFont

IMAGES = os.path.join(holding.ROOT, 'review', holding.SLUG, 'sealed_draft')
READINGS = os.path.join(sealed.READINGS, 'draft')
READERS = os.path.join(sealed.HERE, 'readers')


def parts(page):
    im = Image.open(os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')).convert('RGB')
    w, h = im.size
    left = im.crop((0, 0, w // 2, h))
    yield left.resize((round(left.width * 2000 / h), 2000), Image.LANCZOS)
    column = im.crop((int(w * .36), 0, w, h))
    top = 0
    while top < h - 130:
        yield column.crop((0, top, column.width, min(h, top + 1100)))
        top += 1100 - 130


def make(pages):
    os.makedirs(IMAGES, exist_ok=True)
    os.makedirs(READINGS, exist_ok=True)
    known = sealed.keys()
    font = ImageFont.truetype('arialbd.ttf', 40)
    band = sealed.BAND
    for page in pages:
        codes = []
        for n, part in enumerate(parts(page), 1):
            code = ''.join(secrets.choice(sealed.LETTERS) for _ in range(6))
            sheet = Image.new('RGB', (part.width, part.height + 2 * band), (255, 255, 255))
            sheet.paste(part, (0, band))
            draw = ImageDraw.Draw(sheet)
            draw.text((part.width // 2 - 40, 10), code[:3], fill=(200, 0, 0), font=font)
            draw.text((part.width // 2 - 40, band + part.height + 10), code[3:], fill=(200, 0, 0), font=font)
            sheet.save(os.path.join(IMAGES, '%s_%d.jpg' % (page, n)), quality=90)
            codes.append(code)
        known['draft:' + page] = codes
        print(page, len(codes), 'images')
    with io.open(sealed.KEYS, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(known, f, indent=1)


def take(pages):
    known = sealed.keys()
    for page in pages:
        for reader in ('r1', 'r2'):
            path = os.path.join(READINGS, '%s_%s.txt' % (page, reader))
            if not os.path.isfile(path):
                print(page, reader, 'NOT READ')
                continue
            with io.open(path, encoding='utf-8-sig') as f:
                lines = f.read().replace('\r', '').split('\n')
            given = lines[0].replace('{codes}', '').split()
            if given != known['draft:' + page]:
                print(page, reader, 'REJECTED: gave', given, 'the images carry', known['draft:' + page])
                continue
            with io.open(os.path.join(READERS, '%s_%s.txt' % (page, reader)), 'w',
                         encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(lines[1:]).strip('\n') + '\n')
            print(page, reader, 'codes right,', len(lines) - 1, 'lines')


if __name__ == '__main__':
    {'make': make, 'take': take}[sys.argv[1]](sys.argv[2:])
