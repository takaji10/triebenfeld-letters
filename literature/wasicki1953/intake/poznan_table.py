"""Wąsicki (1953), pp. 162-167: the table of the colonies of the Poznań department to 1804.

    python literature/wasicki1953/intake/poznan_table.py

To-do t919 (the editor, 2026-11-27): transcribed for the editor's review, not
yet on the work's page. Two Sonnet readers read the six pages blind from the
editor's PDF at full resolution (table_reading_2026-11-28/); they differed in 7
of 1764 cells, which Claude settled on the page (SETTLE below). Writes
poznan_table.csv (the settled reading, the source) and poznan_table.xlsx (the
editor's sheet: a figure shared by braced rows stands once, in merged and shaded
cells; a second sheet has the totals check).
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'table_reading_2026-11-28', 'readerA.csv')
# (page, row, column): the settled value, and why
SETTLE = {
    ('162', '9', 'persons'): ('13', 'an ink blot on the 1; both readers 13'),
    ('163', '1', 'l_1_1_5'): ('13', 'the flat-topped 3 of this type; 4 + 13 = the 17 families'),
    ('164', '9', 'persons'): ('', 'the brace joins rows 7-8 only; row 9 is five vacant places (5 v.)'),
    ('164', '13', 'name'): ('„ „ Charbin', 'two ditto marks as printed'),
    ('164', '13', 'area_l'): ('^', 'the dash stands centred on rows 12-13 with the 12'),
    ('166', '3', 'name'): ('„ „ Owieczki', 'two ditto marks as printed'),
    ('167', '5', 'office'): ('Staręczyn', 'printed with ę'),
}
HEAD = ['L. p.', 'Urząd domen (Domänenamt)', 'Nazwa i rodzaj osiedla',
        'rodzin', 'osób', 'Ł.', 'M.', 'P.',
        'morgi 1—3', '3—6', '6—10', '15—20', '20—30',
        'łany (Hufe) 1—1,5', '1,5—2', '2—3', 'ponad 3']
COLS = ['lp', 'office', 'name', 'families', 'persons', 'area_l', 'area_m', 'area_p',
        'm_1_3', 'm_3_6', 'm_6_10', 'm_4th', 'm_20_30', 'l_1_1_5', 'l_1_5_2', 'l_2_3', 'l_over_3']
LAND = COLS[8:]
README = [
    'Wąsicki (1953), pp. 162-167: the colonies of the Poznań department up to 1804.',
    'Transcribed for your review (to-do t919). Two readers read the pages blind; they differed '
    'in 7 of 1764 cells, settled by Claude on the page.',
    'Figures are as printed. A shaded, merged cell is one printed figure shared by the rows it '
    'spans (a brace, or a figure centred on a braced group).',
    '"(1 vacat)", "(5 v.)": vacant places, as printed. A row named "(same)" is a second line of '
    'figures under the same name; "(figure alone)" is a figure that stands on no entry\'s line.',
    'The totals check (second sheet): the printed totals agree with each other (the land columns '
    'add up to the 524 families), but the rows do not add up to them. The misfits sit mostly in '
    'the Ciążyń office (p. 162: Nowe Gałęzewo\'s 35 and the lone 52 in the 2-3 łany column).',
]


def rows():
    out = []
    for r in csv.DictReader(open(SRC, encoding='utf-8-sig')):
        for c in COLS:
            k = (r['page'], r['row_on_page'], c)
            if k in SETTLE:
                r[c] = SETTLE[k][0]
                r['notes'] = (r['notes'] + '; ' if r['notes'] else '') + 'settled: ' + SETTLE[k][1]
        out.append(r)
    return out


def num(x):
    m = re.match(r'\s*(\d+)', x or '')
    return int(m.group(1)) if m else 0


def checks(rs):
    total = next(r for r in rs if 'Razem' in r['name'])
    body = [r for r in rs if r is not total]
    lines = [('Column', 'Sum of the rows', 'Printed total (Razem)', 'Difference')]
    for c, h in zip(COLS[3:5] + LAND, HEAD[3:5] + HEAD[8:]):
        s = sum(num(r[c]) for r in body)
        lines.append((h, s, num(total[c]), s - num(total[c])))
    lines.append(('The printed totals of the land columns', sum(num(total[c]) for c in LAND),
                  'against the printed families', num(total['families'])))
    lines.append(())
    lines.append(('Rows (with their braced rows) whose land figures do not add up to their families',))
    groups = []
    for r in body:
        if any(r[c].strip() == '^' for c in ['persons'] + LAND) and groups:
            groups[-1].append(r)
        else:
            groups.append([r])
    for g in groups:
        fam = sum(num(r['families']) for r in g)
        ld = sum(num(r[c]) for r in g for c in LAND)
        if fam != ld:
            lines.append((f"p. {g[0]['page']}, row {g[0]['row_on_page']}", g[0]['name'],
                          f'families {fam}', f'land figures {ld}'))
    return lines


def main():
    rs = rows()
    with open(os.path.join(HERE, 'poznan_table.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rs[0].keys()), quoting=csv.QUOTE_ALL, lineterminator='\n')
        w.writeheader()
        w.writerows(rs)
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook()
    ws = wb.active
    ws.title = 'Table pp. 162-167'
    ws.append(HEAD + ['Page', 'Notes'])
    for c in ws[1]:
        c.font = Font(bold=True)
        c.alignment = Alignment(wrap_text=True, vertical='top')
    shade = PatternFill('solid', fgColor='FFF2CC')
    for r in rs:
        ws.append([r[c] for c in COLS] + [int(r['page']), r['notes']])
    # each shared figure merged over its braced rows
    for j, c in enumerate(COLS, start=1):
        i = 0
        while i < len(rs):
            k = i + 1
            while k < len(rs) and rs[k][c].strip() == '^':
                k += 1
            if k - i > 1:
                ws.merge_cells(start_row=i + 2, start_column=j, end_row=k + 1, end_column=j)
                cell = ws.cell(row=i + 2, column=j)
                cell.fill = shade
                cell.alignment = Alignment(vertical='center', horizontal='center')
            i = k
    widths = [5, 14, 34] + [7] * 14 + [6, 70]
    for j, wd in enumerate(widths, start=1):
        ws.column_dimensions[ws.cell(row=1, column=j).column_letter].width = wd
    ws.freeze_panes = 'D2'
    ck = wb.create_sheet('Totals check')
    for line in checks(rs):
        ck.append(list(line))
    for col, wd in zip('ABCD', (30, 40, 24, 18)):
        ck.column_dimensions[col].width = wd
    rd = wb.create_sheet('Read me')
    for t in README:
        rd.append([t])
    rd.column_dimensions['A'].width = 140
    wb.save(os.path.join(HERE, 'poznan_table.xlsx'))
    for line in checks(rs):
        print(*line, sep=' | ')


if __name__ == '__main__':
    main()
