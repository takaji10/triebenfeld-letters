#!/usr/bin/env python3
"""Write rewritten "Related documents" sentences back into the files they are
written in (phase 3 of docs/EDITOR_NOTES_2026-12-05_PLAN.md; the work list is
made by related_sentences_sheet.py).

    python pipeline/review/related_sentences_apply.py <approved.json>          # check
    python pipeline/review/related_sentences_apply.py <approved.json> --write  # write

<approved.json> is a list of {old_en, old_de, en, de}. Each old text is found,
by its words, as a folded `en: >-` / `de: >-` block of reference/connections.yml
or literature/links.yml, and only under a `link:`, an `on_page:` uid or a
`beside:` entry: the participants' own older `en`/`de` notes are a record and
are never touched. The new text is folded at the same indent. It stops when
an old text is found nowhere, so that nothing is half applied.
"""
import json
import os
import re
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FILES = ['reference/connections.yml', 'literature/links.yml']
KEY = re.compile(r'^(\s*)(?:-\s+)?([\w-]+):(.*)$')
BLOCK = re.compile(r'^(\s*)(en|de):\s*>-?\s*$')
ALLOWED = ('link', 'on_page', 'beside')


def norm(s):
    return ' '.join((s or '').split())


def apply(lines, repl, used):
    out, i, stack = [], 0, []      # stack: (indent, key) of the open keys
    while i < len(lines):
        line = lines[i]
        m = KEY.match(line)
        if m and line.strip() and not line.lstrip().startswith('#'):
            ind = len(m.group(1)) + (2 if line.lstrip().startswith('- ') else 0)
            while stack and stack[-1][0] >= ind:
                stack.pop()
        b = BLOCK.match(line)
        if b:
            ind = len(b.group(1))
            j = i + 1
            while j < len(lines) and (not lines[j].strip() or
                                      len(lines[j]) - len(lines[j].lstrip()) > ind):
                j += 1
            while j > i + 1 and not lines[j - 1].strip():
                j -= 1
            text = norm(' '.join(l.strip() for l in lines[i + 1:j]))
            lang = b.group(2)
            keys = [k for _, k in stack]
            new = repl.get((lang, text))
            if new is not None and any(k in ALLOWED or k.endswith(ALLOWED) for k in keys[-2:]) \
                    or (new is not None and keys and re.match(r'^[a-z0-9]+-\d', keys[-1] or '')):
                body_ind = len(lines[i + 1]) - len(lines[i + 1].lstrip())
                out.append(line)
                out += [' ' * body_ind + w for w in textwrap.wrap(new, 78 - body_ind)]
                used[(lang, text)] = used.get((lang, text), 0) + 1
                i = j
                continue
        if m and line.strip() and not line.lstrip().startswith('#'):
            ind = len(m.group(1)) + (2 if line.lstrip().startswith('- ') else 0)
            stack.append((ind, m.group(2)))
        out.append(line)
        i += 1
    return out


def main():
    rows = json.load(open(sys.argv[1], encoding='utf-8'))
    write = '--write' in sys.argv
    repl = {}
    for r in rows:
        repl[('en', norm(r['old_en']))] = norm(r['en'])
        repl[('de', norm(r['old_de']))] = norm(r['de'])
    used, outs = {}, {}
    for f in FILES:
        p = os.path.join(ROOT, f)
        lines = open(p, encoding='utf-8').read().split('\n')
        new = apply(lines, repl, used)
        outs[p] = (lines, new)
    missing = [k for k in repl if k not in used]
    for lang, t in missing:
        print(f'NOT FOUND ({lang}): {t[:100]}')
    print(f'{len(used)} of {len(repl)} texts found, {sum(used.values())} blocks')
    if missing:
        sys.exit(1)
    if write:
        for p, (old, new) in outs.items():
            if old != new:
                open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(new))
                print('wrote', os.path.relpath(p, ROOT))


if __name__ == '__main__':
    main()
