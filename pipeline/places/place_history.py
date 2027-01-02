# -*- coding: utf-8 -*-
"""Check the Brief history of the place pages (docs/PLACE_HISTORY_PLAN.md).

    python pipeline/places/place_history.py --check     # fail on any problem
    python pipeline/places/place_history.py --missing   # the local places with none yet

The history of a place is authored in reference/place_history/<slug>.yml:
    slug, status, text_en (prose paragraphs, [^n] footnote markers),
    text_de (empty until the later German pass), footnotes
    [{n, text_en, text_de?, refs: [{source, locator, link, status}]}].

`--check` holds the files to the structure, the citations to the source keys
and links the site can make, and the timeline's optional `places:` list to the
place pages.  `--missing` lists the places of the local area (the gazetteer
and the register's area trabczyn-zagorow places) that have no history file yet.
"""
import glob
import io
import os
import re
import sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HIST = os.path.join(ROOT, 'reference', 'place_history')


def _yaml(p):
    with io.open(p, encoding='utf-8') as f:
        return yaml.safe_load(f) or {}


def place_slugs():
    p = os.path.join(ROOT, 'site', '_data', 'places_pages.yml')
    if not os.path.isfile(p):
        return set()
    return set((_yaml(p) or {}).keys())


def local_slugs():
    out = set()
    gz = os.path.join(ROOT, 'reference', 'gazetteer')
    if os.path.isdir(gz):
        for fn in os.listdir(gz):
            if fn.endswith('.yml'):
                d = _yaml(os.path.join(gz, fn))
                out.add(d.get('slug') or fn[:-4])
    reg = _yaml(os.path.join(ROOT, 'reference', 'places.yml')).get('places') or {}
    for slug, e in reg.items():
        if (e or {}).get('area') == 'trabczyn-zagorow':
            out.add(slug)
    return out


class Checker:
    def __init__(self):
        self.errors = []
        self.sources = (_yaml(os.path.join(ROOT, 'reference', 'gazetteer_sources.yml'))
                        .get('sources') or {})
        self.places = place_slugs()
        self.timeline = _yaml(os.path.join(ROOT, 'site', '_data', 'timeline.yml')) or []
        self.tl_ids = {e.get('id') for e in self.timeline if e.get('id')}
        gl = _yaml(os.path.join(ROOT, 'reference', 'glossary.yml')).get('entries') or []
        self.gloss = {e.get('id') for e in gl if isinstance(e, dict) and e.get('id')}
        self.eras = _yaml(os.path.join(ROOT, 'reference', 'eras.yml')).get('eras') or {}
        self.genealogy = (_yaml(os.path.join(ROOT, 'reference', 'genealogy.yml'))
                          .get('people') or {})
        self.maps = _yaml(os.path.join(ROOT, 'reference', 'maps.yml')).get('maps') or {}
        self._docs = {}

    def err(self, where, msg):
        self.errors.append(f'{where}: {msg}')

    def _doc(self, unit, n):
        key = (unit, n)
        if key not in self._docs:
            p = os.path.join(ROOT, 'dataset', 'documents', f'{unit}-{n}.json')
            self._docs[key] = None
            if os.path.isfile(p):
                import json
                try:
                    with io.open(p, encoding='utf-8') as f:
                        self._docs[key] = json.load(f)
                except Exception:
                    self._docs[key] = None
        return self._docs[key]

    def check_link(self, where, link, slug):
        if not isinstance(link, str) or not link:
            self.err(where, 'a ref has no link')
            return
        if link.startswith(('http://', 'https://')):
            return
        m = re.match(r'^/documents/([^/]+)/([\w-]+)/(?:#p(\d+))?$', link)
        if m:
            unit, n, page = m.group(1), m.group(2), m.group(3)
            d = self._doc(unit, n)
            if not d:
                self.err(where, f'link {link}: no such document')
                return
            if page:
                np = d.get('n_pages')
                try:
                    np = int(np)
                except (TypeError, ValueError):
                    np = None
                pages = d.get('pages') or []
                if np is not None and not (1 <= int(page) <= np):
                    self.err(where, f'link {link}: page out of range ({np} pages)')
                elif np is None and pages and not (1 <= int(page) <= len(pages)):
                    self.err(where, f'link {link}: page out of range ({len(pages)} pages)')
            return
        m = re.match(r'^/literature/([^/]+)/?(?:#p-(\w+))?$', link)
        if m:
            work, key = m.group(1), m.group(2)
            if not os.path.isdir(os.path.join(ROOT, 'literature', work)):
                self.err(where, f'link {link}: no such work folder')
            elif key and not glob.glob(os.path.join(ROOT, 'dataset', 'literature', work, key + '.*.txt')):
                self.err(where, f'link {link}: no such page in dataset/literature')
            return
        m = re.match(r'^/newspapers/([^/]+)/?(?:#.*)?$', link)
        if m:
            if not os.path.isdir(os.path.join(ROOT, 'newspapers', m.group(1))):
                self.err(where, f'link {link}: no such newspaper item')
            return
        m = re.match(r'^/maps/([^/]+)/$', link)
        if m:
            if m.group(1) not in self.maps and not os.path.isdir(os.path.join(ROOT, 'maps', m.group(1))):
                self.err(where, f'link {link}: no such map')
            return
        m = re.match(r'^/places/([^/]+)/?(?:#s-([\w-]+))?$', link)
        if m:
            ps, src = m.group(1), m.group(2)
            if ps not in self.places:
                self.err(where, f'link {link}: no such place page')
            elif src and not os.path.isdir(os.path.join(ROOT, 'places', ps, src)):
                self.err(where, f'link {link}: no such place source folder')
            return
        m = re.match(r'^/people/([^/]+)/$', link)
        if m:
            if m.group(1) not in self.genealogy:
                self.err(where, f'link {link}: no such person page')
            return
        m = re.match(r'^/glossary/#(.+)$', link)
        if m:
            if m.group(1) not in self.gloss:
                self.err(where, f'link {link}: no such glossary entry')
            return
        m = re.match(r'^/timeline/#(.+)$', link)
        if m:
            if m.group(1) not in self.tl_ids:
                self.err(where, f'link {link}: no such timeline event')
            return
        m = re.match(r'^/eras/([^/]+)/$', link)
        if m:
            if m.group(1) not in self.eras:
                self.err(where, f'link {link}: no such era')
            return
        m = re.match(r'^/de/orte/([^/]+)/$', link)
        if m:
            if m.group(1) not in self.places:
                self.err(where, f'link {link}: no such place page')
            return
        self.err(where, f'link {link}: not a form the checker knows')

    def check_doc(self, path):
        fname = os.path.basename(path)
        slug = fname[:-4]
        h = _yaml(path)
        where = f'reference/place_history/{fname}'
        if h.get('slug') != slug:
            self.err(where, "slug does not match the file name")
        if slug not in self.places:
            self.err(where, f'slug {slug!r} is not a place page')
        st = h.get('status', 'draft')
        if st not in ('draft', 'checked'):
            self.err(where, f'status {st!r} is not draft or checked')
        text = h.get('text_en')
        if not isinstance(text, str) or not text.strip():
            self.err(where, 'no text_en')
            text = ''
        if h.get('text_de') is not None and not isinstance(h.get('text_de'), str):
            self.err(where, 'text_de is not a string')
        markers = [int(x) for x in re.findall(r'\[\^(\d+)\]', text)]
        fns = h.get('footnotes') or []
        ns = []
        for f_ in fns:
            if not isinstance(f_, dict):
                self.err(where, 'a footnote is not a mapping')
                continue
            try:
                n = int(f_['n'])
            except (KeyError, TypeError, ValueError):
                self.err(where, 'a footnote has no numeric n')
                continue
            if n in ns:
                self.err(where, f'footnote n {n} is used twice')
            ns.append(n)
            if not (f_.get('text_en') or f_.get('text')):
                self.err(where, f'footnote {n} has no text_en')
            refs = f_.get('refs') or []
            if not refs:
                self.err(where, f'footnote {n} has no refs')
            for r_ in refs:
                if not isinstance(r_, dict):
                    self.err(where, f'footnote {n}: a ref is not a mapping')
                    continue
                if r_.get('source') not in self.sources:
                    self.err(where, f'footnote {n}: unknown source key {r_.get("source")!r}')
                if r_.get('status') == 'linked':
                    if not r_.get('link'):
                        self.err(where, f'footnote {n}: status linked without a link')
                    else:
                        self.check_link(where + f' footnote {n}', r_['link'], slug)
                elif r_.get('link'):
                    self.check_link(where + f' footnote {n}', r_['link'], slug)
        for n in sorted(set(markers) - set(ns)):
            self.err(where, f'marker [^{n}] has no footnote item')
        for n in sorted(set(ns) - set(markers)):
            self.err(where, f'footnote {n} is not cited in the text')
        for m in re.findall(r'\]\((/timeline/#[\w-]+)\)', text):
            self.check_link(where + ' text', m, slug)
        # inline internal links to other site pages: check them too
        for m in re.findall(r'\]\((/[^)\s]+)\)', text):
            if m.startswith('/timeline/#'):
                continue
            self.check_link(where + ' text', m, slug)

    def check_timeline(self):
        for e in self.timeline:
            ps = e.get('places')
            if ps is None:
                continue
            if not isinstance(ps, list):
                self.err('site/_data/timeline.yml', f'event {e.get("id")}: places is not a list')
                continue
            for s in ps:
                if s not in self.places:
                    self.err('site/_data/timeline.yml',
                             f'event {e.get("id")}: places names {s!r}, not a place page')

    def run_check(self):
        for path in sorted(glob.glob(os.path.join(HIST, '*.yml'))):
            self.check_doc(path)
        self.check_timeline()
        if self.errors:
            print(f'place history: {len(self.errors)} problem(s)')
            for e in self.errors:
                print('  ' + e)
            return 1
        n = len(glob.glob(os.path.join(HIST, '*.yml')))
        print(f'place history: OK ({n} file(s))')
        return 0

    def run_missing(self):
        have = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(HIST, '*.yml'))}
        local = sorted(local_slugs())
        miss = [s for s in local if s not in have]
        print(f'local places: {len(local)}, with a brief history: {len(local) - len(miss)}, missing: {len(miss)}')
        for s in miss:
            print('  ' + s)
        return 0


def main():
    c = Checker()
    if '--missing' in sys.argv:
        return c.run_missing()
    return c.run_check()


if __name__ == '__main__':
    sys.exit(main())
