# -*- coding: utf-8 -*-
"""
Link the gazetteer's citations to their sources where the source is now reachable
(the editor, 2026-12-19: "go through the place pages and fix any references without links").

Reads  : reference/gazetteer/*.yml                 the places' footnotes; each reference has a `source` key,
                                                   a `locator`, a `link` and a `status` (linked | missing)
         reference/gazetteer_sources.yml            what each source is and how it resolves
Writes : the `link` and `status` of the references that were missing and can now be linked, by these rules:

  resolve: url       the source's own `url` (a register on FamilySearch, a digitised volume): the link is the address
  resolve: document  the one document of the edition named in `document` (<holding>-<n>)
  resolve: dir       an entry of the Słownik geograficzny Królestwa Polskiego: the page of the volume in the
                     Digital Library of the University of Warsaw's ICM (dir.icm.edu.pl), from the locator's
                     volume and page ("t. VII, p. 587") or, for the entries the editor cites by name, from
                     DIR_ENTRIES below (volumes read from the editor's bibliography). Volume XVI is not on DIR: left
                     missing. Volume XV is on DIR in two parts; the entries cited are all in part 1.
  kdw                a Kodeks entry the holding does not carry: the printed volume, in the Wielkopolska Digital
                     Library (the volumes of units/kdw/intake/kdw_source.py)

A reference that the place page already links through the work's own page (a Słownik entry the literature carries,
pipeline/places/place_pages.py lit_entry_link) is left as it is. Run it again after a source's rule changes; it
changes nothing that is already linked. --verify asks DIR whether each address exists.

Usage: python3 pipeline/gazetteer/link_refs.py [--verify] [--dry]
"""
import glob
import importlib.util
import io
import os
import re
import subprocess
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIR = 'https://dir.icm.edu.pl/Slownik_geograficzny/'
ROMAN = {'I': 1, 'V': 5, 'X': 10}
# the entries cited by name only ("Garbin" 484): their volumes, from the editor's bibliography
DIR_ENTRIES = {'Dziadolina': 'II', 'Garbin': 'II', 'Łukom': 'V', 'Noga': 'VII', 'Pietrzyków': 'VIII',
               # pipeline-check: maps gazetteer place names to the Kodeks numbers; ruling data, not a holding fact
               'Siergiejewo': 'X', 'Trąbczyn': 'XII'}
# the printed Kodeks volumes in the Wielkopolska Digital Library (kdw_source.py VOLUMES)
WBC = 'https://www.wbc.poznan.pl/dlibra/doccontent?id='
KDW_IDS = {1: 20061, 2: 20067, 3: 20085, 5: 20103, 6: 20109, 7: 20111, 10: 20117, 11: 20119}


def dir_link(locator):
    loc = (locator or '').strip()
    m = re.match(r't\.\s*([IVX]+),\s*p\.\s*(\d+)', loc)
    if m:
        vol, page = m.group(1), m.group(2)
    else:
        m = re.match(r'"([^"]+)",\s*pp?\.\s*(\d+)', loc)
        if not m or m.group(1) not in DIR_ENTRIES:
            return None
        vol, page = DIR_ENTRIES[m.group(1)], m.group(2)
    if vol == 'XVI':
        return None
    if vol == 'XV':
        vol = 'XV_cz.1'
    return f'{DIR}Tom_{vol}/{page}'


def place_pages():
    spec = importlib.util.spec_from_file_location('place_pages', os.path.join(ROOT, 'pipeline', 'places', 'place_pages.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    dry = '--dry' in sys.argv
    sources = yaml.safe_load(io.open(os.path.join(ROOT, 'reference', 'gazetteer_sources.yml'), encoding='utf-8'))['sources']
    pp = place_pages()
    done = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'reference', 'gazetteer', '*.yml'))):
        text = io.open(path, encoding='utf-8', newline='').read()
        d = yaml.safe_load(text)
        name = d.get('heading') or d['slug']
        changed = False
        for f in d.get('footnotes') or []:
            for r in f.get('refs') or []:
                if r.get('status') != 'missing' or not r.get('source'):
                    continue
                src = sources.get(r['source'], {})
                how = src.get('resolve')
                link = None
                if how == 'url' and src.get('url') and r['source'] != 'openstreetmap':
                    link = src['url']
                elif how == 'document' and src.get('document'):
                    doc, n = src['document'].rsplit('-', 1)
                    link = f'/documents/{doc}/{n}/'
                elif how == 'dir':
                    if pp.lit_entry_link(r['source'], r.get('locator'), name):
                        continue
                    link = dir_link(r.get('locator'))
                elif how == 'kdw':
                    m = re.match(r'vol\.\s*(\d+),', r.get('locator') or '')
                    if m and int(m.group(1)) in KDW_IDS:
                        link = WBC + str(KDW_IDS[int(m.group(1))])
                if not link:
                    continue
                done.append((d['slug'], f['n'], r['source'], link))
                if not dry:
                    r['link'] = link
                    r['status'] = 'linked'
                    changed = True
        if changed:
            # rewrite only the two lines of each changed reference, so the file keeps its form
            lines = text.split('\n')
            out, i = [], 0
            fixes = {(s, n, src_): link for s, n, src_, link in done if s == d['slug']}
            cur_n = None
            while i < len(lines):
                ln = lines[i]
                m = re.match(r'- n: (\d+)\s*$', ln)
                if m:
                    cur_n = int(m.group(1))
                out.append(ln)
                ms = re.match(r'  - source: (\S+)', ln)
                if cur_n is not None and ms and (d['slug'], cur_n, ms.group(1)) in fixes:
                    j = i + 1
                    block = []
                    while j < len(lines) and lines[j].startswith('    '):
                        block.append(lines[j])
                        j += 1
                    new = []
                    for b in block:
                        if b.startswith('    link:'):
                            b = '    link: ' + fixes[(d['slug'], cur_n, ms.group(1))]
                        elif b.startswith('    status:'):
                            b = '    status: linked'
                        new.append(b)
                    out.extend(new)
                    i = j
                    continue
                i += 1
            io.open(path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    for row in done:
        print(*row)
    print(len(done), 'references' + (' (dry run)' if dry else ' linked'))
    if '--verify' in sys.argv:
        bad = 0
        for u in sorted({l for _, _, _, l in done if l.startswith(DIR)}):
            r = subprocess.run(['curl', '-sS', '-L', '-m', '30', '-o', os.devnull, '-w', '%{http_code}', u], capture_output=True, text=True)
            if r.stdout.strip() != '200':
                bad += 1
                print('NOT FOUND', u, r.stdout)
        print('DIR addresses checked,', bad, 'not found')


if __name__ == '__main__':
    main()
