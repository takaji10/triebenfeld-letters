# -*- coding: utf-8 -*-
"""Oe 1 Bü 9454: the editor's answers on the spot sheet of the four words (2026-12-02, to-do t946).

    python units/oe1bu9454/intake/scripts/four_words_2026_12_02.py            # check only
    python units/oe1bu9454/intake/scripts/four_words_2026_12_02.py --write    # once

The sheet (review/oe1bu9454/four_words.csv, crops from the archive's scans) asked the open word of letter 21
and the three words two readers had changed on 2026-11-22 (four_words_2026_11_22.py). The editor:

- letter 39: "nach Königl. reisen", as the text had it before 2026-11-22 (not "Königs:");
- letter 170: "die Wüsten", as before (not "Kisten");
- letter 303: "Dem p Über" confirmed;
- letter 21: "die Geuerster; looks like. I'm not sure": the word stands as the editor reads it, with its [?].

The English follows (reference/english_corrections.yml); the original's letters stay out of it.
"""
import csv, hashlib, io, os, sys

UNIT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WHY = "the editor on the spot sheet of 2026-12-02 (to-do t946)"
CHANGES = [  # (pad, page, old, new, note)
    ('oe1bu9454-021', 1, 'an die Genuenſter Fürſt geſchickt', 'an die Geuerſter[?] Fürſt geſchickt', '"die Geuerster; looks like. I\'m not sure"'),
    ('oe1bu9454-039', 1, 'ungehindert nach Königs: reisen kan.', 'ungehindert nach Königl. reisen kan.', 'the reading before 2026-11-22 restored'),
    ('oe1bu9454-170', 2, 'daß heute die Kisten mit der', 'daß heute die Wüsten mit der', 'the reading before 2026-11-22 restored'),
]


def main():
    write = '--write' in sys.argv
    sys.stdout.reconfigure(encoding='utf-8')
    path = os.path.join(UNIT, 'corpus.txt')
    text = io.open(path, encoding='utf-8', newline='').read()
    dp = os.path.join(UNIT, 'transcription_decisions.csv')
    log = io.open(dp, encoding='utf-8').read()
    rows = []
    for pad, page, old, new, note in CHANGES:
        if text.count(old) == 0 and text.count(new) == 1:
            print('already done:', pad)
            continue
        assert text.count(old) == 1, (pad, text.count(old))
        text = text.replace(old, new)
        key = hashlib.md5(('%s|%s|%s' % (pad, old, new)).encode()).hexdigest()[:8]
        if key not in log:
            rows.append([key, pad, page, old, new, '%s -> %s' % (old, new), '%s: %s' % (WHY, note)])
    print('%d decision(s)' % len(rows))
    if write:
        io.open(path, 'w', encoding='utf-8', newline='').write(text)
        with io.open(dp, 'a', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(rows)
        print('written')


if __name__ == '__main__':
    main()
