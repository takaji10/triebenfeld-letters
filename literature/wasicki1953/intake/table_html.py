# -*- coding: utf-8 -*-
"""Wąsicki (1953), pp. 162-167: put the reviewed table on the work's page (to-do t930).

    python literature/wasicki1953/intake/table_html.py --take FILE.xlsx   # the editor's sheet -> poznan_table_reviewed.csv
    python literature/wasicki1953/intake/table_html.py                    # the CSV -> original.md and english.md

The editor reviewed the main tab of poznan_table.xlsx, columns A to Q only, and
handed it back on 2026-12-22. poznan_table_reviewed.csv holds those columns and
the page of each row (column R, which only splits the table); a cell that a
brace shares with the row above is "^". Column S and the other two tabs were not
reviewed and are not used. poznan_table.py made the sheet the editor reviewed:
do not run it to change this table.
"""
import csv
import html
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
CSV = os.path.join(HERE, 'poznan_table_reviewed.csv')
COLS = list('ABCDEFGHIJKLMNOPQ')


def take(path):
    import openpyxl
    ws = openpyxl.load_workbook(path).worksheets[0]
    held = {}
    for m in ws.merged_cells.ranges:
        assert m.min_col == m.max_col, str(m)
        for r in range(m.min_row + 1, m.max_row + 1):
            held[(r, m.min_col)] = True
    with io.open(CSV, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['page'] + [ws.cell(1, c).value for c in range(1, 18)])
        for r in range(2, ws.max_row + 1):
            vals = ['^' if (r, c) in held else str(ws.cell(r, c).value or '') for c in range(1, 18)]
            w.writerow([int(float(ws.cell(r, 18).value))] + vals)
    print('wrote', os.path.basename(CSV), ws.max_row - 1, 'rows')


# the descriptive words of the third column; the place names stay as printed
EN = [
    ('Kolonia obok wsi ', 'Colony beside the village '),
    ('na folwarkach ', 'on the manor farms '),
    ('na folwarku ', 'on the manor farm '),
    ('na folw: ', 'on the manor farm: '),
    ('na folw. ', 'on the manor farm '),
    ('kolonia przy folw. ', 'colony by the manor farm '),
    ('kolonia przy wsi ', 'colony by the village '),
    ('kol. przy wsi ', 'col. by the village '),
    ('kol. koło wsi ', 'col. near the village '),
    ('przy wsi (', 'by the village ('),
    ('przy wsi ', 'by the village '),
    ('koło wsi ', 'near the village '),
    ('we wsiach: ', 'in the villages: '),
    ('we wsi Gęsinie do obsadzenia', 'in the village Gęsin, to be settled'),
    ('na wsi ', 'in the village '),
    ('w leśnictwie Trzemeszno przygotowano do obsadzenia', 'in the Trzemeszno forest district, made ready for settlement'),
    ('w gnieźnieńskim urzędzie domen', 'in the Gniezno domain office'),
    ('w kłeckim urzędzie domen', 'in the Kłecko domain office'),
    ('w urzędzie domen', 'in the domain office'),
    ('dodatkowo osiedlono w Sasinowie', 'settled in addition at Sasinowo'),
    ('Osadzono następnie na tej kolonii', 'Settled later on this colony'),
    ('osadzono następnie na tej kolonii', 'settled later on this colony'),
    ('Przygotowano do osiedlenia', 'Made ready for settlement'),
    ('przy Orpiszewie', 'at Orpiszew'),
    ('przy mieście', 'by the town'),
    ('wójtostwo ', 'the wójt\'s holding '),
    ('kolonia ', 'colony '),
    ('kol. ', 'col. '),
    ('Razem', 'Total'),
]


def english_name(s):
    for pl, en in EN:
        if s.startswith(pl):
            return (en + s[len(pl):]).replace(' koło wsi ', ' near the village ').replace(' przy wsi ', ' by the village ')
    return s


HEADS = {
    'pl': ('L. p.', 'Urząd domen (Domänenamt)', 'Nazwa i rodzaj osiedla', 'Liczba osiedl. kolonist.', 'Obszar osiedla ogółem',
           'Obszar ziemi przydzielanej poszczególnym rodzinom kolonistów', 'rodzin', 'osób', 'morgi', 'łany (Hufe)', 'ponad 3'),
    'en': ('No.', 'Domain office (Domänenamt)', 'Name and kind of settlement', 'Colonists settled', 'Area of the settlements in all',
           'Area of land allotted to the individual colonist families', 'families', 'persons', 'morgen', 'hides (Hufe)', 'over 3'),
}


def head(lang):
    lp, office, name, settled, area, land, fam, pers, morg, lany, over = HEADS[lang]
    th = lambda s, **a: '<th%s>%s</th>' % (''.join(' %s="%d"' % (k, v) for k, v in a.items()), html.escape(s, quote=False))
    return ('<thead><tr>' + th(lp, rowspan=3) + th(office, rowspan=3) + th(name, rowspan=3) + th(settled, colspan=2, rowspan=2)
            + th(area, colspan=3, rowspan=2) + th(land, colspan=9) + '</tr>'
            + '<tr>' + th(morg, colspan=5) + th(lany, colspan=4) + '</tr>'
            + '<tr>' + ''.join(th(s) for s in (fam, pers, 'Ł.', 'M.', 'P.', '1—3', '3—6', '6—10', '15—20', '20—30',
                                               '1—1,5', '1,5—2', '2—3', over)) + '</tr></thead>')


def table(rows, lang):
    cells = [[r[i] for i in range(1, 18)] for r in rows]
    # "(same)" is a second line of figures under one printed name; "(figure alone)" stands on no name
    for row in cells:
        if row[2] == '(same)':
            row[2] = '^'
        elif row[2] == '(figure alone)':
            row[2] = ''
    out = []
    for i, row in enumerate(cells):
        tds = []
        for c, v in enumerate(row):
            if v == '^':
                assert i, 'a brace cannot begin a page'
                continue
            n = 1
            while i + n < len(cells) and cells[i + n][c] == '^':
                n += 1
            v = '—' if v == '-' else v
            if lang == 'en' and c == 2:
                v = english_name(v)
            tds.append('<td%s>%s</td>' % (' rowspan="%d"' % n if n > 1 else '', html.escape(v, quote=False)))
        out.append('<tr>' + ''.join(tds) + '</tr>')
    return '<table>' + head(lang) + '<tbody>\n' + '\n'.join(out) + '\n</tbody></table>'


def write():
    with io.open(CSV, encoding='utf-8', newline='') as f:
        rows = list(csv.reader(f))[1:]
    for name, lang in (('original.md', 'pl'), ('english.md', 'en')):
        path = os.path.join(WORK, name)
        s = io.open(path, encoding='utf-8', newline='').read()
        for page in range(162, 168):
            mine = [r for r in rows if r[0] == str(page)]
            new = '[p. %d]\n\n%s\n\n' % (page, table(mine, lang))
            s, n = re.subn(r'^\[p\. %d\]\n.*?(?=^\[p\. %d\])' % (page, page + 1), lambda m: new, s, flags=re.M | re.S)
            assert n == 1, (name, page)
        io.open(path, 'w', encoding='utf-8', newline='\n').write(s)
        print('wrote', name)


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--take':
        take(sys.argv[2])
    else:
        write()
