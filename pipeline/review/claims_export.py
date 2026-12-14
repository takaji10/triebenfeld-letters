"""Write the texts of one stage of docs/DISCREPANCY_PLAN.md as reader chunks.

Each chunk (review/discrepancies/input/<stage>-NN.txt) holds whole documents,
about CHUNK words, in the order given; a literature work is split between
passages. Readers quote from these files; claims_group.py checks the quotes.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'review', 'discrepancies', 'input')
CHUNK = 13000
STAGES = {
    's2': ['oe1bu9454', 'oe1bu14525', 'oe1bu14526',
           'ihagrrep7cnr3570', 'ihagrrep7cnr3705', 'ihagrrep7cnr3709', 'iharep162nr295',
           'app539680801', 'app5371057', 'oe1u199', 'iiihamdaiiinr12765',
           'lit:dorow1843', 'lit:lukasiewicz1997'],
    # the Prusimski court books, oldest first, then what the family literature says
    's3': ['app536017', 'app536036', 'app536040', 'app534062', 'app53170koningr136', 'app536045',
           'app53170koningr114', 'app5321pyzdrygr75', 'app53170koningr115', 'app53170koningr142',
           'app53150kaliszgr414', 'app53170koningr145', 'app53150kaliszgr424', 'app53150kaliszgr425',
           'app53170koningr116', 'app536046', 'app53170koningr117', 'app53170koningr118',
           'app53170koningr150', 'app53170koningr153', 'app536047', 'app53170koningr119',
           'app5320pozgr1181', 'app53170koningr120', 'app53170koningr121', 'app53640kalisztab21',
           'adwl85', 'app5321pyzdrygr115',
           'news:kuryerpolski1754075', 'lit:minakowska2026prusimski', 'lit:minakowska2026zielonacka',
           'lit:minakowska2026ottotrampczynski', 'lit:tekidworzaczka', 'lit:boniecki1900'],
}
# words a chunk may hold, where a stage differs from CHUNK (Latin and dense court acts)
SIZES = {'s3': 9000}


def join_breaks(text):
    return re.sub(r'[¬=‐-]\n\s*(?=[a-zäöüßąćęłńóśźż])', '', text)


def documents(unit):
    folder = os.path.join(ROOT, 'dataset', 'documents')
    found = [n for n in os.listdir(folder)
             if re.fullmatch(re.escape(unit) + r'-(\w+)\.json', n)]
    for name in sorted(found, key=lambda n: (len(n), n)):
        with open(os.path.join(folder, name), encoding='utf-8') as f:
            d = json.load(f)
        text = '\n'.join(p.get('diplomatic') or p.get('text') or '' for p in d.get('pages') or [])
        if text.strip():
            head = (f"=== {d['uid']} | dated {d.get('date_iso') or '?'} | from {d.get('sender') or '?'}"
                    f" | to {d.get('recipient') or '?'} | {d.get('place') or ''} ===")
            yield head, join_breaks(text)


def pieces(uid, limit):
    """documents(), with a document longer than a chunk cut between pages."""
    for head, text in documents(uid):
        if len(text.split()) <= limit:
            yield head, text
            continue
        with open(os.path.join(ROOT, 'dataset', 'documents', head.split()[1] + '.json'), encoding='utf-8') as f:
            d = json.load(f)
        for p in d['pages']:
            body = join_breaks(p.get('diplomatic') or p.get('text') or '')
            if body.strip():
                yield head, f"--- page {p.get('page')} ---\n{body}"


def passages(uid):
    kind, work = uid.split(':', 1)
    folder = 'newspapers' if kind == 'news' else 'literature'
    with open(os.path.join(ROOT, folder, work, 'original.md'), encoding='utf-8') as f:
        text = f.read()
    for part in re.split(r'\n\s*\n', text):
        if part.strip():
            yield f'=== {uid} ===', join_breaks(part)


def main(stage):
    os.makedirs(OUT, exist_ok=True)
    chunks, current, words = [], [], 0
    limit = SIZES.get(stage, CHUNK)
    for unit in STAGES[stage]:
        last = None
        for head, text in (passages(unit) if ':' in unit else pieces(unit, limit)):
            n = len(text.split())
            if current and words + n > limit:
                chunks.append(current)
                current, words, last = [], 0, None
            current.append(text if head == last else f'{head}\n{text}')
            last = head
            words += n
    chunks.append(current)
    for i, chunk in enumerate(chunks, 1):
        body = '\n\n'.join(chunk) + '\n'
        with open(os.path.join(OUT, f'{stage}-{i:02d}.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(body)
        uids = re.findall(r'^=== (\S+)', body, re.M)
        print(f'{stage}-{i:02d}', len(body.split()), body.count('\n'), uids[0], uids[-1], len(set(uids)))


if __name__ == '__main__':
    main(sys.argv[1])
