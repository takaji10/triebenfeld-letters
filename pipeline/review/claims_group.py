"""Check and group the claim lists of docs/DISCREPANCY_PLAN.md.

Every quote in reference/discrepancies/claims/*.jsonl must stand in the text it
names; the claims that pass are written, grouped by subject and topic, to
review/discrepancies/grouped.md.
"""
import collections
import glob
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLAIMS = os.path.join(ROOT, 'reference', 'discrepancies', 'claims')
OUT = os.path.join(ROOT, 'review', 'discrepancies')
# uid prefixes that are not documents, and the files their quotes come from
OTHER = {'lit:dorow1843': ['literature/dorow1843/original.md'],
         'lit:lukasiewicz1997': ['literature/lukasiewicz1997/original.md'],
         'lit:pachonski1982':['literature/pachonski1982/original.md'],
         'prose:genealogy': ['reference/genealogy.yml'],
         'prose:era-restitution': ['site/eras/restitution.md'],
         'prose:era-hohenlohe': ['site/eras/hohenlohe.md']}


def fold(text):
    """Letters and digits only, so that line breaks, hyphens and punctuation do not decide."""
    # casefold, not lower: a reader's "s" then matches the long s of the text
    text = unicodedata.normalize('NFC', text or '').casefold()
    return ''.join(c for c in text if c.isalnum())


def source_of(uid):
    kind, _, work = uid.partition(':')
    if uid not in OTHER and kind in ('lit', 'news'):
        path = os.path.join(ROOT, 'newspapers' if kind == 'news' else 'literature', work, 'original.md')
        if not os.path.isfile(path):
            return ''
        with open(path, encoding='utf-8') as f:
            return fold(f.read())
    if uid in OTHER:
        return fold(''.join(open(os.path.join(ROOT, p), encoding='utf-8').read() for p in OTHER[uid]))
    path = os.path.join(ROOT, 'dataset', 'documents', uid + '.json')
    if not os.path.isfile(path):
        return ''
    with open(path, encoding='utf-8') as f:
        doc = json.load(f)
    text = '\n'.join(p.get('diplomatic') or p.get('text') or '' for p in doc.get('pages') or [])
    return fold(re.sub(r'[¬=‐-]\n\s*(?=[a-zäöüßąćęłńóśźż])', '', text))


def main():
    cache, good, bad = {}, [], []
    # an argument (a file-name prefix, e.g. s2-) takes only that stage's lists
    prefix = sys.argv[1] if sys.argv[1:] else ''
    for path in sorted(glob.glob(os.path.join(CLAIMS, prefix + '*.jsonl'))):
        with open(path, encoding='utf-8') as f:
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                try:
                    c = json.loads(line)
                    uid, quote = c['uid'], c['quote']
                except (ValueError, KeyError):
                    bad.append(f'{os.path.basename(path)}:{n}: not a claim')
                    continue
                if uid not in cache:
                    cache[uid] = source_of(uid)
                if fold(quote) and fold(quote) in cache[uid]:
                    good.append(c)
                else:
                    bad.append(f'{os.path.basename(path)}:{n}: quote not in {uid}: {quote[:80]}')
    groups = collections.defaultdict(list)
    for c in good:
        groups[(c.get('subject') or '?', c.get('topic') or 'other')].append(c)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'grouped.md'), 'w', encoding='utf-8', newline='\n') as f:
        for (subject, topic), cs in sorted(groups.items()):
            f.write(f'\n## {subject}: {topic}\n\n')
            for c in sorted(cs, key=lambda c: (c.get('date_of_fact') or '', c['uid'])):
                stance = c.get('stance') or ''
                if c.get('reports_whom'):
                    stance += ' ' + c['reports_whom']
                f.write(f"- [{c['uid']}] {c.get('who')} ({stance}; {c.get('date_of_fact') or '-'}): {c.get('claim')}\n")
    with open(os.path.join(OUT, 'rejected.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(bad) + '\n')
    print(f'{len(good)} claims stand, {len(bad)} rejected, {len(groups)} groups')


if __name__ == '__main__':
    main()
