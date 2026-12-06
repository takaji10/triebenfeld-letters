# -*- coding: utf-8 -*-
"""
The "Related documents" list of each document's page (the editor, 2026-12-01,
to-do t031): every link from a document to another part of the site, one entry
a link, the link first and then a plain sentence saying what ties the two.

Reads  : dataset/letters.json           relations, duplicates, parts of one number
         reference/connections.yml      documents of other holdings
         literature/links.yml           passages of the literature
         site/_data/connections.yml, site/_data/literature_links.yml
                                        (connections_site.py, literature_site.py:
                                        which link stands on which page, labels)
         site/_data/timeline.yml        the events that name a document as a source
Writes : site/_data/related.yml         the entries, by document (letter.html)

The sentence beside a link, by kind:
  within a holding   RELATION below, by the relation's kind and direction, or the
                     relation's own in reference/related_sentences.yml. The
                     label says "in this series" (the editor, 2026-12-01)
  another holding    the participant's `link:` in connections.yml: what THAT
                     document has to do with the others, read on their pages;
                     `on_page: {uid: {en, de}}` where one page needs its own
  literature         the link's `beside:` in links.yml: {work, documents?, en,
                     de}; one that names the document comes before one that
                     names none
  timeline           the event's title; the event needs an `id:`

It stops on a link with no sentence, and on an event that names a document and
has no id.

Usage: python pipeline/build/related_site.py            # write
       python pipeline/build/related_site.py --missing  # list links whose sentence is still the old one
"""
import os, sys, json
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'site', '_data', 'related.yml')

# kind: (on the document that has the relation, on its target), English and German.
# None begins "The" (the editor, 2026-12-05: "A transfer of ...", not "The transfer ...").
RELATION = {
    'answers':    (('This document answers it.', 'Dieses Dokument beantwortet es.'),
                   ('It answers this document.', 'Es beantwortet dieses Dokument.')),
    'transmits':  (('It was sent with this document.', 'Es wurde mit diesem Dokument übersandt.'),
                   ('This document was sent with it.', 'Dieses Dokument wurde mit ihm übersandt.')),
    'copies':     (('This document is a copy of it.', 'Dieses Dokument ist eine Abschrift davon.'),
                   ('A copy of this document.', 'Eine Abschrift dieses Dokuments.')),
    'confirms':   (('This document confirms it.', 'Dieses Dokument bestätigt es.'),
                   ('It confirms this document.', 'Es bestätigt dieses Dokument.')),
    'certifies':  (('This document certifies it.', 'Dieses Dokument beglaubigt es.'),
                   ('It certifies this document.', 'Es beglaubigt dieses Dokument.')),
    'refuses':    (('This document refuses it consent.', 'Dieses Dokument verweigert ihm die Genehmigung.'),
                   ('It refuses this document consent.', 'Es verweigert diesem Dokument die Genehmigung.')),
    'supersedes': (('This document replaces it.', 'Dieses Dokument ersetzt es.'),
                   ('It replaces this document.', 'Es ersetzt dieses Dokument.')),
    'supplements': (('This document adds appurtenances to its grant.', 'Dieses Dokument ergänzt seine Verleihung um Zubehör.'),
                    ('It adds appurtenances to the grant in this document.', 'Es ergänzt die Verleihung in diesem Dokument um Zubehör.')),
    'registers':  (('This document enters in the mortgage register the title or debt that it creates.', 'Dieses Dokument trägt den Titel oder die Schuld, die es begründet, ins Hypothekenbuch ein.'),
                   ('It enters the title or debt of this document in the mortgage register.',
                    'Es trägt den Titel oder die Schuld aus diesem Dokument ins Hypothekenbuch ein.')),
    'entered_in': (('This document is entered in it.', 'Dieses Dokument ist darin eingetragen.'),
                   ('It is entered in this document.', 'Es ist in diesem Dokument eingetragen.')),
}
DUPLICATE = ('A second copy of this document, kept in the same holding.',
             'Ein zweites Stück dieses Dokuments im selben Bestand.')
SIBLING = ('It is kept under the same archival number, %s.', 'Es liegt unter derselben archivalischen Nummer, %s.')
EVENT = ('An event of the timeline, "%s", rests on this document.',
         'Ein Ereignis der Zeitleiste, „%s“, beruht auf diesem Dokument.')


from connections_site import doc_date   # it also sets stdout to UTF-8


def load(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return yaml.safe_load(f)


def main():
    with open(os.path.join(ROOT, 'dataset', 'letters.json'), encoding='utf-8') as f:
        letters = json.load(f)
    by_uid = {r['uid']: r for r in letters}
    by_link = {r['permalink']: r['uid'] for r in letters}
    strings = load('site', '_data', 'i18n.yml')
    out, errors, old = {}, [], []

    def add(uid, kind, links, text):
        out.setdefault(uid, []).append({'kind': kind, 'links': links,
                                        'en': ' '.join(text[0].split()), 'de': ' '.join(text[1].split())})

    def doc_link(r):
        # a document of the same holding: its number and date, without the reference
        en, de = (strings[lg]['related_in_series'] % r['letter_id'] + f' ({doc_date(r, lg)})' for lg in ('en', 'de'))
        return [{'url': r['permalink'], 'en': en, 'de': de}]

    # ---- the same holding
    seen = {}

    def add_doc(uid, other, text):
        # one entry for each pair on a page: a duplicate that is also another
        # part of one number, or two relations between the same documents
        if other['uid'] in seen.setdefault(uid, set()):
            return
        seen[uid].add(other['uid'])
        add(uid, 'holding', doc_link(other), text)

    special = load('reference', 'related_sentences.yml') or {}
    for r in letters:
        for rel in r['relations'] or []:
            t = by_uid.get(f"{r['unit']}-{rel['target']}")
            if not t:
                continue
            if rel['kind'] not in RELATION:
                errors.append(f"{r['uid']}: no sentence for a relation '{rel['kind']}'")
                continue
            own, back = RELATION[rel['kind']]
            mine = special.pop(f"{r['uid']} {t['uid']}", {})
            add_doc(r['uid'], t, (mine.get('en') or own[0], mine.get('de') or own[1]))
            add_doc(t['uid'], r, (mine.get('back_en') or back[0], mine.get('back_de') or back[1]))
    for k in special:
        errors.append(f'related_sentences.yml: no relation {k}')
    for r in letters:
        t = by_uid.get(f"{r['unit']}-{r['duplicate_of']}") if r['duplicate_of'] else None
        if t:
            add_doc(r['uid'], t, DUPLICATE)
            add_doc(t['uid'], r, DUPLICATE)
    groups = {}
    for r in letters:
        if r['parent_letter']:
            groups.setdefault((r['unit'], r['parent_letter']), []).append(r)
    for (unit, num), parts in groups.items():
        parent = by_uid.get(f'{unit}-{num}')
        for r in parts:
            if parent:
                add_doc(r['uid'], parent, (SIBLING[0] % num, SIBLING[1] % num))
                add_doc(parent['uid'], r, (SIBLING[0] % num, SIBLING[1] % num))
            for s in parts:
                if s is not r:
                    add_doc(r['uid'], s, (SIBLING[0] % num, SIBLING[1] % num))

    # ---- other holdings
    parts = {cn['id']: {d['uid']: d for d in cn['documents']} for cn in load('reference', 'connections.yml')}
    for uid, conns in load('site', '_data', 'connections.yml').items():
        for cn in conns:
            for o in cn['others']:
                d = parts[cn['id']][o['uid']]
                text = (d.get('on_page') or {}).get(uid) or d.get('link')
                if not text:
                    old.append(f"connection {cn['id']}: {o['uid']} on {uid}")
                    text = {'en': d.get('en'), 'de': d.get('de')}
                if not (text.get('en') and text.get('de')):
                    errors.append(f"connections.yml {cn['id']}: {o['uid']} has no sentence")
                    continue
                t = by_uid[o['uid']]
                if o['uid'] in seen.get(uid, ()):     # a relation inside the holding says it already
                    continue
                add(uid, 'documents', doc_link(t) if t['unit'] == by_uid[uid]['unit'] else
                    [{'url': o['permalink'], 'en': o['label_en'], 'de': o['label_de']}],
                    (text['en'], text['de']))

    # ---- the literature
    links = {ln['id']: ln for ln in load('literature', 'links.yml')}
    for uid, lns in load('site', '_data', 'literature_links.yml').items():
        for ln in lns:
            beside = links[ln['id']].get('beside') or []
            for w in ln['works']:
                mine = [b for b in beside if b['work'] == w['work'] and uid in (b.get('documents') or [])]
                mine = mine or [b for b in beside if b['work'] == w['work'] and not b.get('documents')]
                if not mine:
                    old.append(f"literature {ln['id']}: {w['work']} on {uid}")
                    mine = [ln]
                ls = [{'url': f"/literature/{w['work']}/#p-{p['key']}",
                       'url_de': f"/de/literatur/{w['work']}/#p-{p['key']}",
                       'en': (f"{w['cite']}, " if i == 0 else '') + p['en'],
                       'de': (f"{w['cite']}, " if i == 0 else '') + p['de']}
                      for i, p in enumerate(w['pages'])]
                add(uid, 'literature', ls, (mine[0]['en'], mine[0]['de']))

    # ---- the timeline
    ids = set()
    for ev in load('site', '_data', 'timeline.yml'):
        if ev.get('id') in ids:
            errors.append(f"timeline.yml: the id {ev['id']} is used twice")
        ids.add(ev.get('id'))
        uids = [by_link[u] for u in (s.get('url', '') for s in ev.get('sources') or []) if u in by_link]
        if uids and not ev.get('id'):
            errors.append(f"timeline.yml: the event '{ev['title']}' names a document and has no id")
            continue
        for uid in dict.fromkeys(uids):
            add(uid, 'timeline',
                [{'url': f"/timeline/#{ev['id']}", 'url_de': f"/de/zeitleiste/#{ev['id']}",
                  'en': f"{strings['en']['timeline_h1']}, {ev.get('when') or ev['date']}",
                  'de': f"{strings['de']['timeline_h1']}, {ev.get('when_de') or ev.get('when') or ev['date']}"}],
                (EVENT[0] % ev['title'], EVENT[1] % (ev.get('title_de') or ev['title'])))

    if errors:
        sys.exit('related_site.py:\n  ' + '\n  '.join(errors))
    if '--missing' in sys.argv:
        print('\n'.join(old))
        print(f'{len(old)} links still have the old sentence')
        return
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by pipeline/build/related_site.py: the "Related documents"\n'
                '# list of each document, keyed by document.\n')
        yaml.safe_dump(out, f, allow_unicode=True, sort_keys=True, width=1000)
    print(f'{sum(len(v) for v in out.values())} related entries on {len(out)} documents'
          + (f'; {len(old)} still with the old sentence (--missing lists them)' if old else ''))


if __name__ == '__main__':
    main()
