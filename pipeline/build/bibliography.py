# -*- coding: utf-8 -*-
"""
The bibliography page, /sources/bibliography/ (the editor, 2026-12-19: "a bibliography that captures
everything that I have used in the Sources pages ... comprehensive and in an established style ... continuously
updated whenever a source is added or removed"). English only for now (the editor); Chicago bibliography form
(docs/CITATION_STYLE.md).

Reads  : units/*/unit.yml, reference/repositories.yml          the archival holdings, written from their fields
         reference/maps.yml (in_project: true)                 the maps and plans, written from their fields
         literature/*/work.yml, newspapers/*/item.yml,
         places/*/*/source.yml                                  the works, the press and web items: the `bib:` block
                                                                of each record, written out by bibrender.py
         reference/glossary.yml                                the dictionary entries the glossary cites
         reference/bibliography.yml                            what the records do not hold: the dictionary entries
                                                                with their own data, the printed editions of a holding,
                                                                the editor's own works, the details of units and maps,
                                                                and the gaps
         site/_data/rights.yml                                 (not used: the editor's name is `own_author` of the file)
Writes : site/sources/bibliography.md                          the page (layout default, no German version yet)
Every entry has an anchor, `bib-<slug>` (a dictionary entry `bib-ref-<work>-<headword>`), so that a label elsewhere
on the site can lead to its full reference.

Usage  : python3 pipeline/build/bibliography.py            write the page
         python3 pipeline/build/bibliography.py --check    stop (exit 1) when the page is not what the records give,
                                                           a record has no `bib:` block, or a detail names nothing
                                                           (pipeline/verify_site.py runs this)
"""
import glob
import html
import io
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bibrender  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'site', 'sources', 'bibliography.md')


def load(path):
    with io.open(os.path.join(ROOT, path), encoding='utf-8') as f:
        return yaml.safe_load(f)


def fmt(text):
    """Entry text -> HTML: *italics*, bare addresses as links."""
    text = ' '.join(str(text).split())
    out = html.escape(text, quote=False)
    out = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', out)

    def link(m):
        url = m.group(1)
        tail = ''
        while url and url[-1] in '.,;)':
            tail = url[-1] + tail
            url = url[:-1]
        return f'<a href="{url}" rel="noopener">{url}</a>{tail}'
    return re.sub(r'(https?://[^\s<]+)', link, out)


GAPS = {}
PRINTED = {}   # unit slug -> printed-edition entries that stand in place of the holding in the archival list
UNIT_OVR = {}   # unit slug -> fonds / date_span / note the unit.yml does not carry (reference/bibliography.yml)
MAP_OVR = {}    # map slug -> holder / reference / url / maker / year the register does not carry


def mark(*slugs):
    """The highlight of an entry whose citation is not complete: what is missing (`gaps:` in
    reference/bibliography.yml; the editor, 2026-12-19). It goes when the gap is closed."""
    notes = [GAPS[s] for s in slugs if s in GAPS]
    if not notes:
        return ''
    return ' <mark class="bib-gap">[Incomplete: ' + html.escape(' '.join(notes[0].split()), quote=False) + ']</mark>'


def li(ids, body):
    """A list item with its anchor(s): the first id on the item, the others on empty spans."""
    ids = [i for i in ids if i]
    first = f' id="bib-{ids[0]}"' if ids else ''
    extra = ''.join(f'<span id="bib-{i}"></span>' for i in ids[1:])
    return f'<li{first}>{extra}{body}</li>'


def href(path):
    return "{{ '" + path + "' | relative_url }}"


def has_page(folder, slug):
    return os.path.isfile(os.path.join(ROOT, 'site', folder, slug + '.md'))


def link_title(h, title, path):
    """The entry's title as a link to the source's own page on the site (the editor, 2026-12-21): the first
    occurrence of the title in the entry's HTML is wrapped; an entry whose title is not found stays as it is."""
    t = html.escape(' '.join(str(title or '').replace('*', '').split()).rstrip('.'), quote=False)
    if not t or t not in h or not path:
        return h
    return h.replace(t, f'<a class="bib-title" href="{href(path)}">{t}</a>', 1)


def sortkey(s):
    s = re.sub(r'^[\[\]“”"*\s]+', '', s).lower()
    for a, b in (('ą', 'a'), ('ć', 'c'), ('ę', 'e'), ('ł', 'l'), ('ń', 'n'), ('ó', 'o'), ('ś', 's'),
                 ('ź', 'z'), ('ż', 'z'), ('ö', 'o'), ('ü', 'u'), ('ä', 'a')):
        s = s.replace(a, b)
    return s


def sortkey_html(h):
    return sortkey(re.sub(r'<[^>]+>', '', html.unescape(h)))


def end(s):
    s = s.strip()
    return s if s[-1:] in '.?!' else s + '.'


def first_url(online):
    if isinstance(online, list):
        online = online[0] if online else {}
    return (online or {}).get('url') or ''


def natural(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]


# ---- the archival holdings
def archival():
    repos = load('reference/repositories.yml')['repositories']
    groups = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'units', '*', 'unit.yml'))):
        with io.open(p, encoding='utf-8') as f:
            u = yaml.safe_load(f)
        r = repos[u['repository']]
        key = (r['name_en'], r.get('city', ''))
        if u['slug'] in PRINTED:
            continue
        u = {**u, **UNIT_OVR.get(u['slug'], {})}
        fonds = ' '.join(str(u.get('fonds') or '').split())
        title = ' '.join(str(u.get('archive_title') or u.get('original_title') or '').split())
        # Chicago, an archival item: title, date. Signature.
        date = str(u.get('date_span') or '').strip()
        head = title.rstrip('.')
        if date and date not in title:
            head += ', ' + date
        line = end(head) + ' ' + end(str(u['ref']).strip())
        if u.get('note'):
            line += ' ' + end(str(u['note']).strip())     # e.g. "Copies made about 1930" (CITATION_STYLE.md, section 3)
        url = first_url(u.get('online'))
        line = line + (' ' + url if url else '')
        groups.setdefault(key, {}).setdefault(fonds, []).append((sortkey(str(u['ref'])), line, u['slug'], title))
    out = []
    for key in sorted(groups, key=lambda k: sortkey(k[0])):
        subs = []
        for fonds in sorted(groups[key], key=lambda f: (f != '', sortkey(f))):
            es = [li([s], link_title(fmt(t), ttl, f'/sources/{s}/' if has_page('_holdings', s) else '') + mark(s))
                  for _, t, s, ttl in sorted(groups[key][fonds], key=lambda e: natural(e[0]))]
            subs.append((fonds, es))
        name = key[0] if (not key[1] or key[1] in key[0]) else f'{key[0]}, {key[1]}'
        out.append((name, subs))
    return out


# ---- the maps and plans
NOTE = re.compile(r"\s*\([^()]*(?:editor|scan file|file's own|map's own note)[^()]*\)")


def clean(s):
    """A register field without its working notes (what the editor or a file is called, where a map was shown)."""
    s = NOTE.sub('', ' '.join(str(s or '').split()))
    return re.sub(r', Warsaw, Poland\. Map$', '', s)


def maps():
    m = load('reference/maps.yml')['maps']
    entries = {}
    for slug, v in m.items():
        if not v.get('in_project'):
            continue
        v = {**v, **MAP_OVR.get(slug, {})}
        maker = clean(v.get('maker'))
        title = ' '.join(str(v.get('title') or '').split())
        bits = []
        if maker:
            bits.append(end(maker))
        bits.append(end(title))
        year = str(v.get('year') or '').strip()
        if year:
            bits.append(end(year))
        ref = clean(v.get('reference'))
        if ref in title:
            ref = ''
        where = ', '.join(x for x in (clean(v.get('holder')), ref) if x)
        if where:
            bits.append(end(where))
        if v.get('url'):
            bits.append(str(v['url']))
        text = ' '.join(bits)
        entries.setdefault(text, (year, sortkey(maker or title), [], title))[2].append(slug)
    # chronologically: the makers are given in several forms (a person, an office, a copyist), which no
    # alphabetical order would serve
    return [li(v[2], link_title(fmt(t), v[3], next((f'/maps/{x}/' for x in v[2] if has_page('_maps', x)), '')) + mark(*v[2]))
            for t, v in sorted(entries.items(), key=lambda e: (e[1][0], e[1][1], e[0]))]


# ---- the works and the press: the `bib:` block of the record
def records():
    lit, press = {}, {}
    for p in glob.glob(os.path.join(ROOT, 'literature', '*', 'work.yml')):
        d = yaml.safe_load(io.open(p, encoding='utf-8'))
        d['_path'] = os.path.relpath(p, ROOT)
        lit[d['slug']] = d
    for p in glob.glob(os.path.join(ROOT, 'newspapers', '*', 'item.yml')) + \
            glob.glob(os.path.join(ROOT, 'places', '*', '*', 'source.yml')):
        d = yaml.safe_load(io.open(p, encoding='utf-8'))
        d['_path'] = os.path.relpath(p, ROOT)
        press[d['slug']] = d
    return lit, press


# ---- the dictionary and encyclopedia entries
def abbreviate_pages(p):
    """Chicago's shortened page range: 769-772 -> 769–72, 602-609 -> 602–9, 98-104 stays."""
    m = re.match(r'^(\d+)[–-](\d+)$', p)
    if not m:
        return p
    a, b = m.group(1), m.group(2)
    if int(a) < 100 or int(a) % 100 == 0 or len(a) != len(b):
        return f'{a}–{b}'
    if 1 <= int(a) % 100 <= 9:
        return f'{a}–{b[-1]}' if b[:-1] == a[:-1] else f'{a}–{b[-2:]}'
    return f'{a}–{b[-2:]}' if b[:-2] == a[:-2] else f'{a}–{b}'


def reference_groups(b, problems):
    """[(group heading html, group gap mark, [li, ...])]: the entries the editor wrote out (`reference:`) and those
    the glossary's `source:` lines cite (a template per work in `reference_works:`)."""
    works = b.get('reference_works') or {}
    entries = {}     # (work, normalised headword) -> (id, text, gap)
    for e in b.get('reference') or []:
        eid = bibrender.ref_id(e['work'], e['head'])
        entries[(e['work'], sortkey(e['head']))] = (eid, e['text'], GAPS.get(eid))
    g = load('reference/glossary.yml')
    ents = g['entries'] if isinstance(g, dict) and 'entries' in g else g
    kr = (load('reference/kruenitz_pages.yml') or {}).get('entries') or {}     # pipeline/build/kruenitz_pages.py
    for ent in ents:
        for work, head, url, vol, pages in bibrender.glossary_refs(ent.get('source') or ''):
            key = (work, sortkey(head))
            if key in entries:
                continue
            if work == 'kruenitz':
                km = re.search(r'/(k[a-z]\d+)\.htm', url)
                row = kr.get(km.group(1).upper()) if km else None
                if row:
                    vol, pages = str(row['vol']), abbreviate_pages(str(row['pages']))
                else:
                    problems.append(f'reference: the Krünitz entry {head} has no volume and pages in '
                                    'reference/kruenitz_pages.yml (run pipeline/build/kruenitz_pages.py --write)')
            w = works.get(work)
            if not w or not w.get('template'):
                problems.append(f'reference: the glossary entry {ent["id"]} cites {head} ({work}), which has no template in '
                                'reference_works of reference/bibliography.yml')
                continue
            v = f', vol. {vol}' if vol else ''
            pg = f', {pages}' if pages else ''
            text = w['template'].format(head=head, url=url, vol=v, pages=pg)
            gap = None
            if work == 'gloger' and not vol:
                gap = 'The volume and the pages of the entry.'
            entries[key] = (bibrender.ref_id(work, head), text, gap)
    by_work = {}
    for (work, _), (eid, text, gap) in entries.items():
        by_work.setdefault(work, []).append((sortkey(text), eid, text, gap))
    out = []
    for work, rows in by_work.items():
        w = works.get(work) or {}
        heading = fmt(w.get('heading') or work)
        gmark = mark('ref-' + work)
        items = [li([eid[4:]], fmt(text) + (mark(eid[4:]) or (
            ' <mark class="bib-gap">[Incomplete: ' + html.escape(gap, quote=False) + ']</mark>' if gap else '')))
                 for _, eid, text, gap in sorted(rows)]
        out.append((sortkey(w.get('heading') or work), heading, gmark, items))
    return [(h, gm, it) for _, h, gm, it in sorted(out)], {eid[4:] for (eid, _, _) in entries.values()}


def build():
    problems = []
    b = load('reference/bibliography.yml')
    lit, press = records()
    for recs in (lit, press):
        for s, r in sorted(recs.items()):
            if not r.get('bib'):
                problems.append(f'{r["_path"]}: no `bib:` block (the reference as the bibliography prints it; '
                                'docs/CITATION_STYLE.md, pipeline/build/bibrender.py)')
    GAPS.clear()
    GAPS.update(b.get('gaps') or {})
    PRINTED.clear()
    PRINTED.update(b.get('printed_units') or {})
    UNIT_OVR.clear()
    UNIT_OVR.update(b.get('unit_details') or {})
    MAP_OVR.clear()
    MAP_OVR.update(b.get('map_details') or {})
    ref_groups, ref_ids = reference_groups(b, problems)
    known = set(lit) | set(press) | {o['id'] for o in b.get('own') or []} | ref_ids
    known |= {'ref-' + w for w in (b.get('reference_works') or {})}
    known |= {yaml.safe_load(io.open(p, encoding='utf-8'))['slug'] for p in glob.glob(os.path.join(ROOT, 'units', '*', 'unit.yml'))}
    known |= set(load('reference/maps.yml')['maps'])
    for s in sorted((set(UNIT_OVR) | set(MAP_OVR) | set(PRINTED)) - known):
        problems.append(f'details: {s} in reference/bibliography.yml names no unit or map')
    for s in sorted(set(GAPS) - known):
        problems.append(f'gaps: {s} in reference/bibliography.yml names no source')
    author = b.get('own_author', '')

    def cited_volumes(slug):
        """The volumes of a multi-volume work the gazetteer's footnotes cite ("t. 14, p. 176"), in order."""
        vols = set()
        for p in glob.glob(os.path.join(ROOT, 'reference', 'gazetteer', '*.yml')):
            d = yaml.safe_load(io.open(p, encoding='utf-8')) or {}
            for f in d.get('footnotes') or []:
                for r in f.get('refs') or []:
                    m = re.match(r't\. (\d+)', r.get('locator') or '') if r.get('source') == slug else None
                    if m:
                        vols.add(int(m.group(1)))
        return sorted(vols)

    def press_path(slug, r):
        """A newspaper item has its own page; a web source of a place stands on that place's page."""
        parts = r['_path'].replace(os.sep, '/').split('/')
        if parts[0] == 'newspapers':
            return f'/newspapers/{slug}/' if has_page('_newspapers', slug) else ''
        if parts[0] == 'places':
            return f'/places/{parts[1]}/' if has_page('_places', parts[1]) else ''
        return ''

    def rec_entries(recs):
        out = []
        for s, r in recs.items():
            if r.get('bib'):
                bb = dict(r['bib'])
                if bb.get('volumes'):
                    bb['_cited'] = [n for n in cited_volumes(s) if n in bb['volumes']]
                out.append((bibrender.render(bb), s, r))
        return out

    lit_rows = [(t, s, r) for t, s, r in rec_entries(lit)]
    lit_entries = [li([s], link_title(fmt(t), (r.get('bib') or {}).get('title'), f'/literature/{s}/' if has_page('_literature', s) else '') + mark(s))
                   for t, s, r in lit_rows]
    for slug, es in PRINTED.items():
        for e in es:
            vm = re.search(r'Vol\. (\d+)', e)
            tm = re.search(r'\*([^*]+)\*', e)
            lit_entries.append(li([f'{slug}-{vm.group(1)}' if vm else slug],
                                  link_title(fmt(e), tm.group(1) if tm else '', f'/sources/{slug}/' if has_page('_holdings', slug) else '')))
    lit_entries = sorted(lit_entries, key=sortkey_html)
    press_entries = sorted((li([s], link_title(fmt(t), (r.get('bib') or {}).get('title'), press_path(s, r)) + mark(s))
                           for t, s, r in rec_entries(press)), key=sortkey_html)
    own = [li([o['id']], fmt(o['text'].replace('{author}', author)) + mark(o['id']))
           for o in sorted(b.get('own') or [], key=lambda o: sortkey(o['sort']))]
    # The page (the editor, 2026-12-21): a sticky contents column beside the entries, the five sections
    # and the archives / dictionaries under them as its two levels; a heading for each level, the entries
    # indented under their heading. The script (assets/bibnav.js) marks where the reader is.
    head = ['---', 'layout: default', 'permalink: /sources/bibliography/', 'title: Bibliography', 'lang: en', '---', '',
            '<h1>Bibliography</h1>', '',
            '<p class="bib-note">A title in a link opens the source\'s page on this site.</p>', '']
    sections = []   # (id, title, count, [(h3 id, nav label)], lines)

    def nav_label(text, archive=False):
        t = re.sub(r'<[^>]+>', '', html.unescape(text)).strip()
        if archive:    # "State Archive in Poznań", "Zakład Narodowy im. Ossolińskich (Ossolineum), Wrocław"
            t = t.split(' (')[0]
            if len(t) > 40:
                t = t.split(',')[0]
        else:          # the dictionary's author or title: up to the first full stop
            t = re.split(r'\. ', t, maxsplit=1)[0]
        return t if len(t) <= 54 else t[:51].rstrip() + '...'

    def ul(items):
        return ['<ul class="bib-list">'] + items + ['</ul>']

    def add_section(sid, title, body, subs=()):
        n = sum(1 for x in body if x.startswith('<li '))
        sections.append((sid, title, n, list(subs), body))

    body, subs = [], []
    for k, (repo, fonds_list) in enumerate(archival(), 1):
        hid = f'archival-{k}'
        subs.append((hid, nav_label(repo, archive=True)))
        body.append(f'<h3 id="{hid}">{html.escape(repo, quote=False)}</h3>')
        for fonds, es in fonds_list:
            if fonds:
                body.append(f'<h4>{html.escape(fonds, quote=False)}</h4>')
            body += ul(es)
    add_section('archival', 'Archival sources', body, subs)
    add_section('literature', 'Printed and published works', ul(lit_entries))
    body, subs = [], []
    for k, (heading, gm, items) in enumerate(ref_groups, 1):
        hid = f'reference-{k}'
        subs.append((hid, nav_label(heading)))
        body.append(f'<h3 id="{hid}">{heading}{gm}</h3>')
        body += ul(items)
    add_section('reference', 'Dictionary and encyclopedia entries', body, subs)
    add_section('press', 'Newspapers, periodicals and web pages', ul(press_entries))
    add_section('maps', 'Maps and plans', ul(maps()))
    add_section('own', 'Own surveys and databases', ul(own))

    nav = ['<nav class="bib-nav" aria-label="Contents of the bibliography">',
           '<details class="bib-nav-d" open><summary>Contents</summary>', '<ol class="bib-nav-list">']
    for sid, title, n, subs_, _body in sections:
        nav.append(f'<li><a href="#{sid}" data-spy="{sid}">{html.escape(title)} <span class="bib-count">{n}</span></a>')
        if subs_:
            nav.append('<ol>')
            nav += [f'<li><a href="#{h}" data-spy="{h}">{html.escape(lbl, quote=False)}</a></li>' for h, lbl in subs_]
            nav.append('</ol>')
        nav.append('</li>')
    nav += ['</ol>', '</details>', '</nav>']

    L = head + ['<div class="bib-layout">'] + nav + ['<div class="bib-main">']
    for sid, title, n, _subs, body in sections:
        L += [f'<section class="bib-section" id="{sid}">',
              f'<h2>{html.escape(title)} <span class="bib-count">{n} entries</span></h2>'] + body + ['</section>', '']
    L += ['</div>', '</div>', '', '<script src="{{ \'/assets/bibnav.js\' | relative_url }}" defer></script>', '']
    return '\n'.join(L), problems


def main():
    text, problems = build()
    if '--check' in sys.argv:
        if not os.path.isfile(OUT) or io.open(OUT, encoding='utf-8', newline='').read() != text:
            problems.append('site/sources/bibliography.md is not what the records give - run '
                            'python3 pipeline/build/bibliography.py')
        for p in problems:
            print('bibliography: ' + p)
        sys.exit(1 if problems else 0)
    if problems:
        for p in problems:
            print('bibliography: ' + p)
        sys.exit(1)
    with io.open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    if '--quiet' not in sys.argv:
        print('wrote site/sources/bibliography.md')


if __name__ == '__main__':
    main()
