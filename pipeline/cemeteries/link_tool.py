# -*- coding: utf-8 -*-
"""The cemetery photographs: link photographs to headstones and stones to people.

    python pipeline/cemeteries/link_tool.py [--port 4180]

Serves a local page (http://127.0.0.1:4180/) in the browser. Every action is
saved straight to cemeteries/<slug>/photos.yml or links.yml; a closed tab loses
nothing. The originals on the drive are only read. Nothing on the live site is
changed until the site is rebuilt and published.

Photos:   status unassigned | linked (headstones: [row numbers]) | view | hidden
Links:    links.yml, headstones: {<row>: {gid: I####, person: <people slug>, name: <display name>}}
          A gid already in headstones.yml is shown and never overwritten. A name here is
          the editor's correction; the survey reading in headstones.yml stays untouched.
          added: [{name, born, died, note}] are the editor's new person entries, appended
          after the surveyed rows; their row numbers follow the last row of headstones.yml.
"""
import argparse, io, json, os, re, struct, sys, tempfile, unicodedata
from difflib import SequenceMatcher
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import prepare_photos  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, 'pipeline', 'photos'))
import store  # noqa: E402

CEM = os.path.join(ROOT, 'cemeteries')
REPO = os.environ.get('TRIEBENFELD_PHOTOS') or os.path.join(os.path.dirname(ROOT), 'triebenfeld-photos')
PEOPLE_DIR = os.path.join(ROOT, 'site', 'genealogy', 'zelmer', 'data', 'people')
PEOPLE_YML = os.path.join(ROOT, 'site', '_data', 'people.yml')
SITE_URL = 'https://takaji10.github.io/triebenfeld-letters'
UI = os.path.join(HERE, 'link_tool.html')

_lock = __import__('threading').Lock()
_cache = {}


def norm(s):
    s = str(s or '').lower()
    for a, b in (('ł', 'l'), ('ø', 'o'), ('ß', 'ss'), ('đ', 'd'), ('æ', 'ae'), ('œ', 'oe')):
        s = s.replace(a, b)
    s = unicodedata.normalize('NFKD', s)
    s = s.encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'[^a-z0-9 ]+', ' ', s)


def years(s):
    return [int(y) for y in re.findall(r'(?:1[6-9]\d\d|20\d\d)', str(s or ''))]


_MONTHS = {'JAN': 'Jan', 'FEB': 'Feb', 'MAR': 'Mar', 'APR': 'Apr', 'MAY': 'May', 'JUN': 'Jun',
           'JUL': 'Jul', 'AUG': 'Aug', 'SEP': 'Sep', 'OCT': 'Oct', 'NOV': 'Nov', 'DEC': 'Dec'}


def pretty_date(raw):
    """Readable form of a Gramps date string: '23 MAY 1933' -> '23 May 1933'."""
    s = ' '.join(str(raw or '').split())
    if not s:
        return ''
    s = re.sub(r'\bBET\s+(\S+)\s+AND\s+(\S+)\b', lambda m: m.group(1) + '–' + m.group(2), s)
    words = []
    for w in s.split():
        u = w.upper()
        if u in _MONTHS:
            words.append(_MONTHS[u])
        elif u == 'ABT':
            words.append('about')
        elif u == 'EST':
            words.append('est.')
        elif u == 'BEF':
            words.append('before')
        elif u == 'AFT':
            words.append('after')
        elif u == 'CAL' or u == 'CIRCA':
            words.append('circa')
        else:
            words.append(w)
    return ' '.join(words)


def load_people():
    if 'people' not in _cache:
        with open(PEOPLE_YML, encoding='utf-8') as f:
            people = yaml.safe_load(f) or []
        _cache['people'] = people
        _cache['people_by_slug'] = {p['slug']: p for p in people}
        _cache['people_norm'] = {
            p['slug']: norm(' '.join(str(p.get(k) or '') for k in
                                     ('heading', 'heading_de', 'name', 'slug', 'life')))
            for p in people}
    return _cache['people']


def load_zelmer():
    if 'zelmer' not in _cache:
        out = []
        for fn in sorted(os.listdir(PEOPLE_DIR)):
            if not fn.endswith('.json'):
                continue
            with open(os.path.join(PEOPLE_DIR, fn), encoding='utf-8') as f:
                p = json.load(f)
            by = dy = None
            born = died = ''
            for ev in p.get('events') or []:
                d = ev.get('date') or {}
                y = d.get('y')
                try:
                    y = int(y) if y is not None else None
                except (TypeError, ValueError):
                    y = None
                if ev.get('tag') == 'BIRT':
                    born = pretty_date(d.get('raw') or '')
                    if y and not by:
                        by = y
                elif ev.get('tag') == 'DEAT':
                    died = pretty_date(d.get('raw') or '')
                    if y and not dy:
                        dy = y
            life = (f'b. {born}' if born else '') + (' · ' if born and died else '') + (f'd. {died}' if died else '')
            if not life and p.get('living'):
                life = 'living'
            rec = {
                'id': p.get('id'), 'name': p.get('name') or '',
                'surname': p.get('surname') or '', 'given': p.get('given') or '',
                'sex': p.get('sex') or '', 'living': bool(p.get('living')),
                'by': by, 'dy': dy, 'born': born, 'died': died, 'life': life,
                'norm': norm(' '.join(x or '' for x in (p.get('name'), p.get('surname'), p.get('given')))),
                'nsur': norm(p.get('surname')), 'ngiven': norm(p.get('given')),
            }
            out.append(rec)
        _cache['zelmer'] = out
    return _cache['zelmer']


def load_docs():
    if 'docs' not in _cache:
        d = os.path.join(ROOT, 'dataset', 'text')
        docs = []
        for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if fn.endswith('.txt'):
                with open(os.path.join(d, fn), encoding='utf-8') as f:
                    docs.append((fn[:-4], f.read()))
        _cache['docs'] = docs
    return _cache['docs']


def load_lit():
    if 'lit' not in _cache:
        with open(os.path.join(ROOT, 'site', 'assets', 'search-literature.json'), encoding='utf-8') as f:
            meta = {e['id']: e for e in json.load(f)}
        with open(os.path.join(ROOT, 'site', 'assets', 'search-literature-en.json'), encoding='utf-8') as f:
            texts = json.load(f)
        out = []
        for key, text in texts.items():
            m = meta.get(key)
            if not m:
                continue
            out.append((m, text))
        _cache['lit'] = out
    return _cache['lit']


def token_score(toks, fields):
    if not toks:
        return 0.0
    total = 0.0
    for t in toks:
        best = 0.0
        for f in fields:
            if not f:
                continue
            if t == f:
                best = 1.0
                break
            if f.startswith(t) or t in f:
                best = max(best, 0.93)
            else:
                best = max(best, SequenceMatcher(None, t, f).ratio())
                for w in f.split():
                    if w != f:
                        best = max(best, SequenceMatcher(None, t, w).ratio())
        total += best
    return 100.0 * total / len(toks)


def row_years(row):
    if not row:
        return None, None
    b = years(row.get('born'))
    d = years(row.get('died'))
    return (min(b) if b else None, max(d) if d else None)


def year_boost(rec, row):
    b, d = row_years(row)
    if not b and not d:
        return 0
    ys = [y for y in (rec.get('by'), rec.get('dy')) if y]
    if not ys:
        return 0
    lo = (b or d) - 3
    hi = (d or b) + 3
    if any(lo <= y <= hi for y in ys):
        return 18
    if b and d and rec.get('by') and rec.get('dy') and rec['by'] <= d and rec['dy'] >= b:
        return 10
    return 0


def search_zelmer(q, row):
    qn = norm(q)
    toks = qn.split()
    if not toks:
        return []
    out = []
    for rec in load_zelmer():
        sc = token_score(toks, [rec['nsur'], rec['ngiven'], rec['norm']])
        if sc < 62 and not (qn and qn in rec['norm']):
            continue
        score = sc + year_boost(rec, row)
        out.append((score, rec))
    out.sort(key=lambda x: (-x[0], x[1]['surname'], x[1]['given']))
    return [dict(r, score=round(sc, 1)) for sc, r in out[:35]]


def search_edition(q, row):
    qn = norm(q)
    toks = qn.split()
    if not toks:
        return []
    out = []
    for p in load_people():
        f = _cache['people_norm'][p['slug']]
        sc = token_score(toks, [f])
        if sc < 62 and not (qn and qn in f):
            continue
        b, d = row_years(row)
        life_years = years(p.get('life')) + years(p.get('span'))
        boost = 12 if b and d and life_years and any((b or d) - 3 <= y <= (d or b) + 3 for y in life_years) else 0
        out.append((sc + boost, p))
    out.sort(key=lambda x: (-x[0], x[1].get('heading') or x[1].get('name') or ''))
    return [{
        'slug': p['slug'], 'heading': p.get('heading') or p.get('name') or p['slug'],
        'heading_de': p.get('heading_de') or '', 'name': p.get('name') or '',
        'life': p.get('life') or p.get('span') or '', 'docs': p.get('docs') or p.get('count') or 0,
        'bio': (p.get('bio') or '')[:220], 'score': round(sc, 1),
    } for sc, p in out[:25]]


def snippet(text, m):
    s = max(0, m.start() - 90)
    e = min(len(text), m.end() + 130)
    body = ' '.join(text[s:e].split())
    return ('…' if s > 0 else '') + body + ('…' if e < len(text) else '')


def mention_terms(q, row):
    raw = list(re.findall(r"[^\W\d_]{3,}", q or '', re.UNICODE))
    if row:
        raw += re.findall(r"[^\W\d_]{3,}", row.get('name') or '', re.UNICODE)
    seen, out = set(), []
    for t in raw:
        k = t.lower()
        if k in seen or k in ('name', 'born', 'died'):
            continue
        seen.add(k)
        out.append(t)
    return out[:6]


def search_mentions(q, row):
    terms = mention_terms(q, row)
    docs_out, lit_out = [], []
    if not terms:
        return {'docs': [], 'lit': []}
    pats = [re.compile(r'(?<!\w)' + re.escape(t) + r'(?!\w)', re.IGNORECASE) for t in terms]
    for uid, text in load_docs():
        m = None
        for pat in pats:
            m = pat.search(text)
            if m:
                break
        if m:
            unit, _, num = uid.rpartition('-')
            url = f'/documents/{unit}/{num}/'
            docs_out.append({'uid': uid, 'url': SITE_URL + url, 'snippet': snippet(text, m)})
            if len(docs_out) >= 14:
                break
    for meta, text in load_lit():
        m = None
        for pat in pats:
            m = pat.search(text)
            if m:
                break
        if m:
            url = f"/literature/{meta.get('slug')}/#{meta.get('a') or ''}"
            lit_out.append({
                'id': meta.get('id'), 'cite': meta.get('cite') or meta.get('slug'),
                'label': meta.get('label') or '', 'url': SITE_URL + url, 'snippet': snippet(text, m),
            })
            if len(lit_out) >= 14:
                break
    return {'docs': docs_out, 'lit': lit_out}


def added_entries(hs):
    """The editor's added headstone entries, in row order, taken from the loaded headstone list."""
    out = []
    for h in hs:
        if not h.get('_added'):
            continue
        e = {'name': str(h.get('name') or '')}
        for k in ('born', 'died', 'note'):
            if h.get(k):
                e[k] = str(h[k])
        out.append(e)
    return out


def load_cemetery(slug):
    d = os.path.join(CEM, slug)
    if not os.path.isdir(d):
        raise FileNotFoundError(slug)
    with open(os.path.join(d, 'cemetery.yml'), encoding='utf-8') as f:
        c = yaml.safe_load(f) or {}
    with open(os.path.join(d, 'headstones.yml'), encoding='utf-8') as f:
        hs = yaml.safe_load(f) or []
    pp = os.path.join(d, 'photos.yml')
    photos = []
    if os.path.isfile(pp):
        with open(pp, encoding='utf-8') as f:
            photos = yaml.safe_load(f) or []
    lp = os.path.join(d, 'links.yml')
    links = {}
    if os.path.isfile(lp):
        with open(lp, encoding='utf-8') as f:
            raw = yaml.safe_load(f) or {}
        for k, v in (raw.get('headstones') or {}).items():
            links[int(k)] = v or {}
        for ai, a in enumerate(raw.get('added') or [], 1):
            if not isinstance(a, dict) or not ' '.join(str(a.get('name') or '').split()):
                raise ValueError(f'cemeteries/{slug}/links.yml: added entry {ai} has no name')
            e = {'name': ' '.join(str(a.get('name')).split()),
                 'born': str(a.get('born') or ''), 'died': str(a.get('died') or '')}
            if a.get('note'):
                e['note'] = str(a.get('note'))
            e['_added'] = True
            hs.append(e)
    return c, hs, photos, links


def cemetery_json(slug):
    c, hs, photos, links = load_cemetery(slug)
    rows = []
    photo_map = {}
    for p in photos:
        if str(p.get('status')) == 'linked':
            for r in p.get('headstones') or []:
                photo_map.setdefault(int(r), []).append(str(p['id']))
    for i, h in enumerate(hs, 1):
        lk = links.get(i) or {}
        hgid = str(h.get('gid') or '')
        lgid = str(lk.get('gid') or '')
        gid = hgid or lgid
        original = str(h.get('name') or '')
        override = str(lk.get('name') or '')
        added = bool(h.get('_added'))
        rows.append({
            'row': i, 'name': override or original, 'original_name': original,
            'name_edited': bool(override) and not added, 'added': added,
            'born': h.get('born') or '', 'died': h.get('died') or '', 'note': h.get('note') or '',
            'gid': gid, 'gid_source': 'headstones' if hgid else ('links' if lgid else ''),
            'person': lk.get('person') or '', 'photo_ids': photo_map.get(i, []),
        })
    return {
        'type': 'cemetery',
        'slug': slug, 'title': c.get('title') or slug, 'title_de': c.get('title_de') or '',
        'place': c.get('place') or '', 'graves': c.get('graves') or '',
        'photos': [{
            'id': str(p['id']), 'file': p.get('file') or '', 'taken': p.get('taken') or '',
            'width': p.get('width') or 1600, 'height': p.get('height') or 1067,
            'rotate': prepare_photos.normalize_rotate(p.get('rotate')),
            'straighten': prepare_photos.normalize_straighten(p.get('straighten')),
            'status': str(p.get('status') or 'unassigned'),
            'headstones': [int(x) for x in (p.get('headstones') or [])],
            'caption_en': p.get('caption_en') or '', 'caption_de': p.get('caption_de') or '',
        } for p in photos],
        'headstones': rows,
    }


def load_place(slug):
    d = os.path.join(store.PLACE_PHOTOS, slug)
    if not os.path.isdir(d):
        raise FileNotFoundError(slug)
    return store.load_place_photos(slug)


def place_json(slug):
    photos = load_place(slug)
    return {
        'type': 'place', 'slug': slug, 'title': store.place_title(slug),
        'photos': [{
            'id': str(p['id']), 'file': p.get('file') or '', 'taken': p.get('taken') or '',
            'width': p.get('width') or 1600, 'height': p.get('height') or 1067,
            'rotate': store.normalize_rotate(p.get('rotate')),
            'straighten': store.normalize_straighten(p.get('straighten')),
            'status': str(p.get('status') or 'unassigned'),
            'caption_en': p.get('caption_en') or '', 'caption_de': p.get('caption_de') or '',
        } for p in photos],
    }


def overview():
    out = []
    for slug in sorted(os.listdir(CEM)):
        if not os.path.isdir(os.path.join(CEM, slug)):
            continue
        c, hs, photos, links = load_cemetery(slug)
        if not photos and not hs:
            continue
        counts = {'unassigned': 0, 'linked': 0, 'view': 0, 'hidden': 0}
        for p in photos:
            st = str(p.get('status') or 'unassigned')
            counts[st] = counts.get(st, 0) + 1
        out.append({
            'type': 'cemetery',
            'slug': slug, 'title': c.get('title') or slug, 'place': c.get('place') or '',
            'total': len(photos), 'headstones': len(hs),
            'linked_people': sum(1 for i, h in enumerate(hs, 1)
                                 if h.get('gid') or (links.get(i) or {}).get('gid')
                                 or (links.get(i) or {}).get('person')),
            **counts,
        })
    if os.path.isdir(store.PLACE_PHOTOS):
        for slug in sorted(os.listdir(store.PLACE_PHOTOS)):
            if slug.startswith('.'):
                continue
            p = os.path.join(store.PLACE_PHOTOS, slug, 'photos.yml')
            if not os.path.isfile(p):
                continue
            photos = store.load_place_photos(slug)
            counts = {'unassigned': 0, 'view': 0, 'hidden': 0}
            for x in photos:
                st = str(x.get('status') or 'unassigned')
                counts[st] = counts.get(st, 0) + 1
            out.append({
                'type': 'place', 'slug': slug, 'title': store.place_title(slug),
                'total': len(photos), **counts,
            })
    return out


def write_links(slug, links, added=None):
    lines = [
        f'# The people linked to the headstones of the cemetery at {slug}',
        '# (docs/CEMETERY_PHOTOS_PLAN.md). Keyed by the headstone row number in',
        '# headstones.yml (1-based, with added entries after those rows); written',
        '# by pipeline/cemeteries/link_tool.py.',
        '# A gid already in headstones.yml stays there and is not repeated here.',
        "# A name is the editor's correction of the displayed name; headstones.yml stays untouched.",
        '# added: headstone entries the editor added, appended to the rows of headstones.yml in order.',
    ]
    if not links:
        lines.append('headstones: {}')
    else:
        lines.append('headstones:')
        for row in sorted(links):
            v = links[row]
            if not v.get('gid') and not v.get('person') and not v.get('name'):
                continue
            lines.append(f'  {row}:')
            if v.get('gid'):
                lines.append(f'    gid: {json.dumps(str(v["gid"]))}')
            if v.get('person'):
                lines.append(f'    person: {json.dumps(str(v["person"]))}')
            if v.get('name'):
                lines.append(f'    name: {json.dumps(str(v["name"]), ensure_ascii=False)}')
    if added:
        lines.append('added:')
        for e in added:
            lines.append(f'  - name: {json.dumps(str(e["name"]), ensure_ascii=False)}')
            for k in ('born', 'died', 'note'):
                if e.get(k):
                    lines.append(f'    {k}: {json.dumps(str(e[k]), ensure_ascii=False)}')
    path = os.path.join(CEM, slug, 'links.yml')
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    os.replace(tmp, path)


def save_link(body):
    slug = body.get('cemetery')
    c, hs, photos, links = load_cemetery(slug)
    row = int(body.get('row'))
    if not 1 <= row <= len(hs):
        raise ValueError('headstone row out of range')
    gid = str(body.get('gid') or '').strip()
    person = str(body.get('person') or '').strip()
    h = hs[row - 1]
    original_name = str(h.get('name') or '')
    hgid = str(h.get('gid') or '')
    if gid:
        if not re.fullmatch(r'I\d+', gid):
            raise ValueError('gid must look like I1234')
        if not os.path.isfile(os.path.join(PEOPLE_DIR, gid + '.json')):
            raise ValueError(f'the Zelmer tree has no person {gid}')
        if hgid and gid != hgid:
            raise ValueError(f'row {row} already has {hgid} in headstones.yml')
    if person and person not in _cache['people_by_slug']:
        raise ValueError(f'no people page with slug {person}')
    cur = dict(links.get(row) or {})
    if hgid:
        if gid == hgid:
            cur.pop('gid', None)
    elif gid:
        cur['gid'] = gid
    else:
        cur.pop('gid', None)
    if person:
        cur['person'] = person
    else:
        cur.pop('person', None)
    if h.get('_added'):
        if 'name' in body:
            name = ' '.join(str(body.get('name') or '').split())
            if not name:
                raise ValueError('a person entry needs a name')
            h['name'] = name
        for field in ('born', 'died', 'note'):
            if field in body:
                val = str(body.get(field) or '').strip()
                if val:
                    h[field] = val
                else:
                    h.pop(field, None)
        cur.pop('name', None)
    elif 'name' in body:
        name = ' '.join(str(body.get('name') or '').split())
        if not name or name == original_name:
            cur.pop('name', None)
        else:
            cur['name'] = name
    if cur:
        links[row] = cur
    else:
        links.pop(row, None)
    # clean rows gone
    links = {k: v for k, v in links.items()
             if v.get('gid') or v.get('person') or v.get('name')}
    write_links(slug, links, added_entries(hs))


def save_added_person(body):
    """Add a new person entry after the surveyed rows and link it to the given photograph."""
    slug = str(body.get('cemetery') or '')
    if not os.path.isdir(os.path.join(CEM, slug)):
        raise ValueError(f'unknown cemetery {slug!r}')
    c, hs, photos, links = load_cemetery(slug)
    name = ' '.join(str(body.get('name') or '').split())
    if not name:
        raise ValueError('a person entry needs a name')
    born = str(body.get('born') or '').strip()
    died = str(body.get('died') or '').strip()
    note = str(body.get('note') or '').strip()
    pid = str(body.get('photo') or '')
    hit = next((p for p in photos if str(p.get('id')) == pid), None)
    if hit is None:
        raise ValueError(f'no photograph {pid} in {slug}')
    entry = {'name': name}
    if born:
        entry['born'] = born
    if died:
        entry['died'] = died
    if note:
        entry['note'] = note
    added = added_entries(hs)
    added.append(entry)
    row = len(hs) + 1
    rows = [int(x) for x in (hit.get('headstones') or [])] if str(hit.get('status')) == 'linked' else []
    if row not in rows:
        rows.append(row)
    rows.sort()
    hit['status'] = 'linked'
    hit['headstones'] = rows
    hit.pop('caption_en', None)
    hit.pop('caption_de', None)
    write_links(slug, links, added)
    prepare_photos.dump_photos(slug, photos)
    return row


def save_place_photo(body):
    """Save a place photograph's status, captions and turn (place_photos/<slug>/photos.yml)."""
    slug = str(body.get('place') or body.get('slug') or '')
    if not os.path.isdir(os.path.join(store.PLACE_PHOTOS, slug)):
        raise ValueError(f'unknown place group {slug!r}')
    photos = load_place(slug)
    pid = str(body.get('id') or '')
    hit = next((p for p in photos if str(p.get('id')) == pid), None)
    if hit is None:
        raise ValueError(f'no photograph {pid} in {slug}')
    if 'status' in body:
        status = str(body.get('status') or 'unassigned')
        if status not in ('unassigned', 'view', 'hidden'):
            raise ValueError('bad status')
        hit['status'] = status
    if 'caption_en' in body or 'caption_de' in body:
        for k in ('caption_en', 'caption_de'):
            if k in body:
                v = str(body.get(k) or '').strip()
                if v:
                    hit[k] = v
                else:
                    hit.pop(k, None)
    old_rot = store.normalize_rotate(hit.get('rotate'))
    if 'rotate' in body:
        try:
            rot = int(body.get('rotate') or 0) % 360
        except (TypeError, ValueError):
            raise ValueError('bad rotation')
        if rot not in (0, 90, 180, 270):
            raise ValueError('rotation must be 0, 90, 180 or 270')
    else:
        rot = old_rot
    if rot:
        hit['rotate'] = rot
    else:
        hit.pop('rotate', None)
    if rot != old_rot:
        path, apply_orient = store.original_for('place', slug, pid, hit.get('file'))
        if not path or not os.path.isfile(path):
            raise ValueError('the original was not found; the photograph cannot be rotated')
        out_base = os.path.join(store.REPO, 'places', slug, pid)
        (w, h), taken = prepare_photos.make(path, out_base, rot,
                                            apply_cr2_orientation=apply_orient,
                                            straighten=store.normalize_straighten(hit.get('straighten')))
        hit['width'], hit['height'] = w, h
        if taken:
            hit['taken'] = taken
    store.dump_place_photos(slug, photos)


def save_photo(body):
    slug = body.get('cemetery')
    c, hs, photos, links = load_cemetery(slug)
    pid = str(body.get('id') or '')
    hit = None
    for p in photos:
        if str(p.get('id')) == pid:
            hit = p
            break
    if hit is None:
        raise ValueError(f'no photograph {pid} in {slug}')
    status = str(body.get('status') or 'unassigned')
    if status not in ('unassigned', 'linked', 'view', 'hidden'):
        raise ValueError('bad status')
    rows = []
    if status == 'linked':
        for r in body.get('headstones') or []:
            r = int(r)
            if not 1 <= r <= len(hs):
                raise ValueError(f'headstone row {r} out of range')
            if r not in rows:
                rows.append(r)
        rows.sort()
        if not rows:
            raise ValueError('a linked photograph needs at least one headstone row')
    hit['status'] = status
    hit['headstones'] = rows
    if status == 'view':
        ce = str(body.get('caption_en') or '').strip()
        cd = str(body.get('caption_de') or '').strip()
        for k, v in (('caption_en', ce), ('caption_de', cd)):
            if v:
                hit[k] = v
            else:
                hit.pop(k, None)
    else:
        hit.pop('caption_en', None)
        hit.pop('caption_de', None)
    old_rot = prepare_photos.normalize_rotate(hit.get('rotate'))
    if 'rotate' in body:
        try:
            rot = int(body.get('rotate') or 0) % 360
        except (TypeError, ValueError):
            raise ValueError('bad rotation')
        if rot not in (0, 90, 180, 270):
            raise ValueError('rotation must be 0, 90, 180 or 270')
    else:
        rot = old_rot
    if rot:
        hit['rotate'] = rot
    else:
        hit.pop('rotate', None)
    if rot != old_rot:
        path, apply_orient = store.original_for('cemetery', slug, pid, hit.get('file'))
        if not path or not os.path.isfile(path):
            raise ValueError('the original was not found; the photograph cannot be rotated')
        out_base = os.path.join(prepare_photos.REPO, 'cemeteries', slug, pid)
        (w, h), taken = prepare_photos.make(path, out_base, rot,
                                            apply_cr2_orientation=apply_orient,
                                            straighten=prepare_photos.normalize_straighten(hit.get('straighten')))
        hit['width'], hit['height'] = w, h
        if taken:
            hit['taken'] = taken
    prepare_photos.dump_photos(slug, photos)


def original_info(kind, slug, pid):
    """The original file, the stored turn, the straightening and whether the CR2 orientation tag applies."""
    if kind == 'place':
        photos = store.load_place_photos(slug)
    else:
        p = os.path.join(CEM, slug, 'photos.yml')
        photos = []
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                photos = yaml.safe_load(f) or []
    hit = next((x for x in photos if str(x.get('id')) == pid), None)
    if not hit or not hit.get('file'):
        return None, 0, 0, False
    path, apply_orient = store.original_for(kind, slug, pid, hit.get('file'))
    return (path, store.normalize_rotate(hit.get('rotate')),
            store.normalize_straighten(hit.get('straighten')), apply_orient)


class Handler(BaseHTTPRequestHandler):
    server_version = 'CemeteryPhotoLinker/1.0'

    def _send(self, code, body, ctype='application/json; charset=utf-8', extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode('utf-8')
        elif isinstance(body, str):
            body = body.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        if extra is None and ctype.startswith('application/json'):
            extra = {'Cache-Control': 'no-store'}
        if extra:
            for k, v in extra.items():
                self.send_header(k, v)
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _json_body(self):
        n = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(n) if n else b'{}'
        return json.loads(raw.decode('utf-8'))

    def do_GET(self):
        u = urlparse(self.path)
        qs = parse_qs(u.query)
        try:
            if u.path in ('/', '/index.html'):
                with open(UI, encoding='utf-8') as f:
                    self._send(200, f.read(), 'text/html; charset=utf-8',
                               {'Cache-Control': 'no-store'})
            elif u.path == '/api/overview':
                self._send(200, overview())
            elif u.path == '/api/cemetery':
                slug = qs.get('slug', [''])[0]
                self._send(200, cemetery_json(slug))
            elif u.path == '/api/place':
                slug = qs.get('slug', [''])[0]
                self._send(200, place_json(slug))
            elif u.path == '/api/search':
                q = qs.get('q', [''])[0]
                slug = qs.get('cemetery', [''])[0]
                rn = qs.get('row', [''])[0]
                row = None
                if slug and rn:
                    _, hs, _, _ = load_cemetery(slug)
                    try:
                        row = hs[int(rn) - 1]
                    except Exception:
                        row = None
                with _lock:
                    res = {
                        'zelmer': search_zelmer(q, row),
                        'edition': search_edition(q, row),
                        'mentions': search_mentions(q, row),
                    }
                self._send(200, res)
            elif u.path.startswith('/img/'):
                parts = u.path.split('/')
                # /img/cemeteries/<slug>/<fn> or /img/places/<slug>/<fn>;
                # /img/<slug>/<fn> stays as the old cemetery form.
                if len(parts) == 4:
                    coll, slug, fn = 'cemeteries', parts[2], parts[3]
                elif len(parts) == 5 and parts[2] in ('cemeteries', 'places'):
                    coll, slug, fn = parts[2], parts[3], parts[4]
                else:
                    return self._send(404, {'error': 'not found'})
                if (not re.fullmatch(r'[a-z0-9_-]+', slug)
                        or not re.fullmatch(r'[A-Za-z0-9_]+(?:-480)?\.jpg', fn)):
                    return self._send(404, {'error': 'not found'})
                path = os.path.join(REPO, coll, slug, fn)
                if not os.path.isfile(path):
                    return self._send(404, {'error': 'not found'})
                with open(path, 'rb') as f:
                    self._send(200, f.read(), 'image/jpeg', {'Cache-Control': 'max-age=3600'})
            elif u.path.startswith('/full/'):
                parts = u.path.split('/')
                if len(parts) == 4:
                    kind, slug, pid = 'cemetery', parts[2], parts[3]
                elif len(parts) == 5 and parts[2] in ('cemeteries', 'places'):
                    kind = 'cemetery' if parts[2] == 'cemeteries' else 'place'
                    slug, pid = parts[3], parts[4]
                else:
                    return self._send(404, {'error': 'not found'})
                if (not re.fullmatch(r'[a-z0-9_-]+', slug)
                        or not re.fullmatch(r'[A-Za-z0-9_]+', pid)):
                    return self._send(404, {'error': 'not found'})
                path, rot, st, apply_orient = original_info(kind, slug, pid)
                if not path or not os.path.isfile(path):
                    return self._send(404, {'error': 'not found'})
                jpg = prepare_photos.preview_jpeg(path, rot,
                                                  apply_cr2_orientation=apply_orient,
                                                  straighten=st)
                self._send(200, jpg, 'image/jpeg', {'Cache-Control': 'no-store'})
            else:
                self._send(404, {'error': 'not found'})
        except FileNotFoundError as e:
            self._send(404, {'error': str(e)})
        except Exception as e:
            self._send(500, {'error': str(e)})

    def do_POST(self):
        u = urlparse(self.path)
        try:
            body = self._json_body()
            with _lock:
                if u.path == '/api/photo':
                    save_photo(body)
                    self._send(200, {'ok': True, 'data': cemetery_json(body['cemetery'])})
                elif u.path == '/api/place-photo':
                    save_place_photo(body)
                    self._send(200, {'ok': True, 'data': place_json(body['place'])})
                elif u.path == '/api/link':
                    save_link(body)
                    self._send(200, {'ok': True, 'data': cemetery_json(body['cemetery'])})
                elif u.path == '/api/add-person':
                    row = save_added_person(body)
                    self._send(200, {'ok': True, 'row': row, 'data': cemetery_json(body['cemetery'])})
                else:
                    self._send(404, {'error': 'not found'})
        except ValueError as e:
            self._send(400, {'error': str(e)})
        except Exception as e:
            self._send(500, {'error': str(e)})

    def log_message(self, fmt, *args):
        sys.stderr.write('%s - %s\n' % (self.address_string(), fmt % args))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--port', type=int, default=4180)
    a = ap.parse_args()
    load_people()
    load_zelmer()
    print(f'Serving the photograph linking tool on http://127.0.0.1:{a.port}/', flush=True)
    srv = ThreadingHTTPServer(('127.0.0.1', a.port), Handler)
    srv.serve_forever()


if __name__ == '__main__':
    main()
