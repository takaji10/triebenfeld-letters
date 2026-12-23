# -*- coding: utf-8 -*-
"""List where the two readers of a page of III. HA MdA, III. Nr. 12368 differ.

    python units/iiihamdaiiinr12368/intake/compare.py 0074_a2 0075_a1 ...

Each difference is shown with the line number in r1's file and two words either
side, r1 first. Line ends, "¬" and the spaces around them are ignored; so are
the {..} block labels.
"""
import difflib
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
READERS = os.path.join(HERE, 'readers')


def words(page, who):
    out = []
    joined = ''
    with io.open(os.path.join(READERS, '%s_%s.txt' % (page, who)), encoding='utf-8') as f:
        for n, line in enumerate(f.read().split('\n'), 1):
            line = re.sub(r'^\{[^}]*\}\s*', '', line.strip())
            if not line:
                continue
            toks = line.split()
            if joined and toks:
                toks[0] = joined + toks[0]
                joined = ''
            if toks and toks[-1].endswith('¬'):
                joined = toks.pop()[:-1]
            out.extend((t, n) for t in toks)
    if joined:
        out.append((joined, -1))
    return out


def main(pages):
    for page in pages:
        a, b = words(page, 'r1'), words(page, 'r2')
        wa, wb = [t for t, _ in a], [t for t, _ in b]
        sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
        diffs = [o for o in sm.get_opcodes() if o[0] != 'equal']
        print('== %s: %d words, %d differences' % (page, len(wa), len(diffs)))
        for tag, i1, i2, j1, j2 in diffs:
            line = a[min(i1, len(a) - 1)][1]
            print('  l%-3d %s [%s | %s] %s' % (line, ' '.join(wa[max(0, i1 - 2):i1]), ' '.join(wa[i1:i2]),
                                             ' '.join(wb[j1:j2]), ' '.join(wa[i2:i2 + 2])))


if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    main(sys.argv[1:])
