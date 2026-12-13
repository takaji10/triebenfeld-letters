# -*- coding: utf-8 -*-
"""The in-session English of I. HA GR, Rep. 7 C, Nr. 1413 (2026-12-13).

    python units/ihagrrep7cnr1413/intake/translation/write_cache.py

english.txt holds it, a block "@@ <document> <page of that document>" per
page. This writes doc<N>.yml in the shape of the submit_translation tool and
puts each document into the translation cache with translate.py's own save(),
so the record carries the source_hash of the text translated.
"""
import io
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
os.chdir(ROOT)
sys.argv = ['translate.py', '--unit', 'ihagrrep7cnr1413']
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'translate'))
import translate as T  # noqa: E402

docs = {}
for block in io.open(os.path.join(HERE, 'english.txt'), encoding='utf-8').read().split('@@ ')[1:]:
    head, text = block.split('\n', 1)
    d, p = head.split()
    text = text.strip('\n')
    rec = {
        'page': int(p), 'confidence': 'high',
        'marker_count': len(re.findall(r'\[(?:illegible|uncertain[^\]]*|text lost)\]', text)), 'en': text}
    # "Anweisung" is one of the glossary's rare pairs (against "Abweisung"): read as written,
    # a direction, and named here so the check knows it was looked at.
    if (d, p) in (('5', '1'), ('5', '3'), ('6', '2'), ('9', '1')):
        rec['flagged'] = [{'de': 'Anweisung Anweisungen', 'en': 'direction, directions'}]
    docs.setdefault(d, []).append(rec)

recs = {str(r['letter_id']): r for r in T.load_letters()}
for lid in sorted(recs, key=int):
    pages = docs[lid]
    if len(pages) != len(recs[lid]['pages']):
        raise SystemExit(f'document {lid}: {len(pages)} pages, the corpus has {len(recs[lid]["pages"])}')
    payload = {'pages': pages, 'names': []}
    with io.open(os.path.join(HERE, f'doc{lid}.yml'), 'w', encoding='utf-8', newline='\n') as f:
        yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False, width=100)
    T.save(recs[lid], payload, {'input': 0, 'output': 0}, None, {'model': 'claude-code-session'})
    print(f'document {lid}: {len(pages)} pages')
