# -*- coding: utf-8 -*-
"""Puts a reader's file into intake/reading/, one file per page, with settled corrections.

    python units/iharep74nr4680/intake/save.py <reader file> [<fixes.tsv>]

fixes.tsv: page, old, new per line (tab-separated); each old text must occur once on its page.
The readers' files are copied to intake/readers/ so that nothing sits only in a temporary folder.
"""
import io
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = sys.argv[1]
    os.makedirs(os.path.join(HERE, 'reading'), exist_ok=True)
    os.makedirs(os.path.join(HERE, 'readers'), exist_ok=True)
    shutil.copyfile(src, os.path.join(HERE, 'readers', os.path.basename(src)))
    pages, notes, cur = {}, {}, None
    for line in io.open(src, encoding='utf-8').read().split('\n'):
        if line.startswith('== '):
            key = line[3:].replace(' NOTE', '').strip()
            cur = (notes if 'NOTE' in line else pages).setdefault(key, [])
        elif cur is not None and line.strip():
            cur.append(line.strip())
    if len(sys.argv) > 2:
        for row in io.open(sys.argv[2], encoding='utf-8').read().split('\n'):
            if not row.strip():
                continue
            page, old, new = row.split('\t')
            if page not in pages:
                continue
            text = '\n'.join(pages[page])
            if text.count(old) != 1:
                raise SystemExit(f'{page}: {old!r} found {text.count(old)} times')
            pages[page] = text.replace(old, new).split('\n')
    for kind, store, suffix in ((0, pages, ''), (1, notes, '_note')):
        for k, v in store.items():
            if v:
                with io.open(os.path.join(HERE, 'reading', k + suffix + '.txt'), 'w', encoding='utf-8',
                             newline='\n') as f:
                    f.write('\n'.join(v) + '\n')
    print('saved', ', '.join(f'{k}:{len(v)}' for k, v in pages.items()))


if __name__ == '__main__':
    main()
