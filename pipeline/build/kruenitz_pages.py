#!/usr/bin/env python3
"""The volume and pages of the Krünitz entries the glossary cites (reference/kruenitz_pages.yml).

The Trier edition (https://www.kruenitz1.uni-trier.de/) opens an article only in its own viewer, but the viewer's
frame is an ordinary address: /cgi-bin/getKRArticles.tcl?tid=KR02212 returns the article and the ones after it as
HTML, with the printed volume, page and line of every headword (<a name="121.769.30">) and a marker where each
printed page begins (<a name="121_770">). From those the entry's first page is read, and its last page is the
last page marker before the next headword.

  python3 pipeline/build/kruenitz_pages.py            # fetch what is missing and show it
  python3 pipeline/build/kruenitz_pages.py --write    # and write reference/kruenitz_pages.yml
  python3 pipeline/build/kruenitz_pages.py --check    # the file holds every entry the glossary cites

The glossary's `source:` lines name the entries by address (kr02212.htm -> KR02212). Nothing is guessed: an entry
whose headword on the page is not the glossary's is listed and left out.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'pipeline' / 'build'))
import bibrender  # noqa: E402

BASE = 'https://www.kruenitz1.uni-trier.de'
OUT = ROOT / 'reference' / 'kruenitz_pages.yml'
HEAD = re.compile(r'<a name="(K[A-Z]\d+)"></a><em class="lemma"><[bi]>(.*?)</[bi]></em><a name="(\d+)\.(\d+)\.(\d+)"')
PAGE = re.compile(r'<a name="(\d+)_(\d+)"></a><span class="page">')


def cited():
    """{tid: headword} for every Krünitz entry the glossary cites."""
    g = yaml.safe_load((ROOT / 'reference' / 'glossary.yml').read_text(encoding='utf-8'))
    ents = g['entries'] if isinstance(g, dict) and 'entries' in g else g
    out = {}
    for e in ents:
        for work, head, url, vol, pages in bibrender.glossary_refs(e.get('source') or ''):
            if work != 'kruenitz':
                continue
            m = re.search(r'/(k[a-z]\d+)\.htm', url)
            if m:
                out[m.group(1).upper()] = head
    return out


def fetch(tid):
    url = f'{BASE}/cgi-bin/getKRArticles.tcl?tid={tid}+opt=+len=+nid=+plen=+prev=+apos='
    b = subprocess.run(['curl', '-sS', '-m', '60', '-L', url], capture_output=True).stdout
    return b.decode('utf-8', 'replace')


def norm(s):
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'[^a-zäöüß]', '', s.lower())


def read(tid, head):
    """(volume, first page, last page) or (None, reason)."""
    t = fetch(tid)
    heads = list(HEAD.finditer(t))
    for i, m in enumerate(heads):
        if m.group(1) != tid:
            continue
        if norm(m.group(2)) != norm(head):
            return None, f'the headword there is "{re.sub("<[^>]+>", "", m.group(2))}"'
        vol, first = int(m.group(3)), int(m.group(4))
        last = first
        if i + 1 < len(heads):
            end_pos = heads[i + 1].start()
        else:
            # a very long article fills the page: the next headword is read from the next address
            end_pos = len(t)
            nxt = fetch(tid[:2] + '%05d' % (int(tid[2:]) + 1))
            nm = HEAD.search(nxt)
            if not nm or int(nm.group(3)) != vol:
                return None, 'the next headword could not be read, so the last page is unknown'
            last = int(nm.group(4))
        for p in PAGE.finditer(t, m.end(), end_pos):
            if int(p.group(1)) == vol:
                last = max(last, int(p.group(2)))
        return (vol, first, last), None
    return None, 'the headword was not found at that address'


def main():
    args = sys.argv[1:]
    entries = cited()
    have = {}
    if OUT.exists():
        have = (yaml.safe_load(OUT.read_text(encoding='utf-8')) or {}).get('entries') or {}
    if '--check' in args:
        missing = sorted(set(entries) - set(have))
        if missing:
            print('kruenitz_pages: missing', ', '.join(f'{t} ({entries[t]})' for t in missing))
            return 1
        print(f'kruenitz_pages: OK ({len(have)} entries)')
        return 0
    fresh, problems = dict(have), []
    for tid, head in sorted(entries.items()):
        if tid in have:
            continue
        r, why = read(tid, head)
        if r is None:
            problems.append((tid, head, why))
            continue
        vol, first, last = r
        fresh[tid] = {'head': head, 'vol': vol, 'pages': str(first) if first == last else f'{first}–{last}'}
        print(f'{tid:8} {head:28} vol. {vol}, {fresh[tid]["pages"]}')
    for p in problems:
        print('NOT READ', *p)
    if '--write' in args:
        head = ('# The volume and pages of the Krünitz entries the glossary cites, read from the Trier edition by\n'
                '# pipeline/build/kruenitz_pages.py (do not edit by hand). Key: the entry\'s address in the glossary\'s source line.\n')
        body = yaml.safe_dump({'entries': dict(sorted(fresh.items()))}, allow_unicode=True, sort_keys=False)
        OUT.write_text(head + body, encoding='utf-8', newline='\n')
        print('written', OUT)
    return 0


if __name__ == '__main__':
    sys.exit(main())
