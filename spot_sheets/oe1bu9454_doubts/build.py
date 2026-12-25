# -*- coding: utf-8 -*-
"""Build the spot sheet of the doubtful readings of Oe 1 Bue 9454 (to-do t1016).

    python spot_sheets/oe1bu9454_doubts/build.py
    python pipeline/review/queries.py --unit oe1bu9454 --dir spot_sheets/oe1bu9454_doubts --sheet doubts.csv --port 4111

The list is the one in units/oe1bu9454/notes.md ("Scan check" sections), one item per line of
ITEMS:  letter ~ page ~ group ~ readings ~ note
The readings are separated by "/". The script looks in the letter (and page, where given) for the
first of them that the transcription has; that one becomes the highlighted word and the button
"(as written)", the others are the other buttons. "a>>b" means: find a, offer b. An item whose
readings are not found is printed, never dropped silently. A page image is linked from
page_scan_map.csv; no image is read here.
"""
import csv
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
UNIT = os.path.join(ROOT, 'units', 'oe1bu9454')

GROUPS = {
    'd': '1. Dates',
    'f': '2. Figures and sums',
    'n': '3. Names of people and places',
    'w': '4. Words',
}

ITEMS = io.open(os.path.join(HERE, 'items.txt'), encoding='utf-8').read().split('\n')


def main():
    corpus = io.open(os.path.join(UNIT, 'corpus.txt'), encoding='utf-8').read().split('\n')
    # document -> [(corpus line, page number within it)]
    docs, doc, page = {}, None, 0
    for i, l in enumerate(corpus, 1):
        s = l.strip()
        m = re.match(r'\[DOC (.+)\]$', s)
        if m:
            doc, page = m.group(1), 0
            docs[doc] = []
        elif s.startswith('[PAGE '):
            page += 1
        elif s and doc:
            docs[doc].append((i, max(page, 1)))
    images = {}
    for r in csv.DictReader(io.open(os.path.join(UNIT, 'page_scan_map.csv'), encoding='utf-8-sig')):
        if r['page']:
            images[(r['letter'], int(r['page']))] = r['image']

    rows, missed = [], []
    SETTLED = set(io.open(os.path.join(HERE, 'settled.txt'), encoding='utf-8').read().split('\n'))
    for n, raw in enumerate(ITEMS, 1):
        if not raw.strip() or raw.startswith('#'):
            continue
        letter, pg, group, readings, note, *anchor = [x.strip() for x in raw.split('~')]
        anchor = anchor[0] if anchor else ''
        if '>>' in readings:
            a, b = readings.split('>>')
            find, offer = [a], b.split(';' if ';' in b else '/')
        else:
            find, offer = readings.split('/'), None
            if len(find) > 1 and any(x in ('m', 'm[?]') for x in find):
                find = [readings]
        if f'{letter}:{readings}' in SETTLED:
            continue
        lines = docs.get(letter, [])
        if pg and any(p == int(pg) for _, p in lines):
            first = [x for x in lines if x[1] == int(pg)]
            lines = first + [x for x in lines if x[1] != int(pg)]
        hit = None
        for i, p in lines:
            if anchor not in corpus[i - 1]:
                continue
            for w in find:
                if w in corpus[i - 1]:
                    hit = (i, p, w)
                    break
            if hit:
                break
        if not hit:
            missed.append((n, letter, pg, readings))
            continue
        i, p, w = hit
        others = offer if offer is not None else [x for x in find if x != w]
        context = '\n'.join(c for c in corpus[i - 2:i + 1] if c.strip() and not c.startswith(('[PAGE ', '[DOC ')))
        rows.append(dict(key=f'{letter}:{readings}', letter=letter, line=i, word=w, options='|'.join([w] + others),
                         note=note, unit='oe1bu9454', context=context,
                         page=images.get((letter, p), ''), group=GROUPS[group]))

    seen = set()
    rows = [r for r in rows if not ((r['line'], r['word']) in seen or seen.add((r['line'], r['word'])))]
    order = list(GROUPS.values())
    num = lambda s: (int(re.match(r'\d+', s).group()), s)
    rows.sort(key=lambda r: (order.index(r['group']), num(r['letter']), r['line']))
    with io.open(os.path.join(HERE, 'doubts.csv'), 'w', encoding='utf-8', newline='') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    print(len(rows), 'rows;', sum(1 for r in rows if not r['page']), 'without a page image;', len(missed), 'not found')
    for m in missed:
        print('  not found: item line %d, letter %s p.%s: %s' % m)


if __name__ == '__main__':
    main()
