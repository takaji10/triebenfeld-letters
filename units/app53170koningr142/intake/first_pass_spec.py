# -*- coding: utf-8 -*-
"""Writes review/app53170koningr142/first_pass.json, the editor's spot sheet (pipeline/review/first_pass_sheet.py),
from first_pass.txt beside this file and the questions below. Page images: review/app53170koningr142/pages/."""
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(ROOT, 'review', 'app53170koningr142', 'first_pass.json')

LABEL = {'105a': '105a', '105av': '105a verso', '105b': '105b', '105bv': '105b verso (turned)', '105c': '105c',
         '105cv': '105c verso', '105d': '105d', 'g0402_a2': 'Kalisz Gr.414, 402', 'g0403_a1': 'Kalisz Gr.414, 402 verso'}
DOC = {'105a': 1, '105av': 1, '105b': 1, '105bv': 1, '105c': 2, '105cv': 2, '105d': 2}
DOCNAME = {1: 'Document 1 (105a to 105b verso, signed Wstowski)', 2: 'Document 2 (105c to 105d, signed S[?]arnawski)'}
WIDTH = {'105a': 2430, '105av': 2478, '105b': 2542, '105c': 2396, '105cv': 2472, '105d': 2475}
# line -> y of its left end (pixels of the page image), read off the scans; lines between are spaced evenly
Y = {'105a': {1: 372, 14: 1464, 15: 1655, 40: 3626},
     '105av': {1: 380, 37: 3500},
     '105b': {1: 468, 2: 584, 3: 700, 5: 956, 6: 1257, 12: 1852, 13: 2177, 14: 2290, 15: 2398},
     '105c': {1: 438, 13: 1771, 14: 1962, 28: 3554},
     '105cv': {1: 394, 28: 3502},
     '105d': {1: 380, 6: 882, 7: 1086, 8: 1249, 9: 1400, 15: 2280, 16: 2566, 17: 2729, 18: 2891}}
RISE = {'105a': (70, 70), '105av': (170, 70), '105b': (90, 80), '105c': (70, 90), '105cv': (170, 70), '105d': (110, 130)}
BREAKS = {'105a': [1, 5, 10, 15, 20, 25, 29, 33, 37], '105av': [1, 5, 9, 13, 17, 21, 25, 28, 32, 35], '105b': [1, 6, 10, 13],
          '105c': [1, 5, 10, 14, 18, 22, 26], '105cv': [1, 4, 8, 12, 16, 20, 23, 26], '105d': [1, 4, 7, 9, 12, 16]}


def ypos(page, n):
    k = sorted(Y[page])
    for a, b in zip(k, k[1:]):
        if a <= n <= b:
            return Y[page][a] + (Y[page][b] - Y[page][a]) * (n - a) / (b - a)
    return Y[page][k[-1]]


def q(id, group, pics, text, ask, *options):
    return {'id': id, 'group': group, 'pictures': pics, 'text': text, 'ask': ask, 'options': list(options)}


N, A, B, G = ('Names', 'Dates and figures', 'Abbreviations and doubtful words',
              'Kalisz Gr.414: what its own scan and these two copies show (nothing there changes without your answer)')
Q = [
    q('sig2', N, [['105d', [300, 930, 2475, 1350]]], 'Martinus Starza {{S[?]arnawski}} Commissarius et Subdelegatus',
      'The first letter is shaped like the S of "Starza"; the second looks like k or h. Which name?',
      'S[?]arnawski', 'Skarnawski', 'Sharnawski', 'Czarnawski', 'Charnawski'),
    q('kinos1', N, [['105av', [400, 2450, 2478, 2720]]], 'Document 1: Michał {{Kinos}}', 'Kinos or Kines?', 'Kinos', 'Kines'),
    q('kines2', N, [['105cv', [400, 3080, 2472, 3300]]], 'Document 2: Michał {{Kines}}',
      'The vowel looks like e here. Kalisz Gr.414 is transcribed "Kinos".', 'Kines', 'Kinos'),
    q('bedka2', N, [['105cv', [400, 3180, 1700, 3400]]], 'Document 2: Chenryk {{Bedka}}', 'One reader saw "Budka" here; document 1 has Bedka.', 'Bedka', 'Budka'),
    q('tulka1', N, [['105av', [380, 2500, 1700, 2740]], ['105cv', [400, 3180, 2472, 3400]]],
      'Jan {{Tulka}}, Krystyan {{Tulka}} (document 1 above, document 2 below)', 'Is the initial T or F? (Compare T in "Trunkow", F in "Filii" and "Festum".)', 'Tulka', 'Fulka', 'Julka'),
    q('fryn1', N, [['105av', [300, 2640, 1500, 2850]]], 'Document 1: Samol {{Frynderberk}}', 'Document 2 writes Frinderberg.', 'Frynderberk', 'Frynderberg', 'Frinderberg'),
    q('est1', N, [['105av', [1250, 2560, 2478, 2820]]], 'Document 1: Bogusław {{Estthman[?]}}',
      'After E: long s or f, then two t-like letters and h? Gr.414 is transcribed "Effthman".', 'Estthman[?]', 'Estthman', 'Effthman', 'Esthman', 'Eftthman'),
    q('est2', N, [['105cv', [400, 3290, 1900, 3520]]], 'Document 2: Bogusław {{Estthman[?]}}', 'The same name in the second hand.', 'Estthman[?]', 'Estthman', 'Effthman', 'Esthman', 'Eftthman'),
    q('klin', N, [['105av', [1000, 2700, 2478, 2960]], ['105cv', [300, 3400, 1500, 3640]]],
      'Maci {{Klinczpon}} (document 1 above, document 2 below)', 'Is the last letter n or r? Gr.414 is transcribed "Klinczpor".', 'Klinczpon', 'Klinczpor'),
    q('owczarz', N, [['105av', [1000, 2700, 2478, 2960]]],
      'Maci Klinczpon {{Owczarz, Brudzewski}}, Antoni Pisarz',
      'The comma stands after "Owczarz", so the shepherd would be Klinczpon and Brudzewski another man (Gr.414 is transcribed "Klinczpor, owczarz Brudzewski", the shepherd being Brudzewski; there are twelve settlers either way). Is the comma there?',
      'Klinczpon Owczarz, Brudzewski', 'Klinczpon, Owczarz Brudzewski', 'No comma'),
    q('weln', N, [['105av', [1200, 2780, 2478, 3000]], ['105cv', [1300, 3350, 2472, 3600]]],
      'Wawrzyń {{Welner}} (document 1 above, document 2 below)', 'l or t in the middle?', 'Welner', 'Wetner'),
    q('fulw', N, [['105a', [400, 1080, 2000, 1260]], ['105c', [1050, 1240, 2396, 1430]]],
      '{{Fulwarskie}} in document 1, {{Fulwierskie}} in document 2', 'Are the two spellings right?', 'Fulwarskie / Fulwierskie', 'Fulwarskie in both', 'Fulwierskie in both'),
    q('niez1', N, [['105a', [1000, 2620, 2430, 2820]], ['105av', [1200, 230, 2478, 430]]],
      'Document 1: Capitaneu[m] {{Niezczeviense[m]}} (twice)', 'Nie-z-cz... or Nic-z-cz...?', 'Niezczevien-', 'Niczczevien-', 'Nieszczevien-', 'Nieczczevien-'),
    q('niez2', N, [['105c', [240, 3180, 1500, 3400]], ['105cv', [400, 980, 1900, 1200]]],
      'Document 2: Capitaneum {{Nieżczevien[sem]}} (105c), {{Niezczevien[sem]}} (105c verso)', 'The first seems to have a dot or stroke over the z, the second not.',
      'Nieżczevien[sem] / Niezczevien[sem]', 'Nieżczevien[sem] in both', 'Niezczevien[sem] in both', 'Nieczczevien[sem] in both'),
    q('loma', N, [['105a', [200, 3480, 1500, 3740]], ['105cv', [400, 900, 1700, 1080]]],
      'Bonorum Łukomia {{Łomowa}} (document 1 above, document 2 below)', 'Łomowa in both? (Konin Gr.115 has "Łumowo".)', 'Łomowa', 'Łumowa'),

    q('year1', A, [['105av', [600, 620, 2478, 840]]], 'Document 1: a[nn]o {{Elapso 1770}}',
      'The clerk first wrote "Præsenti 177[1?]", struck out "Præsenti" and wrote "Elapso" above it, and changed the last figure, which I take for 0 (Gr.414 has "elapso 1770"). Struck words are not transcribed.',
      'Elapso 1770', 'Elapso 1771', 'Elapso 177[?]'),
    q('year2', A, [['105cv', [380, 1430, 1500, 1640]]], 'Document 2: A[nn]o elapso {{177[0?]}}',
      'The last figure looks like a t or 1 written over something, with a small raised o after it: perhaps a copy of the corrected figure above. How should it stand?',
      '177[0?]', '1770', '1771', '177[?]'),

    q('decret', B, [['105a', [900, 2330, 2100, 2520]], ['105av', [900, 1200, 2478, 1680]], ['105cv', [380, 2030, 2472, 2360]]],
      '{{Decret~}}, {{specificat~}}, {{publicat~}}, {{obten~}} (several times in both documents)',
      'A doubled t with a loop. The same sign ends "relict[um]" in the note of entry. The sentence seems to need the plural ("Decretorum ... prolatorum"), but document 2 once writes "Decreto" in full, and your Gr.414 reads "Decreto", "specificato", "obtentam", "publicatam". My default keeps the tilde, as your rule says for an uncertain expansion.',
      'Keep the tilde: Decret~', 'Decret[orum], specificat[orum], obten[torum], publicat[orum]', 'Decret[o], specificat[o], obten[tam], publicat[am]', 'Decret[i], specificat[i]'),
    q('per', B, [['105a', [200, 2330, 1400, 2520]], ['105c', [300, 2860, 1700, 3030]]],
      '{{p[er]}} oblata[m] porrectæ (in both documents, twice each)', 'A p with a stroke below (document 1) or a loop (document 2): per or pro? Gr.414 is transcribed "pro[/post?] oblata" and "pro oblatam".', 'p[er]', 'p[ro]', 'p~'),
    q('gnan', B, [['105a', [1000, 2430, 2430, 2620]], ['105c', [700, 2980, 2396, 3160]]],
      'Ordinariis {{G[e]n[er]anibus}} Tribunalis (document 1 above, document 2 below)', 'Both clerks seem to write n where "Generalibus" needs l.', 'G[e]n[er]anibus', 'G[e]n[er]alibus'),
    q('wwj', B, [['105av', [1200, 1630, 2478, 1860]], ['105cv', [1500, 2310, 2472, 2560]], ['g0403_a1', [1500, 1500, 2503, 1800]]],
      'oddaie się {{WWJMci}} Panu Chełmskiemu (document 1, document 2, Gr.414)',
      'The strokes before JMci: one W or two? Gr.414 has "W[ielmożnemu?] [Jegomości?]".',
      'WWJMci', 'W[ielmożnemu] J[ego]M[oś]ci', 'W[ielmożnemu] W. J[ego]M[oś]ci', 'J[aśnie] W[ielmożnemu] J[ego]M[oś]ci'),
    q('reliq', B, [['105d', [1000, 490, 2475, 720]]], 'processu evictor[um] {{reliqsien~[?]}} et supra scriptis',
      'Document 1 and Gr.414 have "reliquit". What are the letters here?', 'reliqsien~[?]', 'relinquen[s]', 'reliquit', 'religsien~[?]'),
    q('poenam', B, [['105c', [900, 2320, 2396, 2520]]], 'Document 2: seu potius {{pœnam}} Banitionu[m] cum {{earund[em]}}', 'Document 1 has "pœnaru[m]". Does document 2 really have "pœnam"? And "earund[em]" or "eand[em]"?', 'pœnam ... earund[em]', 'pœnam ... eand[em]', 'pœnarum ... earund[em]'),
    q('hollandes', B, [['105c', [1050, 480, 2396, 780]]], 'Document 2: per {{Hollandes}} infra {{specificandes}} possesa {{Actaq[ue]}} ibidem', 'Document 1 has "Hollandos ... specificandos possesa Casaque". Right for document 2?', 'Hollandes ... specificandes ... Actaq[ue]', 'Hollandos ... specificandos ... Actaq[ue]', 'Hollandos ... specificandos ... Casaq[ue]'),
    q('appo', B, [['105c', [250, 2440, 2396, 2720]]], 'Document 2: Festum {{S[ancti] Bartholomæi}} {{Appostoli}}', 'The saint stands in the crease. "Appostoli" or "Apostoli"?', 'S[ancti] Bartholomæi Appostoli', 'S[ancti] Bartholomæi Apostoli', 'S[ancti] Bartholomei Appostoli'),
    q('marg1', B, [['105a', [0, 100, 900, 650]]], 'Margin of 105a: {{A}} / {{A.}} / {{1771 2 p[os]t f[estum] S[ancti] Andræ}} / {{Conin R. O.}}',
      'The two flourished A\'s look like pen trials. I take "R. O." for R[elationes] O[blatae], but leave it unexpanded.', 'As it stands', 'Leave out the two A\'s', 'Expand R[elationes] O[blatae]', 'Both: leave out the A\'s and expand'),
    q('marg2', B, [['105c', [80, 220, 900, 780]]], 'Margin of 105c (written at a slant): {{ob.}} / {{1771 Andr[eæ] oblata}} / {{Conin}}', 'Is the order right?', 'As it stands', '1771 Andr[eæ] / oblata / Conin, with "ob." left out'),
    q('lusk', B, [['105d', [350, 1480, 2475, 1980]]], '105d, note of entry: Borræ {{Lusnie}} per {{Hollendos}} {{posse / se}}', 'Three small doubts: Lusnie or Luskie; Hollendos or Hollendros; "possese" for possessæ.', 'Lusnie ... Hollendos possese', 'Luskie ... Hollendos possese', 'Lusnie ... Hollendros possese'),

    q('g1', G, [['g0402_a2', [150, 2120, 2449, 2330]]], 'Haeredis et {{jurevincentis}} (now)', 'On 7 October 2026 I changed your "jurevicentis" to "jurevincentis". All three copies have "jurevicentis": your first reading was the page\'s. Put it back?', 'jurevincentis (now)', 'jurevicentis'),
    q('g2', G, [['g0402_a2', [150, 2580, 2449, 2790]], ['g0403_a1', [150, 760, 2503, 1000]]], 'eodem {{pro[/post?] oblata}} porrectae (402) ... eodem {{pro oblatam}} porrectae (402 verso)', 'The page has the same p with a stroke in both places, and "oblata" ends with the sign for m.', 'as now', 'per oblatam (both)', 'pro oblatam (both)'),
    q('g3', G, [['g0402_a2', [150, 3110, 2449, 3320]]], 'Cathegoria {{Bonorae}} Łukom', 'The page has "Bonoru" with the sign for m, as elsewhere.', 'Bonorae (now)', 'Bonorum'),
    q('g4', G, [['g0402_a2', [150, 3330, 2449, 3540]]], 'nec non Decreti {{Tribunalibus}} Condescensionis', 'The page seems to have "Tribunalitij".', 'Tribunalibus (now)', 'Tribunalitii', 'Tribunalitij'),
    q('g5', G, [['g0402_a2', [150, 3620, 2449, 3850]]], 'et Aliorum {{Haredem}} ab una', 'The page seems to have "Hærede" with the sign for m.', 'Haredem (now)', 'Haeredem'),
    q('g6', G, [['g0402_a2', [150, 2050, 2449, 2240]]], 'Magnifici Stanislai {{Scibór}} Chełmski (402)', 'The page seems to have "Skibor" here ("Scibor" on 402 verso).', 'Scibór (now)', 'Skibor', 'Scibor'),
    q('g7', G, [['g0403_a1', [150, 600, 2503, 820]]], 'Feria 2da post {{Dominicae}} cantate', 'The page has "Dnica" with the sign for m.', 'Dominicae (now)', 'Dominicam'),
    q('g8', G, [['g0403_a1', [150, 2180, 2503, 2580]]], 'Samól {{Frinderberg}}, Bogusław {{Effthman}}', 'The page seems to have "Frynderberk". And the second name?', 'Frinderberg, Effthman (now)', 'Frynderberk, Effthman', 'Frynderberk, Estthman'),
    q('g9', G, [['g0403_a1', [150, 2360, 2503, 2660]]], 'Maci {{Klinczpor, owczarz Brudzewski}}', 'The page seems to have no comma after the first name and one after "owczarz": "Klinczpon owczarz, Brudzewski".', 'Klinczpor, owczarz Brudzewski (now)', 'Klinczpor owczarz, Brudzewski', 'Klinczpon owczarz, Brudzewski', 'Klinczpon, owczarz Brudzewski'),
    q('g10', G, [['g0403_a1', [150, 2840, 2503, 3060]]], 'suprascriptis {{Hollendis}}', 'The page seems to have "Holendis".', 'Hollendis (now)', 'Holendis'),
]

pages, cur = {}, None
for ln in io.open(os.path.join(HERE, 'first_pass.txt'), encoding='utf-8').read().splitlines():
    if ln.startswith('#') or not ln.strip():
        continue
    if ln.startswith('@'):
        cur = ln[1:].strip()
        pages[cur] = []
        continue
    k, txt = ln.split(' ', 1)
    pages[cur].append((k, txt))

text = []
for pg, lines in pages.items():
    blocks = []
    margin = [['%s.%s' % (pg, k), t] for k, t in lines if k.startswith('M')]
    if margin:
        blocks.append({'label': 'In the margin', 'box': [0, 100, 900, 700] if pg == '105a' else [60, 200, 900, 800], 'lines': margin})
    if pg == '105bv':
        blocks.append({'label': 'Endorsement on the outside of the folded paper; the page is crossed through', 'box': [1900, 0, 3400, 560],
                       'lines': [['%s.%s' % (pg, k), t] for k, t in lines]})
    else:
        num = [(int(k), t) for k, t in lines if re.match(r'\d+$', k)]
        starts = BREAKS[pg] + [num[-1][0] + 1]
        for a, b in zip(starts, starts[1:]):
            up, down = RISE[pg]
            bl = {'box': [150, int(ypos(pg, a)) - up - 40, WIDTH[pg], int(ypos(pg, b - 1)) + down],
                  'lines': [['%s.%d' % (pg, n), t] for n, t in num if a <= n < b]}
            blocks.append(bl)
        catch = [['%s.%s' % (pg, k), t] for k, t in lines if k == 'C']
        if catch:
            y = int(ypos(pg, num[-1][0]))
            blocks.append({'label': 'Catchword at the foot', 'box': [1400, y - 40, WIDTH[pg], y + 330], 'lines': catch})
    text.append({'page': pg, 'doc': DOCNAME[DOC[pg]], 'blocks': blocks})

spec = {'title': 'Konin Gr.142, leaves 105a to 105d: spot sheet',
        'intro': ['Two copies of the delivery of the Lusnia wood to Stanisław Chełmski, 4 November 1771, entered at Konin on 2 December 1771. '
                  'Part 1 asks about the places I am not sure of. Part 2 is my whole first-pass transcription beside pictures of the page, for you to find errors in. '
                  'Answers save as you go, and you can stop and come back.',
                  'How it is written: the clerk\'s spelling and line breaks; supplied letters in square brackets; a tilde where the expansion is not certain; '
                  '"=" where the clerk marks a word broken at the line end; æ for the clerks\' ligatures. Words the clerk ran together ("intermino", "Bory las", "ato") are separated. '
                  'The first button of each question is what stands now.',
                  'The second readers were of limited use: on document 1 the blind reader could not read the hand, so that text rests on my reading, one reader who had it before them, and the other copies.'],
        'pages': {k: {'label': LABEL[k], 'image': 'pages/%s.jpg' % k} for k in LABEL},
        'questions': Q, 'text': text}
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(json.dumps(spec, ensure_ascii=False, indent=1))
print('wrote', OUT, len(Q), 'questions', sum(len(b['lines']) for t in text for b in t['blocks']), 'lines')
