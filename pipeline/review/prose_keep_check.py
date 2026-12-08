#!/usr/bin/env python3
"""After a rewrite of prose (the colon sweep, docs/EDITOR_NOTES_2026-12-05_PLAN.md,
phase 3): does each file keep every link target, figure and name it had at the
last commit? A rewrite may change the wording, never a fact.

    python pipeline/review/prose_keep_check.py <file> [<file> ...]

For each file, compares the committed version (git HEAD) with the working
one: the Liquid link targets (exactly), the figures, the capitalised words
and the quoted passages, as multisets. Prints what is missing or new; a
capitalised word may move to a sentence's start, so a new one is only shown,
a missing one is what to read.
"""
import collections
import re
import subprocess
import sys

STOP = set('''The A An In On It This That These Those He She They His Her Its Their
There Here When Where While Which Who What But And Or So Yet For As At By Of
To With From After Before Since Until Under Over Both Each Every One Two Three
Der Die Das Ein Eine Es Er Sie Ihr Ihre Sein Seine Im Am Um An Auf Aus Bei
Mit Nach Von Vor Zu Zum Zur Und Oder Aber Doch Denn Weil Als Wie Wo Wer Was
Dies Diese Dieser Dieses Den Dem Des Einen Einem Einer Hier Dort Dann So Da
Damit Dass Nicht Kein Keine Noch Auch Nur Schon Erst Zwei Drei Beide'''.split())


def tokens(t):
    links = re.findall(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", t)
    # a holding page's citations and holding links: [[41, 44]], [[unit:slug]];
    # and its markers <!-- context -->
    links += re.findall(r'\[\[[^\]]+\]\]|<!--.*?-->', t)
    t2 = re.sub(r'\{\{.*?\}\}|\{%.*?%\}|\[\[[^\]]+\]\]|<!--.*?-->', ' ', t)
    nums = [n.rstrip('.,') for n in re.findall(r'\d[\d.,]*\d|\d', t2)]
    caps = [w for w in re.findall(r"[A-ZÀ-ÖØ-ÞĄĆĘŁŃÓŚŹŻ][\w'’-]*", t2) if w not in STOP]
    quotes = [' '.join(q.split()) for q in re.findall(r'["„“]([^"“”]{3,})["“”]', t2)]
    return {'links': collections.Counter(links), 'figures': collections.Counter(nums),
            'names': collections.Counter(caps), 'quotes': collections.Counter(quotes)}


def main():
    bad = 0
    for f in sys.argv[1:]:
        old = subprocess.run(['git', 'show', f'HEAD:{f}'], capture_output=True,
                             encoding='utf-8').stdout
        new = open(f, encoding='utf-8').read()
        a, b = tokens(old), tokens(new)
        for k in a:
            miss = a[k] - b[k]
            if miss:
                bad += 1
                print(f'{f}: {k} missing {dict(miss)}')
            if k in ('links', 'figures', 'quotes'):
                extra = b[k] - a[k]
                if extra:
                    bad += 1
                    print(f'{f}: {k} new {dict(extra)}')
    print('kept' if not bad else f'{bad} to read')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
