# -*- coding: utf-8 -*-
"""
Verify the built site against the canonical database.

Checks:
  1. Every record has a built page.
  2. The diplomatic text on each built page is character-identical to the corpus,
     or, for a document transcribed as a table, cell-identical to it.
  3. Every internal link resolves to something that exists.
  4. No page requests anything from an external host.

Run after `jekyll build`. Exits non-zero on any failure.
"""
import csv, io, sys, os, re, json, html, collections
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unitlib

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site', '_site')
SITE_SRC = os.path.join(ROOT, 'site')


def _baseurl():
    """The path prefix the site is served under.

    Empty for a local build or a user/organisation site; "/<repo>" for a project
    site, where the deploy workflow passes the prefix in. Built links carry it,
    so it has to come off again before resolving them against _site/.
    """
    b = os.environ.get('SITE_BASEURL')
    if b is None:
        b = ''
        try:
            with open(os.path.join(ROOT, 'site', '_config.yml'), encoding='utf-8') as f:
                for line in f:
                    if line.startswith('baseurl:'):
                        b = line.split(':', 1)[1].strip().strip('"').strip("'")
                        break
        except OSError:
            pass
    b = b.strip().strip('/')
    return '/' + b if b else ''


BASEURL = _baseurl()

failures = []


FN_MARKUP = re.compile(r'<sup class="fn">|</sup>|<span class="fn-note">|</span>')

def fail(msg):
    failures.append(msg)
    print('  FAIL ' + msg)


def check_photographs():
    import yaml
    src = os.path.join(ROOT, 'photographs')
    repo = os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
    n = n_units = 0
    bases = ('photographs', os.path.join('de', 'fotografien'))
    for base in bases:
        if not os.path.isfile(os.path.join(SITE, base, 'index.html')):
            fail(f'photographs: no list page at {base}/')
    for slug in sorted(os.listdir(src)) if os.path.isdir(src) else []:
        d = os.path.join(src, slug)
        if not os.path.isfile(os.path.join(d, 'collection.yml')):
            continue
        n_units += 1
        with io.open(os.path.join(d, 'collection.yml'), encoding='utf-8') as f:
            col = yaml.safe_load(f) or {}
        with io.open(os.path.join(d, 'photos.yml'), encoding='utf-8') as f:
            photos = yaml.safe_load(f) or []
        sizes = {}
        if os.path.isfile(os.path.join(d, 'sizes.json')):
            with io.open(os.path.join(d, 'sizes.json'), encoding='utf-8') as f:
                sizes = json.load(f)
        ids = [str(p['id']) for p in photos]
        files = ids + [str(p['detail']['id']) for p in photos if p.get('detail')]
        for i, c in Counter(files).items():
            if c > 1:
                fail(f'photographs: {slug} has the id {i} {c} times')
        for i in files:
            if i not in sizes:
                fail(f'photographs: {slug}/sizes.json has no size for {i}')
            if os.path.isdir(repo):
                for fn in (f'{i}.jpg', f'{i}-480.jpg'):
                    if not os.path.isfile(os.path.join(repo, slug, fn)):
                        fail(f'photographs: the picture repository has no {slug}/{fn}')
        pages = [os.path.join(SITE, b, slug, 'index.html') for b in bases]
        pages += [os.path.join(SITE, b, slug, i, 'index.html') for b in bases for i in ids]
        private = [s for s in (col.get('raw_dir'), 'Downloads') if s]
        for page in pages:
            rel = os.path.relpath(page, SITE)
            if not os.path.isfile(page):
                fail(f'photographs: no page {rel}')
                continue
            with io.open(page, encoding='utf-8') as f:
                built = html.unescape(f.read())
            if any(s in built for s in private):
                fail(f'photographs: {rel} names the folder of the originals')
            if os.path.basename(os.path.dirname(page)) == slug:
                for key in ('full_set', 'catalogue'):
                    if col.get(key) and f'href="{col[key]}"' not in built:
                        fail(f'photographs: {rel} has no link to {col[key]}')
        # the complements (the same thing in another picture) are linked
        for p in photos:
            for c in p.get('complements') or []:
                for b in bases:
                    page = os.path.join(SITE, b, slug, str(p['id']), 'index.html')
                    want = f"/{b.replace(os.sep, '/')}/{c.get('unit', slug)}/{c['id']}/"
                    if os.path.isfile(page):
                        with io.open(page, encoding='utf-8') as f:
                            if want not in f.read():
                                fail(f"photographs: {slug} {p['id']} has no link to {want}")
        for p in photos:
            n += 1
            if p.get('see') and str(p['see']) not in ids:
                fail(f"photographs: {slug} {p['id']} sees {p['see']}, which is not there")
            place = (p.get('place') or {}).get('slug')
            if place:
                for b in ('places', os.path.join('de', 'orte')):
                    if not os.path.isfile(os.path.join(SITE, b, place, 'index.html')):
                        fail(f"photographs: {slug} {p['id']} names the place {place}, "
                             f'which has no page under {b}/')
    print(f'  {n} photographs in {n_units} units with pages in both languages')
    if not os.path.isdir(repo):
        print('  the picture files were not checked: no triebenfeld-photos beside this repository')


def main():
    # Read the per-document files, which are what the dataset is. Verifying
    # against the merged array would leave the primary form unchecked.
    recs = unitlib.load_documents(ROOT)
    # Keyed by uid: an archival number is unique only within its holding, so
    # keying by letter_id drops one unit's document 7 on top of another's.
    by_uid = {r['uid']: r for r in recs}

    if not os.path.isdir(SITE):
        print('No _site/ - run `bundle exec jekyll build` in site/ first.')
        sys.exit(1)

    # A tabulated document's transcription is its table, so its pages are
    # checked cell by cell against the table rows in the corpus.
    tables = {(u.slug, lid): t for u in unitlib.load_units()
              for lid, t in unitlib.load_tables(u).items()}

    # ---- 1 & 2: coverage and text fidelity -------------------------------
    print('checking letter pages...')
    seen = set()
    total_ms_pages = 0
    n_tables = 0
    for lid, rec in by_uid.items():
        # The record carries its own URL, so this follows the unit-scoped
        # permalink rather than assuming a shape.
        rel = rec.get('permalink', f'/documents/{lid}/').strip('/').replace('/', os.sep)
        path = os.path.join(SITE, rel, 'index.html')
        if not os.path.isfile(path):
            fail(f'letter {lid}: no page built at {rec.get("permalink", lid)}')
            continue
        seen.add(lid)
        with open(path, encoding='utf-8') as f:
            page = f.read()
        tbl = tables.get((rec.get('unit'), rec.get('letter_id')))
        if tbl:
            recovered = unitlib.table_rows_in_page(page)
            expected = unitlib.table_expected_rows(tbl)
            if recovered != expected:
                fail(f'letter {lid}: table differs from the corpus '
                     f'({len(recovered)} rows vs {len(expected)})')
            n_tables += 1
            ms = len(re.findall(r'<section class="ms-page"', page))
            total_ms_pages += ms
            if ms != len(rec.get('pages') or []):
                fail(f'letter {lid}: {ms} page sections built, '
                     f'{len(rec.get("pages") or [])} expected')
            if not tbl.get('table_pages'):
                continue
            # a document that is a table on some pages only: its other pages
            # are checked line by line below
            total_ms_pages -= ms
        # The diplomatic view is one <li> per manuscript line, inside
        # <ol class="dip">. Scope the extraction to those lists: the page also
        # carries other <li> - the typed relations to other documents - and a
        # bare <li> match would read them back as if they were transcription.
        # A printed edition's footnote markers are raised and its note lines
        # set apart (build_site_data.footnote_html); the text under the markup
        # is what is checked.
        recovered = [html.unescape(FN_MARKUP.sub('', x))
                     for blk in re.findall(r'<ol class="dip"[^>]*>(.*?)</ol>', page, re.S)
                     for x in re.findall(r'<li(?: class="pstart")?>(.*?)</li>', blk, re.S)]
        # The rendered view is the transcription layer: the manuscript's own
        # lines, with line-end marks resolved per the recorded decisions.
        _tp = (tbl or {}).get('table_pages') or set()
        expected = [l for p in rec['pages'] if p.get('page') not in _tp
                    for l in p.get('transcription', p['diplomatic']).split('\n')
                    if l.strip()]
        if not recovered:
            fail(f'letter {lid}: no diplomatic lines in built page')
            continue
        if recovered != expected:
            fail(f'letter {lid}: diplomatic text differs from the corpus '
                 f'({len(recovered)} lines vs {len(expected)})')
        ms = len(re.findall(r'<section class="ms-page"', page))
        total_ms_pages += ms
        expected_pages = len(rec.get('pages') or [])
        if ms != expected_pages:
            fail(f'letter {lid}: {ms} page sections built, {expected_pages} expected')
    print(f'  {len(seen)}/{len(by_uid)} documents built with exact text'
          + (f' ({n_tables} as tables, checked cell by cell)' if n_tables else ''))
    print(f'  {total_ms_pages} manuscript page sections')

    # ---- 2b: every page of a holding with scans shows its scan ------------
    # A holding with scans (a non-empty scan_rename_map.json) shows a scan
    # beside every page, unless its page_scan_map.csv says in its note why
    # that page has none (the four letters of Oe 1 Bü 9454 missing in the
    # archive). Poznań Gr.1181 and Ossolineum 2289 lost all their scans on
    # 2026-11-04, when a full rebuild in a checkout without their pages in
    # pages/ wrote their maps empty, and the text checks passed it.
    print('checking that the pages show their scans...')
    no_scan = 0
    for u in unitlib.load_units():
        _udir = os.path.join(ROOT, 'units', u.slug)
        _rm = os.path.join(_udir, 'scan_rename_map.json')
        _pm = os.path.join(_udir, 'page_scan_map.csv')
        if not os.path.isfile(_rm):
            continue
        with open(_rm, encoding='utf-8') as f:
            if not json.load(f):
                continue
        excused = {}
        if os.path.isfile(_pm):
            with open(_pm, encoding='utf-8-sig', newline='') as f:
                for row in csv.DictReader(f):
                    if not row['image'].strip() and (row.get('note') or '').strip():
                        excused[row['letter']] = excused.get(row['letter'], 0) + 1
        for rec in recs:
            if rec.get('unit') != u.slug:
                continue
            rel = rec.get('permalink', '').strip('/').replace('/', os.sep)
            path = os.path.join(SITE, rel, 'index.html')
            if not os.path.isfile(path):
                continue
            with open(path, encoding='utf-8') as f:
                secs = re.findall(r'<section class="ms-page".*?</section>', f.read(), re.S)
            bare = sum(1 for s in secs if '<img class="scan"' not in s)
            if bare > excused.get(str(rec['letter_id']), 0):
                no_scan += 1
                fail(f'{rec["uid"]}: {bare} of {len(secs)} pages show no scan, though '
                     f'the holding has scans (units/{u.slug}/page_scan_map.csv)')
    if not no_scan:
        print('  every page of a holding with scans shows one')

    # ---- one page, one document (the editor, 2026-11-23; docs/DOCUMENT_MERGE_PLAN.md) ----
    # A manuscript page stands under one document only, so the site does not
    # show it twice. The exceptions are the editor's: registers and copy-books
    # where one act ends and the next begins on the page, Breyer's notebook,
    # the copies of Rep. 162 Nr. 295 (reference/shared_pages.yml).
    import yaml as _yaml
    sp = os.path.join(ROOT, 'reference', 'shared_pages.yml')
    allowed = set((_yaml.safe_load(open(sp, encoding='utf-8')) or {}).get('holdings') or []) \
        if os.path.isfile(sp) else set()
    where = defaultdict(set)
    for rec in recs:
        for p in rec.get('pages') or []:
            if p.get('page_id'):
                where[(rec['unit'], p['page_id'])].add(str(rec['letter_id']))
    shared = {k: v for k, v in where.items() if len(v) > 1 and k[0] not in allowed}
    for (unit, pid), docs in sorted(shared.items()):
        fail(f'{unit}: page {pid} stands under documents {", ".join(sorted(docs))} '
             f'(one page, one document: join them, or list the holding in reference/shared_pages.yml)')
    if not shared:
        print('  no page stands under two documents (outside %d listed holdings)' % len(allowed))

    # ---- 3: internal links -----------------------------------------------
    print('checking internal links...'
          + (f'  (baseurl {BASEURL})' if BASEURL else ''))
    pages = []
    for dirpath, _, filenames in os.walk(SITE):
        for fn in filenames:
            if fn.endswith('.html'):
                pages.append(os.path.join(dirpath, fn))

    def exists(url, page=''):
        u = url.split('#')[0].split('?')[0]
        if BASEURL:
            if u == BASEURL:
                u = '/'
            elif u.startswith(BASEURL + '/'):
                u = u[len(BASEURL):]
        if not u or u == '/':
            return os.path.isfile(os.path.join(SITE, 'index.html'))
        # A URL the browser resolves against the page's own directory - not
        # starting with / (site root) or ./ ../ (explicitly relative) - is
        # resolved there too. The genealogy explorer's shell loads its
        # bundle as ./assets/app.js precisely so the same built file works
        # under a user-site and a project-site prefix.
        base = SITE
        if not u.startswith('/') and (u.startswith('./') or
                                      u.startswith('../')):
            base = os.path.dirname(os.path.join(SITE, page))
        rel = u.strip('/').replace('/', os.sep)
        target = os.path.join(base, rel)
        return (os.path.isfile(target)
                or os.path.isfile(target + '.html')
                or os.path.isfile(os.path.join(target, 'index.html')))

    broken = Counter()
    checked = 0
    for p in pages:
        with open(p, encoding='utf-8') as f:
            content = f.read()
        page = os.path.relpath(p, SITE)
        for url in re.findall(r'(?:href|src)="([^"]+)"', content):
            if url.startswith(('http://', 'https://', 'mailto:', 'data:', '#')):
                continue
            checked += 1
            if not exists(url, page):
                broken[url] += 1
    if broken:
        for url, n in broken.most_common(15):
            fail(f'broken link ({n}x): {url}')
    print(f'  {checked} internal links checked, {len(broken)} distinct broken')

    # ---- 4: no external requests -----------------------------------------
    # Only resources the browser FETCHES count. A plain <a href> to an external
    # site is a citation, not a dependency - the page renders fine without it.
    print('checking for external dependencies...')
    ext = Counter()
    links = Counter()
    for p in pages:
        with open(p, encoding='utf-8') as f:
            content = f.read()
        for url in re.findall(r'\ssrc="(https?://[^"]+)"', content):
            ext[url] += 1
        for tag in re.findall(r'<link\b[^>]*>', content):
            m = re.search(r'href="(https?://[^"]+)"', tag)
            if m:
                ext[m.group(1)] += 1
        for url in re.findall(r'<a\b[^>]*href="(https?://[^"]+)"', content):
            links[url] += 1
    if ext:
        # The OpenStreetMap embed is the one fetched resource the editor has
        # ruled onto the place pages (docs/PLACES_PLAN.md, section 8): the
        # map view of the place. Everything else stays local.
        ext = Counter({u: n for u, n in ext.items()
                       if 'openstreetmap.org/export/embed.html' not in u})
    # The photographs' pictures are the edition's own, published from its
    # picture repository (photos_base in _config.yml).
    import yaml
    with io.open(os.path.join(SITE_SRC, '_config.yml'), encoding='utf-8') as f:
        photos_base = (yaml.safe_load(f).get('photos_base') or '').rstrip('/')
    if photos_base:
        ext = Counter({u: n for u, n in ext.items()
                       if not u.startswith(photos_base + '/')})
    if ext:
        for url, n in ext.most_common():
            fail(f'external resource fetched ({n}x): {url}')
    print(f'  {len(ext)} external resources fetched (want 0; '
          'the OSM map embeds and the photographs are ruled)')
    print(f'  {len(links)} outbound citation links (fine)')

    # ---- URLs a script builds, which the link check cannot see -------------
    # Everything above reads href="..." out of the built HTML. browse.js used to
    # assemble each result's href from a base plus the unit and id, so the whole
    # browse list could point at a URL space the pages had left and every check
    # here would still pass. Grepping the built assets is crude and catches
    # exactly that.
    print('checking for stale URLs in scripts...')
    stale = collections.Counter()
    for root, dirs, files in os.walk(SITE):
        dirs[:] = [d for d in dirs if d not in ('redirects', 'redirects-static')]
        for fn in files:
            if not fn.endswith('.js'):
                continue
            p = os.path.join(root, fn)
            with io.open(p, encoding='utf-8', errors='replace') as f:
                for m in re.finditer(r'[\'"]/(?:letters|de/briefe)/', f.read()):
                    stale[os.path.relpath(p, SITE) + ': ' + m.group(0)] += 1
    for where, n in stale.most_common():
        fail(f'script builds a pre-migration URL ({n}x): {where}')
    print(f'  {len(stale)} stale URL literal(s) in built scripts (want 0)')

    # ---- the literature (docs/LITERATURE_PLAN.md) -------------------------
    # Every visible work has its page in both languages. A work with
    # visible: false (under copyright: Seidel, Pinkas Hakehillot) has none of
    # its text on the site: it has a page in both languages holding only the
    # summary of its contents (the editor, 2026-10-21), with no passage, and
    # no stretch of its text, original or English, is found in any built file.
    # Its title and its citations ("Seidel 2018, ch. ...") are allowed.
    print('checking the literature...')
    lit_index = os.path.join(ROOT, 'dataset', 'literature', 'index.json')
    lit_dir = os.path.join(ROOT, 'dataset', 'literature')
    works = []
    if os.path.isfile(lit_index):
        with io.open(lit_index, encoding='utf-8') as f:
            works = json.load(f)
    shown = [w for w in works if w.get('visible')]
    hidden = [w for w in works if not w.get('visible')]
    for w in shown:
        for base in ('literature', os.path.join('de', 'literatur')):
            if not os.path.isfile(os.path.join(SITE, base, w['slug'], 'index.html')):
                fail(f"literature: no page {base}/{w['slug']}/")
    if hidden:
        needles = {}
        for w in hidden:
            for base in ('literature', os.path.join('de', 'literatur')):
                page = os.path.join(SITE, base, w['slug'], 'index.html')
                if not os.path.isfile(page):
                    fail(f"literature: {w['slug']} has no summary page {base}/{w['slug']}/")
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = f.read()
                if 'lit-summary' not in built or 'lit-passage' in built:
                    fail(f"literature: {base}/{w['slug']}/ is to hold only a summary, not the text")
            # stretches of its text: the middle of the longest line of up to
            # 40 passages, evenly spread, in each language it has
            ps = w.get('passages') or []
            step = max(1, len(ps) // 40)
            for q in ps[::step]:
                for lg in (w['language'], 'en'):
                    fp = os.path.join(lit_dir, w['slug'], f"{q['key']}.{lg}.txt")
                    if not os.path.isfile(fp):
                        continue
                    # A note line ("[^52]: ...") is left out: notes cite
                    # titles that shown works carry (the editor, 2026-12-01,
                    # to-do t920: Seidel's notes on their printed pages).
                    with io.open(fp, encoding='utf-8') as f:
                        body = [ln.strip() for ln in f
                                if not ln.startswith(('#', '[^'))]
                    longest = max(body, key=len, default='')
                    if len(longest) >= 120:
                        mid = len(longest) // 2
                        needles[longest[mid - 30:mid + 30]] = w['slug']
        leaks = collections.Counter()
        # The pages of the works shown on the site are skipped: two works may
        # share a quoted sentence of a common source (Kraus 2001 and the
        # hidden Seidel 2018 both carry the letter of 12 October 1811), and a
        # shown page is the editor's authorised text in full. A hidden work's
        # own page is still checked strictly above (summary only).
        skip = set()
        for w in shown:
            for base in ('literature', os.path.join('de', 'literatur')):
                skip.add(os.path.normpath(os.path.join(SITE, base, w['slug'])))
        for root, dirs, files in os.walk(SITE):
            if os.path.normpath(root) in skip:
                dirs[:] = []
                continue
            for fn in files:
                if not fn.endswith(('.html', '.js', '.json', '.xml', '.txt', '.csv')):
                    continue
                # The search index of the literature carries the shown works'
                # passages (they may quote a hidden work, as the pages skipped
                # above); it is held to the rule row by row below instead.
                if fn in ('search-literature.json', 'search-literature-en.json'):
                    continue
                p = os.path.join(root, fn)
                with io.open(p, encoding='utf-8', errors='replace') as f:
                    text = html.unescape(f.read())
                for needle, slug in needles.items():
                    if needle in text:
                        leaks[f'{slug} in {os.path.relpath(p, SITE)}'] += 1
        for where in leaks:
            fail(f'literature: the text of a work not to be shown appears on the site: {where}')
        # the search index: a hidden work has one row, its summary, and no text
        _hidden = {w['slug'] for w in hidden}
        for _fn in ('search-literature.json', 'search-literature-en.json'):
            _p = os.path.join(SITE, 'assets', _fn)
            if not os.path.isfile(_p):
                continue
            with io.open(_p, encoding='utf-8') as f:
                _d = json.load(f)
            if isinstance(_d, list):
                for r in _d:
                    if r.get('slug') in _hidden and (r.get('text') or r.get('a')):
                        fail(f"literature: {_fn} carries text of the hidden work {r['slug']}")
            else:
                for k in _d:
                    if k.split('/')[0] in _hidden:
                        fail(f"literature: {_fn} carries text of the hidden work {k.split('/')[0]}")
    print(f'  {len(shown)} works with pages in both languages, '
          f'{len(hidden)} kept off the site (summary only)')

    # ---- the newspapers (docs/NEWSPAPERS_PLAN.md) -------------------------
    # Every visible item has its page in both languages, and its page holds
    # its text. An item with visible: false has a page holding only the
    # summary of its contents, and no stretch of its text appears anywhere.
    print('checking the newspapers...')
    np_data = os.path.join(ROOT, 'site', '_data', 'newspapers.yml')
    if os.path.isfile(np_data):
        import yaml
        with io.open(np_data, encoding='utf-8') as f:
            np_items = yaml.safe_load(f) or []
        np_shown = [w for w in np_items if not w.get('summary_only')]
        np_hidden = [w for w in np_items if w.get('summary_only')]
        for w in np_shown:
            for base in ('newspapers', os.path.join('de', 'zeitungen')):
                if not os.path.isfile(os.path.join(SITE, base, w['slug'], 'index.html')):
                    fail(f"newspapers: no page {base}/{w['slug']}/")
        needles = {}
        for w in np_hidden:
            for base in ('newspapers', os.path.join('de', 'zeitungen')):
                page = os.path.join(SITE, base, w['slug'], 'index.html')
                if not os.path.isfile(page):
                    fail(f"newspapers: {w['slug']} has no summary page {base}/{w['slug']}/")
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = f.read()
                if 'np-summary' not in built or 'lit-orig' in built:
                    fail(f"newspapers: {base}/{w['slug']}/ is to hold only a summary, not the text")
            for fn, lg in (('original.md', w['language']), ('english.md', 'en')):
                fp = os.path.join(ROOT, 'newspapers', w['slug'], fn)
                if not os.path.isfile(fp):
                    continue
                with io.open(fp, encoding='utf-8') as f:
                    body = [ln.strip() for ln in f if not ln.startswith('#')]
                longest = max(body, key=len, default='')
                if len(longest) >= 120:
                    mid = len(longest) // 2
                    needles[longest[mid - 30:mid + 30]] = w['slug']
        leaks = collections.Counter()
        for root, dirs, files in os.walk(SITE):
            for fn in files:
                if not fn.endswith(('.html', '.js', '.json', '.xml', '.txt', '.csv')):
                    continue
                # The search index of the literature carries the shown works'
                # passages (they may quote a hidden work, as the pages skipped
                # above); it is held to the rule row by row below instead.
                if fn in ('search-literature.json', 'search-literature-en.json'):
                    continue
                p = os.path.join(root, fn)
                with io.open(p, encoding='utf-8', errors='replace') as f:
                    text = html.unescape(f.read())
                for needle, slug in needles.items():
                    if needle in text:
                        leaks[f'{slug} in {os.path.relpath(p, SITE)}'] += 1
        for where in leaks:
            fail(f'newspapers: the text of an item not to be shown appears on the site: {where}')
        print(f'  {len(np_shown)} items with pages in both languages, '
              f'{len(np_hidden)} kept off the site (summary only)')

    # ---- the photographs (docs/PHOTOGRAPHS_PLAN.md) -----------------------
    # Every photograph has its page in both languages, its size, and (where
    # the picture repository is beside this one) its two files; ids are not
    # repeated, `see` and a place's slug resolve, and no page says where on the
    # editor's machine the originals came from.
    print('checking the photographs...')
    check_photographs()

    # The people who have their own page (docs/LITERATURE_PLAN.md, section
    # 22): every block of reference/genealogy.yml has its page in both
    # languages, carrying the person's bio and life-line, and each entry on
    # the People page links to it.
    gen_path = os.path.join(ROOT, 'reference', 'genealogy.yml')
    if os.path.isfile(gen_path):
        import yaml
        with io.open(gen_path, encoding='utf-8') as f:
            gen_people = (yaml.safe_load(f) or {}).get('people') or {}
        print('checking the person pages...')
        for slug, block in gen_people.items():
            for base in ('people', os.path.join('de', 'personen')):
                page = os.path.join(SITE, base, slug, 'index.html')
                if not os.path.isfile(page):
                    fail(f"person page: no page {base}/{slug}/")
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = f.read()
                if 'class="genealogy"' not in built:
                    fail(f'person page: {base}/{slug}/ shows no family section')
                if 'class="bio"' not in built:
                    fail(f'person page: {base}/{slug}/ shows no biography')
            # the life-line, where the block gives one, is the person's
            # entry's on /people/ - a standalone block has no entry there
            # (its life-line is its own, shown on its page alone)
            if block.get('standalone'):
                continue
            for lang, base, life_key in (('en', 'people', 'life'),
                                         ('de', os.path.join('de', 'personen'), 'life_de')):
                if not block.get(life_key):
                    continue
                list_page = os.path.join(SITE, base, 'index.html')
                if os.path.isfile(list_page):
                    with io.open(list_page, encoding='utf-8') as f:
                        lp = f.read()
                    if slug not in lp:
                        fail(f'person page: /{base}/ does not carry the entry {slug}')

    # The places that have their own page (docs/PLACES_PLAN.md): every place
    # of places/ has its page in both languages, the page carries the text of
    # each source shown whole, and the place's card on the Places page links
    # the page.
    pp_data = os.path.join(ROOT, 'site', '_data', 'places_pages.yml')
    if os.path.isfile(pp_data):
        import yaml
        with io.open(pp_data, encoding='utf-8') as f:
            pp_places = yaml.safe_load(f) or {}
        print('checking the place pages...')
        for slug, pl in pp_places.items():
            for base in ('places', os.path.join('de', 'orte')):
                page = os.path.join(SITE, base, slug, 'index.html')
                if not os.path.isfile(page):
                    fail(f"place page: no page {base}/{slug}/")
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = html.unescape(f.read())
                # An authored page shows its sources; a generated page
                # (section 8) shows the gazetteer block instead.
                if pl.get('sources'):
                    if 'class="place-source"' not in built:
                        fail(f'place page: {base}/{slug}/ shows no source section')
                elif ('class="place-gaz"' not in built
                      and 'class="place-gaz place-history"' not in built):
                    fail(f'place page: {base}/{slug}/ shows no gazetteer section')
                if os.path.isfile(os.path.join(ROOT, 'reference', 'place_history',
                                               slug + '.yml')):
                    if 'id="history"' not in built:
                        fail(f'place page: {base}/{slug}/ shows no Brief history')
                for s in pl.get('sources') or []:
                    if not s.get('visible'):
                        continue
                    fp = os.path.join(ROOT, 'places', slug, s['slug'],
                                      'original.md')
                    if not os.path.isfile(fp):
                        continue
                    with io.open(fp, encoding='utf-8') as f:
                        body = [ln.strip() for ln in f if not ln.startswith('#')]
                    longest = max(body, key=len, default='')
                    if len(longest) >= 120:
                        mid = len(longest) // 2
                        if longest[mid - 30:mid + 30] not in built:
                            fail(f"place page: {base}/{slug}/ does not carry "
                                 f"the text of {s['slug']}")
            for base in ('places', os.path.join('de', 'orte')):
                list_page = os.path.join(SITE, base, 'index.html')
                if os.path.isfile(list_page):
                    with io.open(list_page, encoding='utf-8') as f:
                        lp = f.read()
                    if slug not in lp:
                        fail(f'place page: /{base}/ does not link {slug}/')
        print(f'  {len(pp_places)} place pages')

    # The Places page's index of places in two tiers (docs/PLACES_PLAN.md,
    # section 7): every place of the index is named on the Places page in
    # both languages, under the name that language's page shows, and the
    # anchor each list item carries is the slug the rest of the edition
    # links.
    pi_data = os.path.join(ROOT, 'site', '_data', 'places_index.yml')
    if os.path.isfile(pi_data):
        import yaml
        with io.open(pi_data, encoding='utf-8') as f:
            pi = yaml.safe_load(f) or {}
        print('checking the Places page index...')
        for base, key in (('places', 'name'),
                          (os.path.join('de', 'orte'), 'name_de')):
            list_page = os.path.join(SITE, base, 'index.html')
            if not os.path.isfile(list_page):
                fail(f'places index: no page {os.path.join(base, "index.html")}')
                continue
            with io.open(list_page, encoding='utf-8') as f:
                lp = html.unescape(f.read())
            for tier in ('tier1', 'tier2'):
                for p in (pi.get(tier) or []):
                    if (p.get(key) or p.get('name')) not in lp:
                        fail(f'places index: {os.path.join(base, "")} does '
                             f'not carry {tier} place {p["slug"]}')
        print(f'  tier1 {len(pi.get("tier1") or [])}, '
              f'tier2 {len(pi.get("tier2") or [])}')

    # The cemeteries (docs/CEMETERIES_PLAN.md): since 2026-12-16 (the editor) a cemetery is a section of its
    # place's page. Every cemetery of the survey has that section in both languages, carries the account and every
    # headstone row it reads, and its old addresses redirect to it.
    cm_data = os.path.join(ROOT, 'site', '_data', 'cemeteries.yml')
    if os.path.isfile(cm_data):
        import yaml
        with io.open(cm_data, encoding='utf-8') as f:
            cems = yaml.safe_load(f) or {}
        print('checking the cemeteries...')
        cem_root = os.path.join(ROOT, 'cemeteries')
        photo_repo = os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
        people_path = os.path.join(ROOT, 'site', '_data', 'people.yml')
        people_slugs = set()
        if os.path.isfile(people_path):
            with io.open(people_path, encoding='utf-8') as f:
                people_slugs = {p['slug'] for p in (yaml.safe_load(f) or [])}
        zelmer_dir = os.path.join(ROOT, 'site', 'genealogy', 'zelmer', 'data', 'people')
        excluded_by_slug = {}
        mf = os.path.join(ROOT, 'reference', 'cemeteries', 'photo_folders.yml')
        if os.path.isfile(mf):
            with io.open(mf, encoding='utf-8') as f:
                pm = yaml.safe_load(f) or {}
            for folder, cfg in (pm.get('folders') or {}).items():
                excluded_by_slug[cfg['cemetery']] = [os.path.splitext(x)[0] for x in (cfg.get('excluded') or [])]
        n_cem_photos = 0
        for slug, c in cems.items():
            hs_path = os.path.join(cem_root, slug, 'headstones.yml')
            rows = []
            if os.path.isfile(hs_path):
                with io.open(hs_path, encoding='utf-8') as f:
                    rows = yaml.safe_load(f) or []
            pp = os.path.join(cem_root, slug, 'photos.yml')
            photos = []
            if os.path.isfile(pp):
                with io.open(pp, encoding='utf-8') as f:
                    photos = yaml.safe_load(f) or []
            lp = os.path.join(cem_root, slug, 'links.yml')
            links = {}
            if os.path.isfile(lp):
                with io.open(lp, encoding='utf-8') as f:
                    raw_links = yaml.safe_load(f) or {}
                for k, v in (raw_links.get('headstones') or {}).items():
                    try:
                        links[int(k)] = v or {}
                    except (TypeError, ValueError):
                        fail(f'cemetery: {slug}/links.yml has a bad row key {k!r}')
                added_raw = raw_links.get('added') or []
                if not isinstance(added_raw, list):
                    fail(f'cemetery: {slug}/links.yml added must be a list')
                    added_raw = []
                for ai, a in enumerate(added_raw, 1):
                    name = (' '.join(str(a.get('name') or '').split())
                            if isinstance(a, dict) else '')
                    if not name:
                        fail(f'cemetery: {slug}/links.yml added entry {ai} has no name')
                        continue
                    e = {'name': name,
                         'born': str(a.get('born') or '').strip(),
                         'died': str(a.get('died') or '').strip()}
                    note = str(a.get('note') or '').strip()
                    if note:
                        e['note'] = note
                    rows.append(e)
                for k in links:
                    if not 1 <= k <= len(rows):
                        fail(f'cemetery: {slug}/links.yml row {k} is outside 1..{len(rows)}')
            seen_ids = set()
            excluded = set(excluded_by_slug.get(slug) or [])
            for p in photos:
                pid = str(p.get('id') or '')
                if not pid:
                    fail(f'cemetery: {slug}/photos.yml has an entry without an id')
                    continue
                if pid in seen_ids:
                    fail(f'cemetery: {slug}/photos.yml repeats the id {pid}')
                seen_ids.add(pid)
                if pid in excluded:
                    fail(f'cemetery: {slug}/photos.yml carries the excluded file {pid}')
                st = str(p.get('status') or 'unassigned')
                if st not in ('unassigned', 'linked', 'view', 'hidden'):
                    fail(f'cemetery: {slug}/{pid} has the bad status {st!r}')
                if p.get('rotate') not in (None, 0, 90, 180, 270):
                    fail(f'cemetery: {slug}/{pid} has the bad rotation {p.get("rotate")!r}')
                if p.get('straighten') is not None:
                    try:
                        st_deg = float(p.get('straighten'))
                    except (TypeError, ValueError):
                        st_deg = 999
                    if not -45 <= st_deg <= 45 or abs(st_deg) < 0.05:
                        fail(f'cemetery: {slug}/{pid} has the bad straightening {p.get("straighten")!r}')
                if st == 'linked':
                    hs_list = p.get('headstones') or []
                    if not hs_list:
                        fail(f'cemetery: {slug}/{pid} is linked but names no headstone')
                    for r in hs_list:
                        try:
                            ri = int(r)
                        except (TypeError, ValueError):
                            fail(f'cemetery: {slug}/{pid} has a bad headstone row {r!r}')
                            continue
                        if not 1 <= ri <= len(rows):
                            fail(f'cemetery: {slug}/{pid} names headstone row {r}, outside 1..{len(rows)}')
                if os.path.isdir(photo_repo):
                    for fn in (pid + '.jpg', pid + '-480.jpg'):
                        if not os.path.isfile(os.path.join(photo_repo, 'cemeteries', slug, fn)):
                            fail(f'cemetery: the picture repository has no cemeteries/{slug}/{fn}')
            effective_gids = {}
            for idx, h in enumerate(rows, 1):
                g1 = str(h.get('gid') or '')
                g2 = str(links.get(idx, {}).get('gid') or '')
                if g1 and g2 and g1 != g2:
                    fail(f'cemetery: {slug} row {idx} has two gids ({g1} and {g2})')
                gid = g1 or g2
                if gid:
                    if not re.fullmatch(r'I\d+', gid):
                        fail(f'cemetery: {slug} row {idx} has a malformed gid {gid}')
                    elif os.path.isdir(zelmer_dir) and not os.path.isfile(os.path.join(zelmer_dir, gid + '.json')):
                        fail(f'cemetery: {slug} row {idx} names {gid}, not in the Zelmer tree')
                    effective_gids[idx] = gid
            for idx, lk in links.items():
                person = str(lk.get('person') or '')
                if person and person not in people_slugs:
                    fail(f'cemetery: {slug} row {idx} names the person {person}, which has no people page')
                gid = str(lk.get('gid') or '')
                if gid and not re.fullmatch(r'I\d+', gid):
                    fail(f'cemetery: {slug} row {idx} has a malformed gid {gid}')
                if 'name' in lk and not str(lk.get('name') or '').strip():
                    fail(f'cemetery: {slug} row {idx} has an empty name override')
            shown = [(i, p) for i, p in enumerate(photos, 1) if str(p.get('status') or '') in ('linked', 'view')]
            n_cem_photos += len(shown)
            for base in ('places', os.path.join('de', 'orte')):
                page = os.path.join(SITE, base, c['place'], 'index.html')
                if not os.path.isfile(page):
                    fail(f'cemetery: no page {base}/{c["place"]}/ for the cemetery {slug}')
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = html.unescape(f.read())
                if 'id="cemetery"' not in built:
                    fail(f'cemetery: {base}/{c["place"]}/ has no cemetery section')
                    continue
                lang = 'de' if base.startswith('de') else 'en'
                acct = 'account_de' if lang == 'de' else 'account_en'
                if (c.get(acct) or '')[:60] not in built:
                    fail(f'cemetery: {base}/{c["place"]}/ does not carry the account of {slug}')
                for idx, h in enumerate(rows, 1):
                    lk = links.get(idx) or {}
                    want_name = str(lk.get('name') or h.get('name') or '')
                    if want_name and want_name not in built:
                        fail(f'cemetery: {base}/{c["place"]}/ does not carry the headstone {want_name}')
                for ex in sorted(excluded):
                    if ex in built:
                        fail(f'cemetery: {base}/{c["place"]}/ names the excluded file {ex}')
                for idx, gid in effective_gids.items():
                    if f'#/person/{gid}' not in built:
                        fail(f'cemetery: {base}/{c["place"]}/ has no link to the Zelmer person {gid}')
                for idx, lk in links.items():
                    person = str(lk.get('person') or '')
                    if person:
                        want = f'/{"de/personen" if lang == "de" else "people"}/{person}/'
                        if want not in built:
                            fail(f'cemetery: {base}/{c["place"]}/ has no link to the person page {want}')
                for n, p in shown:
                    pid = str(p['id'])
                    if f'id="photo-{pid}"' not in built:
                        fail(f'cemetery: {base}/{c["place"]}/ does not carry the photograph {pid}')
                    if f'/cemeteries/{slug}/{pid}-480.jpg' not in built:
                        fail(f'cemetery: {base}/{c["place"]}/ has no thumbnail address for {pid}')
                    if f'/cemeteries/{slug}/{pid}.jpg' not in built:
                        fail(f'cemetery: {base}/{c["place"]}/ has no large address for {pid}')
                    if str(p.get('status')) == 'linked':
                        if f'href="#photo-{pid}"' not in built:
                            fail(f'cemetery: {base}/{c["place"]}/ has no headstone link to {pid}')
                    else:
                        cap = str(p.get('caption_de' if lang == 'de' else 'caption_en') or '')
                        if cap and cap not in built:
                            fail(f'cemetery: {base}/{c["place"]}/ does not carry the caption of {pid}')
            # the addresses the cemetery had keep working
            for old in (os.path.join('places', 'cemeteries', slug), os.path.join('de', 'orte', 'friedhoefe', slug),
                        os.path.join('cemeteries', slug), os.path.join('de', 'friedhoefe', slug)):
                if not os.path.isfile(os.path.join(SITE, old, 'index.html')):
                    fail(f'cemetery: the old address /{old}/ does not redirect')
        print(f'  {len(cems)} cemetery sections, {n_cem_photos} photographs shown')

    # The editor's own photographs of places (docs/PLACE_PHOTOS_PLAN.md):
    # place_photos/<slug>/photos.yml entries with status view stand on the
    # place's page in both languages; their web copies exist in triebenfeld-photos
    # under places/<slug>/; the _pending group is kept for later texts and is
    # checked for its files but never appears on a page.
    pp_root = os.path.join(ROOT, 'place_photos')
    if os.path.isdir(pp_root):
        import yaml
        print('checking the place photographs...')
        photo_repo = os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
        pl_path = os.path.join(ROOT, 'site', '_data', 'places_pages.yml')
        place_slugs = set()
        if os.path.isfile(pl_path):
            with io.open(pl_path, encoding='utf-8') as f:
                place_slugs = set((yaml.safe_load(f) or {}).keys())
        n_place_photos = 0
        for slug in sorted(os.listdir(pp_root)):
            d = os.path.join(pp_root, slug)
            pp = os.path.join(d, 'photos.yml')
            if not os.path.isdir(d) or not os.path.isfile(pp):
                continue
            with io.open(pp, encoding='utf-8') as f:
                photos = yaml.safe_load(f) or []
            seen_ids = set()
            for p in photos:
                pid = str(p.get('id') or '')
                if not pid:
                    fail(f'place photos: {slug}/photos.yml has an entry without an id')
                    continue
                if pid in seen_ids:
                    fail(f'place photos: {slug}/photos.yml repeats the id {pid}')
                seen_ids.add(pid)
                st = str(p.get('status') or 'unassigned')
                if st not in ('unassigned', 'view', 'hidden'):
                    fail(f'place photos: {slug}/{pid} has the bad status {st!r}')
                if p.get('rotate') not in (None, 0, 90, 180, 270):
                    fail(f'place photos: {slug}/{pid} has the bad rotation {p.get("rotate")!r}')
                if p.get('straighten') is not None:
                    try:
                        st_deg = float(p.get('straighten'))
                    except (TypeError, ValueError):
                        st_deg = 999
                    if not -45 <= st_deg <= 45 or abs(st_deg) < 0.05:
                        fail(f'place photos: {slug}/{pid} has the bad straightening {p.get("straighten")!r}')
                if os.path.isdir(photo_repo):
                    for fn in (pid + '.jpg', pid + '-480.jpg'):
                        if not os.path.isfile(os.path.join(photo_repo, 'places', slug, fn)):
                            fail(f'place photos: the picture repository has no places/{slug}/{fn}')
            shown = [p for p in photos if str(p.get('status') or '') == 'view']
            if not slug.startswith('_'):
                if slug not in place_slugs:
                    fail(f'place photos: {slug} has no place page')
                    continue
                n_place_photos += len(shown)
                for base in ('places', os.path.join('de', 'orte')):
                    page = os.path.join(SITE, base, slug, 'index.html')
                    if not os.path.isfile(page):
                        fail(f'place photos: no page {base}/{slug}/')
                        continue
                    with io.open(page, encoding='utf-8') as f:
                        built = html.unescape(f.read())
                    if shown and 'id="photos"' not in built:
                        fail(f'place photos: {base}/{slug}/ has no photographs section')
                    lang = 'de' if base.startswith('de') else 'en'
                    for p in shown:
                        pid = str(p['id'])
                        if f'id="photo-{pid}"' not in built:
                            fail(f'place photos: {base}/{slug}/ does not carry the photograph {pid}')
                        if f'/places/{slug}/{pid}-480.jpg' not in built:
                            fail(f'place photos: {base}/{slug}/ has no thumbnail address for {pid}')
                        if f'/places/{slug}/{pid}.jpg' not in built:
                            fail(f'place photos: {base}/{slug}/ has no large address for {pid}')
                        cap = str(p.get('caption_de' if lang == 'de' else 'caption_en') or '').strip()
                        if lang == 'de' and not cap:
                            cap = str(p.get('caption_en') or '').strip()
                        if cap and cap not in built:
                            fail(f'place photos: {base}/{slug}/ does not carry the caption of {pid}')
                        tpl, ten = p.get('text_pl'), p.get('text_en')
                        if bool(tpl) != bool(ten):
                            fail(f'place photos: {slug}/{pid} has only one of text_pl and text_en')
                        if tpl or ten:
                            if f'id="inscription-{pid}"' not in built:
                                fail(f'place photos: {base}/{slug}/ has no inscription block for {pid}')
                            for key in ('text_pl', 'text_en'):
                                items = p.get(key) or []
                                if isinstance(items, str):
                                    items = [items]
                                for item in items:
                                    if str(item) not in built:
                                        fail(f'place photos: {base}/{slug}/ does not carry the {key} text of {pid}')
                    for p in photos:
                        if str(p.get('status') or '') in ('unassigned', 'hidden'):
                            if f'id="photo-{p.get("id")}"' in built:
                                fail(f'place photos: {base}/{slug}/ carries the hidden photograph {p.get("id")}')
        print(f'  {n_place_photos} place photographs shown')

    # The names and map numbers of the Heimatkarte of Olchowo and Mały Las
    # (reference/photos/heimatkarte_names.yml): on both place pages in both
    # languages, with every name the editor transcribed.
    hk_path = os.path.join(ROOT, 'reference', 'photos', 'heimatkarte_names.yml')
    if os.path.isfile(hk_path):
        import yaml
        with io.open(hk_path, encoding='utf-8') as f:
            hk = yaml.safe_load(f) or {}
        print('checking the Heimatkarte names table...')
        n_hk = 0
        for slug in hk.get('places') or []:
            for base in ('places', os.path.join('de', 'orte')):
                page = os.path.join(SITE, base, slug, 'index.html')
                if not os.path.isfile(page):
                    fail(f'Heimatkarte names: no page {base}/{slug}/')
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = html.unescape(f.read())
                if 'id="heimatkarte-names"' not in built:
                    fail(f'Heimatkarte names: {base}/{slug}/ has no names table')
                    continue
                for row in hk.get('rows') or []:
                    for cell in row:
                        if cell and str(cell) != '?' and str(cell) not in built:
                            fail(f'Heimatkarte names: {base}/{slug}/ does not carry {cell}')
                n_hk += 1
        print(f'  {n_hk} place pages carry the Heimatkarte names table')

    # The maps in the edition (docs/MAPS_SITE_PLAN.md): every map with
    # in_project: true has its viewer page in both languages and carries its
    # tiles' address and its labels; every label's crop is in the site; the
    # Maps page names every map; and every label a gazetteer entry names
    # exists on that map, every map a gazetteer entry names in the register.
    mp_data = os.path.join(ROOT, 'site', '_data', 'maps.yml')
    if os.path.isfile(mp_data):
        import yaml
        with io.open(mp_data, encoding='utf-8') as f:
            mp_maps = yaml.safe_load(f) or {}
        with io.open(os.path.join(ROOT, 'reference', 'maps.yml'),
                     encoding='utf-8') as f:
            reg_maps = (yaml.safe_load(f) or {}).get('maps') or {}
        gaz_slugs = set()
        gz_dir = os.path.join(ROOT, 'reference', 'gazetteer')
        for fn in os.listdir(gz_dir):
            if fn.endswith('.yml'):
                with io.open(os.path.join(gz_dir, fn), encoding='utf-8') as f:
                    g = yaml.safe_load(f) or {}
                gaz_slugs.add(g.get('register') or g.get('slug') or fn[:-4])
        print('checking the map pages...')
        for slug, m in mp_maps.items():
            for base in ('maps', os.path.join('de', 'karten')):
                page = os.path.join(SITE, base, slug, 'index.html')
                if not os.path.isfile(page):
                    fail(f'map page: no page {base}/{slug}/')
                    continue
                with io.open(page, encoding='utf-8') as f:
                    built = f.read()
                if (m.get('tiles') or '') not in built:
                    fail(f"map page: {base}/{slug}/ does not carry its "
                         "tiles' address")
                for l in m.get('labels') or []:
                    if f'data-label="{l["id"]}"' not in built:
                        fail(f"map page: {base}/{slug}/ does not carry the "
                             f"mark {l['id']}")
            for l in m.get('labels') or []:
                if l.get('role') == 'boundary':
                    continue   # a stretch of the boundary walk is a line, it has no crop
                crop = l.get('crop') or ''
                fp =os.path.join(ROOT, 'site', *crop.strip('/').split('/'))
                if not os.path.isfile(fp):
                    fail(f"map {slug}: the crop of {l['id']} is not there: "
                         f'{crop}')
                if l.get('place') and l['place'] not in gaz_slugs:
                    fail(f"map {slug}: label {l['id']} names {l['place']}, "
                         'which the gazetteer does not carry')
            # a map stands on the Maps page; a plan stands in the plans index and on the page of every place it
            # shows (the editor, 2026-12-19); a plan with on_maps_page: true stands on the Maps page too
            if m.get('on_maps_page'):
                list_page = os.path.join(SITE, 'maps', 'index.html')
                if os.path.isfile(list_page):
                    with io.open(list_page, encoding='utf-8') as f:
                        lp = html.unescape(f.read())
                    if (m.get('cited_as') or '') not in lp:
                        fail(f'maps: /maps/ does not carry {slug}')
            if m.get('collection') == 'plan':
                for base_dir, idx in (('maps', 'plans'), (os.path.join('de', 'karten'), 'plaene')):
                    pp = os.path.join(SITE, base_dir, idx, 'index.html')
                    if not os.path.isfile(pp):
                        fail(f'plans: no plans index at {base_dir}/{idx}/')
                        continue
                    with io.open(pp, encoding='utf-8') as f:
                        if (m.get('cited_as') or '') not in html.unescape(f.read()):
                            fail(f'plans: the plans index {base_dir}/{idx}/ does not carry {slug}')
                for ps in (m.get('subject') or []):
                    for place_base in ('places', os.path.join('de', 'orte')):
                        pp = os.path.join(SITE, place_base, ps, 'index.html')
                        if not os.path.isfile(pp):
                            fail(f'plans: {slug} shows {ps}, which has no page {place_base}/{ps}/')
                            continue
                        with io.open(pp, encoding='utf-8') as f:
                            if (m.get('cited_as') or '') not in html.unescape(f.read()):
                                fail(f'plans: the page {place_base}/{ps}/ does not carry the plan {slug}')
        # the gazetteer's side: every map an entry names is in the register,
        # and every label it names is on that map
        gz_dir = os.path.join(ROOT, 'reference', 'gazetteer')
        for fn in sorted(os.listdir(gz_dir)):
            if not fn.endswith('.yml'):
                continue
            with io.open(os.path.join(gz_dir, fn), encoding='utf-8') as f:
                g = yaml.safe_load(f) or {}
            for item in (g.get('maps') or []):
                mk = item.get('map')
                if mk not in reg_maps:
                    fail(f"gazetteer {g.get('slug')}: names the map {mk!r}, "
                         'which reference/maps.yml does not carry')
                    continue
                if item.get('label'):
                    lp = os.path.join(ROOT, 'maps', mk, 'labels.yml')
                    ids = set()
                    if os.path.isfile(lp):
                        with io.open(lp, encoding='utf-8') as f:
                            ids = {lb['id'] for lb in
                                   (yaml.safe_load(f).get('labels') or [])}
                    if item['label'] not in ids:
                        fail(f"gazetteer {g.get('slug')}: names the label "
                             f"{item['label']}, which {mk} does not carry")
        print(f'  {len(mp_maps)} maps in the edition, '
              f'{sum(len(m.get("labels") or []) for m in mp_maps.values())} '
              'labels on them')

    # The Sources overview (2026-10-27): the archive list lives at
    # /sources/archive/ (and /de/quellen/archiv/) and carries every holding,
    # the overview page names the four kinds of source, in both languages.
    with io.open(os.path.join(ROOT, 'site', '_data', 'units.yml'),
                 encoding='utf-8') as f:
        units = yaml.safe_load(f) or []
    for base in (os.path.join('sources', 'archive'),
                 os.path.join('de', 'quellen', 'archiv')):
        page = os.path.join(SITE, base, 'index.html')
        if not os.path.isfile(page):
            fail(f'sources: no archive list at {os.path.join(base, "index.html")}')
            continue
        with io.open(page, encoding='utf-8') as f:
            built = html.unescape(f.read())
        # a holding listed with the literature (unit.yml listed_in) is on the
        # Literature list instead, and not on this one
        missing = [u['slug'] for u in units
                   if u.get('listed_in') != 'literature' and u['slug'] not in built]
        if missing:
            fail('sources: the archive list does not carry '
                 + ', '.join(missing[:4]))
    for base, lbase in (('literature', 'literature'), (os.path.join('de', 'literatur'), 'literatur')):
        page = os.path.join(SITE, base, 'index.html')
        if os.path.isfile(page):
            with io.open(page, encoding='utf-8') as f:
                lp = html.unescape(f.read())
            for u in units:
                if u.get('listed_in') == 'literature' and f'id="{u["slug"]}"' not in lp:
                    fail(f'sources: /{base}/ does not carry the holding {u["slug"]}')
    for base in ('sources', os.path.join('de', 'quellen')):
        page = os.path.join(SITE, base, 'index.html')
        if not os.path.isfile(page):
            fail(f'sources: no overview page at /{base}/')
            continue
        with io.open(page, encoding='utf-8') as f:
            ov = html.unescape(f.read())
        for anchor in ('id="archival"', 'id="newspapers"', 'id="photographs"',
                       'id="literature"', 'id="maps"'):
            if anchor not in ov:
                fail(f'sources: /{base}/ has no {anchor[3:]} section')

    # The Timeline page (2026-11-07: the eras and the timeline are one page,
    # /timeline/ and /de/zeitleiste/; /eras/ is a redirect): every era that has
    # documents has its section there, carrying its label and the link to its
    # documents on the browse page.
    with io.open(os.path.join(ROOT, 'site', '_data', 'eras.yml'),
                 encoding='utf-8') as f:
        eras = yaml.safe_load(f) or []
    print('checking the timeline page...')
    for base in ('timeline', os.path.join('de', 'zeitleiste')):
        page = os.path.join(SITE, base, 'index.html')
        if not os.path.isfile(page):
            fail(f'timeline: no page at /{base}/')
            continue
        with io.open(page, encoding='utf-8') as f:
            built = html.unescape(f.read())
        for e in eras:
            if not e.get('count'):
                continue
            label = e.get('label_de' if base.startswith('de') else 'label_en')
            if label not in built:
                fail(f'timeline: /{base}/ does not carry the era {e["slug"]}')
            if f'?era={e["slug"]}' not in built:
                fail(f'timeline: /{base}/ does not link the documents of '
                     f'{e["slug"]}')
    print(f'  {sum(1 for e in eras if e.get("count"))} eras on the page')

    # The hand-made links (literature/links.yml), on both sides: each passage's
    # box links each document, and each document's page links each passage.
    links_data = os.path.join(ROOT, 'site', '_data', 'literature_links.yml')
    if os.path.isfile(links_data):
        import yaml
        with io.open(links_data, encoding='utf-8') as f:
            per_doc = yaml.safe_load(f) or {}
        with io.open(os.path.join(ROOT, 'dataset', 'letters.json'), encoding='utf-8') as f:
            permalink = {r['uid']: r['permalink'] for r in json.load(f)}
        n = 0
        for uid, lns in per_doc.items():
            doc_page = os.path.join(SITE, permalink[uid].strip('/'), 'index.html')
            with io.open(doc_page, encoding='utf-8') as f:
                doc_html = f.read()
            for ln in lns:
                for w in ln['works']:
                    for base in ('literature', os.path.join('de', 'literatur')):
                        with io.open(os.path.join(SITE, base, w['work'], 'index.html'),
                                     encoding='utf-8') as f:
                            work_html = f.read()
                        for pg in w['pages']:
                            n += 1
                            sec = work_html.split(f'id="p-{pg["key"]}"', 1)[-1].split('</section>', 1)[0]
                            if f'href="{BASEURL}{permalink[uid]}"' not in sec:
                                fail(f"literature: {base}/{w['work']}/#p-{pg['key']} does not link {uid}")
                            if f'/literature/{w["work"]}/#p-{pg["key"]}"' not in doc_html:
                                fail(f"literature: {uid}'s page does not link {w['work']}/#p-{pg['key']}")
        print(f'  {n} hand-made links checked on both sides ({len(per_doc)} documents)')

    # The cross-holding connections (reference/connections.yml), on both
    # sides: each participant's page links every other participant of each of
    # its connections (docs/CONNECTIONS.md).
    conns_data = os.path.join(ROOT, 'site', '_data', 'connections.yml')
    if os.path.isfile(conns_data):
        import yaml
        with io.open(conns_data, encoding='utf-8') as f:
            per_doc = yaml.safe_load(f) or {}
        with io.open(os.path.join(ROOT, 'dataset', 'letters.json'), encoding='utf-8') as f:
            permalink = {r['uid']: r['permalink'] for r in json.load(f)}
        n = 0
        for uid, cns in per_doc.items():
            doc_page = os.path.join(SITE, permalink[uid].strip('/'), 'index.html')
            with io.open(doc_page, encoding='utf-8') as f:
                doc_html = f.read()
            for cn in cns:
                for o in cn['others']:
                    n += 1
                    if f'href="{BASEURL}{o["permalink"]}"' not in doc_html:
                        fail(f'connections: {uid}\'s page does not link {o["uid"]} '
                             f'({cn["id"]})')
        print(f'  {n} cross-holding connections checked on both sides '
              f'({len(per_doc)} documents)')

    # "Related documents" (site/_data/related.yml, pipeline/build/related_site.py;
    # the editor, 2026-12-01): each entry's links and both sentences stand on the
    # document's page, the list is closed, and what a link points to exists.
    rel_data = os.path.join(ROOT, 'site', '_data', 'related.yml')
    if os.path.isfile(rel_data):
        import yaml
        with io.open(rel_data, encoding='utf-8') as f:
            per_doc = yaml.safe_load(f) or {}
        with io.open(os.path.join(ROOT, 'dataset', 'letters.json'), encoding='utf-8') as f:
            permalink = {r['uid']: r['permalink'] for r in json.load(f)}
        targets, n = {}, 0

        def target_html(path):
            if path not in targets:
                fp = os.path.join(SITE, path.strip('/'), 'index.html')
                targets[path] = io.open(fp, encoding='utf-8').read() if os.path.isfile(fp) else None
            return targets[path]

        for uid, link in permalink.items():
            page_html = io.open(os.path.join(SITE, link.strip('/'), 'index.html'), encoding='utf-8').read()
            sec = page_html.partition('<section class="related-docs">')[2].partition('</section>')[0]
            if bool(sec) != (uid in per_doc):
                fail(f'related: {uid} has entries and no list, or a list and no entries')
                continue
            if re.search(r'<details[^>]*open', sec):
                fail(f'related: the list of {uid} is not closed')
            sec = html.unescape(sec)
            for e in per_doc.get(uid, []):
                if f'data-en="{e["en"]}"' not in sec or f'data-de="{e["de"]}"' not in sec:
                    fail(f'related: {uid} lacks the sentence "{e["en"][:60]}"')
                for ln in e['links']:
                    n += 1
                    if f'href="{BASEURL}{ln["url"]}"' not in sec:
                        fail(f'related: {uid} does not link {ln["url"]}')
                    for u in (ln['url'], ln.get('url_de') or ln['url']):
                        path, _, anchor = u.partition('#')
                        t = target_html(path)
                        if t is None or (anchor and f'id="{anchor}"' not in t):
                            fail(f'related: {uid} links {u}, which is not there')
        print(f'  {n} related links checked ({len(per_doc)} documents)')
        # the sentences' form (the editor, 2026-12-05; HOUSE_STYLE, "References"
        # and "No lists strung together with colons"): never "The ...", at most
        # forty words, no colon but before a quotation
        seen = set()
        for uid, entries in per_doc.items():
            for e in entries:
                s = ' '.join(e['en'].split())
                if s in seen:
                    continue
                seen.add(s)
                if s.startswith('The '):
                    fail(f'related: a sentence begins "The": "{s[:70]}"')
                if len(s.split()) > 40:
                    fail(f'related: a sentence of {len(s.split())} words (40 at most): "{s[:70]}"')
                # a quoted title (a timeline event's) is checked with the timeline below
                if re.search(r'\w: (?!["„“\'])', re.sub(r'"[^"]*"', '""', s)):
                    fail(f'related: a sentence strings clauses with a colon: "{s[:70]}"')

    # The timeline's titles and notes string no clauses with a colon (the
    # editor, 2026-12-05; HOUSE_STYLE, "No lists strung together with colons")
    import yaml
    with io.open(os.path.join(ROOT, 'site', '_data', 'timeline.yml'), encoding='utf-8') as f:
        for ev in yaml.safe_load(f) or []:
            for fld in ('title', 'title_de', 'note', 'note_de'):
                s = re.sub(r'["„“][^"“”]*["“”]', '""', ev.get(fld) or '')
                if re.search(r'\w: (?!["„“\'])', s):
                    fail(f'timeline: {ev.get("id")} {fld} strings clauses with a colon')

    # No readers' page calls the project "the edition" / "die Edition" (the
    # editor, 2026-12-05, Person 5). A printed edition ("the edition of 1931",
    # "der Edition der großpolnischen Urkunden") is followed by "of"/"der" and
    # passes; the to-do page is the editor's own and is not checked.
    ed_pat = re.compile(r"(?i)\bthe edition(?:'s|’s)?\b(?! of )|\b(?:die|der) Edition\b(?! der | des | von )")
    ed_hits = []
    for dirpath, _, filenames in os.walk(SITE):
        if os.sep + 'todo' in dirpath:
            continue
        for fn in filenames:
            if not fn.endswith('.html'):
                continue
            with io.open(os.path.join(dirpath, fn), encoding='utf-8') as f:
                t = f.read()
            t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
            t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))
            for m in ed_pat.finditer(t):
                ed_hits.append(f'{os.path.relpath(dirpath, SITE)}: "...{t[max(0, m.start() - 40):m.end() + 20]}..."')
    for h in ed_hits[:10]:
        fail(f'"the edition" on a readers\' page: {h}')

    # ---- the places (docs/PLACES_PLAN.md, section 8) ----------------------
    # Every place of the index has its page in both languages; no built page
    # links the old estate anchors; the index itself is intact.
    import yaml as _yaml
    idx_path = os.path.join(SITE, '_data', 'places_index.yml')
    if os.path.isfile(idx_path):
        with io.open(idx_path, encoding='utf-8') as f:
            _idx = _yaml.safe_load(f) or {}
        _rows = (_idx.get('tier1') or []) + (_idx.get('tier2') or [])
        _n = 0
        for _r in _rows:
            for base in ('places', os.path.join('de', 'orte')):
                p = os.path.join(SITE, base, _r['slug'], 'index.html')
                if not os.path.isfile(p):
                    fail(f"places: no page {base}/{_r['slug']}/")
                    continue
                _n += 1
                with io.open(p, encoding='utf-8') as f:
                    _html = f.read()
                if '<h1' not in _html:
                    fail(f"places: {_r['slug']}'s page has no heading")
        # the estate anchors are gone; their links retargeted to the pages
        _estate_links = 0
        for root, dirs, files in os.walk(SITE):
            for fn in files:
                if fn.endswith('.html'):
                    p = os.path.join(root, fn)
                    with io.open(p, encoding='utf-8', errors='ignore') as f:
                        if '#estate-' in f.read():
                            _estate_links += 1
        if _estate_links:
            fail(f'places: {_estate_links} built pages still link the old '
                 '#estate- anchors')
        print(f'  {_n} place pages checked in both languages, '
              'no estate anchors left')

    # ---- the Places lists in alphabetical order -----------------------------
    # (the editor, 2026-11-24: kept alphabetical whatever order places are
    # added in; the order is made by build_site_data with pipeline/placesort.py)
    print('checking the Places lists are alphabetical...')
    sys.path.insert(0, ROOT)
    from pipeline.placesort import place_sort_key as _psk
    import yaml as _yaml
    with open(os.path.join(ROOT, 'site', '_data', 'places_index.yml'), encoding='utf-8') as _fh:
        _pidx = _yaml.safe_load(_fh)
    for _tier in ('tier1', 'tier2'):
        _names = [r['name'] for r in _pidx.get(_tier) or []]
        if _names != sorted(_names, key=_psk):
            fail(f'places: {_tier} is not in alphabetical order; run build_site_data.py')
    print('  both lists in order')

    # ---- links that would miss the live site's prefix ----------------------
    # The live site is served under /triebenfeld-letters (pages.yml builds with
    # --baseurl); this check runs on a local build with an empty baseurl, so a
    # root-relative link written plainly in a page source (or inside a raw
    # block) looks fine here and 404s live (2026-11-24: the place entries'
    # citations and fourteen glossary links of the era pages). Every internal
    # link in a source page must go through relative_url.
    print('checking for links that bypass relative_url...')
    import glob as _glob
    _bad = []
    for _f in (_glob.glob(os.path.join(SITE_SRC, '**', '*.md'), recursive=True)
               + _glob.glob(os.path.join(SITE_SRC, '**', '*.html'), recursive=True)):
        # node_modules: libraries installed for the genealogy explorer; git-ignored,
        # never published, and their own READMEs carry links that are theirs
        if (os.sep + '_site' + os.sep in _f or os.sep + 'vendor' + os.sep in _f
                or os.sep + 'node_modules' + os.sep in _f):
            continue
        with open(_f, encoding='utf-8', errors='replace') as _fh:
            _txt = _fh.read()
        for _m in re.finditer(r'\]\((/[a-z][^)\s]*)\)|href="(/[a-z][^"]*)"', _txt):
            _bad.append(f'{os.path.relpath(_f, SITE_SRC)}: {_m.group(0)[:70]}')
    if _bad:
        fail(f'{len(_bad)} link(s) bypass relative_url and would 404 on the live site, '
             f'e.g. {_bad[:3]}')
    else:
        print('  every internal link in the page sources goes through relative_url')

    # ---- the places' coordinates -------------------------------------------
    # every place of the Places page has a position or a recorded reason, and
    # site/_data/place_coords.yml is current (pipeline/places/coords.py)
    print('checking the places\' coordinates...')
    sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'places'))
    import coords as _coords
    _ctext, _cmiss, _cstale = _coords.build()
    if _cmiss:
        fail('places: no position and no reason in reference/place_coords_unplaced.yml: '
             + '; '.join(_cmiss[:10]))
    if _cstale:
        fail('places: placed but still listed as unplaced: ' + ', '.join(_cstale))
    _cout = os.path.join(ROOT, 'site', '_data', 'place_coords.yml')
    if not os.path.isfile(_cout) or io.open(_cout, encoding='utf-8').read() != _ctext:
        fail('places: site/_data/place_coords.yml is stale - run python3 pipeline/places/coords.py')

    # ---- the year range of the search bar ---------------------------------
    # The range selector's limits are the earliest and latest year of anything
    # the site holds: documents, newspapers, literature, maps. They are written
    # into site/_data/stats.yml (year_min / year_max) by search_indexes.py. New
    # material that widens the range would otherwise be unreachable in the
    # selector, so the built limits must equal the data's own.
    print('checking the search bar\'s year range...')
    import yaml as _y
    _years = []
    _idx_dir = os.path.join(SITE, 'assets')
    for _fn in ('search-index.json', 'search-newspapers.json', 'search-literature.json', 'search-maps.json'):
        _p = os.path.join(_idx_dir, _fn)
        if not os.path.isfile(_p):
            fail(f'search: assets/{_fn} is missing from the built site - run '
                 'python3 pipeline/build/search_indexes.py (and build_site_data.py), then jekyll build')
            continue
        with io.open(_p, encoding='utf-8') as f:
            _rows = json.load(f)
        _years += [int(r['year']) for r in _rows if str(r.get('year') or '').isdigit()]
    # the same years again from the data the lists are built from, so an index
    # file left stale is caught as well as stale limits
    _src = []
    for _fn, _key in (('newspapers.yml', 'year'), ('literature.yml', 'year'), ('maps_list.yml', 'year')):
        with io.open(os.path.join(ROOT, 'site', '_data', _fn), encoding='utf-8') as f:
            _src += [int(r[_key]) for r in (_y.safe_load(f) or []) if str(r.get(_key) or '').isdigit()]
    with io.open(os.path.join(ROOT, 'site', '_data', 'stats.yml'), encoding='utf-8') as f:
        _stats = _y.safe_load(f)
    _src += [int(y['year']) for y in _stats.get('years', [])]
    if _years and _src:
        if min(_years) != min(_src) or max(_years) != max(_src):
            fail(f'search: the built indexes span {min(_years)}-{max(_years)} but the site data span '
                 f'{min(_src)}-{max(_src)} - run python3 pipeline/build/search_indexes.py to rebuild them')
        _lo, _hi = min(_years + _src), max(_years + _src)
        if _stats.get('year_min') != _lo or _stats.get('year_max') != _hi:
            fail(f'search: the year range selector is {_stats.get("year_min")}-{_stats.get("year_max")} '
                 f'but the material spans {_lo}-{_hi} - run python3 pipeline/build/search_indexes.py '
                 '(after build_site_data.py), then rebuild the site')
        _page = os.path.join(SITE, 'documents', 'index.html')
        if os.path.isfile(_page):
            with io.open(_page, encoding='utf-8') as f:
                _h = f.read()
            _m = re.search(r'id="yr" data-min="(\d+)" data-max="(\d+)"', _h)
            if not _m or (int(_m.group(1)), int(_m.group(2))) != (_lo, _hi):
                fail(f'search: the built /documents/ page offers the year range '
                     f'{_m.group(1) + "-" + _m.group(2) if _m else "none"}, the material spans {_lo}-{_hi} '
                     '- run python3 pipeline/build/search_indexes.py, then rebuild the site (jekyll build)')
        print(f'  year range {_lo}-{_hi} agrees with the data')

    # ---- the to-do list ---------------------------------------------------
    # reference/todo.yml is the one source; the page data and docs/TODO.md are built from it
    # (docs/TODO_PAGE_PLAN.md). A hand edit of either, an item left out of a rebuild, or a
    # link that no longer resolves fails the build.
    import subprocess
    _r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'todo', 'build_todo.py'), '--check'], capture_output=True, text=True)
    if _r.returncode != 0:
        fail('to-do list: ' + ' | '.join(l.strip() for l in (_r.stdout + _r.stderr).splitlines() if l.strip()))
    else:
        print('  to-do list: page data and docs/TODO.md agree with reference/todo.yml')
    _td = os.path.join(SITE, 'todo', 'index.html') if 'SITE' in globals() else ''
    if _td and os.path.isfile(_td):
        with io.open(_td, encoding='utf-8') as f:
            if 'name="robots" content="noindex"' not in f.read():
                fail('to-do list: the page /todo/ must carry noindex')

    # ---- the bibliography ----------------------------------------------------
    # /sources/bibliography/ is built from the records (pipeline/build/bibliography.py); a work, item or web
    # source with no entry in reference/bibliography.yml, an entry whose record is gone, or a page that is not
    # what the records give fails the build (the editor, 2026-12-19).
    _r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'build', 'bibliography.py'), '--check'], capture_output=True, text=True)
    if _r.returncode != 0:
        fail('bibliography: ' + ' | '.join(l.strip() for l in (_r.stdout + _r.stderr).splitlines() if l.strip()))
    else:
        print('  bibliography: the page agrees with the records')
    # every link on the site to an entry of the bibliography (a work's page, the glossary, the lists of works) has its anchor
    _bp = os.path.join(SITE, 'sources', 'bibliography', 'index.html')
    if os.path.isfile(_bp):
        with io.open(_bp, encoding='utf-8') as f:
            _ids = set(re.findall(r'id="(bib-[^"]+)"', f.read()))
        _missing = set()
        for _dp, _dn, _fn in os.walk(SITE):
            for _f in _fn:
                if _f.endswith('.html'):
                    with io.open(os.path.join(_dp, _f), encoding='utf-8') as f:
                        _missing |= {a for a in re.findall(r'/sources/bibliography/#(bib-[^"\s]+)"', f.read()) if a not in _ids}
        if _missing:
            fail('bibliography: links to entries that are not on the page: ' + ', '.join(sorted(_missing)[:10]))
        else:
            print('  bibliography: every link to an entry has its anchor')

    # ---- the reading guide's quotations ------------------------------------
    # Every Latin quotation of the court-books guide must stand in a transcription
    # (docs/COURT_RECORDS_GUIDE_PLAN.md, section 4, step 5): a correction of the text that the
    # guide quotes fails the build until the quotation follows it.
    _r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'guide', 'check_quotes.py')], capture_output=True, text=True)
    if _r.returncode != 0:
        fail('reading guide: ' + ' | '.join(l.strip() for l in _r.stdout.splitlines() if 'MISSING' in l))
    else:
        print('  reading guide: every Latin quotation stands in its transcription')

    # ---- set-apart voices (the editor, 2026-12-17) ---------------------------
    # A voice file (office_notes, margin_notes, hand_notes, issuing_notes) that lists a block the
    # text no longer has, or more blocks than the English labels, means a second writer or an
    # office's note running on with the main text. pipeline/review/voice_audit.py has the other,
    # heuristic checks (marks the files do not list, catchwords); only these two are exact.
    print('checking the set-apart voices...')
    sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'review'))
    import voice_audit as _va
    _bad = 0
    for _u in sorted(os.listdir(os.path.join(ROOT, 'units'))):
        _res = _va.unit_findings(_u)
        if _res is None:
            continue
        for _row in _res[0]:
            if _row['check'] in ('stale-block', 'label-missing'):
                fail(f"voices {_u}: {_row['check']}: {_row['detail']}")
                _bad += 1
    # A correction of the English that inserts text can apply again at every run of english_forms.py
    # when a later correction changes what it checks against (Nr. 3705, APP 53/71/0/-/57, 2026-12-19):
    # the same label and paragraph then stand several times on one page.
    import re as _re, yaml as _yy
    _lab = _re.compile(r'^\[(Written by the receiving office|Written in the margin|Written in another hand'
                       r'|Issuing office|The document continues):\]$')
    for _f in sorted(os.listdir(os.path.join(ROOT, 'site', '_data', 'translations'))):
        if not _f.endswith('.yml'):
            continue
        _d = _yy.safe_load(open(os.path.join(ROOT, "site", "_data", "translations", _f), encoding="utf-8")) or {}
        for _s in _d.get('segments') or []:
            _ps = [x.strip() for x in _re.split(r'\n\s*\n', _s.get('en') or '') if x.strip()]
            _seen = set()
            for _i, _p in enumerate(_ps[:-1]):
                if _lab.match(_p):
                    if (_p, _ps[_i + 1]) in _seen:
                        fail(f"voices {_f[:-4]} page {_s.get('page')}: the label {_p} and the paragraph after it "
                             f"stand twice (a correction of the English applied again?)")
                        _bad += 1
                        break
                    _seen.add((_p, _ps[_i + 1]))
    if not _bad:
        print('  every voice block is in the text and labelled in the English, none twice')

    # ---- every page of a translated document has its English ------------------
    # The editor's rule, 2026-12-24: a dropped page fails the build. The
    # publisher once left six pages out and every check still passed.
    import csv as _pc
    import re as _px
    import glob as _pg
    import yaml as _py
    _short, _docs = 0, 0
    for _pp in sorted(_pg.glob(os.path.join(ROOT, 'dataset', 'units', '*', 'pages.csv'))):
        _slug = os.path.basename(os.path.dirname(_pp))
        _want = {}
        with open(_pp, encoding='utf-8-sig', newline='') as _fh:
            for _r in _pc.DictReader(_fh):
                if (_r['reading'] or '').strip():
                    _want.setdefault(_r['letter_id'], []).append(_r['page'])
        for _lid, _ps in _want.items():
            _m = _px.match(r'(\d+)(\D*)$', _lid)
            _names = [_lid] + ([_m.group(1).zfill(3) + _m.group(2), _lid.zfill(4)] if _m else [])
            _tf = next((_f for _f in (os.path.join(ROOT, 'site', '_data', 'translations', f'{_slug}-{_x}.yml')
                                      for _x in _names) if os.path.isfile(_f)), None)
            if not _tf:
                continue
            _docs += 1
            with open(_tf, encoding='utf-8') as _fh:
                _have = {str(_s['page']) for _s in _py.safe_load(_fh)['segments']}
            _miss = [_x for _x in _ps if _x not in _have]
            if _miss:
                fail(f"translation {os.path.basename(_tf)}: no English for page(s) {', '.join(_miss)} "
                     f"(held back by publish_translations.py?)")
                _short += 1
    if not _short:
        print(f'  every page of {_docs} translated documents has its English')

    # ---- the search over every name (the editor, 2026-12-25) ---------------
    # "It should be possible to search for all names": the People page's list of names without an
    # entry must be there and agree with the documents and entries it was made from.
    import json as _nj
    with open(os.path.join(ROOT, 'site', 'assets', 'search-names.json'), encoding='utf-8') as _fh:
        _nm = _nj.load(_fh)
    with open(os.path.join(ROOT, 'site', 'assets', 'cards.json'), encoding='utf-8') as _fh:
        _uids = {_c['uid'] for _c in _nj.load(_fh)}
    with open(os.path.join(ROOT, 'site', '_data', 'people.yml'), encoding='utf-8') as _fh:
        _slugs = {_p['slug'] for _p in _py.safe_load(_fh)}
    _bad = [_o[0] for _o in _nm['others'] if not _o[2] or set(_o[2]) - _uids]
    _old = sorted(set(_nm['forms']) - _slugs)
    if not _nm['others'] or _bad or _old:
        fail(f'search-names.json is out of date (run pipeline/build/search_indexes.py): {(_bad + _old)[:8]}')
    else:
        print(f"  the People page's search holds {len(_nm['others'])} names without an entry")

    # ---- summary ----------------------------------------------------------
    print()
    if failures:
        print(f'FAILED - {len(failures)} problem(s)')
        sys.exit(1)
    print('ALL CHECKS PASSED')
    print(f'  {len(by_uid)} documents, text verified character-exact')
    print(f'  {checked} internal links resolve')
    print('  no external network dependencies')


if __name__ == '__main__':
    main()
