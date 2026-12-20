# -*- coding: utf-8 -*-
"""
The maps that are in the edition get their pages on the website
(docs/MAPS_SITE_PLAN.md, the site half of docs/MAPS_PLAN.md section 7).

Reads  : reference/maps.yml                 the register of maps
         maps/<key>/labels.yml              the editor's marks on the map
         maps/<key>/positions.yml           the fit's ground position of each mark
         maps/<key>/legend.yml              the map's own legend, where it has one
         reference/gazetteer/*.yml          the places and their map appearances
Writes : site/_data/maps.yml                per in-project map: its page's data
         site/_data/maps_list.yml           the Maps page's cards
         site/_data/place_maps.yml          per place: the maps that show it
         site/_maps/<key>.md                /maps/<key>/
         site/_maps_de/<key>.md             /de/karten/<key>/

Only a map with in_project: true gets a page and a card: the editor chooses
which maps come in, one at a time (docs/MAPS_PLAN.md), and a map the
gazetteer cites and the edition does not hold stays a citation - it appears
on a place's page as its short form only, and on the missing list
(docs/MISSING_SOURCES.md). A map brought in by docs/ADDING_A_MAP.md turns
its in_project to true and this script gives it its page.

Every mark is in the pixels of the original image (docs/MAPS_PLAN.md,
section 2); the data carries it adjusted for the map's crop, which is what
the tiles show, so the viewer places it right whatever the crop.

The appearances of a place come from the gazetteer's `maps:` lists, which
pipeline/maps/import_labels.py fills; an appearance with absent: true is a
record of a check (the place judged not to be on the map), not an
appearance, and is shown nowhere.

Run as a step of pipeline/regenerate.py, after the place pages (the place pages'
layout reads place_maps.yml, which this writes).

Usage: python pipeline/maps/map_pages.py [--quiet]
"""
import io, os, json, re, sys
import yaml

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from common import (expand_abbr, GAZETTEER_DIR, maps_repo, tile_base, MAPS_YML, ROOT, die,
                    read_yaml)  # noqa: E402

SITE = os.path.join(ROOT, 'site')
MAPS_DIR = os.path.join(ROOT, 'maps')

# The label's `shows` values (docs/MAPS_PLAN.md, section 4), for the page in
# both languages. The editor's list, with the simple kinds the marking uses.
FEATURE_ORDER = ['manor', 'folwark', 'cemetery', 'jewish-cemetery', 'tavern', 'brickworks', 'distillery']
SHOWS_EN = {
    'village': 'Village', 'colony': 'Colony', 'apiary': 'Apiary', 'brickworks': 'Brickworks', 'school': 'School', 'distillery': 'Distillery', 'foresters-house': "Forester's house", 'hunters-lodge': "Hunter's lodge", 'settlement': 'Settlement (osada)', 'town': 'Town', 'hamlet': 'Hamlet', 'city': 'City', 'oleder-settlement': 'Olęder settlement',
    'folwark': 'Folwark', 'folwark-or-manor': 'Folwark or manor', 'manor': 'Manor house',
    'tavern': 'Tavern', 'water-mill': 'Water mill', 'windmill': 'Windmill',
    'mill': 'Mill', 'forest': 'Forest', 'hill': 'Hill or mound', 'field': 'Field',
    'field-or-meadow': 'Field or meadow', 'meadow': 'Meadow', 'water': 'Water',
    'road': 'Road', 'road-or-crossing': 'Road or crossing', 'crossing': 'Crossing',
    'church': 'Church', 'cemetery': 'Cemetery', 'other': 'Other', 'unknown': 'Unknown',
}
SHOWS_DE = {
    'village': 'Dorf', 'colony': 'Kolonie', 'apiary': 'Bienenstand', 'brickworks': 'Ziegelei', 'school': 'Schule', 'distillery': 'Brennerei', 'foresters-house': 'Försterhaus', 'hunters-lodge': 'Jägerhaus', 'settlement': 'Siedlung (Osada)', 'town': 'Stadt', 'hamlet': 'Weiler', 'city': 'Großstadt', 'oleder-settlement': 'Haulandsiedlung',
    'folwark': 'Vorwerk', 'folwark-or-manor': 'Vorwerk oder Herrenhaus',
    'manor': 'Herrenhaus', 'tavern': 'Kretscham', 'water-mill': 'Wassermühle',
    'windmill': 'Windmühle', 'mill': 'Mühle', 'forest': 'Wald', 'hill': 'Hügel', 'field': 'Flur',
    'field-or-meadow': 'Flur oder Wiese', 'meadow': 'Wiese', 'water': 'Gewässer',
    'road': 'Weg', 'road-or-crossing': 'Weg oder Übergang', 'crossing': 'Übergang',
    'church': 'Kirche', 'cemetery': 'Friedhof', 'other': 'Sonstiges', 'unknown': 'Unbekannt',
}

# The glossary entry that explains a kind of feature (the place page links the kind to it).
FEATURE_GLOSS = {
    'manor': 'dwor', 'folwark': 'vorwerk', 'tavern': 'karczma', 'apiary': 'pasieka', 'settlement': 'osada',
    'colony': 'kolonia', 'brickworks': 'ziegelei', 'distillery': 'gorzelnia', 'oleder-settlement': 'haulaender', 'foresters-house': 'gajowka', 'hunters-lodge': 'jagerhaus',
}

# Labels saved under the older, finer types show under the short fixed list
# (docs/EDITOR_NOTES_2026-12-05_PLAN.md, section 6; as in import_labels.py).
LEGACY_SHOWS = {'water-mill': 'mill', 'windmill': 'mill', 'city': 'town',
                'road': 'other', 'church': 'other', 'unsure': 'unknown'}

# The register's `kind` values (the head of reference/maps.yml), for the card.
KIND_EN = {
    'estate': 'Estate plan', 'parish': 'Parish map', 'regional': 'Regional map',
    'topographic': 'Topographic map', 'military': 'Military map',
    'town': 'Town plan', 'sketch': 'Sketch map', 'atlas': 'Atlas',
    'allotment': 'Allotment plan', 'colony-plan': 'Colony plan', 'village-plan': 'Village plan',
    'pasture': 'Pasture plan', 'meadow': 'Meadow plan', 'forest-plan': 'Forest plan',
    'boundary': 'Boundary map', 'survey': 'Survey plan',
}
KIND_DE = {
    'estate': 'Gutsplan', 'parish': 'Pfarrkarte', 'regional': 'Regionalkarte',
    'topographic': 'Topographische Karte', 'military': 'Militärkarte',
    'town': 'Stadtplan', 'sketch': 'Skizze', 'atlas': 'Atlas',
    'allotment': 'Zuteilungsplan', 'colony-plan': 'Kolonieplan', 'village-plan': 'Dorfplan',
    'pasture': 'Weideplan', 'meadow': 'Wiesenplan', 'forest-plan': 'Waldplan',
    'boundary': 'Grenzkarte', 'survey': 'Vermessungsplan',
}



def yaml_str(v):
    return json.dumps(v, ensure_ascii=False)


def write_data(path, header, data, dump=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(header)
        (dump or yaml.safe_dump)(data, f, allow_unicode=True,
                                 default_flow_style=False, sort_keys=False,
                                 width=100)


def label_point(lb, crop):
    """The mark's anchor in the pixels the tiles show: the place's symbol,
    or where the symbol is missing the start of the lettering; moved into
    the crop, which is what the viewer's image is."""
    p = lb.get('point') or (lb.get('trace') or [[None]])[0]
    if not p or p[0] is None:
        return None
    if crop:
        return [p[0] - crop[0], p[1] - crop[1]]
    return list(p)


def main():
    quiet = '--quiet' in sys.argv
    maps = read_yaml(MAPS_YML)['maps']
    in_project = {k: dict(v or {}, key=k) for k, v in maps.items()
                  if v.get('in_project')}
    if not in_project:
        die('no map of reference/maps.yml has in_project: true - nothing to '
            'build (docs/ADDING_A_MAP.md brings one in)')

    # The gazetteer, keyed as the place pages key it (the register's slug
    # where the entry names one): the appearances' labels and the refs sit
    # there, and the place's heading is the name the site shows.
    gaz = {}
    for p in sorted(GAZETTEER_DIR.glob('*.yml')):
        g = read_yaml(p)
        if isinstance(g, dict) and g.get('slug'):
            gaz[g.get('register') or g['slug']] = g
    # A colony the Prince of Hohenlohe-Ingelfingen founded and the Polish
    # authorities later renamed carries its first name in `founded_as`: the
    # map shows that name first and today's in brackets, "Kolonia Adolfsberg
    # (Zalesie)", so that a reader who sees the map's Колонія Адольфсбергъ
    # knows why Zalesie is named beside it (the editor, 2026-11-14).
    def map_heading(s, g):
        h = g.get('heading') or s
        return f"{g['founded_as']} ({h})" if g.get('founded_as') else h
    headings = {s: map_heading(s, g) for s, g in gaz.items()}

    # The label refs: the gazetteer item of each label may carry the
    # documents the appearance belongs to (the inscription of Łukom 1766:
    # the Ląd copy-book's two documents).
    refs_of, doubt_of = {}, {}
    for g in gaz.values():
        for item in (g.get('maps') or []):
            if item.get('label'):
                if str(item.get('note') or '').startswith('uncertain'):
                    doubt_of[item['label']] = (item['note'], item.get('note_de')
                                               or item['note'].replace('uncertain', 'unsicher', 1))
                refs_of[item['label']] = item.get('refs') or []

    # The survey's cemeteries are map places too (the editor, 2026-12-02): a label with
    # `cemetery: <slug>` is named and linked like a place, to the cemetery's page.
    cem_of = {c['slug']: c for c in (read_yaml(os.path.join(ROOT, 'site', '_data', 'cemeteries_list.yml')) or [])}

    out_maps = {}
    for key, m in sorted(in_project.items()):
        where = f'map {key}'
        _lp = os.path.join(MAPS_DIR, key, 'labels.yml')
        labels_y = read_yaml(_lp) if os.path.isfile(_lp) else {'labels': []}    # a plan need not be marked (the editor, 2026-12-19)
        positions_p = os.path.join(MAPS_DIR, key, 'positions.yml')
        pos, rms = {}, None
        if os.path.isfile(positions_p):
            ps = read_yaml(positions_p)
            rms = ps.get('rms_m')
            pos = {p['label']: p for p in (ps.get('positions') or [])}
        crop = m.get('crop') or None
        disp_w = crop[2] if crop else m.get('width')
        disp_h = crop[3] if crop else m.get('height')
        labels = []
        for lb in (labels_y.get('labels') or []):
            lid = lb['id']
            place = lb.get('place')
            if place and place not in gaz:
                die(f'{where}: label {lid} names {place}, which the '
                    'gazetteer does not carry')
            pp = pos.get(lid) or {}
            role = lb.get('role') or 'place'
            labels.append({
                'id': lid,
                'role': role,
                'place': place,
                'place_name': headings.get(place) if place else (cem_of.get(lb.get('cemetery')) or {}).get('title'),
                # a label the editor named with a form the gazetteer does not
                # carry yet (new_place): the modern name it is to have, shown
                # upright with the map's own spelling under it in italics
                # (docs/MAPS_PLAN.md, section 4)
                'name': lb.get('new_place') or None,
                'form': lb.get('form'),
                'shows': LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows')),
                'shows_en': SHOWS_EN.get(LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows')), LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows'))) if role == 'place' else None,
                'shows_de': SHOWS_DE.get(LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows')), LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows'))) if role == 'place' else None,
                'feature': bool(lb.get('feature')),
                'note': lb.get('note'),
                'doubt_en': doubt_of.get(lid, (None, None))[0],
                'doubt_de': doubt_of.get(lid, (None, None))[1],
                'point': label_point(lb, crop),
                'crop': f'/assets/maps/crops/{key}/{lid}.jpg' if role != 'boundary' else None,
                'lat': pp.get('lat'),
                'lon': pp.get('lon'),
                'refs': refs_of.get(lid) or lb.get('refs') or [],
                'sort_name': (headings.get(place) if place else (cem_of.get(lb.get('cemetery')) or {}).get('title')) or lb.get('form'),
                'letter': lb.get('letter'),
                'from': lb.get('from'),
                'to': lb.get('to'),
                'n': lb.get('n'),
                'skipped': bool(lb.get('skipped')),
            })
            if lb.get('cemetery'):    # marks a cemetery of the survey: named and linked like a place
                c = cem_of.get(lb['cemetery'])
                if not c:
                    die(f'{where}: label {lid} names the cemetery {lb["cemetery"]}, which the survey does not list')
                labels[-1].update(cemetery=lb['cemetery'], cemetery_name_de=c.get('title_de'))
        kind = (m.get('kind') or 'unknown').lower()
        out_maps[key] = {
            'slug': key,
            'cited_as': m.get('cited_as') or key,
            'title': m.get('title'),
            'title_en': m.get('title_en'),
            'title_de': m.get('title_de'),
            'maker': m.get('maker'),
            'scale': m.get('scale'),
            'year': m.get('year'),
            'kind': kind,
            'kind_en': KIND_EN.get(kind, kind),
            'kind_de': KIND_DE.get(kind, kind),
            # a map shows an area with many place names and stands on the Maps page; a plan shows one
            # village, estate, field or boundary and stands on the page of the place it shows and in the
            # plans index; a plan with on_maps_page: true stands on the Maps page too (the editor, 2026-12-19)
            'collection': m.get('collection') or 'map',
            'on_maps_page': (m.get('collection') or 'map') == 'map' or bool(m.get('on_maps_page')),
            'subject': list(m.get('subject') or []),
            'subject_places': [{'slug': s, 'name': headings.get(s) or s} for s in (m.get('subject') or [])],
            'holder': m.get('holder'),
            'reference': m.get('reference'),
            'url': m.get('url'),
            'tiles': m.get('tiles'),
            # the overlay on OpenStreetMap needs the map's annotation in the
            # tiles repository; a map with too few marks for a fit (Blaeu
            # 1665, Zagorowo 1799: two each) has none, and no link
            'warp': (f'{tile_base(key)}/warp.html?map={key}'
                     if os.path.isfile(os.path.join(maps_repo(key), key, 'georef.json'))
                     else None),
            # the satellite overlay page (pipeline/maps/sat_overlay.py,
            # beside the map's tiles in the tiles repository), linked from
            # the map's page when it has been built - a map with no farms.yml
            # has none
            'sat_warp': (f'{tile_base(key)}/{key}/sat_overlay.html'
                         if os.path.isfile(os.path.join(maps_repo(key), key,
                                                        'sat_overlay.html'))
                         else None),
            'view_rotation': m.get('view_rotation') or 0,
            'open_turned': bool(m.get('open_turned') and m.get('view_rotation')),
            'width': disp_w,
            'height': disp_h,
            'rms_m': rms,
            'n_labels': len(labels),
            'n_places': len({l['place'] or l.get('cemetery') for l in labels if l['place'] or l.get('cemetery')}),
            'labels': labels,
        }
        legend_p = os.path.join(MAPS_DIR, key, 'legend.yml')
        if os.path.isfile(legend_p):
            legend = read_yaml(legend_p)
            out_maps[key]['legend'] = legend
            # the language the sheet's own text is in (the original panes'
            # lang attribute and the tabs' middle name)
            out_maps[key]['orig_lang'] = legend.get('lang') or 'pl'
        else:
            out_maps[key]['orig_lang'] = 'pl'
        # a plain table of the abbreviations the sheet uses (abbr, en, de)
        abbr_p = os.path.join(MAPS_DIR, key, 'abbreviations.yml')
        if os.path.isfile(abbr_p):
            out_maps[key]['abbreviations'] = read_yaml(abbr_p)
        texts_p = os.path.join(MAPS_DIR, key, 'texts.yml')
        if os.path.isfile(texts_p):
            blocks = read_yaml(texts_p).get('blocks') or []
            # The land-area table's figures in Morgen and hectares as well
            # (the editor, 2026-11-06): a desyatina is 2400 square sazhens
            # and the square sazhen 4.5522 m² (2.1336 m to the sazhen), so
            # the desiatina is about 1.0925 ha; the Morgen are the hectares
            # at the mórg nowopolski (0.5598 ha, the conversion the
            # farmsteads' table carries). The original-language pane keeps
            # the table as written; the translation panes gain the columns.
            for b in blocks:
                if not b.get('land_table'):
                    continue
                for r in (b.get('rows') or []):
                    nm = r.get('sum') or r.get('total') or r
                    des, saz = nm.get('des'), nm.get('saz')
                    if des in (None, ''):
                        continue
                    saz_n = int(saz) if saz else 0
                    ha = (int(des) * 2400 + saz_n) * 4.5522e-4
                    # plain digits: a thousands comma would ride in a
                    # string that reads as a number to one YAML reader
                    # and a string to another (PyYAML writes 1,167
                    # unquoted; Jekyll's Ruby YAML takes it for 1167)
                    nm['ha'] = str(round(ha))
                    m_tot = ha / 0.5598
                    m_whole = int(m_tot)
                    rods = int(round((m_tot - m_whole) * 300))
                    if rods == 300:
                        m_whole, rods = m_whole + 1, 0
                    nm['morgen'] = '{:,} M {} r'.format(m_whole, rods)
            out_maps[key]['texts'] = blocks
        # The farmsteads of the liquidation and the editor's labels on the
        # plan (maps/<key>/farms.yml): the settlers' table rows and one mark
        # per farm the map's page shows as a layer of name labels
        # (docs/MAPS_SITE_PLAN.md, section 5).
        farms_p = os.path.join(MAPS_DIR, key, 'farms.yml')
        if os.path.isfile(farms_p):
            farms = read_yaml(farms_p)
            names = {s['n']: s for s in (farms.get('settlers') or [])}
            marks = []
            for mk in (farms.get('marks') or []):
                s = names.get(mk['n']) or {}
                marks.append({
                    'n': mk['n'],
                    'name': s.get('name'),
                    # the proper spelling (the editor's normalisation of
                    # the Russian transliteration, docs/
                    # NAME_NORMALISATION_PLAN.md): the pill shows it when
                    # it is firm; institution rows carry name_de beside
                    # the Polish for the German page
                    'name_norm': s.get('name_norm'),
                    'norm_conf': s.get('norm_conf'),
                    'name_de': s.get('name_de'),
                    'institution': s.get('institution'),
                    'total': s.get('total'),
                    'x': mk['x'],
                    'y': mk['y'],
                    'note': mk.get('note'),
                })
            marked = {mk['n'] for mk in marks}
            rows = []
            for s in (farms.get('settlers') or []):
                # the 1868 statement's Morgen and rods in hectares, for the
                # table's parenthetical after the morgen figures: the mórg
                # nowopolski, the Królestwo's official morga of 1819 (0.5598
                # ha, 300 square rods - the table's own rods run to 295, so
                # the 300-rod mórg is the unit it writes in). The survey of
                # 1896 measured the holding anew and found it larger; the
                # hectares convert the 1868 figures alone, beside them.
                ha = None
                if s.get('morgen') is not None:
                    ha = round((s['morgen'] + (s.get('rods') or 0) / 300.0)
                               * 0.5598, 1)
                rows.append(dict(s, mark=s['n'] in marked, ha=ha))
            out_maps[key]['farms'] = {
                'source': farms.get('source') or {},
                'marks': marks,
                'rows': rows,
            }
        # The red numbers, the statement's row numbers on each parcel
        # (maps/<key>/reds.yml): shown as a second layer of the map's page,
        # toggleable beside the farmsteads' name labels.
        reds_p = os.path.join(MAPS_DIR, key, 'reds.yml')
        if os.path.isfile(reds_p):
            out_maps[key]['reds'] = read_yaml(reds_p).get('marks') or []
        if not m.get('tiles'):
            die(f'{where}: no `tiles` in reference/maps.yml - the page has '
                'nothing to open')

    # The Maps page's cards, by date (docs/MAPS_SITE_PLAN.md, section 2).
    # The card's picture: the map's whole face, fetched by make_thumbs.py
    # from the tiles' lowest whole-map level; written only when the file is
    # here, so the card shows no image the site does not carry.
    out_list = []
    for m in sorted(out_maps.values(), key=lambda x: (x['year'] or 0, x['slug'])):
        thumb = (f'/assets/thumbs/map-{m["slug"]}.jpg'
                 if os.path.isfile(os.path.join(SITE, 'assets', 'thumbs',
                                                f'map-{m["slug"]}.jpg'))
                 else None)
        out_list.append({
            'slug': m['slug'], 'cited_as': m['cited_as'], 'year': m['year'],
            'kind_en': m['kind_en'], 'kind_de': m['kind_de'],
            'title': m['title'], 'title_en': m['title_en'], 'title_de': m['title_de'],
            'maker': m['maker'], 'holder': m['holder'],
            'reference': m['reference'], 'scale': m.get('scale'), 'n_places': m['n_places'],
            'thumb': thumb,
            'collection': m['collection'], 'on_maps_page': m['on_maps_page'],
            'subject': m['subject'],
        })

    # The plans (collection: plan): on the page of every place they show (the same cards as the Maps page),
    # and in the plans index, grouped by place.
    place_plans, by_place = {}, {}
    for card in out_list:
        if card['collection'] != 'plan':
            continue
        if not card['subject']:
            die(f'plan {card["slug"]}: no `subject` (the gazetteer place it shows) in reference/maps.yml')
        for ps in card['subject']:
            if ps not in gaz:
                die(f'plan {card["slug"]}: the subject {ps!r} is not in the gazetteer')
            place_plans.setdefault(ps, []).append(card)
    for ps, cards in place_plans.items():
        by_place[ps] = {'place': ps, 'name': headings.get(ps) or ps, 'plans': cards}
    plans_by_place = sorted(by_place.values(), key=lambda e: ' '.join((e['name'] or '').lower().split()))

    # The place side (docs/MAPS_SITE_PLAN.md, section 4): per place, the
    # maps that show it, the appearances in date order, absent items
    # dropped. Keyed as the place pages key the place.
    place_maps = {}
    for slug, g in sorted(gaz.items()):
        apps = []
        for item in (g.get('maps') or []):
            if item.get('absent'):
                continue
            mk = maps.get(item.get('map'))
            if mk is None:
                die(f'gazetteer {slug}: names the map {item.get("map")!r}, '
                    'which reference/maps.yml does not carry')
            inproj = bool(mk.get('in_project'))
            lid = item.get('label')
            app = {
                'map': item['map'],
                'cited_as': mk.get('cited_as') or item['map'],
                'year': mk.get('year'),
                'in_project': inproj,
                'form': expand_abbr(item.get('form')),
                'feature': item.get('feature'),
                'feature_en': SHOWS_EN.get(LEGACY_SHOWS.get(item.get('feature'), item.get('feature'))) if item.get('feature') else None,
                'feature_de': SHOWS_DE.get(LEGACY_SHOWS.get(item.get('feature'), item.get('feature'))) if item.get('feature') else None,
                'feature_gloss': FEATURE_GLOSS.get(item.get('feature')) if item.get('feature') else None,
                'note': item.get('note'),
                'note_de': item.get('note_de') or ('unsicher' if item.get('note') == 'uncertain' else None),
                'label': lid,
                'crop': (f'/assets/maps/crops/{item["map"]}/{lid}.jpg'
                         if inproj and lid and not any(
                             l['id'] == lid and l.get('role') == 'boundary'
                             for l in ((out_maps.get(item['map']) or {}).get('labels') or [])) else None),
                'refs': item.get('refs') or [],
            }
            apps.append(app)
        if not apps:
            continue
        # the place's own appearances first, then what the maps mark beside it, by kind of feature
        apps.sort(key=lambda a: (1 if a.get('feature') else 0, a.get('feature') or '', a['year'] or 0, a['map']))
        on_site, seen = [], set()
        for a in apps:
            if a['in_project'] and a['map'] not in seen and not a.get('feature'):
                seen.add(a['map'])
                on_site.append({'map': a['map'], 'cited_as': a['cited_as'],
                                'label': a['label']})
        # the kinds of feature that maps in the edition mark beside the place (the Places page's small icons)
        feats, fseen = [], set()
        for a in apps:
            if not (a.get('feature') and a['in_project']):
                continue
            kind, en, de = a['feature'], a['feature_en'], a['feature_de']
            # a Jewish cemetery is told by the lettering ("Jsr. Fr.", "Евр. кл.", the label's own note says so too)
            if kind == 'cemetery' and re.match(r'(Jsr\.|Jüd|Евр\.|Żyd|Jewish)', a.get('form') or ''):
                kind, en, de = 'jewish-cemetery', 'Jewish cemetery', 'Jüdischer Friedhof'
            if kind not in fseen:
                fseen.add(kind)
                feats.append({'kind': kind, 'en': en, 'de': de})
        feats.sort(key=lambda f: FEATURE_ORDER.index(f['kind']) if f['kind'] in FEATURE_ORDER else 99)
        place_maps[slug] = {'appearances': apps, 'maps_on_site': on_site, 'features': feats}

    gen = ('# Generated by pipeline/maps/map_pages.py - do not hand-edit.\n')
    write_data(os.path.join(SITE, '_data', 'maps.yml'),
               gen + '# The maps in the edition (in_project: true), each with '
                     'its page\'s data\n# (docs/MAPS_SITE_PLAN.md).\n',
               out_maps)
    write_data(os.path.join(SITE, '_data', 'maps_list.yml'),
               gen + '# The Maps page\'s cards, by date '
                     '(docs/MAPS_SITE_PLAN.md, section 2).\n', out_list)
    write_data(os.path.join(SITE, '_data', 'place_plans.yml'),
               gen + '# Per place of the gazetteer: the plans that show it (collection: plan; their `subject` in\n'
                     '# reference/maps.yml), the cards of the place page\'s "Plans of this place".\n',
               {ps: cards for ps, cards in sorted(place_plans.items())})
    write_data(os.path.join(SITE, '_data', 'plans_by_place.yml'),
               gen + '# The plans index (/maps/plans/): the places that have plans, each with its plans by date;\n'
                     '# a plan that shows two places stands under both.\n',
               plans_by_place)
    write_data(os.path.join(SITE, '_data', 'place_maps.yml'),
               gen + '# Per place of the gazetteer: the maps that show it, '
                     'the appearances in date\n# order; absent items are not '
                     'appearances and are not here '
                     '(docs/MAPS_SITE_PLAN.md,\n# section 4).\n', place_maps)

    # The pages (docs/MAPS_SITE_PLAN.md, section 3): one per in-project map
    # in both languages; the layout map.html renders everything from the
    # data, so the page's body is a comment only.
    BASES = {'en': ('_maps', '/maps/', '/de/karten/'),
             'de': ('_maps_de', '/de/karten/', '/maps/')}
    for lang, (folder, base, other) in BASES.items():
        out_dir = os.path.join(SITE, folder)
        os.makedirs(out_dir, exist_ok=True)
        for fn in os.listdir(out_dir):
            os.remove(os.path.join(out_dir, fn))
        for key, m in out_maps.items():
            fm = ['---',
                  'layout: map',
                  f'map: {key}',
                  f'title: {yaml_str(m["cited_as"])}',
                  f'lang: {lang}',
                  f'permalink: {yaml_str(base + key + "/")}',
                  f'alt_url: {yaml_str(other + key + "/")}',
                  'excerpt_separator: ""',
                  '---', '']
            with open(os.path.join(SITE, folder, key + '.md'), 'w',
                      encoding='utf-8', newline='\n') as f:
                f.write('\n'.join(fm) + '\n')

    if not quiet:
        print(f'maps: {len(out_list)} in the edition '
              f'({", ".join(m["cited_as"] for m in out_list)}); '
              f'{sum(m["n_labels"] for m in out_maps.values())} labels; '
              f'{len(place_maps)} places with map appearances '
              f'-> site/_maps*/ and the maps data')


if __name__ == '__main__':
    main()
