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
        c['has_gid'] = any(h.get('gid') for h in hs)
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
    if c['headstones']:
        L += ['<div class="cem-table-wrap">',
              '<h3>{{ t.cem_names_h2 }}</h3>',
              '',
              '<table class="cem-table">',
              '<thead><tr><th>{{ t.cem_th_name }}</th><th>{{ t.cem_th_born }}</th>'
              '<th>{{ t.cem_th_died }}</th><th>{{ t.cem_th_note }}</th></tr></thead>',
              '<tbody>']
        for h in c['headstones']:
            name = h['name']
            if h.get('gid'):
                gid = html.escape(str(h['gid']), quote=False)
                if re.fullmatch(r'I\d+', str(h['gid'])):
                    # the Gramps ID of the person, linked to their page in the Zelmer tree
                    href = "{{ '/genealogy/zelmer/#/person/" + h['gid'] + "' | relative_url }}"
                    gid = f'<a href="{href}" title="{{{{ t.cem_gid_link }}}}">{gid}</a>'
                name += f'<sup class="cem-gid">{gid}</sup>'
            cells = [name, h.get('born', ''), h.get('died', ''), h.get('note', '')]
            if h.get('source'):
                cells[-1] += ' — <a class="cem-fn" href="#cem-sources">{{ t.cem_sources_h2 }}</a>'
            L.append('<tr>' + ''.join(f'<td>{v}</td>' for v in cells) + '</tr>')
        L += ['</tbody>', '</table>', '</div>', '']
    if c['has_gid']:
        L += ['<p class="lit-caveat">{{ t.cem_gid_note }}</p>', '']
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
