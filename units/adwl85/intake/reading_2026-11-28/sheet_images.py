# -*- coding: utf-8 -*-
"""Pictures for the spot sheet review/adwl85/added_pages_2026-11-28.csv (to-do t935).

    python units/adwl85/intake/reading_2026-11-28/sheet_images.py

For each row, a crop of the page around the doubtful word, saved to
review/adwl85/spot_img/<key>.jpg and named in the sheet's `image` column. The
word's place is estimated: the page's written lines are found from the ink
profile, the text's words are spread over them in order, and the crop takes the
estimated line with one line above and two below (so the word is in the crop
even when the estimate is a line out). The settled page texts are in settled/.
"""
import csv
import os
import re

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
RAW = 'J:/Documents/Archive/Genealogy/References/Archiwum Diecezjalne we Włocławku/Wizytacja/Wizytacja_0385_k_'
FILE = {'0034_c': '34a', '0034_d': '34a_v', '0035_a': '35'}
# the part of the page the settled text covers (y from, y to); None = the whole page
SPAN = {'0034_c': (2560, None), '0035_a': (0, 1500), '0033_a': (0, 3300)}
SHEET = os.path.join(ROOT, 'review', 'adwl85', 'added_pages_2026-11-28.csv')
OUT = os.path.join(ROOT, 'review', 'adwl85', 'spot_img')


def leaf_file(pid):
    if pid in FILE:
        return RAW + FILE[pid] + '.jpg'
    n = str(int(pid[:4]))
    return RAW + n + ('_v' if pid.endswith('_b') else '') + '.jpg'


def text_lines(a, x0, x1, y0, y1):
    """Bands of written lines: rows of the text column whose ink rises above the gaps."""
    prof = (a[y0:y1, x0:x1] < 130).mean(axis=1)
    k = np.ones(25) / 25
    sm = np.convolve(prof, k, mode='same')
    thr = max(0.01, sm.mean() * 0.6)
    on = sm > thr
    bands, start = [], None
    for i, v in enumerate(on):
        if v and start is None:
            start = i
        if not v and start is not None:
            if i - start > 25:
                bands.append((y0 + start, y0 + i))
            start = None
    if start is not None:
        bands.append((y0 + start, y1))
    return bands


def main():
    rows = list(csv.DictReader(open(SHEET, encoding='utf-8')))
    os.makedirs(OUT, exist_ok=True)
    cache = {}
    for r in rows:
        pid, k = r['key'].rsplit('-', 1)
        k = int(k)
        if pid not in cache:
            im = Image.open(leaf_file(pid)).convert('L')
            a = np.asarray(im)
            dark = (a < 120).mean(axis=0)
            w = a.shape[1]
            cols = [x for x in range(int(w * 0.04), w) if dark[x] > 0.004]
            x0, x1 = max(0, min(cols) - 40), min(w, max(cols) + 40)
            y0, y1 = SPAN.get(pid, (0, None))
            y1 = y1 or a.shape[0]
            bands = text_lines(a, x0, x1, y0, y1)
            words = re.findall(r'\S+', open(os.path.join(HERE, 'settled', pid + '.txt'), encoding='utf-8').read())
            cache[pid] = (im, x0, x1, bands, len(words))
        im, x0, x1, bands, n = cache[pid]
        li = min(len(bands) - 1, int(k / max(1, n) * len(bands)))
        top = bands[max(0, li - 1)][0] - 20
        bot = bands[min(len(bands) - 1, li + 2)][1] + 20
        crop = im.crop((x0, max(0, top), x1, min(im.height, bot)))
        crop.thumbnail((1400, 900))
        name = r['key'] + '.jpg'
        crop.save(os.path.join(OUT, name), quality=85)
        r['image'] = name
    with open(SHEET, 'w', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)
    print(len(rows), 'pictures ->', OUT)


if __name__ == '__main__':
    main()
