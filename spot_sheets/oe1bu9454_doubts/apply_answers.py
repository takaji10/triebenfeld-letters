# -*- coding: utf-8 -*-
"""Apply the editor's answers on the sheet (2026-12-25, 33 rows) to the transcription and the English.

Run once, from the repository root: python spot_sheets/oe1bu9454_doubts/apply_answers.py
Kept as the record; a second run stops because the old readings are gone.
"""
import csv
import hashlib
import io

S = 'oe1bu9454'
SRC = 'the editor, spot sheet of doubtful readings, 2026-12-25'

# (corpus line, old, new)
GERMAN = [
    (14500, '20ten Aug', '30ten Aug'),
    (17279, '11ten July', '15ten July'),
    (10148, 'minirt[?]', 'minirt'),
    (11795, '31000', '35000'),
    (20512, '130000', '120000'),
    (21175, '91[?]', '9[5?]'),
    (19065, '18000', '[1?]8000'),
    (3501, '20. 50', '20. 30[?]'),   # "Can't tell. More likely 30."
    (1672, 'Haupt', 'Haugt'),
    (1821, 'Trąbczyn', 'Trąpczin'),
    (1821, 'Kaemen', 'Kemen'),
]

# letter -> [(old, new)] in intake/translation/doc<N>.yml
ENGLISH = {
    24: [('Girard and Haupt', 'Girard and Haugt')],
    46: [('20, 50 per cent', '20, 30[?] per cent'), ("'20', '50'", "'20', '30'")],
    138: [('fixed[?] at 10,000', 'fixed at 10,000')],
    166: [('31,000 Rthl', '35,000 Rthl'), ("'31000'", "'35000'")],
    202: [('the 20th of Aug. 10', 'the 30th of Aug. 10')],
    236: [('11th July 1812', '15th July 1812')],
    268: [('18,000 Rthl yearly', '18,000[?] Rthl yearly')],
    287: [('130,000 for Italy', '120,000 for Italy'), ("'130000'", "'120000'")],
    297: [('[uncertain: 91] Friedrichs', '[uncertain: 95] Friedrichs')],
}


def main():
    p = f'units/{S}/corpus.txt'
    lines = io.open(p, encoding='utf-8', newline='').read().split('\n')
    pm = list(csv.DictReader(io.open(f'units/{S}/page_scan_map.csv', encoding='utf-8-sig')))
    log = []
    for n, old, new in GERMAN:
        eol = '\r' if lines[n - 1].endswith('\r') else ''
        text = lines[n - 1].rstrip('\r')
        assert text.count(old) == 1, (n, old, text)
        lines[n - 1] = text.replace(old, new) + eol
        d, page = next((r['letter'], r['image'].split('9454_')[1].split('-')[0]) for r in pm
                       if r['line_start'].isdigit() and int(r['line_start']) <= n <= int(r['line_end']))
        pad = f'{S}-{int(d):03d}' if d.isdigit() else f'{S}-{int(d[:-1]):03d}{d[-1]}'
        log.append([hashlib.md5(f'{S}|{n}|{old}|{new}'.encode()).hexdigest()[:8], pad, page,
                    text, text.replace(old, new), f'@{n} {old} -> {new}', SRC])
        print(n, '|', text.replace(old, new))
    english = {}
    for doc, reps in ENGLISH.items():
        f = f'units/{S}/intake/translation/doc{doc}.yml'
        s = io.open(f, encoding='utf-8').read()
        for old, new in reps:
            assert old in s, (doc, old)
            s = s.replace(old, new)
        english[f] = s
    io.open(p, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
    for f, s in english.items():
        io.open(f, 'w', encoding='utf-8', newline='\n').write(s)
    with io.open(f'units/{S}/transcription_decisions.csv', 'a', encoding='utf-8', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows(log)


main()
