# -*- coding: utf-8 -*-
"""Joins the settled page readings of Nr. 4680 (intake/reading/) into corpus.txt.

    python units/iharep74nr4680/intake/assemble.py

Writes corpus.txt and office_notes.yml. A draft's date and address, written at
its head or in its margin, open its part of the page; the office's marks close
it. Folio numbers, the readers' descriptions of strokes and unread paraphs are
left out. Struck passages are not in the readings. Run again after a reading
changes.
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)
READ = os.path.join(HERE, 'reading')

DOCS = [
    (1, ['0003_a2']), (2, ['0004_a2']), (3, ['0005_a2', '0006_a1']), (4, ['0006_a2', '0007_a1']),
    (5, ['0007_a2', '0008_a1', '0008_a2', '0009_a1', '0009_a2', '0010_a1', '0010_a2', '0011_a1', '0014_a2',
         '0015_a1', '0015_a2', '0016_a1']),
    (6, ['0016_a2', '0017_a1', '0017_a2', '0018_a1', '0018_a2', '0019_a1', '0019_a2', '0020_a1']),
    (7, ['0020_a2', '0021_a1', '0021_a2', '0022_a1', '0022_a2', '0023_a1', '0023_a2', '0024_a1', '0024_a2',
         '0025_a1', '0025_a2', '0026_a1']),
    (8, ['0026_a2', '0027_a1', '0028_a1']), (9, ['0028_a2', '0029_a1']), (10, ['0031_a2', '0032_a1']),
    (11, ['0032_a2', '0033_a1']), (12, ['0033_a2', '0034_a1', '0034_a2', '0035_a1', '0037_a2', '0038_a1']),
    (13, ['0038_a2', '0039_a1']), (14, ['0039_a2']), (15, ['0040_a2']),
]
# page: (lines that open it, the office's marks that close it)
HEAD_OFFICE = {
    '0003_a2': (['Berlin d. 10. Julius 1817.', 'An', 'des K. Staats und Justitz Ministers', 'Herrn v. Kircheisen',
                 'Excellenz.'], ['6640.', 'No. 3516.', 'F. 9/7.']),
    '0004_a2': ([], ['pr. 26. Juli 1817.', 'Num: 7470.', 'Zu den Acten.', 'Berl. 29/7 17.']),
    '0005_a2': ([], ['pr. 20 Aug 1817.', '8052.']),
    '0006_a2': (['Nürnberg, d. 28. Aug: 1817.', 'An', 'die Frau Gräfin v. Mia¬', 'czynska geb: v. Prusczins¬',
                 'ka Hochgebohrn', 'zu Berlin', 'im Gasthofe zur Stadt Rom.'],
                ['8052.', 'abg: 1/9.', 'Nach vier Wochen wieder¬', 'vorzulegen, wenn inzwischen',
                 'die Antwort d. H. Justitz¬', 'Ministers nicht eingegangen', 'sein sollte.']),
    '0007_a2': ([], ['Pr: d. 11. Septbr 1817.', 'Num: 8489.']),
    '0016_a2': ([], ['Pr: d. 30. Juny 1817.', 'Num: 6640.']),
    '0020_a2': ([], ['pr d. 27. Juny 1817.', 'Num. 6505.', 'dem Herrn Geheimen Rath und Oberpräsidenten',
                     'von Zerboni di Sposetti zum Gutachten', 'Berlin den 27 Juny 1817', 'CFvHardenberg']),
    '0026_a2': (['Pyrmont d. 26. Sept. 1817.', 'An', 'die Frau Gräfin v. Mianczynska',
                 'gebh v. Prusczinska Hochgebohrn'],
                ['8489.', 'abgeg cal[?] 5/10.', 'Das Gutachten d. H. Justiz Ministers', 'ist abschriftlich beyzufügen',
                 'u. die mit Bleistift enclavirten', 'Stellen bey der Abschrift', 'wegzulassen.']),
    '0028_a1': (['An', 'des Herrn Geheimen Raths und Ober Präsi¬', 'denten Herrn v. Zerboni', 'Hochwolb[?] zu Posen.'],
                ['abgeg: c. all', '5/10.', 'Rother[?] 24/9']),
    '0028_a2': ([], ['Præ. 7. October 1817.', 'Num. 9053.', 'Zu den Acten, da die Bittstellerin inzwischen be-',
                     'schieden ist. Berl. 8 Octob. 1817.']),
    '0031_a2': ([], ['Num 10463.', 'dem K. Gh LegRt[?]', 'Herrn Eichhorn[?] Hw[?]', 'vorzulegen', 'Rother', '23/11 17[?]',
                     'Nach 3 Wochen wied[?]', 'einzulegen.']),
    '0032_a2': ([], ['prsd: 12 Novbr 1817.', 'Num 10164.', 'Mit der Entscheidung Sr M[?] des',
                     'Königs wieder vorzulegen', 'Nach der Cab. Extr. ist eine Immediat Vorstellung der',
                     'Gräfin von Miaczynska nicht eingegangen, auch',
                     'ist von einer solchen Vorstellung beim Journal', 'des Cabinets nichts auszumitteln gewesen. Adler.',
                     '21/11.', 'Das Immediat Gesuch ist', 'Eur Hochwohlgeb. gestern',
                     'sub N. 10,463. des Journals', 'vorgelegt worden. Hoogeweg', '23/11[?].', 'Nach Sr: Durchlaucht',
                     'Bestimmung sind die', 'sämmtlichen Verhandlungen', 'in dieser Angelegenheit',
                     'dH GhLegRt[?] Eichhorn[?]', 'H[?] zum gefälligen', 'Gutachten vorzulegen']),
    '0038_a2': (['Berlin den 31t[?] Januar 1818.', 'An', 'die Gräfin Michalina von Miaczynska',
                 'geborne von Prusimska', 'in', 'Posen.'],
                ['No: 10463. & 10164.', 'abgg. 4/2. 18.', 'Acta sind nach dem Abgang', 'dieser Kab. Ordre wieder',
                 'vorzulegen, um auch das', 'Schreiben des Fürsten[?] Radziwil', 'k. H. alsdan̄ zu beantworten']),
    '0039_a2': (['Schloß Engers am 28. Februar 1818.', 'An', 'die Frau Fürstin von Radziwill', 'Königl. Hoheit',
                 'in Posen'], ['R. J. No. 1745.', 'Nom. 10463 & 10164.', 'd: 3/3 abgg.']),
    '0040_a2': ([], ['pr: 22 März 1818', 'N. 2501. RJ.', 'Zu den Akten. Schloß[?] Engers[?] den', '24t Maerz 1818.']),
}


def read(name):
    p = os.path.join(READ, name + '.txt')
    if not os.path.isfile(p):
        return []
    with io.open(p, encoding='utf-8') as f:
        return [x.rstrip() for x in f.read().split('\n') if x.strip()]


def main():
    out, offices, seen = ['[PAGE 0001_a]'] + read('0001_a'), [], {'0001_a'}
    for doc, pages in DOCS:
        out.append('[DOC %d]' % doc)
        for pid in pages:
            head, office = HEAD_OFFICE.get(pid, ([], []))
            text = read(pid)
            assert text or head, pid
            out.append('[PAGE %s]' % pid)
            out += head + text + office
            if office:
                offices.append((doc, pid, office[0], len(office)))
            seen.add(pid)
    missing = {f[:-4] for f in os.listdir(READ) if f.endswith('.txt') and not f.endswith('_note.txt')} - seen
    missing = {m for m in missing if read(m)}
    assert not missing, ('pages in no document', sorted(missing))
    y = ["# The office's marks, at the end of their page (intake/assemble.py).", 'blocks:']
    for doc, pid, first, n in offices:
        y += ["  - letter: '%d'" % doc, "    page: '%s'" % pid, "    first: '%s'" % first.replace("'", "''"),
              '    lines: %d' % n]
    for name, lines in (('corpus.txt', out), ('office_notes.yml', y)):
        with io.open(os.path.join(UNIT, name), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(lines) + '\n')
    print(len(DOCS), 'documents,', len(seen) - 1, 'pages,', len(out), 'lines,', len(offices), 'office blocks')


if __name__ == '__main__':
    main()
