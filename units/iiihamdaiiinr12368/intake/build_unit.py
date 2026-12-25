# -*- coding: utf-8 -*-
"""How the page files became corpus.txt, office_notes.yml and margin_notes.yml.

    python units/iiihamdaiiinr12368/intake/build_unit.py            # check only
    ... --write

Run once (2026-12-25). The page files it reads (transcriptions/, made by
settle.py) are removed afterwards; corpus.txt is the text from then on, and
this script stays as the record of where each document begins and ends.

Thirty documents: the eighteen of the clean copies (approved by the editor,
2026-12-23) and the ministry's twelve draft letters, each its own document
(the editor, 2026-12-25). Three pages hold the end of one draft and the start
of the next (0017_a1, 0038_a1, 0084_a1). The four registry notes (0012_a2,
0022_a2, 0023_a1, 0050_a2) are images without a transcription.
"""
import csv
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)
TR = os.path.join(UNIT, 'transcriptions')

NOTE_PAGES = ('0012_a2', '0022_a2', '0023_a1', '0050_a2')
NOTE_LINE = '[Kanzleivermerk, nicht transkribiert]'

# page: (first line of the second document on it, blocks of the page that stay
# with the first document, by their first text line)
SPLITS = {
    '0017_a1': ('In Folge der, in Ew. p Eingabe', ()),
    '0038_a1': ('Ew. Exc. beehrte sich das unt. Min.', ('10.',)),
    '0084_a1': ('Ew. Excellenz dankt das unterz. Ministerium ver¬', ()),
}

# (pages; "+" the part of a shared page from its second document on, "-" the
# part before it), is it a draft
DOCS = [
    (['0005_a2', '0006_a1'], False),
    (['0006_a2'], True),
    (['0008_a2', '0009_a2'], False),
    (['0010_a2', '0011_a2', '0012_a2'], False),
    (['0014_a2', '0015_a1', '0015_a2'], False),
    (['0016_a2', '0017_a1-'], True),
    (['0017_a1+', '0017_a2'], True),
    (['0019_a2', '0020_a2'], False),
    (['0021_a2', '0022_a1', '0022_a2', '0023_a1'], True),
    (['0024_a2', '0025_a1'], False),
    (['0025_a2', '0026_a1', '0026_a2', '0027_a1', '0027_a2'], True),
    (['0029_a2', '0030_a1', '0030_a2', '0031_a2', '0032_a1', '0032_a2', '0033_a1'], False),
    (['0033_a2', '0034_a1', '0034_a2', '0035_a1'], True),
    (['0035_a2', '0036_a1', '0036_a2', '0037_a1', '0037_a2', '0038_a1-'], True),
    (['0038_a1+', '0038_a2', '0039_a1', '0039_a2', '0040_a1', '0040_a2'], True),
    (['0041_a2', '0042_a2', '0043_a1'], False),
    (['0043_a2', '0044_a1', '0044_a2'], True),
    (['0045_a2'], False),
    (['0047_a2'], False),
    (['0049_a2', '0050_a1', '0050_a2'], True),
    (['0052_a2'], False),
    (['0054_a2'], False),
    (['0056_a2', '0057_a1', '0057_a2', '0058_a1', '0058_a2'], False),
    (['0059_a1'], False),
    (['0059_a2', '0060_a1', '0060_a2', '0061_a1', '0061_a2', '0062_a1', '0062_a2',
      '0063_a1', '0063_a2', '0064_a1', '0064_a2', '0065_a1', '0065_a2', '0066_a1',
      '0066_a2'], False),
    (['0067_a1', '0067_a2', '0068_a1'], False),
    (['0068_a2', '0069_a1', '0069_a2', '0070_a1', '0070_a2', '0071_a1'], False),
    (['0072_a2', '0073_a1', '0073_a2', '0074_a1', '0074_a2', '0075_a1', '0075_a2',
      '0076_a1', '0076_a2', '0077_a1', '0077_a2', '0078_a1', '0078_a2', '0079_a1',
      '0079_a2', '0080_a1'], False),
    (['0080_a2', '0081_a1', '0081_a2', '0082_a1', '0082_a2', '0083_a1', '0083_a2',
      '0084_a1-'], True),
    (['0084_a1+'], True),
]

# A block in the margin that belongs to the letter itself (address, subject,
# enclosure numbers); every other block is the office's.
MARGIN = re.compile(r"^(An( |$)|Berlin, den|betr|Betref|NB\.|[1-5]\.$|Tit\.|a linea|\[u'trz|\[md H)")


def note_line(page):
    return NOTE_LINE.replace('[K', '[Zweiter K') if page == '0023_a1' else NOTE_LINE


TABLE_DOC = 25          # the list of the creditors' cases: rows as comma-separated cells


def table_row(line):
    if line == 'Abschluß':
        return None     # the catchword at the foot of the last page
    cells = [c.strip().replace('\u00ac / ', '').replace(' / ', ' ') for c in line.split('|')]
    if cells[0].startswith('No des '):
        return None     # the column heads repeated on each later page (spelling varies);
                        # the table shows the first set ("No der ...") over every page
    if len(cells) > 1:
        cells = (cells + [''] * 4)[:4]
    buf = io.StringIO()
    csv.writer(buf, lineterminator='').writerow(cells)
    return buf.getvalue()


def read(page):
    """(body lines, [(label, lines)]) of one page file."""
    body, blocks, cur = [], [], None
    for line in io.open(os.path.join(TR, page + '.txt'), encoding='utf-8').read().split('\n'):
        line = line.rstrip()
        if not line:
            continue
        if line.startswith('{catchword}'):
            body.append(line[len('{catchword}'):].strip())
            cur = None
        elif line.startswith('{'):
            cur = (line[1:-1], [])
            blocks.append(cur)
        elif cur:
            cur[1].append(line)
        else:
            body.append(line)
    return body, blocks


def part(ref):
    page = ref.rstrip('+-')
    if page in NOTE_PAGES:
        return page, [note_line(page)], []
    body, blocks = read(page)
    if ref != page:
        first, stay = SPLITS[page]
        i = body.index(first)
        if ref.endswith('-'):
            body = body[:i]
            blocks = [b for b in blocks if b[1][0] in stay]
        else:
            body = body[i:]
            blocks = [b for b in blocks if b[1][0] not in stay]
    return page, body, blocks


def main(write):
    front = read('0002_a')[0]
    corpus = ['[PAGE 0002_a]'] + front
    notes = {'office': [], 'margin': []}
    used = []
    for n, (pages, draft) in enumerate(DOCS, 1):
        corpus.append('[DOC %d]' % n)
        for ref in pages:
            page, body, blocks = part(ref)
            used.append(ref)
            corpus.append('[PAGE %s]' % page)
            corpus += [r for r in map(table_row, body) if r is not None] if n == TABLE_DOC else body
            if page in NOTE_PAGES:
                notes['office'].append((n, page, note_line(page), 1, 'note'))
            # adjacent blocks of one kind are one block
            run = []
            for label, lines in blocks:
                kind = 'margin' if label.startswith('margin') and MARGIN.match(lines[0]) else 'office'
                if run and run[-1][0] == kind:
                    run[-1][1].extend(lines)
                else:
                    run.append((kind, list(lines)))
            for kind, lines in run:
                corpus += lines
                notes[kind].append((n, page, lines[0], len(lines), 'draft' if draft else 'in'))
    have = sorted(f[:-4] for f in os.listdir(TR) if f.endswith('.txt'))
    got = sorted({r.rstrip('+-') for r in used} - set(NOTE_PAGES) | {'0002_a'})
    assert have == got, (set(have) ^ set(got))
    print(len(DOCS), 'documents;', len(used), 'page parts;', len(corpus), 'corpus lines;',
          len(notes['office']), 'office blocks;', len(notes['margin']), 'margin blocks')
    if not write:
        return
    with io.open(os.path.join(UNIT, 'corpus.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(corpus) + '\n')
    for kind, rows in notes.items():
        out = ['# Text set apart on the site, written by intake/build_unit.py.',
               '#   first: the block\'s first line exactly as it stands in corpus.txt',
               '#   lines: how many lines the block has', 'blocks:']
        for n, page, first, count, src in rows:
            out += ["  - letter: '%d'" % n, "    page: '%s'" % page,
                    "    first: '%s'" % first.replace("'", "''"), '    lines: %d' % count]
            if kind == 'office' and src != 'in':
                out += ["    title: 'Office note'", "    title_de: 'Kanzleivermerk'"]
        with io.open(os.path.join(UNIT, kind + '_notes.yml'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(out) + '\n')
    print('written')


if __name__ == '__main__':
    main('--write' in sys.argv)
