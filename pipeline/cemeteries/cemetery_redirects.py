# -*- coding: utf-8 -*-
"""
The redirect stubs for the cemeteries' addresses: every address a cemetery page or the cemeteries' list has ever
had keeps working, as the documents' redirects do. The stubs live in site/redirects-static/ - site/redirects/ is
wiped and rewritten by build_site_data.py at every build, so anything static must not go there.

Since 2026-12-16 a cemetery is a section of its place's page (the editor), so every old address of a cemetery goes
to /places/<place>/#cemetery (German /de/orte/<place>/#cemetery), and the lists go to the Places page:

  /cemeteries/<slug>/            cemetery-<slug>.html            (the first addresses, 2026-10)
  /de/friedhoefe/<slug>/         cemetery-de-<slug>.html
  /places/cemeteries/<slug>/     cemetery-places-<slug>.html     (under Places, 2026-10-27 to 2026-12-16)
  /de/orte/friedhoefe/<slug>/    cemetery-orte-<slug>.html
  /cemeteries/, /de/friedhoefe/  cemeteries.html, friedhoefe.html

Usage: python pipeline/cemeteries/cemetery_redirects.py
"""
import io, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'site', '_data', 'cemeteries_list.yml')
OUT = os.path.join(ROOT, 'site', 'redirects-static')

LIST_TO = {'en': '/places/', 'de': '/de/orte/'}
PLACE_TO = {'en': '/places/%s/#cemetery', 'de': '/de/orte/%s/#cemetery'}
OLD_LIST = {'en': '/cemeteries/', 'de': '/de/friedhoefe/'}
# (file pattern, address pattern) per language
ADDRESSES = {
    'en': [('cemetery-%s.html', '/cemeteries/%s/'), ('cemetery-places-%s.html', '/places/cemeteries/%s/')],
    'de': [('cemetery-de-%s.html', '/de/friedhoefe/%s/'), ('cemetery-orte-%s.html', '/de/orte/friedhoefe/%s/')],
}


def stub(path, permalink, target, text):
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('---\n')
        f.write('permalink: "%s"\n' % permalink)
        f.write('sitemap: false\n')
        f.write('---\n')
        f.write('<link rel="canonical" href="{{ \'%s\' | relative_url }}">\n' % target)
        f.write('<meta http-equiv="refresh" content="0; url={{ \'%s\' | relative_url }}">\n' % target)
        f.write('<p>%s <a href="{{ \'%s\' | relative_url }}">%s</a>.</p>\n' % (text, target, target))


def main():
    with io.open(DATA, encoding='utf-8') as f:
        cems = yaml.safe_load(f) or []
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for lang, word in (('en', 'This page has moved to'), ('de', 'Diese Seite ist umgezogen nach')):
        stub(os.path.join(OUT, 'cemeteries.html' if lang == 'en' else 'friedhoefe.html'),
             OLD_LIST[lang], LIST_TO[lang], word)
        n += 1
        for c in cems:
            target = PLACE_TO[lang] % c['place']
            for fpat, apat in ADDRESSES[lang]:
                stub(os.path.join(OUT, fpat % c['slug']), apat % c['slug'], target, word)
                n += 1
    # a cemetery that was a gazetteer entry of its own until 2026-12-16
    for lang, word, apat, fname in (
            ('en', 'This page has moved to', '/places/%s/', 'place-%s.html'),
            ('de', 'Diese Seite ist umgezogen nach', '/de/orte/%s/', 'place-de-%s.html')):
        for old, place in (('zagorow-cemetery', 'zagorowo'),):
            stub(os.path.join(OUT, fname % old), apat % old, PLACE_TO[lang] % place, word)
            n += 1
    print(f'wrote {n} cemetery redirect stubs to site/redirects-static/')


if __name__ == '__main__':
    main()
