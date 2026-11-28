# -*- coding: utf-8 -*-
"""The visitation of Zagórów (document 2) on the spot sheet review/adwl85/added_pages_2026-11-28.csv.

    python units/adwl85/intake/reading_2026-11-28/zagorow_sheet.py

Appends a row for every [?] and [...] of the settled Zagórów pages (settled2/),
with the two readers' readings (reader?4 to reader?8) as options and a picture
of the lines around the word (review/adwl85/spot_img/). Rows already on the
sheet (same key) are replaced. Keys: <page>-<word index>, with "z" after the
page for the parts of leaves 33 and 35 that the first sheet did not cover.
"""
import csv
import difflib
import os
import re

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
SHEET = os.path.join(ROOT, 'review', 'adwl85', 'added_pages_2026-11-28.csv')
OUT = os.path.join(ROOT, 'review', 'adwl85', 'spot_img')
RAW = 'J:/Documents/Archive/Genealogy/References/Archiwum Diecezjalne we Włocławku/Wizytacja/processed/'
BATCH = {'4': ['0033_a', '0033_b', '0034_a', '0034_b', '0035_a'],
         '5': ['0035_b', '0036_b', '0037_a', '0037_b', '0038_a'],
         '6': ['0038_b', '0039_a', '0039_b', '0040_a', '0040_b'],
         '7': ['0041_a', '0041_b', '0042_a', '0042_b', '0043_a'],
         '8': ['0043_b', '0044_a', '0044_b', '0045_a', '0045_b', '0046_a']}
PART = {'0033_a': (2900, None), '0035_a': (1350, None), '0046_a': (0, 1700)}   # y-range on the page image
corpus = open(os.path.join(ROOT, 'units', 'adwl85', 'corpus.txt'), encoding='utf-8').read().split('\n')


def toks(t):
    return re.findall(r'\S+', t)


def bare(w):
    return re.sub(r'\[\?\]|\[\.\.\.\]', '', w).strip(',.;:')


def bands(a, y0, y1):
    dark = (a < 120).mean(axis=0)
    w = a.shape[1]
    cols = [x for x in range(int(w * 0.04), w) if dark[x] > 0.004]
    x0, x1 = max(0, min(cols) - 40), min(w, max(cols) + 40)
    prof = (a[y0:y1, x0:x1] < 130).mean(axis=1)
    sm = np.convolve(prof, np.ones(25) / 25, mode='same')
    on = sm > max(0.01, sm.mean() * 0.6)
    out, s = [], None
    for i, v in enumerate(on):
        if v and s is None:
            s = i
        if not v and s is not None:
            if i - s > 25:
                out.append((y0 + s, y0 + i))
            s = None
    if s is not None:
        out.append((y0 + s, y1))
    return x0, x1, out


def page_span(pid):
    """The doc-2 lines of this page in the corpus."""
    doc, cur, span = None, None, []
    for i, l in enumerate(corpus):
        if l.startswith('[DOC'):
            doc = l[5:-1]
        elif l.startswith('[PAGE '):
            cur = l[6:-1]
        elif doc == '2' and cur == pid:
            span.append(i + 1)
    return span


def main():
    rows = list(csv.DictReader(open(SHEET, encoding='utf-8')))
    new = []
    os.makedirs(OUT, exist_ok=True)
    for b, pages in BATCH.items():
        for p in pages:
            s = toks(open(os.path.join(HERE, 'settled2', p + '.txt'), encoding='utf-8').read())
            alts = []
            for r in 'AB':
                o = toks(open(os.path.join(HERE, f'reader{r}{b}', p + '.txt'), encoding='utf-8').read())
                sm = difflib.SequenceMatcher(None, [bare(x) for x in s], [bare(x) for x in o], autojunk=False)
                m = {}
                for op, i1, i2, j1, j2 in sm.get_opcodes():
                    for k in range(i1, i2):
                        m[k] = ' '.join(o[j1:j2]) if op != 'equal' else o[j1 + k - i1]
                alts.append(m)
            im = Image.open(RAW + p + '.jpg').convert('L')
            a = np.asarray(im)
            y0, y1 = PART.get(p, (0, None))
            x0, x1, bd = bands(a, y0, y1 or a.shape[0])
            span = page_span(p)
            key_p = p + ('z' if p in ('0033_a', '0035_a') else '')
            for k, w in enumerate(s):
                if '[?]' not in w and '[...]' not in w:
                    continue
                core = bare(w)
                ctx = ' '.join(s[max(0, k - 6):k + 7])
                opts = [core or '(unread)'] + [re.sub(r'\[\?\]', '', x.get(k, '')).strip(',.;:') for x in alts]
                opts = [x for i, x in enumerate(opts) if x and x not in opts[:i]]
                line = next((n for n in span if core and core in corpus[n - 1]), span[0] if span else '')
                li = min(len(bd) - 1, int(k / max(1, len(s)) * len(bd)))
                top = bd[max(0, li - 1)][0] - 20
                bot = bd[min(len(bd) - 1, li + 2)][1] + 20
                crop = im.crop((x0, max(0, top), x1, min(im.height, bot)))
                crop.thumbnail((1400, 900))
                name = f'{key_p}-{k}.jpg'
                crop.save(os.path.join(OUT, name), quality=85)
                leaf = str(int(p[:4])) + (' verso' if p.endswith('_b') else '')
                new.append({'key': f'{key_p}-{k}', 'letter': '2', 'line': line, 'word': w,
                            'options': ' | '.join(opts) + " | can't tell",
                            'note': f'Zagórów, leaf {leaf}: "{ctx}"', 'image': name})
    keys = {r['key'] for r in new}
    rows = [r for r in rows if r['key'] not in keys] + new
    with open(SHEET, 'w', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=['key', 'letter', 'line', 'word', 'options', 'note', 'image'], lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)
    print(len(new), 'Zagórów rows;', len(rows), 'on the sheet')


if __name__ == '__main__':
    main()
