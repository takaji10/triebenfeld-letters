# -*- coding: utf-8 -*-
"""The settled page texts of III. HA MdA, III. Nr. 12368, made from the readers' files.

    python units/iiihamdaiiinr12368/intake/settle.py

Each page is reader r1's file (intake/readers/<page>_r1.txt) with the changes
below, each decided on the image where the two readers differed (compare.py)
or where Claude saw a slip. Written to units/iiihamdaiiinr12368/transcriptions/.
A change must be found exactly once on its line; the script stops otherwise.
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)

# page: [(line number in r1, old, new)]
SETTLED = {
    '0074_a2': [(16, 'ausgedrückte', 'ausgedruckte'),       # the u has only its bow
                (20, 'Curators', 'Kurators'), (22, 'Curators', 'Kurators'),
                (28, 'Curators', 'Kurators')],
    '0075_a1': [],
    '0075_a2': [],
    '0076_a1': [],
    '0076_a2': [(14, 'sollen —:', 'sollen.:'), (26, 'haben sich', 'haben Sich')],
    '0077_a1': [(5, '[Fürsten?]', 'Fürsten'), (23, '[Fürsten?]', 'Fürsten')],   # so written; "Fürstin" is meant
    '0077_a2': [(12, '[Fürsten?]', 'Fürsten'), (30, 'Rücksichten', 'Rüksichten')],
    '0078_a1': [],
    '0068_a2': [(36, '[3374. 9543 B d41?]', '3374. 9543 B [d41?]')],
    '0069_a1': [],
    '0069_a2': [],
    '0070_a1': [(9, 'Prinzipien', 'Principien'), (19, 'Haupt-Locatoria', 'Haupt-Locatoria,')],
    '0070_a2': [(7, '[Biehling?]', 'Biehling')],
    '0071_a1': [],
    '0078_a2': [(28, 'Pariscenten', 'Paciscenten')],
    '0079_a1': [(31, 'Die', 'die')],
    '0079_a2': [],
    '0080_a1': [],
    '0072_a2': [],
    '0073_a1': [],
    '0073_a2': [(10, '[Fürsten?]', 'Fürsten'), (16, 'Zinsen,', 'Zinsen;')],
    '0074_a1': [(21, '[G?]Dankelman', 'GDankelman')],        # G and D joined; "G[raf]" is likely but not written
}


def settled(page):
    with io.open(os.path.join(HERE, 'readers', page + '_r1.txt'), encoding='utf-8-sig') as f:
        lines = f.read().replace('\r', '').rstrip('\n').split('\n')
    for n, old, new in SETTLED[page]:
        hits = lines[n - 1].count(old)
        assert hits == 1, '%s line %d: %r found %d times in %r' % (page, n, old, hits, lines[n - 1])
        lines[n - 1] = lines[n - 1].replace(old, new)
    # the dashes of the money columns and of punctuation are the edition's long dash
    return [l.replace(' – ', ' — ') for l in lines]


if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    out = os.path.join(UNIT, 'transcriptions')
    os.makedirs(out, exist_ok=True)
    for page in SETTLED:
        with io.open(os.path.join(out, page + '.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(settled(page)) + '\n')
    print(len(SETTLED), 'page(s) written')
