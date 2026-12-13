# -*- coding: utf-8 -*-
"""The editor's answers on the spot sheet (2026-12-13), put into intake/reading/. Run once."""
import glob
import io
import os

READ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reading')


def edit(name, old, new, count):
    p = os.path.join(READ, name + '.txt')
    with io.open(p, encoding='utf-8') as f:
        s = f.read()
    assert s.count(old) == count, (name, old, s.count(old))
    with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s.replace(old, new))


def main():
    # q01: the editor's reading of the name, applied to the same word three times more on the page
    edit('0002_a2', 'Pruszynszkischen[?]', 'Prudzynskischen', 3)
    edit('0002_a2', 'Pruszynski[?]', 'Prudzynski', 1)
    edit('0002_a2', 'Smildzirowe[?]', 'Smilowice', 1)                       # q02
    edit('0006_a2_note', 'Zeitpuncte[?]', 'Zeitpuncte', 1)                  # q03
    edit('0006_a2_note', 'aufgegeben[?]', 'aufgegeben', 1)                  # q04
    edit('0013_a1', 'Ingeström[?]', 'Engeström', 1)                         # q05
    edit('0014_a2', 'Prudzinska[?]', 'Prudzinska', 1)                       # q06
    edit('0014_a2', 'Rebellion[?]', 'Rebellien', 1)                         # q08
    edit('0020_a2', 'Goed[...][?]', 'Goldbeck', 1)                          # q11
    edit('0024_a1', 'Götze[?]', 'vGötze', 1)                                # q14
    n = 0                                                                   # q12: every signature read "Goetz"
    for p in sorted(glob.glob(os.path.join(READ, '*.txt'))):
        with io.open(p, encoding='utf-8') as f:
            s = f.read()
        k = s.count('Goetz[?]')
        if k:
            edit(os.path.basename(p)[:-4], 'Goetz[?]', 'Goldbeck', k)
            print('  Goldbeck:', os.path.basename(p)[:-4], k)
            n += k
    print(n, 'signatures')


if __name__ == '__main__':
    main()
