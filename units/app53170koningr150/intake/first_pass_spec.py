# -*- coding: utf-8 -*-
"""Writes review/app53170koningr150/first_pass.json, the editor's spot sheet (pipeline/review/first_pass_sheet.py),
from first_pass.txt beside this file and the questions below. Page image: review/app53170koningr150/pages/294.jpg."""
import io
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(ROOT, 'review', 'app53170koningr150', 'first_pass.json')
# y of the left end of the first and the last line; the lines rise about 110 pixels to the right
Y1, Y33, X0, X1 = 300, 3640, 320, 2661
Y = {1: 300, 2: 600, 5: 900, 33: 3640}


def ypos(n):
    k = sorted(Y)
    for a, b in zip(k, k[1:]):
        if a <= n <= b:
            return Y[a] + (Y[b] - Y[a]) * (n - a) / (b - a)


def q(id, group, box, text, ask, *options):
    return {'id': id, 'group': group, 'pictures': [['294', b] for b in (box if isinstance(box[0], list) else [box])],
            'text': text, 'ask': ask, 'options': list(options)}


S, A, N = 'Sense', 'Abbreviations', 'Names and letters'
Q = [
    q('adora', S, [[440, 2260, 1700, 2500], [1300, 2900, 2661, 3160]],
      'Clenodia Inventaria / {{adora}} morte ejus in bonis Trąbczyn p[er] Te p[rae]venta ... Clenodiorum Invent[ariorum] {{Adorum}} morte ejus',
      'The word stands twice. I take it for the Latin "ador", grain: the jewels, the stock and the grain that Prusimski took at Trąbczyn at her death. Do you read "adora" and "Adorum"?',
      'adora ... Adorum', 'ac ora ... Adorum', 'aliora ... Aliorum'),
    q('praeventa', S, [[1700, 2180, 2661, 2400], [440, 3110, 1500, 3340]],
      'p[er] Te {{p[rae]venta}} ... morte ejus {{p[rae]vent[o]rum}}',
      'The p inside a loop is the clerk\'s sign for "præ" (as in "præsen~" and "præstand~"); the p with a stroke is "per", the p with a tail "pro". So "seized beforehand by you". The second ends with a raised sign like rum. Agreed?',
      'p[rae]venta ... p[rae]vent[o]rum', 'p[er]venta ... p[er]vent[o]rum', 'p[ro]venta ... p[ro]vent[o]rum'),
    q('sum', S, [440, 1640, 2000, 1900], 'Summamq[ue] {{21000}} {{f[lorenorum] p[olonicalium]}}', 'The figure, and "fp" for Polish florins (złoty)?', '21000 f[lorenorum] p[olonicalium]', '21000 fp', '27000 f[lorenorum] p[olonicalium]'),
    q('date', S, [420, 3380, 2661, 3700], 'Petricoviæ F[e]r[i]a 2da p[os]t D[omini]cam Ramispalmarum {{q[u]adr[agesima]lem}} p[ro]x[im]a A[nn]o D[omi]ni {{1781}}', 'The Monday after Palm Sunday, 9 April 1781. Are the last line\'s letters right?', 'q[u]adr[agesima]lem ... 1781', 'q[u]adr[agesima]lem ... 1784'),

    q('brown', S, [420, 1250, 2400, 1500], 'pareas. Ad Instantiam M[agnifi]ci Stephani Zielonacki {{Judicis T[e]rr[est]ris Calissien[sis]}} Act[oris]',
      'The paler brown strokes here (and as dashes lower down) look like the print of pen strokes on another leaf, not a deletion: nothing is left out of the text. Agreed?', 'Not a deletion', 'Words are struck out'),

    q('olim', A, [[1400, 1620, 2661, 1820], [1400, 1760, 2661, 1960]], '{{ol[im]}} M[agnifi]cæ ... p[er] {{ol[im]}} M[agnifi]cam', 'The sign is an o with the doubled, looped letter that also ends Act~, retent~, parit~ and Dat~. The sense is "olim" (the late). In Konin Gr.118 your text has "ott~".', 'ol[im]', 'ott~'),
    q('jm', A, [400, 450, 1600, 700], 'Tibi {{J[llustri] M[agnifi]co}} Antonio Prusimski', 'JM as Illustris Magnificus, as in the other Konin books?', 'J[llustri] M[agnifi]co', 'JM[agnifi]co'),
    q('omnibus', A, [1300, 640, 2661, 900], 'de Bonis tuis {{g[e]n[erali]t[e]r o[mni]b[us]}} mandamus', 'The page has "gntr OOb9": a doubled O for the plural, written once by your rule for doubled letters.', 'g[e]n[erali]t[e]r o[mni]b[us]', 'g[e]n[erali]t[e]r oo[mni]b[us]'),
    q('condr', A, [420, 800, 2661, 1240], 'Juditio {{Cond[escenso]r[ia]li}} ... {{Cond[escensio]nis}} ... {{p[ersona]l[i]t[e]r}}', 'The page has "Condrli", "Condnis" and "pltr". Certain enough to expand?', 'Cond[escenso]r[ia]li ... Cond[escensio]nis ... p[ersona]l[i]t[e]r', 'Keep the tildes'),
    q('end', A, [420, 3180, 2661, 3560], '{{sentent[iari]}} sis {{parit[urus]}} et {{J[u]d[icia]l[ite]r}} responsurus {{Dat[um]}}', 'The closing formula ("Sitis parituri ... Judicialiter ... responsuri Datum" in Gr.118). Certain enough to expand?', 'sentent[iari] ... parit[urus] ... J[u]d[icia]l[ite]r ... Dat[um]', 'Keep the tildes'),

    q('pruz', N, [420, 1760, 1900, 1960], 'de {{Pruzimskie}} Zakrzewska', 'Is the fourth letter z here (Prusimski has s elsewhere on the page)?', 'Pruzimskie', 'Prusimskie'),
    q('amittae', N, [420, 1880, 1500, 2080], '{{Amittæ}} tuæ', 'Two t\'s, for "amitæ" (of your father\'s sister).', 'Amittæ', 'Amitæ'),
    q('rozra', N, [[420, 1970, 1700, 2190], [1700, 2290, 2661, 2500], [420, 2460, 1500, 2680]], 'de {{Rozrazewskie}} ... de {{Rozra / zewskie}}', 'No d in either place?', 'Rozrazewskie (both)', 'Rozdrazewskie (both)'),
]

text = []
lines = [ln.split(' ', 1) for ln in io.open(os.path.join(HERE, 'first_pass.txt'), encoding='utf-8').read().splitlines()
         if ln.strip() and not ln.startswith(('#', '@'))]
num = [(int(k), t) for k, t in lines]
starts = [1, 2, 6, 10, 14, 18, 22, 26, 30, 34]
blocks = []
for a, b in zip(starts, starts[1:]):
    top = 120 if a == 1 else int(ypos(a)) - 250
    blocks.append({'box': [X0, top, X1, int(ypos(b - 1)) + 110], 'lines': [['294.%d' % n, t] for n, t in num if a <= n < b]})
spec = {'title': 'Konin Gr.150, leaf 294: spot sheet',
        'intro': ['A citation in the king\'s name, dated at Piotrków on 9 April 1781: Stefan Zielonacki, judge of the Kalisz land court, against Antoni Prusimski. '
                  'Part 1 asks about the places I am not sure of. Part 2 is the whole text beside pictures of the page. Answers save as you go.',
                  'How it is written: the clerk\'s spelling and line breaks; supplied letters in square brackets; "=" where the clerk marks a word broken at the line end; æ for the clerk\'s ligature. '
                  'The first button of each question is what stands now. The marks at the right edge of the first lines ("ij", "r a") belong to the leaf behind and are left out.'],
        'pages': {'294': {'label': '294', 'image': 'pages/294.jpg'}}, 'questions': Q,
        'text': [{'page': '294', 'doc': 'The citation', 'blocks': blocks}]}
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(spec, ensure_ascii=False, indent=1))
print('wrote', len(Q), 'questions', sum(len(b['lines']) for b in blocks), 'lines')
