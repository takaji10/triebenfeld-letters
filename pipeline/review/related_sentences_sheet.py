#!/usr/bin/env python3
"""The work list for rewriting the "Related documents" sentences (the editor's
notes of 2026-12-05, Doc 4 and 5; docs/EDITOR_NOTES_2026-12-05_PLAN.md,
phase 3): every distinct sentence the lists show, once, with the pages it
stands on and each page's introduction (the summary a reader has just read),
its word count, and where it is written.

    python pipeline/review/related_sentences_sheet.py [--kind documents|literature|holding|timeline]

Writes scratch/related_sentences/work.json (scratch/ is not committed): a
list of {key, kind, en, de, words, source, hosts: [{uid, title, intro, links}]}.
Give a drafter the links: a sentence describes the linked side, not the page
(a drafter without them wrote "This is the first printing" under a link to the
first printing).
`source` names the file the sentence is written in (reference/connections.yml,
literature/links.yml, reference/related_sentences.yml, or the templates of
pipeline/build/related_site.py), so that a rewritten sentence can be written
back by its exact text.
"""
import argparse
import json
import os
import re

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KIND_SOURCE = {
    'documents': 'reference/connections.yml',
    'literature': 'literature/links.yml',
    'holding': 'reference/related_sentences.yml or the templates of pipeline/build/related_site.py',
    'timeline': 'the template EVENT of pipeline/build/related_site.py',
}


def norm(s):
    return ' '.join((s or '').split())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kind')
    a = ap.parse_args()
    with open(os.path.join(ROOT, 'site', '_data', 'related.yml'), encoding='utf-8') as f:
        rel = yaml.safe_load(f) or {}
    with open(os.path.join(ROOT, 'site', 'assets', 'cards.json'), encoding='utf-8') as f:
        cards = {c['uid']: c for c in json.load(f)}
    by_text = {}
    for uid, entries in rel.items():
        for e in entries or []:
            if a.kind and e.get('kind') != a.kind:
                continue
            k = norm(e.get('en'))
            d = by_text.setdefault(k, {'kind': e.get('kind'), 'en': k, 'de': norm(e.get('de')),
                                       'hosts': []})
            c = cards.get(uid) or {}
            d['hosts'].append({'uid': uid,
                               'title': f"{c.get('label') or ''} ({uid})",
                               'intro': norm(c.get('summary')),
                               # what the sentence stands under: which side it describes
                               'links': [l.get('en') for l in e.get('links') or []]})
    out = []
    for i, (k, d) in enumerate(sorted(by_text.items(), key=lambda kv: (kv[1]['kind'], kv[0]))):
        d['key'] = f's{i + 1:03d}'
        d['words'] = len(k.split())
        d['source'] = KIND_SOURCE.get(d['kind'], '?')
        out.append(d)
    od = os.path.join(ROOT, 'scratch', 'related_sentences')
    os.makedirs(od, exist_ok=True)
    path = os.path.join(od, 'work.json' if not a.kind else f'work_{a.kind}.json')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    kinds = {}
    for d in out:
        kinds[d['kind']] = kinds.get(d['kind'], 0) + 1
    print(f'{len(out)} distinct sentences -> {os.path.relpath(path, ROOT)}: '
          + ', '.join(f'{k} {n}' for k, n in sorted(kinds.items())))
    long_ = [d for d in out if d['words'] > 40]
    the = [d for d in out if d['en'].startswith('The ')]
    colon = [d for d in out if re.search(r'\w: \w', d['en'])]
    print(f'  over 40 words: {len(long_)}; beginning "The": {len(the)}; with a colon: {len(colon)}')


if __name__ == '__main__':
    main()
