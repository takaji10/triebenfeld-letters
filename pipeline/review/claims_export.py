"""Write the texts of one stage of docs/DISCREPANCY_PLAN.md as reader chunks.

Each chunk (review/discrepancies/input/<stage>-NN.txt) holds whole documents,
about CHUNK words, in the order given; a literature work is split between
passages. Readers quote from these files; claims_group.py checks the quotes.
"""
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'review', 'discrepancies', 'input')
STAGES = os.path.join(ROOT, 'reference', 'discrepancies', 'stages.yml')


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


def one_document(uid):
    for head, text in documents(uid.rsplit('-', 1)[0]):
        if head.split()[1] == uid:
            yield head, text


def source_text(uid):
    """The text of a source that is not a document: a work, a press item, a place
    page (place:<place>/<source>) or a cemetery's account (cem:<cemetery>)."""
    kind, name = uid.split(':', 1)
    if kind == 'cem':
        with open(os.path.join(ROOT, 'cemeteries', name, 'cemetery.yml'), encoding='utf-8') as f:
            return yaml.safe_load(f).get('account_en') or ''
    folder = {'lit': 'literature', 'news': 'newspapers', 'place': 'places'}[kind]
    with open(os.path.join(ROOT, folder, *name.split('/'), 'original.md'), encoding='utf-8') as f:
        return f.read()


def passages(uid, near=None, around=0):
    """The paragraphs of a source; with near (a pattern), only those naming the area, each with
    `around` neighbours on either side."""
    parts = [p for p in re.split(r'\n\s*\n', source_text(uid)) if p.strip()]
    keep = range(len(parts))
    if near is not None:
        hits = [i for i, p in enumerate(parts) if near.search(p)]
        keep = sorted({j for i in hits for j in range(i - around, i + around + 1) if 0 <= j < len(parts)})
    for i in keep:
        yield f'=== {uid} ===', join_breaks(parts[i])


def main(stage):
    os.makedirs(OUT, exist_ok=True)
    chunks, current, words = [], [], 0
    with open(STAGES, encoding='utf-8') as f:
        plan = yaml.safe_load(f)[stage]
    limit = plan['words']
    near = re.compile(plan['near']) if plan.get('near') else None
    for unit in plan['sources']:
        filtered = unit.startswith('near ')
        unit = unit[5:] if filtered else unit
        last = None
        for head, text in (one_document(unit[4:]) if unit.startswith('doc:') else
                           passages(unit, near if filtered else None, plan.get('around', 0)) if ':' in unit
                           else pieces(unit, limit)):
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
