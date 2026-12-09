"""The map labels whose type differs from their place's kind in the gazetteer,
and the gazetteer's kinds that look wrong or are missing
(docs/EDITOR_NOTES_2026-12-05_PLAN.md, section 6: "a report shows every label
whose type differs from its place's kind, for the editor to rule on, not to be
changed silently").

    python pipeline/maps/label_kinds_report.py

Writes review/maps/label_kinds.html (served with the labelling pages) and
prints the counts. Changes nothing.
"""
import glob
import html
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))

# As in label_page.py and import_labels.py.
KIND2SHOWS = {'village': 'village', 'town': 'town', 'city': 'town', 'hamlet': 'hamlet', 'settlement': 'hamlet',
              'isolated-dwellings': 'hamlet', 'oleder-settlement': 'oleder-settlement', 'folwark': 'folwark',
              'tavern': 'tavern', 'water-mill': 'mill', 'windmill': 'mill', 'windmills': 'mill', 'forest': 'forest',
              'forest-precinct': 'forest', 'river': 'water', 'stream': 'water', 'field': 'field', 'hill': 'field',
              'mound': 'field', 'mounds': 'field'}
LEGACY_SHOWS = {'water-mill': 'mill', 'windmill': 'mill', 'hill': 'field', 'city': 'town',
                'road': 'other', 'church': 'other', 'cemetery': 'other'}


def load(p):
    with open(p, encoding='utf-8') as f:
        return yaml.safe_load(f)


def kinds_of(g):
    """All the kinds a place has had: `kind` and the optional `kinds:` list
    (each {kind, from, until, note}), for a place that changed over time."""
    ks = [g.get('kind')] + [(k or {}).get('kind') for k in g.get('kinds') or []]
    return [k for i, k in enumerate(ks) if k and k not in ks[:i]]


def main():
    gaz, by_register = {}, {}
    for p in sorted(glob.glob(str(ROOT / 'reference/gazetteer/*.yml'))):
        g = load(p) or {}
        slug = Path(p).stem
        gaz[slug] = g
        if g.get('register'):
            by_register[g['register']] = slug
    rows = []
    for p in sorted(glob.glob(str(ROOT / 'maps/*/labels.yml'))):
        key = Path(p).parent.name
        d = load(p) or {}
        labels = d.get('labels', d) if isinstance(d, dict) else d
        for lb in labels or []:
            if (lb.get('role') or 'place') != 'place' or not lb.get('place'):
                continue
            slug = lb['place'] if lb['place'] in gaz else by_register.get(lb['place'], lb['place'])
            g = gaz.get(slug)
            if not g:
                continue
            ks = kinds_of(g)
            kind = ' / '.join(ks) if ks else g.get('kind')
            shows = LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows'))
            expects = [KIND2SHOWS.get(k) for k in ks]
            if shows not in expects:
                rows.append((key, lb.get('id'), g.get('heading') or slug, slug, lb.get('form') or '', shows, kind,
                             ' / '.join(x for x in expects if x) or None))
    odd = []
    for slug, g in gaz.items():
        kind = g.get('kind')
        if kind in (None, 'unknown'):
            odd.append((slug, g.get('heading') or slug, kind, 'no kind given'))
        elif kind == 'village' and len(kinds_of(g)) == 1 and any(w in (g.get('heading') or '') + ' ' + slug for w in ('Olędr', 'Holendr', 'Hauland', 'oledry', 'holendry')):
            odd.append((slug, g.get('heading') or slug, kind, 'the name says an Olęder settlement'))
        elif kind in ('mounds', 'windmills'):
            odd.append((slug, g.get('heading') or slug, kind, 'plural beside the singular kind'))
    out = ROOT / 'review/maps/label_kinds.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    pairs = Counter((r[5], r[6]) for r in rows)
    e = html.escape
    h = ['<!DOCTYPE html><meta charset="utf-8"><title>Label types against the gazetteer</title>',
         '<style>body{font:15px/1.45 system-ui,sans-serif;max-width:70rem;margin:2rem auto;padding:0 1rem}'
         'table{border-collapse:collapse;width:100%;margin:1rem 0 2rem}td,th{border-bottom:1px solid #ddd;padding:.3rem .5rem;text-align:left}'
         'th{background:#f4f1ea}code{font-size:.9em}</style>',
         '<h1>Map labels whose type differs from the gazetteer</h1>',
         '<p>Nothing has been changed. For each pair below, say which is right: the label\'s type, or the place\'s kind in '
         'the gazetteer. The labelling page fills in the type from the gazetteer\'s kind when a place is chosen; '
         'hamlets, settlements and isolated dwellings now show as <b>hamlet</b>, mills of both kinds as <b>mill</b>, '
         'and hills and mounds as <b>field or hill</b>.</p>',
         f'<h2>By pair ({len(rows)} labels)</h2><table><tr><th>Label type</th><th>Gazetteer kind</th><th>Labels</th></tr>']
    for (s, k), n in pairs.most_common():
        h.append(f'<tr><td>{e(str(s))}</td><td>{e(str(k))}</td><td>{n}</td></tr>')
    h.append('</table><h2>Every label</h2><table><tr><th>Map</th><th>Label</th><th>Place</th><th>Form on the map</th>'
             '<th>Label type</th><th>Gazetteer kind</th><th>Would be</th></tr>')
    for key, lid, head, slug, form, shows, kind, expect in sorted(rows, key=lambda r: (r[5] or '', r[6] or '', r[2])):
        h.append(f'<tr><td>{e(key)}</td><td><code>{e(str(lid))}</code></td><td>{e(head)}</td><td>{e(form)}</td>'
                 f'<td>{e(str(shows))}</td><td>{e(str(kind))}</td><td>{e(str(expect or "(no type)"))}</td></tr>')
    h.append(f'</table><h2>Gazetteer kinds to look at ({len(odd)})</h2><table><tr><th>Place</th><th>Kind now</th><th>Why</th></tr>')
    for slug, head, kind, why in sorted(odd, key=lambda r: r[1]):
        h.append(f'<tr><td>{e(head)} <code>{e(slug)}</code></td><td>{e(str(kind))}</td><td>{e(why)}</td></tr>')
    h.append('</table>')
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(h) + '\n')
    print(f'{len(rows)} labels differ; {len(odd)} gazetteer kinds to look at -> {out.relative_to(ROOT)}')
    for (s, k), n in pairs.most_common():
        print(f'  label {s!s:18} gazetteer {k!s:20} {n}')
    for r in sorted(odd, key=lambda r: r[1]):
        print('  kind:', r)


if __name__ == '__main__':
    main()
