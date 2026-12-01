# -*- coding: utf-8 -*-
"""
Who and which places the place sources name, for questions and for the site.

Reads  : places/<place>/<source>/original.md (the sources shown on a
         place's page), the edition's authorities through
         pipeline/build/entities.py (reference/people.yml, name_seeds.json,
         places.yml), and places/index.yml, the rulings
Writes : dataset/places/mentions.json   every hit that was ruled right
         site/_data/places_mentions.yml for the "On the place pages" list
                                        of a person (/people/) or an estate
                                        (/places/)
         review/places/mentions.md      (--sheet) every hit in context,
                                        grouped by name and spelling

It is the newspapers' index (pipeline/newspapers/newspapers_index.py) run
over the sources of the places section instead of the press items, the
editor's ruling of 2026-12-01 ("Run the people and places index" over the
places section, to-do t052), with the differences that follow from a place
having more than one source:

- a source is identified by its place AND its own slug (a place's page can
  carry several sources, each its own witness), so a mention links the
  place's page with the anchor #s-<source slug> rather than the page alone;
- **the uid alias is the source's slug with "-1"**, as the newspapers' is
  the item's slug with "-1": the authority's `only_in` filters were built
  for the corpus, and the alias keeps them working when a pattern pinned to
  a document's uid runs over a source that left the corpus.

No hit goes live unread: each pair of a name and a spelling is ruled in
places/index.yml as the newspapers' are (yes, no with the reason, or a
default with exceptions); `--check` fails on a pair with no ruling, so a new
source cannot bring unread hits to the site. Only the originals are
searched, and only the sources shown on the site (`visible: true`).

Usage: python pipeline/places/places_index.py [--sheet] [--check]
"""
import io, os, re, sys, json, argparse, collections
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'build'))
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'literature'))
sys.path.insert(0, ROOT)
import entities                     # noqa: E402
import literature_index             # noqa: E402  (the ruling mechanics)

sys.stdout.reconfigure(encoding='utf-8')

PLACES = os.path.join(ROOT, 'places')
OUT = os.path.join(ROOT, 'dataset', 'places')
RULINGS = os.path.join(ROOT, 'places', 'index.yml')
SHEET = os.path.join(ROOT, 'review', 'places', 'mentions.md')


def sources():
    """Every source shown on a place's page, as newspapers_index.items reads
    an item: (place slug, the source's yaml)."""
    out = []
    for place in sorted(os.listdir(PLACES)):
        pd = os.path.join(PLACES, place)
        if not os.path.isdir(pd):
            continue
        for src in sorted(os.listdir(pd)):
            sy = os.path.join(pd, src, 'source.yml')
            if not os.path.isfile(sy):
                continue
            with open(sy, encoding='utf-8') as f:
                s = yaml.safe_load(f)
            if not s.get('visible', True):
                continue
            out.append((place, s))
    return out


def hits(patterns=None):
    """Every hit in the originals of the visible sources, in order."""
    authority = {'person': entities.load_people(), 'place': entities.place_authority()}
    extra = literature_index.extra_patterns(authority, patterns)
    edition_rx = collections.defaultdict(list)
    for kind, auth in authority.items():
        for slug, _, rx in auth:
            edition_rx[(kind, slug)].append(rx)
    out = []
    for place, s in sources():
        slug = s['slug']
        path = os.path.join(PLACES, place, slug, 'original.md')
        text = '\n'.join(l for l in io.open(path, encoding='utf-8').read().split('\n')
                         if not l.startswith('#')).strip('\n')
        lines = text.split('\n')
        # the uid alias: see the module docstring
        rec = {'uid': f'{slug}-1',
               'pages': [{'diplomatic': text, 'page': '1', 'line_start': 1}]}
        for kind, auth in authority.items():
            found = entities._mentions(rec, auth, kind)
            # a source-only form the edition's own pattern already takes is
            # dropped, but only where that pattern may match in this source:
            # an entry pinned to other documents (only_in) never matched here
            # (as literature_index.hits and newspapers_index.hits)
            found += [m for m in entities._mentions(rec, extra.get(kind, []), kind)
                      if not any(getattr(rx, 'rx', rx).fullmatch(m['surface'])
                                 and literature_index._applies_or_true(rx, rec['uid'])
                                 for rx in edition_rx[(kind, m['entity'])])]
            for m in sorted(found, key=lambda m: m['line']):
                out.append({'kind': kind, 'entity': m['entity'], 'display': m['display'],
                            'surface': m['surface'], 'place': place, 'source': slug,
                            'work': place, 'cite': s['cite'],
                            'passage': 'source', 'line': m['line'],
                            'context': lines[m['line'] - 1].strip()})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sheet', action='store_true', help='write review/places/mentions.md')
    ap.add_argument('--check', action='store_true', help='fail if a hit has no ruling')
    args = ap.parse_args()

    data = {}
    if os.path.isfile(RULINGS):
        with open(RULINGS, encoding='utf-8') as f:
            data = yaml.safe_load(f) or {}
    rulings = {'person': data.get('people') or {}, 'place': data.get('places') or {}}

    found = hits(data.get('patterns'))
    kept, unruled = [], collections.Counter()
    for h in found:
        where = f"{h['place']}/{h['source']}"
        r = literature_index.ruling_of(
            (rulings[h['kind']].get(h['entity']) or {}).get(h['surface']), where)
        if r is None:
            unruled[(h['kind'], h['entity'], h['surface'])] += 1
        elif r:
            kept.append(h)

    # an exception naming a place/source where the spelling is not found is
    # a slip
    where_of = collections.defaultdict(set)
    for h in found:
        where_of[(h['kind'], h['entity'], h['surface'])].add(f"{h['place']}/{h['source']}")
    stale = [(kind, ent, surf, k)
             for kind, per in rulings.items() for ent, surfs in per.items()
             for surf, rule in (surfs or {}).items() if isinstance(rule, dict)
             for k in (rule.get('except') or {}) if k not in where_of[(kind, ent, surf)]]
    stale_pairs = [(kind, ent, surf)
                   for kind, per in rulings.items() for ent, surfs in per.items()
                   for surf in (surfs or {}) if not where_of[(kind, ent, surf)]]

    if args.sheet:
        groups = collections.defaultdict(list)
        for h in found:
            groups[(h['kind'], h['entity'], h['surface'])].append(h)
        os.makedirs(os.path.dirname(SHEET), exist_ok=True)
        with open(SHEET, 'w', encoding='utf-8', newline='\n') as f:
            f.write("# Hits of the edition's index in the place sources\n\n"
                    'Made by pipeline/places/places_index.py --sheet. Rule each '
                    'pair in places/index.yml.\n')
            for (kind, ent, surf), hs in sorted(groups.items()):
                r = (rulings[kind].get(ent) or {}).get(surf)
                f.write(f'\n## {kind} `{ent}` "{surf}" ({len(hs)}; ruling: '
                        f'{"none" if r is None else json.dumps(r, ensure_ascii=False)})\n\n')
                for h in hs:
                    f.write(f"- {h['place']}/{h['source']} line {h['line']}: "
                            f"{literature_index.context(h)}\n")
        print(f'wrote {os.path.relpath(SHEET, ROOT)}: {len(groups)} pairs, {len(found)} hits')

    # corpus: every hit that stands, for questions
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'mentions.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(kept, f, ensure_ascii=False, indent=1)
        f.write('\n')

    # site: for each person and estate, the place sources that name them.
    # Places that are not estates have no list on the site (they stay in
    # mentions.json).
    with open(os.path.join(ROOT, 'site', '_data', 'estates.yml'), encoding='utf-8') as f:
        estates = {e['slug'] for e in yaml.safe_load(f)}
    site = {'person': {}, 'place': {}}
    for h in kept:
        if h['kind'] == 'place' and h['entity'] not in estates:
            continue
        lst = site[h['kind']].setdefault(h['entity'], [])
        if not any(x['place'] == h['place'] and x['source'] == h['source'] for x in lst):
            lst.append({'place': h['place'], 'source': h['source'], 'cite': h['cite']})
    out = {kind: dict(sorted(per.items())) for kind, per in site.items()}
    with open(os.path.join(ROOT, 'site', '_data', 'places_mentions.yml'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write('# Generated by pipeline/places/places_index.py from the rulings in\n'
                '# places/index.yml. Do not edit by hand.\n')
        yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=1000)

    links = sum(len(ws) for per in out.values() for ws in per.values())
    print(f'{len(found)} hits in {len(sources())} sources; {len(kept)} stand '
          f'({links} links from a person or place to a place page); '
          f'{sum(unruled.values())} hits in {len(unruled)} pairs not yet ruled')
    for kind, ent, surf, k in stale:
        print(f'  exception for a place/source without the hit: {kind} {ent} "{surf}" {k}')
    for kind, ent, surf in stale_pairs:
        print(f'  ruling for a spelling not found: {kind} {ent} "{surf}"')
    if (unruled or stale) and args.check:
        for (kind, ent, surf), n in sorted(unruled.items()):
            print(f'  no ruling: {kind} {ent} "{surf}" ({n})')
        sys.exit(1)


if __name__ == '__main__':
    main()
