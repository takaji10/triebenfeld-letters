# -*- coding: utf-8 -*-
"""Puts intake/summaries.txt into site/_data/summaries.yml and summaries_de.yml.

    python units/ihagrrep7cnr1413/intake/write_summaries.py [--replace]

Written in session 2026-12-13 from the German (Claude); the claim check is
intake/claim_check.yml. Follows units/ihagrrep7cnr3132/intake/write_summaries.py.
"""
import io
import os
import sys

SLUG = 'ihagrrep7cnr1413'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))


def quote(v):
    return "'" + v.replace("'", "''") + "'"


parts = io.open(os.path.join(HERE, 'summaries.txt'), encoding='utf-8').read().split('== ')
blocks = {}
for part in parts[1:]:
    lang, body = part.split('\n', 1)
    blocks[lang] = ['%s-%s: %s' % (SLUG, line.split(': ', 1)[0], quote(line.split(': ', 1)[1]))
                    for line in body.split('\n') if line.strip()]

for lang, name in (('en', 'summaries.yml'), ('de', 'summaries_de.yml')):
    path = os.path.join(ROOT, 'site', '_data', name)
    lines = io.open(path, encoding='utf-8').read().rstrip('\n').split('\n')
    if '--replace' in sys.argv:
        lines = [x for x in lines if not x.startswith(SLUG + '-')]
    elif any(x.startswith(SLUG + '-') for x in lines):
        sys.exit(name + ': entries already there (use --replace)')
    i = next(k for k, x in enumerate(lines) if x.startswith('ihagrrep7cnr3067-'))
    lines = lines[:i] + blocks[lang] + lines[i:]
    io.open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print(name, len(blocks[lang]))
