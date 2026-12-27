# -*- coding: utf-8 -*-
"""
The photographs on the website: the list of units, one page per unit and one
per photograph (docs/PHOTOGRAPHS_PLAN.md).

Reads  : photographs/<slug>/collection.yml, photos.yml, sizes.json,
         site/_data/rights.yml (the archives' names),
         site/_data/i18n.yml (the labels)
Writes : site/_data/photographs.yml          everything the layouts need
         site/_photographs/*.md              /photographs/<slug>/[<id>/]
         site/_photographs_de/*.md           /de/fotografien/<slug>/[<id>/]

A photograph is not a document: nothing here enters the document counts, the
document lists or the timeline. The pictures themselves are in another
repository (triebenfeld-photos); the layouts put site.photos_base before the
paths written here. Neither the folder the originals came from (raw_dir) nor
their file names are written to the site. Every field but a photograph's id
may be missing.

Everything under site/_photographs* is generated output.

Usage: python pipeline/photographs/photographs_site.py
"""
import io, os, re, sys, json
import yaml

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'photographs')
SITE = os.path.join(ROOT, 'site')
BASES = {'en': ('_photographs', '/photographs/', '/de/fotografien/'),
         'de': ('_photographs_de', '/de/fotografien/', '/photographs/')}
THUMB = 480     # the long side of <id>-480.jpg

# What of each file goes on the site; anything not named here stays out.
UNIT_FIELDS = ('ref', 'repository', 'fonds', 'archive_title', 'title_en', 'title_de',
               'account_en', 'account_de', 'brief_en', 'brief_de',
               'date_en', 'date_de', 'year', 'kind', 'full_set', 'catalogue')
PHOTO_FIELDS = ('title_en', 'title_de', 'description_en', 'description_de',
                'back', 'back_lang', 'back_en', 'back_de', 'stamp', 'photographer',
                'same_en', 'same_de', 'see')
PLACE_FIELDS = ('en', 'de', 'slug')
INSCRIPTION_FIELDS = ('label_en', 'label_de', 'lang', 'text', 'en', 'de')


def pick(d, fields):
    """The named fields that have something in them, text without the blank
    lines at its end. (Liquid counts an empty string as true, so an empty
    field is left out altogether.)"""
    out = {}
    for k in fields:
        v = (d or {}).get(k)
        if isinstance(v, str):
            v = v.strip('\n').rstrip()
        if v not in (None, ''):
            out[k] = v
    return out


def load(path, default):
    if not os.path.isfile(path):
        return default
    with open(path, encoding='utf-8') as f:
        data = json.load(f) if path.endswith('.json') else yaml.safe_load(f)
    return data or default


def picture(slug, pid, sizes):
    """One picture's addresses (under photos_base) and dimensions."""
    out = {'id': pid, 'src': f'/{slug}/{pid}.jpg', 'small': f'/{slug}/{pid}-480.jpg'}
    size = sizes.get(pid)
    if size:
        w, h = size
        k = min(1.0, THUMB / max(w, h))
        out |= {'w': w, 'h': h, 'ratio': round(w / h, 4),
                'small_w': max(1, round(w * k)), 'small_h': max(1, round(h * k))}
    return out


def short_name(name):
    """"State Archive in Poznań (Archiwum ...)" without the bracket."""
    return re.sub(r'\s*\([^()]*\)\s*$', '', name or '')


def yaml_str(v):
    return json.dumps(v, ensure_ascii=False)


def page(lang, name, layout, title, tail, fields):
    folder, base, other = BASES[lang]
    fm = ['---', f'layout: {layout}', f'title: {yaml_str(title)}', f'lang: {lang}',
          f'permalink: {yaml_str(base + tail)}', f'alt_url: {yaml_str(other + tail)}']
    fm += [f'{k}: {yaml_str(v)}' for k, v in fields.items()]
    fm += ['---', '']
    with open(os.path.join(SITE, folder, name + '.md'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(fm))


def main():
    strings = load(os.path.join(SITE, '_data', 'i18n.yml'), {})
    rights = load(os.path.join(SITE, '_data', 'rights.yml'), {})
    archives = {a['slug']: a for a in rights.get('archives', [])}

    units, linked = [], {}
    for slug in sorted(os.listdir(SRC)) if os.path.isdir(SRC) else []:
        d = os.path.join(SRC, slug)
        if not os.path.isfile(os.path.join(d, 'collection.yml')):
            continue
        col = load(os.path.join(d, 'collection.yml'), {})
        entries = load(os.path.join(d, 'photos.yml'), [])
        sizes = load(os.path.join(d, 'sizes.json'), {})

        unit = {'slug': slug} | pick(col, UNIT_FIELDS)
        a = archives.get(col.get('repository'), {})
        for lang in BASES:
            unit['archive_' + lang] = short_name(a.get('name_' + lang))
        photos = []
        for e in entries:
            pid = str(e['id'])
            p = picture(slug, pid, sizes) | pick(e, PHOTO_FIELDS)
            if 'see' in p:
                p['see'] = str(p['see'])
            place = pick(e.get('place'), PLACE_FIELDS)
            if place:
                p['place'] = place
            ins = [pick(i, INSCRIPTION_FIELDS) for i in e.get('inscriptions') or []]
            if any(ins):
                p['inscriptions'] = [i for i in ins if i]
            det = e.get('detail')
            if det:
                p['detail'] = (picture(slug, str(det['id']), sizes)
                               | pick(det, ('caption_en', 'caption_de')))
            p['_complements'] = linked[(slug, pid)] = e.get('complements') or []
            photos.append(p)
        # previous and next, in the order of the file
        for i, p in enumerate(photos):
            if i:
                p['prev'] = photos[i - 1]['id']
            if i + 1 < len(photos):
                p['next'] = photos[i + 1]['id']
        unit['count'] = len(photos)
        cover = str(col.get('cover') or '')
        chosen = next((p for p in photos if p['id'] == cover), photos[0] if photos else None)
        if chosen:
            unit['cover'] = chosen['small']
        unit['photos'] = photos
        units.append(unit)
    # the complements: another picture of the same thing, in this unit or another
    # (photos.yml, complements: [{unit, id, en, de}]; no unit = this one)
    by = {(u['slug'], p['id']): (u, p) for u in units for p in u['photos']}
    for (slug, pid), (u, p) in by.items():
        for c in p.pop('_complements', []):
            key = (c.get('unit', slug), str(c['id']))
            if key not in by:
                sys.exit(f'{slug} {pid}: no picture {key[1]} in {key[0]}')
            v, q = by[key]
            if not any(d.get('unit', key[0]) == slug and str(d['id']) == pid for d in linked[key]):
                sys.exit(f'{key[0]} {key[1]}: no link back to {slug} {pid}')
            p.setdefault('complements', []).append(
                {'unit': key[0], 'id': key[1], 'small': q['small'], 'w': q.get('small_w'), 'h': q.get('small_h')}
                | pick(c, ('en', 'de')))
    units.sort(key=lambda u: (str(u.get('year', '')), u.get('ref', u['slug'])))

    for folder, _, _ in BASES.values():
        out_dir = os.path.join(SITE, folder)
        os.makedirs(out_dir, exist_ok=True)
        for fn in os.listdir(out_dir):
            os.remove(os.path.join(out_dir, fn))

    for unit in units:
        slug = unit['slug']
        for lang in BASES:
            t = strings[lang]
            page(lang, slug, 'photo-collection',
                 unit.get('title_' + lang) or unit.get('ref', slug),
                 f'{slug}/', {'unit': slug})
            for p in unit['photos']:
                title = p.get('title_' + lang) or t['ph_untitled'].replace('%s', p['id'])
                page(lang, f'{slug}-{p["id"]}', 'photograph', title,
                     f'{slug}/{p["id"]}/', {'unit': slug, 'photo': p['id']})

    with open(os.path.join(SITE, '_data', 'photographs.yml'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write('# Generated by pipeline/photographs/photographs_site.py from\n'
                '# photographs/<slug>/collection.yml, photos.yml and sizes.json.\n')
        yaml.safe_dump(units, f, allow_unicode=True, sort_keys=False, width=1000)
    print(f'wrote {sum(u["count"] for u in units)} photographs of {len(units)} units '
          'to site/_photographs/ and site/_photographs_de/')


if __name__ == '__main__':
    main()
