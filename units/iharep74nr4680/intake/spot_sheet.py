# -*- coding: utf-8 -*-
"""The editor's spot sheet for Nr. 4680: review/iharep74nr4680/open_queries.csv and its pictures."""
import csv
import io
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(UNIT))
OUT = os.path.join(ROOT, 'review', 'iharep74nr4680')
PREFIX = 'I_HA_Rep_74_Nr_4680_'

# (document, page, word as in the text, other choices, top and bottom of the picture, question)
ROWS = [
    (6, '0019_a2', '100,000[?]', '109,000', (.36, .52), 'The sum to be struck out of the mortgage. Is the third figure a 0 with the comma joined to it, or a 9?'),
    (5, '0015_a2', 'Rogemowice[?]', 'Kogemowice', (.56, .74), 'The place of v. Madalinski, sixth in the second list.'),
    (5, '0007_a2', 'Mięczynska[?]', 'Miączynska', (.18, .36), 'How the Justice Minister\'s clerk wrote her name.'),
    (7, '0020_a2', 'Pruszinska[?]', 'Prusimska', (.42, .60), 'Her mother\'s name in the petition.'),
    (7, '0020_a2', 'Schlauder[?]', 'Schlander', (.50, .74), 'A doctor at Danzig.'),
    (6, '0017_a2', 'Koemen[?]', 'Kaemen', (.30, .50), 'The estate beside Kolno.'),
    (6, '0019_a2', 'Leixner[?]', 'Leisner', (.14, .30), 'The bank director.'),
    (6, '0020_a1', 'Zerboni di Sposetti[?]', 'Zerboni de Sposetti', (.60, .92), 'The signature of the president at Posen.'),
    (12, '0034_a2', '[...]', 'Volontaires', (.08, .22), 'French: the overwritten word after "& de". Can you read it?'),
    (13, '0038_a2', '31t[?]', '3t', (.02, .14), 'The day in the date of the answer to her.'),
    (14, '0039_a2', '[...]', 'nur', (.48, .72), 'The small word inserted above "nichts thun kann".'),
    (15, '0040_a2', 'Leidweisen[?]', 'Leidwesen', (.45, .65), 'The Princess\'s letter.'),
]


def main():
    os.makedirs(os.path.join(OUT, 'spot_img'), exist_ok=True)
    corpus = io.open(os.path.join(UNIT, 'corpus.txt'), encoding='utf-8').read().split('\n')
    page_of, page = {}, None
    for i, line in enumerate(corpus, 1):
        if line.startswith('[PAGE '):
            page = line[6:-1]
        elif not line.startswith('[DOC '):
            page_of[i] = page
    out = []
    for k, (doc, pid, word, other, (a, b), ask) in enumerate(ROWS, 1):
        hits = [i for i, p in page_of.items() if p == pid and word in corpus[i - 1]]
        assert hits, (pid, word)
        im = Image.open(os.path.join(ROOT, 'pages', PREFIX + pid + '.jpg')).convert('RGB')
        w, h = im.size
        c = im.crop((0, int(a * h), w, int(b * h)))
        c = c.resize((1400, int(c.height * 1400 / c.width)), Image.LANCZOS)
        name = 'q%02d.jpg' % k
        c.save(os.path.join(OUT, 'spot_img', name), quality=90)
        out.append({'key': 'q%02d' % k, 'letter': str(doc), 'line': str(hits[0]), 'word': word,
                    'options': word + '|' + other, 'note': ask, 'image': name})
    with io.open(os.path.join(OUT, 'open_queries.csv'), 'w', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(out)
    ims = [Image.open(os.path.join(OUT, 'spot_img', r['image'])) for r in out]
    sheet = Image.new('RGB', (1400, sum(i.height + 10 for i in ims)), (255, 0, 255))
    y = 0
    for i in ims:
        sheet.paste(i, (0, y))
        y += i.height + 10
    sheet.resize((700, sheet.height // 2)).save(os.path.join(OUT, 'check.jpg'), quality=80)
    print(len(out), 'rows')


if __name__ == '__main__':
    main()
