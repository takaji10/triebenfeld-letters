#!/usr/bin/env python3
"""The one way references are shown (the editor, 2026-12-05;
docs/EDITOR_NOTES_2026-12-05_PLAN.md, phase 2): a person's documents,
literature, newspapers and place sources as one list, "References (n)",
grouped by kind (the documents by their type), each reference a bullet: the
link, then a line saying how it bears on the person.

    python pipeline/build/references_site.py

Reads (all generated before it, in pipeline/regenerate.py's order):
  site/_data/people.yml               the documents that name each person
  site/assets/cards.json              each document's type, date and summary
  site/_data/literature_mentions.yml  the passages of the literature
  site/_data/newspapers_mentions.yml  the items of the press
  site/_data/places_mentions.yml      the sources of the place pages
  literature/<work>/work.yml, newspapers/<item>/item.yml,
  places/<place>/<source>/source.yml  their titles
  site/_data/i18n.yml                 the document types' names
Writes: site/_data/references.yml (person: slug: {total, groups: [...]}),
drawn by site/_includes/references.html.

The line under a document is the sentence of its summary that names the
person (else the summary's first sentence), cut to about forty words: it is
taken from the summary as written, never made up. A literature or press
reference has no line: its link says what it is (author, year, the title in
English, the page).
"""
import json
import os
import re
import sys
import unicodedata

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, 'site')
DATA = os.path.join(SITE, '_data')
MAX_WORDS = 40

# The document types' group headings, plural (the singular names are i18n.yml's).
PLURAL = {
    'attestation': ('Attestations', 'Beglaubigungen'),
    'certification': ('Certifications', 'Bescheinigungen'),
    'certified_copy': ('Certified Copies', 'Beglaubigte Abschriften'),
    'cession': ('Cessions', 'Zessionen'),
    'confirmation': ('Confirmations', 'Bestätigungen'),
    'contract': ('Contracts', 'Verträge'),
    'decree': ('Decrees', 'Dekrete'),
    'delivery': ('Deliveries of Possession', 'Besitzeinweisungen'),
    'document': ('Documents', 'Dokumente'),
    'donation': ('Donations', 'Schenkungen'),
    'draft': ('Drafts', 'Entwürfe'),
    'lease': ('Leases', 'Pachtverträge'),
    'letter': ('Letters', 'Briefe'),
    'memorandum': ('Memoranda', 'Denkschriften'),
    'notarial_attestation': ('Notarial Attestations', 'Notarielle Beglaubigungen'),
    'note': ('Notes', 'Notizen'),
    'petition': ('Petitions', 'Bittschriften'),
    'plan': ('Plans', 'Pläne'),
    'power_of_attorney': ('Powers of Attorney', 'Vollmachten'),
    'privilege': ('Privileges', 'Privilegien'),
    'protest': ('Protests', 'Proteste'),
    'protocol': ('Protocols', 'Protokolle'),
    'punctation': ('Punctations', 'Punktationen'),
    'register': ('Registers', 'Register'),
    'report': ('Reports', 'Berichte'),
    'royal_consent': ('Royal Consents', 'Königliche Konsense'),
    'royal_rescript': ('Royal Rescripts', 'Königliche Reskripte'),
    'summons': ('Summonses', 'Ladungen'),
    'transfer': ('Transfers', 'Übertragungen'),
    'visitation': ('Visitations', 'Visitationen'),
}
OTHER_GROUPS = {
    'literature': ('Literature', 'Literatur'),
    'newspapers': ('Newspapers', 'Zeitungen'),
    'places': ('Place pages', 'Ortsseiten'),
}


def load(path):
    with open(path, encoding='utf-8') as f:
        return yaml.safe_load(f) or {}


def fold(s):
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s.replace('ł', 'l').replace('Ł', 'L').lower()


def name_tokens(p):
    """The words that name the person in a summary: the surname of the heading
    and the capitalised words of the display name, folded, four letters and
    more. A stem is used for a Polish surname so that its inflected forms
    match (Prusimski, Prusimskiego, Prusimskis)."""
    words = set()
    for src in (p.get('heading') or '', p.get('name') or ''):
        src = re.sub(r'\(.*?\)', ' ', src)
        for w in re.findall(r"[^\W\d_][\w'-]*", src):
            if len(w) >= 4 and w[0].isupper() and w.lower() not in {
                    'king', 'prince', 'count', 'treasurer', 'starost', 'abbot',
                    'bishop', 'pastor', 'duke', 'heir', 'graf', 'fürst'}:
                words.add(fold(w))
    stems = set()
    for w in words:
        stems.add(w[:-1] if w.endswith(('ski', 'cki', 'dzki')) else w)
    return stems


SENT = re.compile(r'(?<=[.!?])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻÄÖÜ"„(])')


def why(summary, tokens):
    """The summary's sentence that names the person, else its first, cut to
    about MAX_WORDS words at a word boundary."""
    summary = ' '.join((summary or '').split())
    if not summary:
        return ''
    sents = []
    for piece in SENT.split(summary):
        # not a sentence end: a German ordinal date ("15. April"), an
        # abbreviation ("Nr.", "S.", "St.", "Dr.") or an initial ("J. Kolberg")
        if sents and re.search(r'(\b\d{1,2}|\b(?:Nr|S|St|Dr|vgl|bzw|ca|Hl|hl|ks|Ks|o|v)|\b[A-ZŁŚŻ])\.$', sents[-1]):
            sents[-1] += ' ' + piece
        else:
            sents.append(piece)
    pick = next((s for s in sents if any(t in fold(s) for t in tokens)), sents[0])
    words = pick.split()
    if len(words) > MAX_WORDS:
        pick = ' '.join(words[:MAX_WORDS]).rstrip(',;:') + ' …'
    return pick


def main():
    i18n = load(os.path.join(DATA, 'i18n.yml'))
    people = load(os.path.join(DATA, 'people.yml'))
    if isinstance(people, dict):
        people = people.get('people') or []
    with open(os.path.join(SITE, 'assets', 'cards.json'), encoding='utf-8') as f:
        cards = {c['uid']: c for c in json.load(f)}
    lit = (load(os.path.join(DATA, 'literature_mentions.yml')) or {}).get('person') or {}
    nps = (load(os.path.join(DATA, 'newspapers_mentions.yml')) or {}).get('person') or {}
    pls = (load(os.path.join(DATA, 'places_mentions.yml')) or {}).get('person') or {}
    works, items, sources = {}, {}, {}

    def work(slug):
        if slug not in works:
            p = os.path.join(ROOT, 'literature', slug, 'work.yml')
            works[slug] = load(p) if os.path.isfile(p) else {}
        return works[slug]

    def item(slug):
        if slug not in items:
            p = os.path.join(ROOT, 'newspapers', slug, 'item.yml')
            items[slug] = load(p) if os.path.isfile(p) else {}
        return items[slug]

    def source(place, slug):
        k = (place, slug)
        if k not in sources:
            p = os.path.join(ROOT, 'places', place, slug, 'source.yml')
            sources[k] = load(p) if os.path.isfile(p) else {}
        return sources[k]

    unknown_types = set()

    def build(slug, letters, toks, lit, nps, pls):
        groups = []
        # the documents, by type, each type's in date order
        by_type = {}
        for l in letters or []:
            c = cards.get(l['uid'])
            if not c:
                continue
            ty = c.get('type') or 'document'
            if ty not in PLURAL:
                unknown_types.add(ty)
                ty = 'document'
            hold = (l.get('unit_label') or '').strip()
            label_en = f"{c.get('label') or ''} · {hold}, document {l['id']}".strip(' ·')
            label_de = f"{c.get('label_de') or c.get('label') or ''} · {hold}, Dokument {l['id']}".strip(' ·')
            by_type.setdefault(ty, []).append({
                'date': c.get('date') or '9999',
                'links': [{'url': l['url'], 'en': label_en, 'de': label_de}],
                'why_en': why(c.get('summary'), toks),
                'why_de': why(c.get('summary_de'), toks),
            })
        for ty in sorted(by_type, key=lambda t: (-len(by_type[t]), PLURAL[t][0])):
            rows = sorted(by_type[ty], key=lambda r: r['date'])
            for r in rows:
                del r['date']
            groups.append({'key': ty, 'en': PLURAL[ty][0], 'de': PLURAL[ty][1],
                           'n': len(rows), 'items': rows})
        # the literature: one bullet per work, its pages as links
        rows, n = [], 0
        for w in lit.get(slug) or []:
            wy = work(w['work'])
            t_en = (wy.get('title_en') or wy.get('title') or '').strip()
            t_de = (wy.get('title_de') or wy.get('title') or t_en).strip()
            links = []
            for i, pg in enumerate(w.get('pages') or []):
                url_en = f"/literature/{w['work']}/#p-{pg['key']}"
                url_de = f"/de/literatur/{w['work']}/#p-{pg['key']}"
                if i == 0:
                    links.append({'url': url_en, 'url_de': url_de,
                                  'en': f"{w['cite']}, {t_en}, {pg['en']}" if t_en else f"{w['cite']}, {pg['en']}",
                                  'de': f"{w['cite']}, {t_de}, {pg['de']}" if t_de else f"{w['cite']}, {pg['de']}"})
                else:
                    links.append({'url': url_en, 'url_de': url_de, 'en': pg['en'], 'de': pg['de']})
                n += 1
            rows.append({'links': links, 'why_en': '', 'why_de': ''})
        if rows:
            groups.append({'key': 'literature', 'en': OTHER_GROUPS['literature'][0],
                           'de': OTHER_GROUPS['literature'][1], 'n': n, 'items': rows})
        # the press: one bullet per item
        rows = []
        for w in nps.get(slug) or []:
            it = item(w['slug'])
            t_en = (it.get('title_en') or '').strip()
            t_de = (it.get('title_de') or t_en).strip()
            rows.append({'links': [{'url': f"/newspapers/{w['slug']}/",
                                    'url_de': f"/de/zeitungen/{w['slug']}/",
                                    'en': f"{w['cite']}, {t_en}" if t_en else w['cite'],
                                    'de': f"{w['cite']}, {t_de}" if t_de else w['cite']}],
                         'why_en': '', 'why_de': ''})
        if rows:
            groups.append({'key': 'newspapers', 'en': OTHER_GROUPS['newspapers'][0],
                           'de': OTHER_GROUPS['newspapers'][1], 'n': len(rows), 'items': rows})
        # the sources of the place pages
        rows = []
        for m in pls.get(slug) or []:
            sy = source(m['place'], m['source'])
            t_en = ' '.join((sy.get('title_en') or '').split())
            t_de = ' '.join((sy.get('title_de') or t_en).split())
            rows.append({'links': [{'url': f"/places/{m['place']}/#s-{m['source']}",
                                    'url_de': f"/de/orte/{m['place']}/#s-{m['source']}",
                                    'en': f"{m['cite']}, {t_en}" if t_en else m['cite'],
                                    'de': f"{m['cite']}, {t_de}" if t_de else m['cite']}],
                         'why_en': '', 'why_de': ''})
        if rows:
            groups.append({'key': 'places', 'en': OTHER_GROUPS['places'][0],
                           'de': OTHER_GROUPS['places'][1], 'n': len(rows), 'items': rows})
        if groups:
            return {'total': sum(g['n'] for g in groups), 'groups': groups}
        return None

    out = {}
    for p in people:
        r = build(p['slug'], p.get('letters'), name_tokens(p), lit, nps, pls)
        if r:
            out[p['slug']] = r
    # the places (their pages, place_pages.py), from the same three indexes
    named = load(os.path.join(DATA, 'places_named.yml'))
    if isinstance(named, dict):
        named = named.get('places') or []
    lit_pl = (load(os.path.join(DATA, 'literature_mentions.yml')) or {}).get('place') or {}
    nps_pl = (load(os.path.join(DATA, 'newspapers_mentions.yml')) or {}).get('place') or {}
    pls_pl = (load(os.path.join(DATA, 'places_mentions.yml')) or {}).get('place') or {}
    out_pl = {}
    for pl in named:
        toks = set()
        for w in re.findall(r"[^\W\d_][\w'-]*", re.sub(r'\(.*?\)', ' ', pl.get('name') or '')):
            if len(w) >= 4:
                fw = fold(w)
                toks.add(fw[:max(4, len(fw) - 2)])
        # a place page's own sources are on that page: not listed as its references
        own = {pl['slug']: [m for m in pls_pl.get(pl['slug']) or [] if m['place'] != pl['slug']]}
        r = build(pl['slug'], pl.get('letters'), toks, lit_pl, nps_pl, own)
        if r:
            out_pl[pl['slug']] = r
    path = os.path.join(DATA, 'references.yml')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by pipeline/build/references_site.py - do not hand-edit.\n')
        yaml.safe_dump({'person': out, 'place': out_pl}, f, allow_unicode=True, sort_keys=False, width=100)
    print(f'references: {len(out)} people, {len(out_pl)} places, '
          f'{sum(v["total"] for v in out.values())} references -> {os.path.relpath(path, ROOT)}')
    if unknown_types:
        print('  document types with no group heading (shown as Documents): '
              + ', '.join(sorted(unknown_types)))
    missing = [t for t in PLURAL if t != 'document' and t not in (i18n.get('en') or {})]
    if missing:
        print('  types in PLURAL that i18n.yml does not name: ' + ', '.join(missing))


if __name__ == '__main__':
    sys.exit(main())
