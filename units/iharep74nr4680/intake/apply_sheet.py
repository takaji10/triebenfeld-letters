# -*- coding: utf-8 -*-
"""The editor's answers on the spot sheet of Nr. 4680 (2026-12-13), put into intake/reading/. Run once."""
import io
import os

READ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reading')
ANSWERS = [
    ('0019_a2', '100,000[?]', '100,000', 1),                 # q01
    ('0015_a2', 'Rogemowice[?]', 'Rogemowice', 1),           # q02
    ('0007_a2', 'Mięczynska[?]', 'Miączynska', 1),           # q03
    ('0020_a2', 'Pruszinska[?]', 'Pruszinska', 1),           # q04
    ('0020_a2', 'Schlauder[?]', 'Schlauder', 1),             # q05
    ('0017_a2', 'Koemen[?]', 'Kaemen', 1),                   # q06
    ('0018_a1', 'Kaemen[?]', 'Kaemen', 1),                   # q06, the same name
    ('0019_a2', 'Leixner[?]', 'Leixner', 1),                 # q07
    ('0020_a1', 'Zerboni di Sposetti[?]', 'Zerboni di Sposetti', 1),   # q08
    ('0034_a2', 'de [...] de rapeller', 'de neplus[?] de rapeller', 1),  # q09: "looks like replus/neplus"
    ('0038_a2', '31t[?]', '31t', 1),                         # q10
]                                                            # q11, q12: the editor cannot tell


def main():
    for page, old, new, count in ANSWERS:
        p = os.path.join(READ, page + '.txt')
        with io.open(p, encoding='utf-8') as f:
            s = f.read()
        assert s.count(old) == count, (page, old, s.count(old))
        with io.open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(s.replace(old, new))
    print(len(ANSWERS), 'applied')


if __name__ == '__main__':
    main()
