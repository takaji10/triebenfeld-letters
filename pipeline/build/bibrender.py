# -*- coding: utf-8 -*-
"""
A reference written out from its parts (docs/CITATION_STYLE.md): Chicago bibliography form.

The parts are the `bib:` block of a record (literature/<slug>/work.yml, newspapers/<slug>/item.yml,
places/<place>/<slug>/source.yml). `render(bib, lang)` returns the entry with *asterisks* for italics, which
pipeline/build/bibliography.py turns into HTML. English only is in use; TERMS carries the small words of the
German and Polish forms of the style sheet (section 2) for the day those pages are made.

Fields of a `bib:` block (all optional but `title` or `in_text`):

  kind          book | article | chapter | newspaper | web        (what the entry looks like)
  authors       [[family, given], ...]    in the order of the title page; `role: ed|eds` when they are editors,
                `et_al: true`, `attributed: true` for an author the work does not print ([Held, Hans von])
  title         the title as printed (a book's in italics, the others in quotation marks)
  title_bracket true: a title supplied by the cataloguer, in square brackets without quotation marks
  tr            the translation of the title, in square brackets after it
  translator    "Translated by ..."
  after_title   a sentence that follows the title ("Chapters V and VI only.")
  volume, volume_title, tr_volume   "Vol. 1", the volume's own title, its translation (books);
                for an article the volume number
  edition       "2nd ed."
  series        "Beiträge zur Unternehmensgeschichte 10"
  volumes       {n: {place, publisher, year, note}}: a work whose volumes have each their own imprint; only the volumes
                the site cites are printed (`_cited`, set by bibliography.py from the gazetteer's references)
  place, publisher, year            the imprint ("Leipzig: Librairie étrangère, 1861"; no publisher: "Leipzig, 1843")
  journal, issue, pages             an article: *Journal* volume, no. issue (year): pages
  container, container_detail, editors   a chapter: In *Container*, detail, edited by Editors, pages
  paper, paper_note, date           a newspaper: *Paper* (place), paper_note, year volume, no. issue, date, pages
  site                              a web page's site
  in_text       the container written out, for the few entries that do not fit the parts
  note          a sentence or two before the address; note_after one after it
  url, url_lead, doi, accessed      the address ("Clipping as reproduced at <url>."), the DOI, "Accessed ..."
"""

TERMS = {
    'en': {'vol': 'vol.', 'no': 'no.', 'in': 'In', 'edited_by': 'edited by', 'translated_by': 'Translated by',
           'ed': 'ed.', 'eds': 'eds.', 'et_al': 'et al.', 'accessed': 'Accessed', 'and': 'and'},
    'de': {'vol': 'Bd.', 'no': 'Nr.', 'in': 'In', 'edited_by': 'hg. von', 'translated_by': 'Übersetzt von',
           'ed': 'Hg.', 'eds': 'Hgg.', 'et_al': 'u. a.', 'accessed': 'Abgerufen am', 'and': 'und'},
    'pl': {'vol': 't.', 'no': 'nr', 'in': 'W', 'edited_by': 'red.', 'translated_by': 'Przeł.',
           'ed': 'red.', 'eds': 'red.', 'et_al': 'i in.', 'accessed': 'Dostęp', 'and': 'i'},
}


def _end(s):
    s = s.strip()
    if s and s[-1] in '.?!':
        return s
    if len(s) > 1 and s[-1] in '”’' and s[-2] in '.?!':     # the full stop is inside the closing quotation mark
        return s
    return s + '.'


def _after_quote(s):
    """A sentence's full stop or comma goes inside a closing quotation mark (American usage)."""
    return s


def names(b, t):
    a = b.get('authors') or []
    if not a:
        return ''
    out = []
    for i, (fam, giv) in enumerate(a):
        out.append(f'{fam}, {giv}' if i == 0 else f'{giv} {fam}')
    if len(out) == 1:
        s = out[0]
    elif len(out) == 2:
        s = f'{out[0]}, {t["and"]} {out[1]}'
    else:
        s = ', '.join(out[:-1]) + f', {t["and"]} {out[-1]}'
    role = b.get('role')
    if role:
        s += ', ' + (t['ed'] if role == 'ed' else t['eds'])
        if b.get('et_al'):
            s += ', ' + t['et_al']
    elif b.get('et_al'):
        s += ', ' + t['et_al']
    if b.get('attributed'):
        s = '[' + s + ']'
    return _end(s)


def title_part(b):
    ti = b.get('title') or ''
    kind = b.get('kind', 'book')
    tr = b.get('tr')
    if not ti:
        return ''
    if b.get('title_bracket'):
        return _end('[' + ti + ']')
    if kind == 'book':
        core = '*' + ti + '*'
        if tr and not b.get('tr_volume'):
            core += ' [' + tr + ']'
        s = _end(core)
        if b.get('volume'):
            v = b['volume'] + (', *' + b['volume_title'] + '*' if b.get('volume_title') else '')
            if b.get('tr_volume'):
                v += ' [' + b['tr_volume'] + ']'
            s += ' ' + _end(v)
        return s
    # quoted titles
    if tr:
        return '“' + ti + '” [' + tr + '].'
    if ti[-1] in '.?!':
        return '“' + ti + '”'
    return '“' + ti + '.”'


def imprint(b):
    place, pub, year = b.get('place'), b.get('publisher'), b.get('year')
    if not (place or pub or year):
        return ''
    year = str(year) if year else ''
    if pub:
        p = f'{place}: {pub}' if place else pub
        if p[-1] in '”’':
            p = p[:-1] + ',' + p[-1]
            s = f'{p} {year}' if year else p
        else:
            s = f'{p}, {year}' if year else p
    else:
        s = f'{place}, {year}' if place and year else (place or year)
    return _end(s)


def render(b, lang='en'):
    t = TERMS[lang]
    kind = b.get('kind', 'book')
    parts = []
    n = names(b, t)
    if n:
        parts.append(n)
    parts.append(title_part(b))
    if b.get('translator'):
        parts.append(f'{t["translated_by"]} {b["translator"]}.')
    if b.get('after_title'):
        parts.append(_end(b['after_title']))
    year = str(b.get('year') or '')
    if kind == 'book':
        if b.get('edition'):
            parts.append(_end(b['edition']))
        if b.get('series'):
            parts.append(_end(b['series']))
        if b.get('volumes'):
            # a work whose volumes each have their own imprint: the volumes the site cites, in order
            vols = []
            for n in (b.get('_cited') or sorted(b['volumes'])):
                v = b['volumes'][n]
                imp = imprint(v)
                if v.get('note'):
                    imp = imp[:-1] + f' ({v["note"]}).'
                vols.append(f'Vol. {n}. {imp}')
            parts.append(' '.join(vols))
        else:
            parts.append(imprint(b))
    elif kind == 'article':
        if b.get('in_text'):
            parts.append(_end(b['in_text']))
        else:
            j = '*' + b['journal'] + '*'
            if b.get('volume'):
                j += ' ' + str(b['volume'])
            if b.get('issue'):
                j += ', ' + f'{t["no"]} {b["issue"]}'
            if year:
                j += f' ({year})'
            if b.get('pages'):
                j += ': ' + str(b['pages'])
            parts.append(_end(j))
            if b.get('place') or b.get('publisher'):
                parts.append(imprint(b))
    elif kind == 'chapter':
        c = f'{t["in"]} *{b["container"]}*'
        if b.get('container_detail'):
            c += ', ' + b['container_detail']
        if b.get('editors'):
            c += f', {t["edited_by"]} {b["editors"]}'
        if b.get('pages'):
            c += ', ' + str(b['pages'])
        parts.append(_end(c))
        if b.get('edition'):
            parts.append(_end(b['edition']))
        parts.append(imprint(b))
    elif kind == 'newspaper':
        c = '*' + b['paper'] + '*'
        if b.get('place'):
            c += f' ({b["place"]})'
        bits = [c]
        if b.get('paper_note'):
            bits.append(b['paper_note'])
        if b.get('volume'):
            bits.append(f'year {b["volume"]}')
        if b.get('issue'):
            bits.append(f'{t["no"]} {b["issue"]}')
        if b.get('date'):
            bits.append(b['date'])
        if b.get('pages'):
            bits.append(str(b['pages']))
        parts.append(_end(', '.join(bits)))
    elif kind == 'web':
        bits = [b['site']]
        if b.get('date'):
            bits.append(b['date'])
        parts.append(_end(', '.join(bits)))
    if b.get('note'):
        parts.append(b['note'] if b['note'][-1] in '.?!,:;' else _end(b['note']))
    if b.get('doi'):
        parts.append(_end('https://doi.org/' + b['doi']))
    if b.get('url'):
        u = b['url']
        if b.get('url_lead'):
            parts.append(_end(b['url_lead'] + ' ' + u))
        else:
            parts.append(_end(u))
    if b.get('note_after'):
        parts.append(_end(b['note_after']))
    if b.get('accessed'):
        parts.append(f'{t["accessed"]} {b["accessed"]}.')
    return ' '.join(p for p in parts if p)


# ---- the dictionary and encyclopedia entries the glossary cites (docs/CITATION_STYLE.md)
import re
import unicodedata

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10}


def slugify(s):
    s = unicodedata.normalize('NFKD', s.replace('ł', 'l').replace('Ł', 'L'))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def ref_id(work, head):
    """The anchor of a dictionary entry in the bibliography: bib-ref-gloger-komornik."""
    return 'bib-ref-' + work + '-' + slugify(head)


WORKS = (('kruenitz', r'Kr[üu]nitz'), ('adelung', r'Adelung'), ('grimm', r'Grimm'), ('gloger', r'Gloger'),
         ('arct', r'Arct'), ('mencel', r'Szukaj w Archiwach'))


def glossary_refs(source):
    """The entries a glossary `source:` line cites: [(work, headword, url, volume, pages)]. A line like
    "Krünitz, Oekonomische Encyklopädie, s.v. Hufe (https://...); s.v. Ruthe (https://...)" gives two entries
    of one work; "Szukaj w Archiwach, after T. Mencel's introduction ..." gives the one archival description."""
    out = []
    work = None
    for seg in re.split(r';\s+', source or ''):
        for key, rx in WORKS:
            if re.match(rx, seg):
                work = key
                break
        if work == 'mencel':
            if 'Mencel' in seg:
                out.append(('mencel', 'Patrimonial courts in South Prussia', '', '', ''))
            continue
        m = re.search(r's\.v\. ([^()]+?) \((https?://[^)\s]+)\)', seg)
        if not (work and m):
            continue
        head, url = m.group(1).strip(), m.group(2)
        vol = pages = ''
        hm = re.match(r'(.+?), vol\. ([IVX]+), pp?\. ([\d–-]+)$', head)
        if hm:
            head, vol, pages = hm.group(1), str(ROMAN[hm.group(2)]), hm.group(3).replace('-', '–')
        else:
            gm = re.search(r',\s+(I{1,3}|IV|VI{0,3}|IX|X),\s+s\.v\.', seg)
            if gm:
                vol = str(ROMAN[gm.group(1)])
            am = re.search(r'vol\. (\d+), p\. (\d+),\s+s\.v\.', seg)
            if am:
                vol, pages = am.group(1), am.group(2)
        out.append((work, head, url, vol, pages))
    return out
