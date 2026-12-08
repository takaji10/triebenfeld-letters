#!/usr/bin/env python3
"""Check a batch of rewritten summaries before set_summaries.py applies it (the
colon sweep, docs/EDITOR_NOTES_2026-12-05_PLAN.md, phase 3).

    python pipeline/review/summary_batch_check.py <batch.yml> [--diff]

For each pad and language in the batch: every figure, capitalised word and
quoted passage of the site's current summary must still be in the new one; no
colon may string clauses (one before a quotation may stay); the English has
no em dash. --diff prints each change word by word ([-old-] {+new+}), for
reading every change before it is applied.
"""
import collections
import difflib
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prose_keep_check import STOP  # noqa: E402

COLON = re.compile(r'[a-zà-ž\)\d\]]: (?![\"„“\'])\S', re.I)


def toks(s):
    nums = [n.rstrip('.,') for n in re.findall(r'\d[\d.,]*\d|\d', s)]
    caps = [w for w in re.findall(r"[A-ZÀ-ÖØ-ÞĄĆĘŁŃÓŚŹŻ][\w'’-]*", s) if w not in STOP]
    quotes = [' '.join(q.split()) for q in re.findall(r'["„“]([^"“”]{3,})["“”]', s)]
    return collections.Counter(nums + caps + quotes)


def wdiff(a, b):
    a, b = a.split(), b.split()
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
        if op == 'equal':
            seg = a[i1:i2]
            out.append(' '.join(seg) if len(seg) <= 6 else ' '.join(seg[:3]) + ' … ' + ' '.join(seg[-3:]))
        else:
            if i2 > i1:
                out.append('[-' + ' '.join(a[i1:i2]) + '-]')
            if j2 > j1:
                out.append('{+' + ' '.join(b[j1:j2]) + '+}')
    return ' '.join(out)


def main():
    batch = yaml.safe_load(open(sys.argv[1], encoding='utf-8')) or {}
    cur = {'en': yaml.safe_load(open(os.path.join(ROOT, 'site', '_data', 'summaries.yml'), encoding='utf-8')),
           'de': yaml.safe_load(open(os.path.join(ROOT, 'site', '_data', 'summaries_de.yml'), encoding='utf-8'))}
    probs = n = 0
    for pad, langs in batch.items():
        for lang, v in langs.items():
            n += 1
            old, new = cur[lang].get(pad), v['text']
            if old is None:
                print(f'{pad} {lang}: no such summary'); probs += 1; continue
            miss = toks(old) - toks(new)
            if miss:
                print(f'{pad} {lang}: missing {dict(miss)}'); probs += 1
            extra = {k: c for k, c in (toks(new) - toks(old)).items() if re.match(r'\d', k)}
            if extra:
                print(f'{pad} {lang}: new figures {extra}'); probs += 1
            if COLON.search(re.sub(r'["„“][^"“”]*["“”]', '""', new)):
                print(f'{pad} {lang}: a colon is left'); probs += 1
            if lang == 'en' and '—' in new:
                print(f'{pad} {lang}: an em dash'); probs += 1
            if '--diff' in sys.argv:
                print(f'  {pad} {lang}: {wdiff(old, new)}')
    print(f'{n} texts, {probs} to read')


if __name__ == '__main__':
    main()
