# -*- coding: utf-8 -*-
"""
The bibliography page, /sources/bibliography/ (the editor, 2026-12-19: "a bibliography that captures
everything that I have used in the Sources pages ... comprehensive and in an established style ... continuously
updated whenever a source is added or removed"). English only for now (the editor); Chicago bibliography form.

Reads  : units/*/unit.yml, reference/repositories.yml          the archival holdings, written from their fields
         reference/maps.yml (in_project: true)                 the maps and plans, written from their fields
         literature/*/work.yml, newspapers/*/item.yml,
         places/*/*/source.yml                                  the works, the press and web items, which are
                                                                cited by the entries of reference/bibliography.yml
         reference/bibliography.yml                            those entries, authored (Chicago form)
         site/_data/rights.yml                                 `holder`: the name for the editor's own works
Writes : site/sources/bibliography.md                          the page (layout default, no German version yet)

Usage  : python3 pipeline/build/bibliography.py            write the page
         python3 pipeline/build/bibliography.py --check    stop (exit 1) when the page is not what the records give,
                                                           a record has no entry, or an entry has no record
                                                           (pipeline/verify_site.py runs this)
"""
import glob
import html
import io
import os
import re
import sys

import yaml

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
UNIT_OVR = {}   # unit slug -> fonds / date_span the unit.yml does not carry (reference/bibliography.yml)
MAP_OVR = {}    # map slug -> holder / reference / url / maker / year the register does not carry


def mark(*slugs):
    """The highlight of an entry whose citation is not complete: what is missing (`gaps:` in
    reference/bibliography.yml; the editor, 2026-12-19). It goes when the gap is closed."""
    notes = [GAPS[s] for s in slugs if s in GAPS]
    if not notes:
        return ''
    return ' <mark class="bib-gap">[Incomplete: ' + html.escape(' '.join(notes[0].split()), quote=False) + ']</mark>'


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
        url = first_url(u.get('online'))
        line = line + (' ' + url if url else '')
        groups.setdefault(key, {}).setdefault(fonds, []).append((sortkey(str(u['ref'])), line, u['slug']))
    out = []
    for key in sorted(groups, key=lambda k: sortkey(k[0])):
        subs = []
        for fonds in sorted(groups[key], key=lambda f: (f != '', sortkey(f))):
            es = [fmt(t) + mark(s) for _, t, s in sorted(groups[key][fonds], key=lambda e: natural(e[0]))]
            subs.append((fonds, es))
        name = key[0] if (not key[1] or key[1] in key[0]) else f'{key[0]}, {key[1]}'
        out.append((name, subs))
    return out


def natural(s):
    return [int(t) if t.isdigit() else t for t in re.split(r'(\d+)', s)]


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
        entries.setdefault(text, (year, sortkey(maker or title), []))[2].append(slug)
    # chronologically: the makers are given in several forms (a person, an office, a copyist), which no
    # alphabetical order would serve
    return [fmt(t) + mark(*v[2]) for t, v in sorted(entries.items(), key=lambda e: (e[1][0], e[1][1], e[0]))]


def records():
    """slug -> sort key, for the three kinds of record that need an authored entry."""
    lit, press = {}, {}
    for p in glob.glob(os.path.join(ROOT, 'literature', '*', 'work.yml')):
        d = yaml.safe_load(io.open(p, encoding='utf-8'))
        lit[d['slug']] = d
    for p in glob.glob(os.path.join(ROOT, 'newspapers', '*', 'item.yml')) + \
            glob.glob(os.path.join(ROOT, 'places', '*', '*', 'source.yml')):
        d = yaml.safe_load(io.open(p, encoding='utf-8'))
        press[d['slug']] = d
    return lit, press


def build():
    problems = []
    b = load('reference/bibliography.yml')
    lit, press = records()
    for kind, recs in (('literature', lit), ('press', press)):
        have = b.get(kind) or {}
        for s in sorted(set(recs) - set(have)):
            problems.append(f'{kind}: no entry in reference/bibliography.yml for {s}')
        for s in sorted(set(have) - set(recs)):
            problems.append(f'{kind}: the entry {s} in reference/bibliography.yml has no record any more')
    GAPS.clear()
    GAPS.update(b.get('gaps') or {})
    PRINTED.clear()
    PRINTED.update(b.get('printed_units') or {})
    UNIT_OVR.clear()
    UNIT_OVR.update(b.get('unit_details') or {})
    MAP_OVR.clear()
    MAP_OVR.update(b.get('map_details') or {})
    known = set(lit) | set(press) | {o['id'] for o in b.get('own') or []}
    known |= {yaml.safe_load(io.open(p, encoding='utf-8'))['slug'] for p in glob.glob(os.path.join(ROOT, 'units', '*', 'unit.yml'))}
    known |= set(load('reference/maps.yml')['maps'])
    for s in sorted(set(UNIT_OVR) | set(MAP_OVR) - known):
        pass
    for s in sorted((set(UNIT_OVR) | set(MAP_OVR) | set(PRINTED)) - known):
        problems.append(f'details: {s} in reference/bibliography.yml names no unit or map')
    for s in sorted(set(GAPS) - known):
        problems.append(f'gaps: {s} in reference/bibliography.yml names no source')
    author = b.get('own_author', '')
    lit_entries = [fmt(t) + mark(s) for _, t, s in sorted((sortkey(t), t, s) for s, t in (b.get('literature') or {}).items() if s in lit)]
    lit_entries = sorted(lit_entries + [fmt(e) for es in PRINTED.values() for e in es], key=sortkey_html)
    ref_entries = [fmt(e) for e in sorted(b.get('reference') or [], key=sortkey)]
    press_entries = [fmt(t) + mark(s) for _, t, s in sorted((sortkey(t), t, s) for s, t in (b.get('press') or {}).items() if s in press)]
    own = [fmt(o['text'].replace('{author}', author)) + mark(o['id']) for o in sorted(b.get('own') or [], key=lambda o: sortkey(o['sort']))]
    sections = [
        ('archival', 'Archival sources', archival(), None),
        ('literature', 'Printed and published works', None, lit_entries),
        ('reference', 'Dictionary and encyclopedia entries', None, ref_entries),
        ('press', 'Newspapers, periodicals and web pages', None, press_entries),
        ('maps', 'Maps and plans', None, maps()),
        ('own', 'Own surveys and databases', None, own),
    ]
    L = ['---', 'layout: default', 'permalink: /sources/bibliography/', 'title: Bibliography', 'lang: en', '---', '',
         '<h1>Bibliography</h1>', '',
         '<p class="bib-intro">Every source the edition draws on, in the form of the <em>Chicago Manual of Style</em> '
         '(bibliography), grouped by kind. The archival holdings are listed by archive and fonds, with the '
         'archive’s own signature; the maps and plans by date; the other sources alphabetically. Works in other languages keep their '
         'titles, with a translation in square brackets. The list includes the works that the site keeps '
         'out of sight and shows only as a summary. It is built from the records of the site, and a source '
         'added to or removed from the edition appears here or leaves it at the next build. Entries marked '
         '<mark class="bib-gap">Incomplete</mark> lack a detail that the edition’s records do not yet give.</p>', '']
    for sid, title, groups, entries in sections:
        L += [f'<section class="bib-section" id="{sid}">', f'<h2>{html.escape(title)}</h2>']
        if groups is not None:
            for repo, subs in groups:
                L.append(f'<h3>{html.escape(repo, quote=False)}</h3>')
                for fonds, es in subs:
                    if fonds:
                        L.append(f'<h4>{html.escape(fonds, quote=False)}</h4>')
                    L += ['<ul class="bib-list">'] + [f'<li>{e}</li>' for e in es] + ['</ul>']
        else:
            L += ['<ul class="bib-list">'] + [f'<li>{e}</li>' for e in entries] + ['</ul>']
        L += ['</section>', '']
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
