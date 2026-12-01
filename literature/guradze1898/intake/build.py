# -*- coding: utf-8 -*-
"""Guradze (1898): original.md and english.md made from the editor's files, read against the print.

The print is the Zeitschrift der Historischen Gesellschaft für die Provinz Posen XIII (1898),
pp. 243-339, read from the University of Toronto's scan (archive.org, zeitschrift1314histuoft;
leaf = page + 20). The editor's file follows that printing, not the Halle dissertation of the
same year (archive.org, derbauerinposen00guragoog), which differs in title, preface and pages.

    python literature/guradze1898/intake/build.py              # write original.md and english.md
    python literature/guradze1898/intake/build.py --check      # fail if either differs
    python literature/guradze1898/intake/build.py --show 250   # one page of the German, to read against the scan
    python literature/guradze1898/intake/build.py --show-en 250

Inputs, all in this folder:
    original_as_supplied.md, english_as_supplied.md   the editor's files, never changed
    corrections.tsv      page, old, new, why: the German read against the print. Each `old` must
                         occur exactly once in the file (body or notes); `\\n` is a line break
    page_starts.tsv      page, anchor: the words with which the printed page begins (unique in the
                         corrected text). A word broken across two pages stays whole on the first,
                         and the anchor is the next word
    english_notes.tsv    english, german: which German note each English note copies. The English
                         file numbered its notes on its own; it now takes the German numbers, and its
                         notes are the corrected German notes (as before, the notes are not translated).
                         An English note with no German number was a translator's query and is dropped
    corrections_en.tsv   page, old, new, why: the English, after its notes are renumbered (so `old`
                         uses the German note numbers): the marks of the German notes the English
                         lacked, and the English made to follow the corrected German
    page_starts_en.tsv   page, anchor: the same page turns in the English

The page mark `[p. N]` stands on its own line before the anchor, splitting the paragraph where
the page turns. Each note goes to the foot of the page where its number stands in the text.
The editor's Google Docs table of contents (not in the print) is left out of both files.
"""
import os, re, sys, csv, glob

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.dirname(HERE)
FIRST_PAGE = 243
# Note numbers are the print's; a note the editor's file lacked takes a letter after the one before
# it (171a), so that no later number changes.
NOTE_DEF = r'\[\^(\d+[a-z]?)\]:'
# used on the body only (the notes are split off first), where a mark followed by a colon is still a mark
NOTE_REF = r'\[\^(\d+[a-z]?)\]'


def note_key(n):
    m = re.match(r'(\d+)([a-z]?)', n)
    return int(m.group(1)), m.group(2)
LAST_PAGE = 339


def read_tsv(name):
    path = os.path.join(HERE, name)
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8', newline='') as f:
        rows = [r for r in csv.reader(f, delimiter='\t', quoting=csv.QUOTE_NONE)
                if r and not r[0].startswith('#')]
    return rows[1:] if rows and not rows[0][0].strip().isdigit() else rows


def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()


def split_notes(text):
    """-> body, {n: note block}"""
    lines = text.split('\n')
    i = next(k for k, l in enumerate(lines) if re.match(NOTE_DEF, l))
    body, notes, cur = '\n'.join(lines[:i]).rstrip('\n'), {}, None
    for l in lines[i:]:
        m = re.match(NOTE_DEF, l)
        if m:
            cur = m.group(1)
            notes[cur] = [l]
        elif cur is not None and l.strip():
            notes[cur].append(l)
    return body, {n: '\n'.join(v) for n, v in notes.items()}


def unescape(s):
    # \n a line break, \v the vertical tab the editor's file uses for a line break inside a table cell
    return s.replace('\\n', '\n').replace('\\v', '\x0b')


def apply(text, tsv, problems):
    for row in read_tsv(tsv):
        page, old, new = row[0], unescape(row[1]), unescape(row[2])
        n = text.count(old)
        if n != 1:
            problems.append(f'{tsv}, p. {page}: {old!r} found {n} times')
            continue
        text = text.replace(old, new)
    return text


def drop_contents(body):
    # the editor's Google Docs table of contents (lines linking to "#anchors"), not in the print
    body = re.sub(r'^[^\n]*\]\(#[^\n]*$', '', body, flags=re.M)
    return re.sub(r'\n{3,}', '\n\n', body)


def paginate(body, notes, starts_tsv, problems, marked=()):
    starts = sorted([(int(p), unescape(a)) for p, a in read_tsv(starts_tsv)] + list(marked))
    cuts = [(FIRST_PAGE, 0)]
    for page, anchor in starts:
        n = body.count(anchor)
        if n != 1:
            problems.append(f'{starts_tsv}, p. {page}: anchor {anchor!r} found {n} times')
            continue
        at = body.index(anchor)
        if at and body[at - 1].isalpha():
            problems.append(f'{starts_tsv}, p. {page}: anchor {anchor!r} starts inside a word')
        cuts.append((page, at))
    if [c for _, c in cuts] != sorted(c for _, c in cuts):
        problems.append(f'{starts_tsv}: anchors out of order')
    if [p for p, _ in cuts] != list(range(FIRST_PAGE, FIRST_PAGE + len(cuts))):
        problems.append(f'{starts_tsv}: pages not consecutive')
    pages = []
    for k, (page, at) in enumerate(cuts):
        end = cuts[k + 1][1] if k + 1 < len(cuts) else len(body)
        pages.append((page, body[at:end].strip()))
    placed, out = set(), []
    for page, text in pages:
        refs = re.findall(NOTE_REF, text)
        for n in refs:
            if n not in notes:
                problems.append(f'{starts_tsv}, p. {page}: note mark {n} has no note')
        block = [f'[p. {page}]', text]
        own = [notes[n] for n in dict.fromkeys(refs) if n in notes and n not in placed]
        placed.update(refs)
        if own:
            block.append('\n\n'.join(own))
        out.append('\n\n'.join(block))
    rest = [notes[n] for n in sorted(set(notes) - placed, key=note_key)]
    if rest:
        if pages[-1][0] == LAST_PAGE:
            problems.append(f'{starts_tsv}: notes with no mark in the text: {sorted(set(notes) - placed, key=note_key)}')
        out[-1] += '\n\n' + '\n\n'.join(rest)
    return '\n\n'.join(out) + '\n', pages


def german(problems):
    body, notes = split_notes(apply(read('original_as_supplied.md'), 'corrections.tsv', problems))
    return drop_contents(body), notes


def english(notes, problems):
    body, _ = split_notes(read('english_as_supplied.md'))
    mapping = {e: (g.strip() or None) for e, g, *_ in read_tsv('english_notes.tsv')}

    def renumber(m):
        g = mapping.get(m.group(1), 'missing')
        if g == 'missing':
            problems.append(f'english note {m.group(1)} not in english_notes.tsv')
            return m.group(0)
        return '' if g is None else f'[^{g}]'
    body = re.sub(r'\[\^(\d+)\]', renumber, body)
    body = drop_contents(apply(body, 'corrections_en.tsv', problems))
    return translations(body, problems)


def translations(body, problems):
    """Splice in the passages the editor's English left in German (intake/translation/*.md).

    Each file: a line "from: <text>" (where the German run begins in the English) and a line
    "to: <text>" (the first text kept after it), a blank line, then the English, with a line
    "[p. N]" where each printed page begins. The files of one run are taken in name order and
    joined; the first and last file of a run carry its from and to. -> body, [(page, anchor)]
    """
    marked, runs, cur = [], [], None
    for path in sorted(glob.glob(os.path.join(HERE, 'translation', '*.md'))):
        text = open(path, encoding='utf-8').read()
        head, _, eng = text.partition('\n\n')
        meta = dict(l.split(': ', 1) for l in head.splitlines() if ': ' in l)
        if 'from' in meta:
            cur = {'from': unescape(meta['from']), 'parts': []}
        cur['parts'].append(eng.strip())
        if 'to' in meta:
            cur['to'] = unescape(meta['to'])
            runs.append(cur)
            cur = None
    for run in runs:
        a, b = body.find(run['from']), body.find(run['to'])
        if body.count(run['from']) != 1 or body.count(run['to']) != 1 or b < a:
            problems.append(f"translation: from {run['from'][:40]!r} / to {run['to'][:40]!r} not found once, in order")
            continue
        eng = '\n\n'.join(run['parts'])
        body = body[:a] + eng + '\n\n' + body[b:]
    # each "[p. N]" line gives the page start: the words after it, as many as make them unique
    pieces = re.split(r'(?m)^\[p\. (\d+)\]\n+', body)
    body = pieces[0]
    pending = []
    for k in range(1, len(pieces), 2):
        pending.append((int(pieces[k]), len(body)))
        body += pieces[k + 1]
    for page, at in pending:
        words = re.split(r'(\s+)', body[at:at + 400])
        for n in range(9, len(words), 2):
            anchor = ''.join(words[:n]).strip()
            if body.count(anchor) == 1:
                break
        marked.append((page, anchor))
    return body, marked


def build(problems):
    gbody, notes = german(problems)
    gmd, gpages = paginate(gbody, notes, 'page_starts.tsv', problems)
    ebody, marked = english(notes, problems)
    emd, epages = paginate(ebody, notes, 'page_starts_en.tsv', problems, marked)
    return {'original.md': (gmd, gpages), 'english.md': (emd, epages)}, notes


def show(pages, notes, want):
    for page, text in pages:
        if page == want or (page == pages[-1][0] and want > page):
            if page != want:
                print(f'(after the last anchor, p. {page}; the first 4000 characters)')
                text = text[:4000]
            print(text)
            for n in dict.fromkeys(re.findall(NOTE_REF, text)):
                print('\n' + notes.get(n, f'[^{n}]: MISSING'))


def main():
    problems = []
    out, notes = build(problems)
    for flag, name in (('--show', 'original.md'), ('--show-en', 'english.md')):
        if flag in sys.argv:
            show(out[name][1], notes, int(sys.argv[sys.argv.index(flag) + 1]))
            return
    for p in problems:
        print('PROBLEM:', p)
    if '--check' in sys.argv:
        ok = not problems
        for name, (md, _) in out.items():
            if open(os.path.join(WORK, name), encoding='utf-8', newline='').read() != md:
                print(f'{name} differs from what intake/build.py gives')
                ok = False
        print('guradze1898: OK' if ok else 'guradze1898: FAILED')
        sys.exit(0 if ok else 1)
    if problems:
        sys.exit(1)
    for name, (md, pages) in out.items():
        open(os.path.join(WORK, name), 'w', encoding='utf-8', newline='\n').write(md)
        print(f'written literature/guradze1898/{name}: {len(pages)} pages')


if __name__ == '__main__':
    main()
