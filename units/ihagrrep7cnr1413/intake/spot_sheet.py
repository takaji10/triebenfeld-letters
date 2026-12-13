# -*- coding: utf-8 -*-
"""The editor's spot sheet for Nr. 1413: review/ihagrrep7cnr1413/open_queries.csv and its pictures."""
import csv
import io
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(UNIT))
OUT = os.path.join(ROOT, 'review', 'ihagrrep7cnr1413')
PREFIX = 'I_HA_Rep_7_C_Nr_1413_'

# (document, page, word as in the text, other choices, picture box, question)
ROWS = [
    (1, '0002_a2', 'Pruszynszkischen[?]', 'Niadzynszkischen', (.36, .09, 1, .18),
     'The family name in the first draft. Both readers saw "Niadz..."; this clerk\'s "Pr" looks like "N" elsewhere.'),
    (1, '0002_a2', 'Smildzirowe[?]', 'Smilowice', (.36, .83, 1, .92),
     'A place near the end of the draft to Hoym.'),
    (5, '0006_a2', 'Zeitpuncte[?]', 'Zeitstelle', (.45, .36, 1, .44),
     'The note beside the petition, after "Prusinska und dem". The clean copy has "Zeit-Punkte".'),
    (5, '0006_a2', 'aufgegeben[?]', 'und gegeben', (.45, .46, 1, .53),
     'The same note, lower down. The clean copy has "aufgegeben".'),
    (7, '0013_a1', 'Ingeström[?]', 'Engeström', (.2, .39, 1, .48),
     'The Swedish name in Brinckman\'s letter.'),
    (8, '0014_a2', 'Prudzinska[?]', 'Prusinska', (.36, .06, .98, .13),
     'The daughter\'s name in the first line of the reply.'),
    (8, '0014_a2', '[...]', 'Grund', (.36, .24, .98, .30),
     'The word after "ungeachtet", on the stain.'),
    (8, '0014_a2', 'Rebellion[?]', 'Insurektion', (.36, .28, .98, .34),
     '"... eine Haupt trieb Feder der ..." in Südpreußen.'),
    (8, '0014_a2', 'Küchler[?]', 'Büchler', (.36, .49, .98, .56),
     'The name before "v Engestrom" at the end.'),
    (9, '0018_a1', 'vGaldenberg[?]', 'vGoldenberg', (0, .76, 1, .86),
     'The four signatures of the Thorn court. Is the last one right? Note any of the others you read differently.'),
    (11, '0020_a2', 'Goed[...][?]', 'Goldbeck|Goetz', (.40, .50, .98, .62),
     'The signature under the draft of 1 March 1798.'),
    (11, '0021_a2', 'Goetz[?]', 'Goez', (.45, .70, .98, .80),
     'The official who signs most of the drafts. One answer serves for all of them.'),
    (12, '0023_a2', 'Jaronowek[?]', 'Jaronower', (.0, .49, 1, .58),
     'The third of the mother\'s estates.'),
    (12, '0024_a1', 'Götze[?]', 'Goetz', (.0, .68, 1, .81),
     'The third signature of the Posen court.'),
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
    for k, (doc, pid, word, other, box, ask) in enumerate(ROWS, 1):
        hits = [i for i, p in page_of.items() if p == pid and word in corpus[i - 1]]
        assert hits, (pid, word)
        # the signature, where a word stands more than once on the page, is the last
        line = hits[-1] if word.startswith(('Goetz', 'Goed', 'Götze')) else hits[0]
        im = Image.open(os.path.join(ROOT, 'pages', PREFIX + pid + '.jpg')).convert('RGB')
        w, h = im.size
        c = im.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)))
        if c.width > 1500:
            c = c.resize((1500, int(c.height * 1500 / c.width)), Image.LANCZOS)
        name = 'q%02d.jpg' % k
        c.save(os.path.join(OUT, 'spot_img', name), quality=90)
        out.append({'key': 'q%02d' % k, 'letter': str(doc), 'line': str(line), 'word': word,
                    'options': word + '|' + other, 'note': ask, 'image': name})
    with io.open(os.path.join(OUT, 'open_queries.csv'), 'w', encoding='utf-8', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(out)
    ims = [Image.open(os.path.join(OUT, 'spot_img', r['image'])) for r in out]
    sheet = Image.new('RGB', (1500, sum(i.height + 10 for i in ims)), (255, 0, 255))
    y = 0
    for i in ims:
        sheet.paste(i, (0, y))
        y += i.height + 10
    sheet.resize((1000, int(sheet.height * 1000 / 1500))).save(os.path.join(OUT, 'check.jpg'), quality=80)
    print(len(out), 'rows')


if __name__ == '__main__':
    main()
