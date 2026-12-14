"""Write the site's own English prose as reader chunks, for stage 6 of docs/DISCREPANCY_PLAN.md.

review/discrepancies/input/s6-NN.txt: era pages, holding descriptions (era by era), person
biographies, gazetteer entries and timeline events, about CHUNK words a chunk. Whatever is
in the medieval era is left out (the editor, 2026-12-14).
"""
import glob
import os

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'review', 'discrepancies', 'input')
CHUNK = 7500
SKIP = 'medieval'


def path(*parts):
    return os.path.join(ROOT, *parts)


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def rel(p):
    return os.path.relpath(p, ROOT).replace('\\', '/')


def pieces():
    for p in sorted(glob.glob(path('site', 'eras', '*.md'))):
        if SKIP not in os.path.basename(p):
            yield rel(p), read(p)
    holdings = []
    for p in glob.glob(path('units', '*', 'about.md')):
        meta = yaml.safe_load(read(os.path.join(os.path.dirname(p), 'unit.yml')))
        if meta.get('era') != SKIP:
            holdings.append((str(meta.get('era')), rel(p), read(p)))
    for _, name, text in sorted(holdings):
        yield name, text
    people = yaml.safe_load(read(path('reference', 'genealogy.yml')))
    for slug, block in walk(people):
        text = '\n'.join(f"{b['text'].strip()} (source: {b.get('source', 'none')})" for b in block)
        yield f'reference/genealogy.yml: {slug}', text
    for p in sorted(glob.glob(path('reference', 'gazetteer', '*.yml'))):
        d = yaml.safe_load(read(p))
        if d.get('text_en'):
            yield rel(p), d['text_en']
    for e in yaml.safe_load(read(path('site', '_data', 'timeline.yml'))):
        if e.get('era') == SKIP:
            continue
        src = '; '.join(f"{s.get('text')} {s.get('url', '')}" for s in e.get('sources') or [])
        yield (f"site/_data/timeline.yml: {e.get('id')}",
               f"{e.get('when')}. {e.get('title')}. {e.get('note')} (sources: {src})")


def walk(node, key=''):
    """(slug, biography list) for every mapping in genealogy.yml that has a biography."""
    if isinstance(node, dict):
        if isinstance(node.get('biography'), list):
            yield key, node['biography']
        for k, v in node.items():
            yield from walk(v, k)


def main():
    os.makedirs(OUT, exist_ok=True)
    chunks, current, words = [], [], 0
    for name, text in pieces():
        n = len(text.split())
        if current and words + n > CHUNK:
            chunks.append(current)
            current, words = [], 0
        current.append(f'=== {name} ===\n{text.strip()}')
        words += n
    chunks.append(current)
    for i, chunk in enumerate(chunks, 1):
        body = '\n\n'.join(chunk) + '\n'
        with open(os.path.join(OUT, f's6-{i:02d}.txt'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(body)
        print(f's6-{i:02d}', len(body.split()), len(chunk))


if __name__ == '__main__':
    main()
