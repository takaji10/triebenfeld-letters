# -*- coding: utf-8 -*-
"""Joins the settled page readings (intake/reading/) into corpus.txt.

    python units/ihagrrep7cnr1413/intake/assemble.py

Writes corpus.txt, office_notes.yml and hand_notes.yml. The division into
documents is Claude's proposal of 2026-12-13, for the editor to confirm.
A draft's dateline and address, written in its margin, open its part of the
page; the receiving office's marks close it and are listed in office_notes.yml.
Run again after a reading changes; do not edit corpus.txt by hand until the
page files are retired (docs/NEW_UNIT.md).
"""
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)
READ = os.path.join(HERE, 'reading')


def read(name):
    with io.open(os.path.join(READ, name + '.txt'), encoding='utf-8') as f:
        return [x.rstrip() for x in f.read().split('\n') if x.strip()]


def note(page):
    p = os.path.join(READ, page + '_note.txt')
    return read(page + '_note') if os.path.isfile(p) else []


DOCS = [  # number, pages
    (1, ['0002_a2']), (2, ['0003_a2']), (3, ['0004_a2']), (4, ['0005_a2']),
    (5, ['0006_a2', '0007_a1', '0007_a2', '0008_a1']), (6, ['0010_a2', '0011_a1']),
    (7, ['0011_a2', '0012_a1', '0012_a2', '0013_a1']), (8, ['0014_a2']),
    (9, ['0015_a2', '0016_a1', '0016_a2', '0017_a1', '0017_a2', '0018_a1']),
    (10, ['0019_a2']), (11, ['0020_a2', '0021_a2']),
    (12, ['0022_a2', '0023_a1', '0023_a2', '0024_a1', '0025_a2', '0026_a1', '0026_a2']),
    (13, ['0027_a2', '0028_a1', '0028_a2']), (14, ['0029_a2', '0030_a1']), (15, ['0030_a2']),
]
COVER = ['d 10. Novbr. 1796.', '– 5. Jan. 1797.', '– 1. Mart. 1798.', 'Südprß', 'Acta',
         'wegen Bevormundung der minorennen Michaline von Pru¬',
         'simska und deren Ansprüche an die confiscirten Güter ihres', 'Vaters.']


def pick(lines, first, last=None):
    """The lines of a note from `first` to `last`, both given whole."""
    i = lines.index(first)
    j = lines.index(last, i) if last else i
    return lines[i:j + 1]


def page(pid):
    """(head lines, text lines, office lines, second-hand lines) of one page."""
    t, n = read(pid), note(pid)
    head, office, hand = [], [], []
    if pid == '0002_a2':
        a = pick(n, 'Berlin d. 10t Novbr. 1796.', 'die Regierungs Deputation zu Thorn')
        b = pick(n, 'An\x00', 'in Cujavien') if 'An\x00' in n else None
        i = n.index('den Caspar Gr. v Skarbeck auf')
        b = n[i - 1:n.index('in Cujavien') + 1]
        i = n.index('des p. Herrn Grafen v Hoym Excellenz')
        c = n[i - 1:i + 1]
        s2 = t.index(next(x for x in t if x.startswith('Daß[?] auf die Anzeige')))
        s3 = t.index(next(x for x in t if x.startswith('Ew. Excellenz geruhen')))
        t = t[:s2] + b + t[s2:s3] + c + t[s3:]
        head = a
        # The stamp-duty note stands twice in the left margin, beside the first two drafts' addresses
        # (image, 2026-12-17); both read alike. A block is found by its first line, which must be
        # unique on the page, so the two identical marks follow the dispatch note and the number.
        office = ['d. 15t. sämtl. cum alleg. zur Post', 'S. 2663.', '6 gl. Stpl.[?]', '6 gl. Stpl.[?]']
    elif pid == '0004_a2':
        head = pick(n, 'Berlin den 2ten Decbr: 1796.', 'dHn EtMl[?] Grafen von Hoym Excell.')
        office = pick(n, 'Mund. u z. P. den 3. ejd', 'Vol. XII. Ins Acten')
    elif pid == '0006_a2':
        # The file number "S. 3029." stands at the foot of the page, at the left
        # (checked against the image, 2026-12-17): the office's, with the date
        # at the top right and the note in the left margin, not the petition's.
        t = [x for x in t if x != 'S. 3029.']
        office = ['[...] 17[?]. De[?] 96[?]'] + n[n.index('[left margin]') + 1:] + ['S. 3029.']
        hand = n[n.index('[decree beside the petition]') + 1:n.index('[left margin]')]
    elif pid == '0010_a2':
        head = pick(n, 'Berlin, d. 5. Januar 1797.', 'von Prusinska.)')
        r = t.index('#        #        #') if '#        #        #' in t else t.index('# # #')
        t = t[:r + 1] + pick(n, 'Resolution', 'zu Dresden.') + t[r + 1:]
        office = pick(n, 'NB. Drey ggl.[?] ausgelegtes Porto für die', 'einzuziehen.') + \
            ['d. 12n beydes zur Post.', 'S. 3029[?].']
    elif pid == '0014_a2':
        head = pick(n, 'Berlin d. 18t[?] Febr. 1797.', 'tair Herrn v Brinckmann[?] Hochwohlgb')
        office = pick(n, 'Mund. und befördl.[?] eodem', 'Act Spec.')
    elif pid == '0019_a2':
        head = pick(n, 'Berlin d 22t Febr. 1797.', 'die Regierungs Deputation zu Thorn.')
        office = pick(n, '+ Gütern', 'Not Spei[?]')
    elif pid == '0020_a2':
        head = pick(n, 'Berlin, d. 1. März 1798.', 'Friedrich Wilhelm König p')
        office = ['P. 615[?].']
    elif pid == '0021_a2':
        head = pick(n, 'Berlin, d. 1. März 1798.', '(wegen der minorennen v. Prusimska[?].)')
        office = pick(n, 'gratis', 'Aa liegen bey.') + ['d. 7te[?] c. all: z Post.', 'P. 605[?].']
    elif pid == '0030_a2':
        head = pick(n, 'Berlin den 24t April 1798.', 'Dresden.')
        office = pick(n, 'Mund. u. z. P. d. 27ten ej:', 'Vil[?].')
    elif pid == '0015_a2':
        office = ['g. 16. febr 97', 'S. 400.', 'Ad Spec:']
    else:
        office = [x for x in n if not x.startswith('[') and x not in ('3470[?]',)]
    return head, t, office, hand


def main():
    out, offices, hands, seen = ['[PAGE 0001_a]'] + COVER, [], [], set()
    for doc, pages in DOCS:
        out.append('[DOC %d]' % doc)
        for pid in pages:
            head, text, office, hand = page(pid)
            out.append('[PAGE %s]' % pid)
            out += head + text + hand + office
            if office:
                offices.append((doc, pid, office[0], len(office)))
            if hand:
                hands.append((doc, pid, hand[0], len(hand)))
            seen.add(pid)
    missing = {os.path.basename(f)[:-4] for f in os.listdir(READ)
               if f.endswith('.txt') and not f.endswith('_note.txt')} - seen
    assert not missing, ('pages in no document', sorted(missing))

    def write(name, lines):
        with io.open(os.path.join(UNIT, name), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(lines) + '\n')

    ROUTINE = {(6, '0010_a2')}     # postage notes: a routine mark whatever its length

    def blocks(comment, items, extra=()):
        y = ['# ' + comment, 'blocks:']
        for doc, pid, first, n in items:
            y += ["  - letter: '%d'" % doc, "    page: '%s'" % pid,
                  "    first: '%s'" % first.replace("'", "''"), '    lines: %d' % n] + (['    routine: true'] if (doc, pid) in ROUTINE else []) + list(extra)
        return y

    write('corpus.txt', out)
    write('office_notes.yml', blocks("The receiving office's marks, at the end of their page (intake/assemble.py).", offices))
    write('hand_notes.yml', blocks("A second voice on the same sheet: the draft decree beside Michalina's petition.", hands,
                                        ['    writer: 2', '    title: "Goldbeck\'s reply"',
                                         '    title_de: "Goldbecks Antwort"']))
    print(len(DOCS), 'documents,', len(seen), 'pages,', len(out), 'lines;', len(offices), 'office blocks')


if __name__ == '__main__':
    main()
