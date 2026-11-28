"""The spot sheet of the pages added to ADWł 85 (t918): every [?] and [...] of the settled text,
with the two readers' readings as options. Writes review/adwl85/added_pages_2026-11-28.csv."""
import csv
import difflib
import re

D = 'C:/Users/Tersnaus/AppData/Local/Temp/claude/292ee483764eaf57/2d0abcdd-26cb-4694-a1cb-55a7ff4e88f5/scratchpad/adwl/'
BATCH = {'1': ['0026_a', '0026_b', '0027_a', '0027_b', '0028_a'], '2': ['0030_a', '0030_b', '0031_a', '0031_b'],
         '3': ['0032_a', '0032_b', '0033_a', '0034_c', '0034_d', '0035_a']}
LEAF = {'0034_c': '34a', '0034_d': '34a verso', '0035_a': '35'}
corpus = open('units/adwl85/corpus.txt', encoding='utf-8').read().split('\n')


def leaf(p):
    return LEAF.get(p) or (str(int(p[:4])) + (' verso' if p.endswith('_b') else ''))


def toks(t):
    return re.findall(r'\S+', t)


def bare(w):
    return re.sub(r'\[\?\]|\[\.\.\.\]', '', w).strip(',.;:')


rows = []
for b, pages in BATCH.items():
    for p in pages:
        s = toks(open(D + f'settled/{p}.txt', encoding='utf-8').read())
        alts = []
        for r in 'AB':
            o = toks(open(D + f'reader{r}{b}/{p}.txt', encoding='utf-8').read())
            sm = difflib.SequenceMatcher(None, [bare(x) for x in s], [bare(x) for x in o], autojunk=False)
            m = {}
            for op, i1, i2, j1, j2 in sm.get_opcodes():
                for k in range(i1, i2):
                    m[k] = ' '.join(o[j1:j2]) if op != 'equal' else o[j1 + k - i1]
            alts.append(m)
        doc = '2' if p in ('0034_c', '0034_d', '0035_a') else '1'
        for k, w in enumerate(s):
            if '[?]' not in w and '[...]' not in w:
                continue
            ctx = ' '.join(s[max(0, k - 6):k + 7])
            mine = bare(w) or '(unread)'
            opts = [mine] + [re.sub(r'\[\?\]', '', a.get(k, '')).strip(',.;:') for a in alts]
            opts = [x for i, x in enumerate(opts) if x and x not in opts[:i]]
            core = bare(w)
            line = next((i + 1 for i, l in enumerate(corpus) if core and core in l and ctx.split()[0] in l), '')
            rows.append({'key': f'{p}-{k}', 'letter': doc, 'line': line, 'word': w,
                         'options': ' | '.join(opts) + " | can't tell",
                         'note': f'leaf {leaf(p)}: "{ctx}"', 'image': ''})
with open('review/adwl85/added_pages_2026-11-28.csv', 'w', encoding='utf-8', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=['key', 'letter', 'line', 'word', 'options', 'note', 'image'], lineterminator='\n')
    wr.writeheader()
    wr.writerows(rows)
print(len(rows), 'rows')
