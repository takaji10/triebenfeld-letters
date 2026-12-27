# -*- coding: utf-8 -*-
"""
A cemetery of the editor's survey as a section of its place's page (the editor, 2026-12-16:
"instead of separate cemetery places, incorporate them into their associated place pages").

Reads  : cemeteries/<slug>/cemetery.yml   the facts, the account, the place, the sources
         cemeteries/<slug>/headstones.yml the headstones, one entry each, as read
Gives  : by_place()            the cemeteries keyed by the gazetteer slug of the place they belong to
         section_lines(c, lang) the lines of the section for the place page (HTML with the site's
                                 Liquid strings), "en" or "de"

The section stands on the place's page after the gazetteer's text (pipeline/places/place_pages.py),
address /places/<place>/#cemetery and /de/orte/<place>/#cemetery. The account, the table and the sources are
what the cemetery's own page carried (docs/CEMETERIES_PLAN.md): the readings are kept as the survey has them,
the same table on both language pages, the asterisked numbers kept as genealogical identifiers.
"""
import html
import os
import re

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CEM = os.path.join(ROOT, 'cemeteries')


def load_all():
    """Every cemetery, with its headstones, in the survey's order."""
    out = []
    for slug in sorted(os.listdir(CEM)):
        d = os.path.join(CEM, slug)
        if not os.path.isdir(d):
            continue
        with open(os.path.join(d, 'cemetery.yml'), encoding='utf-8') as f:
            c = yaml.safe_load(f)
        if c.get('slug') != slug:
            raise SystemExit(f'cemeteries/{slug}/cemetery.yml: slug {c.get("slug")!r} does not match the folder')
        for field in ('title', 'title_de', 'place', 'graves', 'visited', 'account_en', 'account_de'):
            if not c.get(field):
                raise SystemExit(f'cemeteries/{slug}/cemetery.yml: a cemetery needs a {field}')
        with open(os.path.join(d, 'headstones.yml'), encoding='utf-8') as f:
            hs = yaml.safe_load(f) or []
        for i, h in enumerate(hs):
            if not h.get('name'):
                raise SystemExit(f'cemeteries/{slug}/headstones.yml: row {i + 1} has no name (an unreadable stone is name: "?")')
        c['headstones'] = hs
        # The editor's links and photographs (docs/CEMETERY_PHOTOS_PLAN.md).
        pp = os.path.join(d, 'photos.yml')
        photos = []
        if os.path.isfile(pp):
            with open(pp, encoding='utf-8') as f:
                photos = yaml.safe_load(f) or []
        lp = os.path.join(d, 'links.yml')
        raw_links = {}
        if os.path.isfile(lp):
            with open(lp, encoding='utf-8') as f:
                raw_links = yaml.safe_load(f) or {}
        links = {}
        for k, v in (raw_links.get('headstones') or {}).items():
            try:
                links[int(k)] = v or {}
            except (TypeError, ValueError):
                raise SystemExit(f'cemeteries/{slug}/links.yml: bad headstone row {k!r}')
        added_raw = raw_links.get('added') or []
        if not isinstance(added_raw, list):
            raise SystemExit(f'cemeteries/{slug}/links.yml: added must be a list')
        for ai, a in enumerate(added_raw, 1):
            if not isinstance(a, dict) or not ' '.join(str(a.get('name') or '').split()):
                raise SystemExit(f'cemeteries/{slug}/links.yml: added entry {ai} has no name')
            e = {'name': ' '.join(str(a.get('name')).split()),
                 'born': str(a.get('born') or '').strip(),
                 'died': str(a.get('died') or '').strip(),
                 '_added': True}
            note = str(a.get('note') or '').strip()
            if note:
                e['note'] = note
            hs.append(e)
        for k in links:
            if not 1 <= k <= len(hs):
                raise SystemExit(f'cemeteries/{slug}/links.yml: row {k} is outside 1..{len(hs)}')
        for idx, h in enumerate(hs, 1):
            g1 = str(h.get('gid') or '')
            g2 = str(links.get(idx, {}).get('gid') or '')
            if g1 and g2 and g1 != g2:
                raise SystemExit(f'cemeteries/{slug}: headstones.yml and links.yml give two gids for row {idx}')
        c['photos'] = photos
        c['links'] = links
        c['has_gid'] = any(h.get('gid') for h in hs) or any(v.get('gid') for v in links.values())
        out.append(c)
    out.sort(key=lambda c: c.get('order') or 0)
    return out


def by_place():
    """{gazetteer slug of the place: cemetery}. A place with two cemeteries is not met yet."""
    d = {}
    for c in load_all():
        if c['place'] in d:
            raise SystemExit(f'two cemeteries for the place {c["place"]}: {d[c["place"]]["slug"]} and {c["slug"]}')
        d[c['place']] = c
    return d


def _paras(text):
    return [p.strip() for p in str(text).strip().split('\n\n') if p.strip()]


def display_name(h, link=None):
    """The name the site shows: the editor's correction in links.yml if given, else the survey reading."""
    override = str((link or {}).get('name') or '').strip()
    return override or str(h.get('name') or '')


def section_lines(c, lang):
    """The cemetery's section on its place's page, as lines of HTML."""
    de = lang == 'de'
    title = c['title_de'] if de else c['title']
    account = c['account_de'] if de else c['account_en']
    L = ['<section class="place-cemetery" id="cemetery">',
         '<h2>{{ t.place_cemetery_h2 }}</h2>',
         f'<h3>{html.escape(title, quote=False)}</h3>',
         '<dl class="source-facts">',
         f'<div><dt>{{{{ t.cem_graves }}}}</dt><dd>{html.escape(str(c["graves"]), quote=False)}</dd></div>',
         f'<div><dt>{{{{ t.cem_visited }}}}</dt><dd>{html.escape(str(c["visited"]), quote=False)}</dd></div>',
         '</dl>', '']
    for p in _paras(account):
        L.append('<p>' + html.escape(p, quote=False) + '</p>')
        L.append('')
    photos = c.get('photos') or []
    links = c.get('links') or {}
    shown = [(n, p) for n, p in enumerate(photos, 1) if str(p.get('status') or '') in ('linked', 'view')]
    row_photos = {}
    for n, p in shown:
        if str(p.get('status') or '') == 'linked':
            for r in p.get('headstones') or []:
                try:
                    row_photos.setdefault(int(r), []).append((n, str(p['id'])))
                except (TypeError, ValueError):
                    pass
    if shown:
        L += ['<div class="cem-photos" id="cem-photos">',
              '<h3>{{ t.cem_photos_h2 }}</h3>',
              '<ul class="ph-grid cem-photo-grid">']
        for n, p in shown:
            pid = html.escape(str(p['id']))
            base = "{{ site.photos_base }}/cemeteries/" + html.escape(c['slug']) + "/" + pid
            if str(p.get('status')) == 'linked':
                names = [display_name(c['headstones'][int(r) - 1], links.get(int(r)))
                         for r in (p.get('headstones') or [])
                         if isinstance(r, int) and 1 <= r <= len(c['headstones'])]
                cap = html.escape('; '.join(names), quote=True)
            else:
                custom = p.get('caption_de' if de else 'caption_en')
                cap = html.escape(str(custom), quote=True) if custom else '{{ t.cem_view_caption }}'
            w = p.get('width') or 1600
            h = p.get('height') or 1067
            L.append(f'<li id="photo-{pid}"><a href="{base}.jpg">'
                     f'<span class="ph-tile-pic"><img src="{base}-480.jpg" width="{w}" height="{h}" '
                     f'alt="{cap}" loading="lazy"></span>'
                     f'<span class="ph-tile-cap">{cap}</span></a></li>')
        L += ['</ul>', '</div>', '']
    if c['headstones']:
        has_photo_col = bool(row_photos)
        L += ['<div class="cem-table-wrap">',
              '<h3>{{ t.cem_names_h2 }}</h3>',
              '',
              '<table class="cem-table">',
              '<thead><tr><th>{{ t.cem_th_name }}</th>'
              + ('<th>{{ t.cem_th_photo }}</th>' if has_photo_col else '')
              + '<th>{{ t.cem_th_born }}</th>'
              '<th>{{ t.cem_th_died }}</th><th>{{ t.cem_th_note }}</th></tr></thead>',
              '<tbody>']
        people_base = '/de/personen/' if de else '/people/'
        for idx, h in enumerate(c['headstones'], 1):
            link_entry = links.get(idx) or {}
            name = html.escape(display_name(h, link_entry), quote=False)
            gid_value = h.get('gid') or link_entry.get('gid')
            if gid_value:
                gid = html.escape(str(gid_value), quote=False)
                if re.fullmatch(r'I\d+', str(gid_value)):
                    # the Gramps ID of the person, linked to their page in the Zelmer tree
                    href = "{{ '/genealogy/zelmer/#/person/" + str(gid_value) + "' | relative_url }}"
                    gid = f'<a href="{href}" title="{{{{ t.cem_gid_link }}}}">{gid}</a>'
                name += f'<sup class="cem-gid">{gid}</sup>'
            person = link_entry.get('person')
            if person:
                pslug = html.escape(str(person), quote=True)
                href = "{{ '" + people_base + pslug + "/' | relative_url }}"
                name += (f'<sup class="cem-gid cem-person"><a href="{href}" '
                         f'title="{{{{ t.cem_person_link }}}}">{{{{ t.cem_person_short }}}}</a></sup>')
            cells = [name]
            if has_photo_col:
                plinks = row_photos.get(idx) or []
                cells.append(', '.join(
                    f'<a class="cem-photo-ref" href="#photo-{html.escape(pid)}" '
                    f'title="{{{{ t.cem_photo_link }}}}">{pnum}</a>' for pnum, pid in plinks))
            cells += [html.escape(str(h.get('born') or ''), quote=False),
                      html.escape(str(h.get('died') or ''), quote=False),
                      html.escape(str(h.get('note') or ''), quote=False)]
            if h.get('source'):
                cells[-1] += ' — <a class="cem-fn" href="#cem-sources">{{ t.cem_sources_h2 }}</a>'
            L.append('<tr>' + ''.join(f'<td>{v}</td>' for v in cells) + '</tr>')
        L += ['</tbody>', '</table>', '</div>', '']
    if c.get('sources'):
        L += ['<div class="cem-sources" id="cem-sources">', '<h3>{{ t.cem_sources_h2 }}</h3>', '<ul>']
        for s in c['sources']:
            label = s.get('label_de') if de else s.get('label_en')
            link = s.get('link_de') if de else s.get('link_en')
            li = html.escape(label or '', quote=False)
            if s.get('url'):
                rel = ' rel="noopener"' if s.get('external') else ''
                href = s['url']
                if href.startswith('/'):    # an address in this site goes through relative_url (the live site has a base path)
                    href = "{{ '" + href + "' | relative_url }}"
                li += f' — <a href="{href}"{rel}>{html.escape(link or "", quote=False)}</a>'
            L.append(f'<li>{li}</li>')
        L += ['</ul>', '</div>', '']
    L += ['</section>', '']
    return L
