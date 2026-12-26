# -*- coding: utf-8 -*-
"""
Generate the Jekyll site data from the canonical corpus database.

Reads  : dataset/documents/ via unitlib.load_documents() (themselves derived
         from the canonical .txt)
Writes : site/_letters/*.html          one page per record
         site/_data/*.yml              people, places, stats
         site/assets/search-index.json client-side search + filter index

The canonical corpus is never modified. This script is rerunnable at any time;
everything under site/_letters and site/assets/search-index.json is generated
output and should not be hand-edited. Translations live in site/_data/translations/
and are NOT touched here.

Fidelity: the diplomatic view is the corpus text with HTML-escaping as the only
transformation. verify() re-extracts it from the generated files and asserts a
character-exact round trip.
"""
import os as _os, sys as _sys
# pipeline scripts are run directly from two levels down; make the project
# root importable so `import unitlib` and the sibling modules resolve
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.dirname(
    _os.path.abspath(__file__)))))
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'pipeline'))

import io, sys, os, json, re, csv, html, shutil, unicodedata
from collections import Counter, defaultdict
import unitlib
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UNITS = unitlib.load_units()


_CITATIONS = {}
_FOOTNOTES = {}
_SITTING = {}


def sitting_heading_html(slug, lid):
    """The heading of the sitting a court-book entry stands under, where it is not part of the
    entry's transcription (units/<slug>/sitting_headings.yml: the editor's transcription with
    its page, and its English; the editor, 2026-11-27/28: "the dates I supplied come with page
    numbers, which should be included when you insert the transcribed dates into the
    transcriptions and the translations"). Shown at the head of the entry's first page in every
    view, marked with its page, and set apart from the entry's own lines: it is not on the
    entry's page image, so it is kept out of the numbered transcription, which verify_site reads
    back against corpus.txt. '' where the entry has none."""
    if slug not in _SITTING:
        import yaml
        p = os.path.join(ROOT, 'units', slug, 'sitting_headings.yml')
        _SITTING[slug] = {}
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                _SITTING[slug] = {str(k): v for k, v in (yaml.safe_load(f) or {}).items()}
    h = _SITTING[slug].get(str(lid))
    if not h:
        return ''
    la, en, page = html.escape(h['la']), html.escape(h['en']), html.escape(str(h['page']))
    return ('<div class="sitting-head">'
            f'<p class="leaf-mark">[p. {page}]</p>'
            f'<p class="text-view" data-view="diplomatic">{la}</p>'
            f'<p class="text-view" data-view="reading" hidden>{la}</p>'
            f'<p class="text-view" data-view="translation" hidden>{en}</p>'
            '</div>')
_LEAVES = {}


def leaf_of(slug, page_id):
    """The leaf or page number of a manuscript page ('172v'), from units/<slug>/leaves.yml
    (pipeline/intake/make_leaves.py; the editor, 2026-11-27: "[p. 585v]" in the transcriptions
    and translations), or ''."""
    if slug not in _LEAVES:
        import yaml
        p = os.path.join(ROOT, 'units', slug, 'leaves.yml')
        _LEAVES[slug] = {}
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                _LEAVES[slug] = {str(k): str(v) for k, v in (yaml.safe_load(f) or {}).items()}
    return _LEAVES[slug].get(str(page_id or ''), '')



from pipeline.placesort import place_sort_key  # noqa: E402

def footnote_html(slug, lid, text):
    """`text` escaped for HTML, with its footnote markers raised and a note line set apart.

    units/<slug>/footnotes.yml (the Kodeks Dyplomatyczny Wielkopolski, 2026-10-16)
    says where the markers stand: a piece of text with the marker in braces
    ("Mezeconis{1},"), and the beginning of each note line ("{1}Mieszko"). The
    text itself is never changed; pipeline/verify_site.py reads through this markup.
    """
    if slug not in _FOOTNOTES:
        import yaml
        u = next((x for x in UNITS if x.slug == slug), None)
        path = os.path.join(u.dir, 'footnotes.yml') if u is not None else ''
        spec = {}
        if path and os.path.isfile(path):
            with open(path, encoding='utf-8') as f:
                spec = {str(k): v for k, v in (yaml.safe_load(f) or {}).items()}
        _FOOTNOTES[slug] = spec
    d = _FOOTNOTES[slug].get(str(lid))
    if not d:
        return html.escape(text)

    def parts(piece):
        i = piece.index('{')
        lab = piece[i + 1:piece.index('}')]
        return piece.replace('{', '').replace('}', ''), i, len(lab)
    spans, note = [], False
    for piece in d.get('markers') or []:
        raw, i, n = parts(piece)
        at = text.find(raw)
        if at >= 0:
            spans.append((at + i, at + i + n))
    for piece in d.get('notes') or []:
        raw, i, n = parts(piece)
        if text.startswith(raw):
            spans.append((i, i + n))
            note = True
    out, pos = [], 0
    for a, b in sorted(spans):
        out.append(html.escape(text[pos:a]) + '<sup class="fn">' + html.escape(text[a:b]) + '</sup>')
        pos = b
    out.append(html.escape(text[pos:]))
    s = ''.join(out)
    return '<span class="fn-note">' + s + '</span>' if note else s


def citation_of(slug, lid):
    """(English, German) citation of a document inside a printed edition, or None.

    rulings.yml `documents: citation:` maps a document number to
    {work, volume, number, page, url} (page and url optional; page "56" or
    "56-58"; url the volume online). Returns (English, German, url). Added for the
    Kodeks Dyplomatyczny Wielkopolski (2026-10-16), whose entries from many
    volumes are documents of one holding.
    """
    if slug not in _CITATIONS:
        import yaml
        u = next((x for x in UNITS if x.slug == slug), None)
        cit = {}
        if u is not None and os.path.isfile(u.rulings_path):
            with open(u.rulings_path, encoding='utf-8') as f:
                cit = ((yaml.safe_load(f) or {}).get('documents') or {}).get('citation') or {}
        _CITATIONS[slug] = {str(k): v for k, v in cit.items()}
    c = _CITATIONS[slug].get(str(lid))
    if not c:
        return None
    page = str(c.get('page') or '')
    many = '-' in page
    en = f"{c['work']}, vol. {c['volume']}, no. {c['number']}" + (f", pp. {page.replace('-', '–')}" if many else f", p. {page}" if page else '')
    de = f"{c['work']}, Bd. {c['volume']}, Nr. {c['number']}" + (f", S. {page.replace('-', '–')}" if page else '')
    return en, de, str(c.get('url') or '')
SITE = os.path.join(ROOT, 'site')
LETTERS_DIR = os.path.join(SITE, '_letters')
DATA_DIR = os.path.join(SITE, '_data')
ASSETS_DIR = os.path.join(SITE, 'assets')

# ---------------------------------------------------------------- people
# The authorities and the matching both live in entities.py now, so this script
# and the dataset builder cannot drift apart on who a document names.
from entities import load_people, load_places, entities_in, place_authority, mention_counts

PEOPLE_RE = [(slug, disp, rx) for slug, disp, rx in load_people()]
PEOPLE_DISPLAY = {slug: disp for slug, disp, _ in PEOPLE_RE}
# One row per person. load_people() gives a person a second pattern where a
# form is his only in some documents (issuer_match: "Wir Friedrich Wilhelm"),
# and listing every pattern put both kings on the People page twice.
PEOPLE = list({slug: (slug, disp, None) for slug, disp, _ in reversed(PEOPLE_RE)}.values())[::-1]
PLACE_CANON = load_places()
# The places a document NAMES, which for a grant or a mortgage-book report is
# the question worth asking: the dateline gives the chancery, not the estate.
PLACES_RE = place_authority()
PLACE_DISP = {slug: disp for slug, disp, _ in PLACES_RE}
# The place of writing takes the same Polish (German) label as the lists.
PLACE_LABEL = unitlib.load_place_labels()
# The English name of a place of writing where English has its own (Vienna,
# Warsaw): the register's `render`. German pages keep the register's label.
PLACE_RENDER = {unitlib.place_label(e): e['render']
                for e in (unitlib.load_places_authority().get('places') or {}).values()
                if e.get('render')}

MONTHS = {1:'January',2:'February',3:'March',4:'April',5:'May',6:'June',
          7:'July',8:'August',9:'September',10:'October',11:'November',12:'December'}

SOURCE_LABEL = {
    'signature': 'read from the letter',
    'dateline':  "read from the document's own dateline",
    'supplied':  'supplied by the researcher',
    'inferred':  'inferred from neighbouring letters',
    'sitting':   "from the heading of the court's sitting",
    'twin':      'taken from its duplicate (letter 48)',
    'none':      'no date in the source',
}


def _reference(name):
    import yaml as _yaml
    p = os.path.join(ROOT, 'reference', name)
    return (_yaml.safe_load(open(p, encoding='utf-8')) or {}) if os.path.exists(p) else {}


# Short biographies (reference/people_bios.yml, keyed by the person's slug) and
# map coordinates (reference/places_osm.yml, keyed by the name the site prints).
# Both are written by hand and optional: a person or place without an entry
# simply shows without one.
BIOS = _reference('people_bios.yml')
OSM = _reference('places_osm.yml')
# How each person is headed on the People page, surname first ("Hardenberg,
# Karl August von"), and the order of the list (reference/people_headings.yml).
HEADINGS = _reference('people_headings.yml')


def person_heading(slug, disp, lang):
    h = HEADINGS.get(slug)
    if isinstance(h, dict):
        h = h.get(lang) or h.get('en')
    return h or disp


def heading_sort_key(h):
    """Alphabetical as a reader expects it: accents and case ignored."""
    import unicodedata
    base = ''.join(c for c in unicodedata.normalize('NFKD', h)
                   if not unicodedata.combining(c))
    return base.replace('ł', 'l').replace('Ł', 'L').casefold()


def life_de(s):
    """'b. c. 1760 (estimated), d. 1816' -> 'geb. ca. 1760 (geschätzt), gest. 1816'."""
    for en, de in (('documented', 'belegt'), ('(estimated)', '(geschätzt)'),
                   ('d. by ', 'gest. spätestens '), ('b. ', 'geb. '), ('d. ', 'gest. '),
                   ('c. ', 'ca. ')):
        s = s.replace(en, de)
    return s


def osm_lines(name):
    v = OSM.get(name)
    return f'  lat: {v["lat"]}\n  lon: {v["lon"]}\n' if v else ''


def slugify(s):
    s = s.lower()
    for a, b in (('ä','ae'),('ö','oe'),('ü','ue'),('ß','ss'),('ą','a'),('ę','e'),
                 ('ł','l'),('ń','n'),('ó','o'),('ś','s'),('ź','z'),('ż','z'),('è','e')):
        s = s.replace(a, b)
    s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s


def date_label(r, lang='en'):
    if not r['date_iso']:
        return 'undatiert' if lang == 'de' else 'undated'
    y, m, d = r['year'], r['month'], r['day']
    if lang == 'de':
        if d:
            return f"{d}. {MONTHS_DE[m]} {y}"
        return f"{MONTHS_DE[m]} {y}" if m else str(y)
    if d:
        return f"{d} {MONTHS[m]} {y}"
    if m:
        return f"{MONTHS[m]} {y}"
    return str(y)


# The German view of a document page. The page is shared between the two
# languages, so it carries both and i18n.js shows the one asked for.
MONTHS_DE = {1:'Januar',2:'Februar',3:'März',4:'April',5:'Mai',6:'Juni',
             7:'Juli',8:'August',9:'September',10:'Oktober',11:'November',12:'Dezember'}
SOURCE_LABEL_DE = {
    'signature': 'aus dem Brief gelesen',
    'dateline':  'aus der Datumszeile des Dokuments gelesen',
    'supplied':  'vom Bearbeiter ergänzt',
    'inferred':  'aus benachbarten Briefen erschlossen',
    'sitting':   'aus der Überschrift der Gerichtssitzung',
    'twin':      'aus dem Duplikat übernommen (Brief 48)',
    'none':      'kein Datum in der Quelle',
}
_NOTES_DE = None


def note_de(s):
    """German for a short English note, from reference/site_notes_de.yml; '' if none."""
    global _NOTES_DE
    if _NOTES_DE is None:
        import yaml as _yaml
        p = os.path.join(ROOT, 'reference', 'site_notes_de.yml')
        _NOTES_DE = (_yaml.safe_load(open(p, encoding='utf-8')) or {}) if os.path.exists(p) else {}
    return _NOTES_DE.get((s or '').strip(), '')


def reading_html(text, is_register):
    """
    Reading view: line-wrap hyphens resolved, lines flowed into paragraphs.
    Blank lines in the corpus are page breaks, so they delimit blocks.
    Presentational only - the diplomatic view remains canonical.
    """
    blocks = re.split(r'\n\s*\n', text)
    out = []
    for block in blocks:
        lines = [l for l in block.split('\n') if l.strip()]
        if not lines:
            continue
        if is_register:
            # tabular: one entry per line, keep the line structure
            body = '<br>\n'.join(html.escape(l.strip()) for l in lines)
            out.append(f'<p>{body}</p>')
            continue
        buf = ''
        for line in lines:
            s = line.strip()
            if not buf:
                buf = s
            elif buf.endswith('¬'):
                # ¬ is unambiguously a word-continuation mark: join, drop it.
                buf = buf[:-1] + s
            elif re.search(r'\w-$', buf) and s[:1].islower():
                # A hyphen attached to a word with a lowercase continuation is a
                # line-wrap ("Ver-" + "mögen"): join and drop the hyphen.
                # Deliberately NOT applied when the next line starts uppercase -
                # those are ambiguous in this corpus between real compounds
                # ("Haupt-" + "Ersaz") and the writer's habitual dash, so they
                # are left exactly as written.
                buf = buf[:-1] + s
            else:
                buf += ' ' + s
        out.append('<p>' + html.escape(buf) + '</p>')
    return '\n'.join(out)


def diplomatic_html(text):
    """Exactly the corpus text, HTML-escaped. No other transformation."""
    return html.escape(text)


_DOC_LABELS = None


def doc_type_label(doc_type):
    """'certified_copy' -> 'Certified copy'.

    Read out of site/_data/i18n.yml so the label has one home: the site renders
    the German from the same file, and a kind added there needs no change here.
    Anything unlabelled falls back to the generic word rather than to 'Letter'.
    """
    global _DOC_LABELS
    if _DOC_LABELS is None:
        _DOC_LABELS = {}
        path = os.path.join(ROOT, 'site', '_data', 'i18n.yml')
        try:
            import yaml
            with open(path, encoding='utf-8') as f:
                _DOC_LABELS = yaml.safe_load(f).get('en', {}) or {}
        except Exception:
            _DOC_LABELS = {}
    label = _DOC_LABELS.get((doc_type or '').strip())
    if isinstance(label, str) and label:
        return label
    return _DOC_LABELS.get('document', 'Document')


# Shared with publish_translations.py, which renders the English table.
render_table = unitlib.render_table

# How a block the page sets apart opens, by kind (corpus_pages.SET_APART). The
# label is English here and swapped by the language switch through data-i18n.
SET_APART_OPEN = {
    'sideways': '<div class="sideways"><div class="sideways-note" data-i18n="sideways">'
                'Written sideways on the page</div>',
    'office': '<div class="sideways office-note"><div class="sideways-note" '
              'data-i18n="office_note">Written by the receiving office</div>',
    'margin': '<div class="sideways margin-note"><div class="sideways-note" '
              'data-i18n="margin_note">Written in the margin</div>',
    # a second voice in another hand (hand_notes.yml, 2026-11-22)
    'hand': '<div class="sideways hand-note"><div class="sideways-note" '
            'data-i18n="hand_note">Written in another hand</div>',
    # notes of the office that issued the document (issuing_notes.yml, 2026-12-17)
    'issuing': '<div class="sideways issuing-note"><div class="sideways-note" '
               'data-i18n="issuing_note">Issuing office</div>',
}


def voice_open(v):
    """The opening of a box for one block of set-apart text (a voice of the page).

    A routine mark (a file number, a date, a postage note) is a quiet grey line with no title. Any
    other voice has an indented block with a thin rule and its title, ending in a colon: the
    writer's name where it is known ("Goldbeck's reply:"), otherwise "Writer 2:", "Margin note:",
    "Receiving office:". The title carries both languages (data-en / data-de) for the language
    switch (the editor, 2026-12-17)."""
    kind = v['kind']
    if v.get('routine'):
        return f'<div class="sideways voice-routine voice-{kind}">'
    en = html.escape(v['title'] + ':', quote=True)
    de = html.escape((v.get('title_de') or v['title']) + ':', quote=True)
    return (f'<div class="sideways voice voice-{kind}"><div class="voice-title" '
            f'data-en="{en}" data-de="{de}">{en}</div>')


def voices_attr(voices):
    """The page's voices as the attribute the English view reads (kind, title, German title, routine)."""
    if not voices:
        return ''
    data = [{'k': v['kind'], 't': v['title'], 'td': v.get('title_de') or v['title'],
             'r': bool(v.get('routine'))} for v in voices]
    return " data-voices='" + html.escape(json.dumps(data, ensure_ascii=False), quote=True).replace("'", '&#39;') + "'"


def yaml_str(s):
    """Quote a scalar safely for YAML."""
    return '"' + str(s).replace('\\', '\\\\').replace('"', '\\"') + '"'


_SUPPLIED = {}


def supplied_html(unit, p):
    """The panel of proposed wording for the lost edges of one page ('' if none).

    units/<unit>/supplied.yml: pages: {<page id>: [{line, supply, grade,
    witness_en, witness_de, nth}]}. `line` counts from 1 on the page; `supply`
    replaces the nth (default first) "[...]" of that line, in brackets.
    """
    if unit not in _SUPPLIED:
        import yaml
        path = os.path.join(ROOT, 'units', unit, 'supplied.yml')
        data = {}
        # Shown only where the unit says so (`show_supplied: true` in its
        # unit.yml): the editor ruled 2026-11-12 that the layer stays off the
        # site for now, one transcription, one reading, one translation.
        with open(os.path.join(ROOT, 'units', unit, 'unit.yml'), encoding='utf-8') as f:
            _show = (yaml.safe_load(f) or {}).get('show_supplied')
        if _show and os.path.isfile(path):
            with open(path, encoding='utf-8') as f:
                data = (yaml.safe_load(f) or {}).get('pages') or {}
        _SUPPLIED[unit] = data
    rows = _SUPPLIED[unit].get(p.get('page_id') or '')
    if not rows:
        return ''
    lines = p.get('transcription', p['diplomatic']).split('\n')
    out = ['<details class="supplied"><summary data-i18n="supplied_h">'
           'Reconstruction of the lost edges (a proposal)</summary>',
           '<p class="supplied-note" data-i18n="supplied_note">The transcription keeps '
           'every burnt stretch as [...]. This panel offers wording for some of them, '
           'each with what it rests on. It is Claude\'s proposal, not read from the '
           'page, and is not used in the translation or the summaries.</p>',
           '<table class="supplied-table"><thead><tr>'
           '<th data-i18n="supplied_line">Line</th>'
           '<th data-i18n="supplied_text">The line with the proposed words in brackets</th>'
           '<th data-i18n="supplied_witness">Rests on</th>'
           '<th data-i18n="supplied_grade">Grade</th></tr></thead><tbody>']
    for row in sorted(rows, key=lambda x: x['line']):
        text = lines[row['line'] - 1]
        marks = [m for m in re.finditer(r'\[\.\.\.\]', text)]
        k = int(row.get('nth', 1)) - 1
        if k >= len(marks):
            sys.exit(f'supplied.yml {unit}: {p.get("page_id")} line {row["line"]} '
                     f'has no mark number {k + 1}: {text!r}')
        m = marks[k]
        shown = (html.escape(text[:m.start()]) + '<span class="sup">['
                 + html.escape(row['supply']) + ']</span>' + html.escape(text[m.end():]))
        g = row['grade']
        out.append(
            f'<tr><td>{p["doc_line_start"] + row["line"] - 1}</td><td>{shown}</td>'
            f'<td data-en="{html.escape(row["witness_en"], quote=True)}" '
            f'data-de="{html.escape(row.get("witness_de") or row["witness_en"], quote=True)}">'
            f'{html.escape(row["witness_en"])}</td>'
            f'<td data-i18n="supplied_grade_{g}">{g}</td></tr>')
    out.append('</tbody></table></details>')
    return '\n'.join(out)


_CORR = None
_CORR_MISSING = set()


def correspondent(raw, lang='en', full=True):
    """How a recorded sender or recipient is shown (reference/correspondents.yml).

    full: "name, title", for the document header; otherwise the name alone, for
    the lists. A form with no entry is shown as it stands, and reported once.
    """
    global _CORR
    if not raw:
        return ''
    if _CORR is None:
        import yaml as _yaml
        p = os.path.join(ROOT, 'reference', 'correspondents.yml')
        _CORR = (_yaml.safe_load(open(p, encoding='utf-8')) or {}) if os.path.exists(p) else {}
    e = _CORR.get(raw)
    if not e:
        if raw not in _CORR_MISSING:
            _CORR_MISSING.add(raw)
            print(f'  correspondent not in reference/correspondents.yml: {raw!r}')
        return raw
    name = e.get('name_' + lang) or e.get('name_en') or raw
    title = e.get('title_' + lang) or ''
    return f'{name}, {title}' if full and title else name


def yaml_opt(s):
    """
    Optional scalar: empty becomes a real YAML null.

    This matters. Liquid treats the empty string as TRUTHY, so emitting "" for an
    absent value makes `{% if page.duplicate_of %}` fire on every page. Nulls are
    falsy, so absent fields behave the way the templates assume.
    """
    if s is None or str(s).strip() == '':
        return 'null'
    return yaml_str(s)


def load_scan_map():
    """(unit, letter_id, page) -> image filename, across every unit.

    Reads it out of the records rather than out of page_scan_map.csv, because
    build_db now resolves the pairing when it builds the page. This used to be
    a second, independent read of the same file, which is how the site could
    show a scan the dataset knew nothing about.
    """
    out = {}
    for r in unitlib.load_documents(ROOT):
        for p in r.get('pages') or []:
            if p.get('scan'):
                out[(r['unit'], r['letter_id'], p['page'])] = p['scan']
    return out


def main():
    # The per-document files are the primary form; the merged array is derived
    # from them and kept only for readers outside this project.
    recs = unitlib.load_documents(ROOT)
    print(f'loaded {len(recs)} records')
    scans = load_scan_map()
    have = os.path.isdir(os.path.join(SITE, 'assets', 'scans'))
    print(f'scan mapping: {len(scans)} pages'
          + ('' if have else '  (derivatives not built yet - run make_scan_derivatives.py)'))

    # ---------- ordering ----------
    def archival_key(r):
        # An archival number only orders documents within its own holding, so
        # the unit comes first: unit A's 303 precedes unit B's 1.
        m = re.match(r'(\d+)([a-z]*)$', r['letter_id'])
        return (r['unit'], int(m.group(1)), m.group(2))

    def chrono_key(r):
        if not r['date_iso']:
            return (1, '9999', archival_key(r))
        return (0, r['date_iso'], archival_key(r))

    archival = sorted(recs, key=archival_key)
    chrono = sorted(recs, key=chrono_key)
    units_by_slug = {u.slug: u for u in UNITS}
    # Documents the editor has laid out as tables, keyed (unit, letter_id).
    tables = {(u.slug, lid): t for u in UNITS for lid, t in unitlib.load_tables(u).items()}
    # duplicate_of is recorded in the unit's own rulings.yml, so it names an
    # archival number in the same holding - resolve it inside that unit.
    _url_by_uid = {r['uid']: r['permalink'] for r in recs}
    # parent_letter names a document number inside the same holding, so the
    # lookup has to be scoped by unit: two units both have a document 7.
    _by_unit_lid = {(r['unit'], r['letter_id']): r for r in recs}
    # A document's previous and next stay inside its own holding (editor,
    # 2026-10-03): a reader browsing one holding expects to stay in it, so each
    # order is kept per unit. Keyed by uid: document numbers repeat between units.
    arch_unit, chrono_unit = defaultdict(list), defaultdict(list)
    for r in archival:
        arch_unit[r['unit']].append(r)
    for r in chrono:
        chrono_unit[r['unit']].append(r)
    arch_pos = {r['uid']: i for lst in arch_unit.values() for i, r in enumerate(lst)}
    chrono_pos = {r['uid']: i for lst in chrono_unit.values() for i, r in enumerate(lst)}

    # ---------- people / places ----------
    people_index = defaultdict(list)
    place_index = defaultdict(list)
    named_index = defaultdict(list)
    estate_index = defaultdict(list)
    for r in recs:
        # The shared matcher, so a pattern limited to some documents (a king
        # named only as "Wir Friedrich Wilhelm") is limited here too.
        found = entities_in(r, PEOPLE_RE)
        # how many times each is named: the People page counts mentions
        r['_pmc'] = mention_counts(r, PEOPLE_RE)
        for slug in found:
            people_index[slug].append(r['uid'])
        r['_people'] = found
        p = PLACE_CANON.get(r['place'], r['place'])
        _lab = PLACE_LABEL.get((p or '').strip().lower())
        if not _lab and p:
            # a dateline form the authority does not list verbatim
            # (Frankfurth a.d. Oder): the place whose pattern it opens with
            # A pattern limited to some documents (`match_in:`, `not_in:`) is
            # asked first: the bare "Łazińsk" of the 1867-1868 petitions is the
            # colony, Breyer's Łazińsk of 1936 not yet (2026-11-13).
            _lab = next((disp for _s, disp, rx in PLACES_RE
                         if (not hasattr(rx, 'applies') or rx.applies(r['uid']))
                         and rx.match(p)), None)
        p = _lab or p
        # Letters that name no place of writing are grouped under "Unknown"
        # rather than dropped. Many of these genuinely never say where they were
        # written, and silently omitting them made the places list look complete
        # when a third of the corpus was missing from it.
        r['_place'] = p or 'Unknown'
        place_index[r['_place']].append(r['uid'])
        named = []
        r['_plmc'] = {}
        for slug, disp, rx in PLACES_RE:
            # a place shut out of this document (`not_in` in places.yml): the
            # pattern itself would still match, so ask it first. Until
            # 2026-10-07 this was not asked, and "święcie", a feast day, was
            # listed as the estate Swięcia in the Polish documents.
            if hasattr(rx, 'applies') and not rx.applies(r['uid']):
                continue
            _n = sum(1 for _ in rx.finditer(r['text']))
            if _n:
                named.append(slug)
                named_index[slug].append(r['uid'])
                r['_plmc'][slug] = _n
        r['_places_named'] = named
        r['_estates'] = r.get('estates') or []
        for slug in r['_estates']:
            estate_index[slug].append(r['uid'])

    # ---------- write letter pages ----------
    if os.path.isdir(LETTERS_DIR):
        shutil.rmtree(LETTERS_DIR)
    os.makedirs(LETTERS_DIR)
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(ASSETS_DIR, exist_ok=True)

    for r in recs:
        lid = r['letter_id']
        is_reg = r['doc_type'] == 'register'
        tbl = tables.get((r['unit'], lid))
        a, c = arch_pos[r['uid']], chrono_pos[r['uid']]
        arch_l, chrono_l = arch_unit[r['unit']], chrono_unit[r['unit']]
        fm = []
        fm.append('---')
        fm.append('layout: letter')
        # The URL carries the archival unit and the document number, which
        # together are the citation key: /letters/oe1bu9454/48/. The filename
        # stays flat and padded so the collection sorts.
        fm.append(f'permalink: {yaml_str(r["permalink"])}')
        # The page names itself for what it is. Calling a purchase deed
        # "Letter 7" was harmless while the edition held only correspondence.
        _kind = doc_type_label(r["doc_type"])
        fm.append(f'title: {yaml_str("Document " + lid + ("" if _kind == "Document" else " · " + _kind))}')
        fm.append(f'letter_id: {yaml_str(lid)}')
        fm.append(f'unit: {yaml_str(r["unit"])}')
        fm.append(f'uid: {yaml_str(r["uid"])}')
        fm.append(f'pad: {yaml_str(r["pad"])}')
        fm.append(f'doc_type: {yaml_str(r["doc_type"])}')
        fm.append(f'seq_archival: {r["seq_archival"]}')
        fm.append(f'date_iso: {yaml_opt(r["date_iso"])}')
        fm.append(f'date_label: {yaml_str(date_label(r))}')
        fm.append(f'date_label_de: {yaml_str(date_label(r, "de"))}')
        fm.append(f'date_precision: {yaml_str(r["date_precision"])}')
        fm.append(f'date_source: {yaml_str(r["date_source"])}')
        fm.append(f'date_source_label: {yaml_opt(SOURCE_LABEL.get(r["date_source"], ""))}')
        # Only carry the basis when it says more than the source label already does.
        basis = r['date_inferred_from'] if r['date_source'] in ('inferred', 'sitting', 'none') else ''
        # A date from the heading of the sitting is not repeated under the title: the
        # title gives it, and the heading itself stands above the text (the editor,
        # 2026-12-05). The basis stays in the dataset.
        if r['date_source'] == 'sitting' and basis.startswith('The heading of the sitting'):
            basis = ''
        fm.append(f'date_basis: {yaml_opt(basis)}')
        fm.append(f'date_source_label_de: {yaml_opt(SOURCE_LABEL_DE.get(r["date_source"], ""))}')
        fm.append(f'date_basis_de: {yaml_opt(note_de(basis))}')
        fm.append(f'year: {r["year"] if r["year"] else "null"}')
        fm.append(f'place: {yaml_opt(PLACE_RENDER.get(r["_place"], r["_place"]))}')
        fm.append(f'place_de: {yaml_opt("Unbekannt" if r["_place"] == "Unknown" else r["_place"])}')
        fm.append(f'sender: {yaml_opt(correspondent(r.get("sender", "")))}')
        fm.append(f'sender_de: {yaml_opt(correspondent(r.get("sender", ""), "de"))}')
        fm.append(f'recipient: {yaml_opt(correspondent(r.get("recipient", "")))}')
        fm.append(f'recipient_de: {yaml_opt(correspondent(r.get("recipient", ""), "de"))}')
        fm.append(f'parent_letter: {yaml_opt(r["parent_letter"])}')
        # Where the document stands in a printed edition that holds many
        # (the Kodeks Dyplomatyczny Wielkopolski: volume, number, page),
        # from `documents: citation:` in the holding's rulings. Written only
        # where there is one, so no other page changes.
        _cit = citation_of(r['unit'], lid)
        if _cit:
            fm.append(f'citation: {yaml_str(_cit[0])}')
            fm.append(f'citation_de: {yaml_str(_cit[1])}')
            if _cit[2]:
                fm.append(f'citation_url: {yaml_str(_cit[2])}')
        # The parent's own kind, so an enclosure reads "part of contract 18"
        # rather than "part of letter 18" over a deed.
        _par = _by_unit_lid.get((r['unit'], r['parent_letter'])) if r['parent_letter'] else None
        fm.append(f'parent_doc_type: {yaml_opt(_par["doc_type"] if _par else "")}')
        fm.append(f'duplicate_of: {yaml_opt(r["duplicate_of"])}')
        fm.append(f'uncertainty_count: {r["uncertainty_count"]}')
        fm.append(f'has_damage: {"true" if r["has_damage"] else "false"}')
        fm.append(f'rough_transcription: {"true" if r.get("rough_transcription") else "false"}')
        fm.append(f'is_missing: {"true" if r["is_missing"] else "false"}')
        fm.append(f'n_lines: {r["n_lines"]}')
        # The document's own line range, numbered from 1. The layout asked
        # for page.line_start and the front matter never carried it, so every
        # document read "archival lines 1-" with nothing after the dash:
        # Liquid's nil | plus: 1 is 1, and nil renders as empty.
        pgs = r.get('pages') or []
        if pgs:
            fm.append(f'line_first: {pgs[0]["doc_line_start"]}')
            fm.append(f'line_last: {pgs[-1]["doc_line_end"]}')
        fm.append(f'n_pages: {len(r.get("pages") or [])}')
        fm.append('people: [' + ', '.join(yaml_str(p) for p in r['_people']) + ']')
        fm.append('places_named: ['
                  + ', '.join(yaml_str(p) for p in r['_places_named']) + ']')
        fm.append('estates: ['
                  + ', '.join(yaml_str(p) for p in r['_estates']) + ']')
        fm.append('themes: [' + ', '.join(yaml_str(t) for t in (r.get('themes') or [])) + ']')
        fm.append(f'era: {yaml_str(r.get("era") or "")}')
        fm.append(f'prev_archival: {yaml_opt(arch_l[a-1]["letter_id"]) if a > 0 else "null"}')
        fm.append(f'next_archival: {yaml_opt(arch_l[a+1]["letter_id"]) if a < len(arch_l)-1 else "null"}')
        fm.append(f'prev_chrono: {yaml_opt(chrono_l[c-1]["letter_id"]) if c > 0 else "null"}')
        fm.append(f'next_chrono: {yaml_opt(chrono_l[c+1]["letter_id"]) if c < len(chrono_l)-1 else "null"}')
        # The template is handed the URL rather than building one from the id.
        fm.append(f'prev_archival_url: {yaml_opt(arch_l[a-1]["permalink"]) if a > 0 else "null"}')
        fm.append(f'next_archival_url: {yaml_opt(arch_l[a+1]["permalink"]) if a < len(arch_l)-1 else "null"}')
        fm.append(f'prev_chrono_url: {yaml_opt(chrono_l[c-1]["permalink"]) if c > 0 else "null"}')
        fm.append(f'next_chrono_url: {yaml_opt(chrono_l[c+1]["permalink"]) if c < len(chrono_l)-1 else "null"}')
        # Typed links to other documents in the same holding. Rendered as
        # links, so a confirmation reaches the contract it confirms.
        _rels = [(_rel, _by_unit_lid.get((r['unit'], str(_rel.get('target', '')))))
                 for _rel in (r.get('relations') or [])]
        _rels = [(a, b) for a, b in _rels if b]
        if _rels:
            fm.append('relations:')
            for _rel, _t in _rels:
                fm.append(f'  - kind: {yaml_str(_rel.get("kind", ""))}')
                fm.append(f'    target: {yaml_str(_t["letter_id"])}')
                fm.append(f'    target_url: {yaml_str(_t["permalink"])}')
                fm.append(f'    target_title: {yaml_str(doc_type_label(_t["doc_type"]) + " " + _t["letter_id"])}')
                fm.append(f'    note: {yaml_str(_rel.get("note", ""))}')
                fm.append(f'    target_type: {yaml_str(_t["doc_type"])}')
                fm.append(f'    note_de: {yaml_str(note_de(_rel.get("note", "")))}')
        _dup = f"{r['unit']}-{r['duplicate_of']}" if r['duplicate_of'] else ''
        fm.append('duplicate_of_url: ' + (yaml_str(_url_by_uid[_dup])
                                         if _dup and _dup in _url_by_uid else 'null'))
        fm.append('---')

        # One block per manuscript page, so page breaks stay visible and each
        # page has somewhere for its scan to sit later.
        body = []
        pages = r.get('pages') or []
        for p in pages:
            # A tabulated document's transcription is its table: each page shows
            # the table's rows for that page, in every text view, and is cited
            # by entry number rather than by the lines of a text export.
            _table = render_table(tbl, p['page']) if tbl else ''
            # numbered entries only: a page's own total has no number
            _entries = [row[0].strip() for row in tbl['pages'].get(p['page'], [])
                        if row and row[0].strip()] if _table else []
            # Entry numbers written with a stop ("12,", the list of the
            # condemned, Nr. 3067, 3) are given without it; where such a
            # page's numbering starts again (its sections A, B, C each count
            # from 1) no range is given at all (None). Every other table
            # keeps its label as it was.
            _nums = [unitlib.entry_number(e) for e in _entries]
            if any(n is not None and n != e for n, e in zip(_nums, _entries)):
                _entries = (_nums if None not in _nums and _nums == sorted(_nums, key=int)
                            and len(set(_nums)) == len(_nums) else None)
            body.append(f'<section class="ms-page" id="p{p["page"]}" '
                        f'data-page="{p["page"]}" '
                        f'data-lines="{p["doc_line_start"]}-{p["doc_line_end"]}">')
            if len(pages) > 1:
                # A line range only where the text is matched line by line to the
                # manuscript; a paragraph transcription has no such lines, so a
                # range there ("lines 4-4") says nothing (editor, 2026-10-29).
                _where = (f'entries {_entries[0]}-{_entries[-1]}' if _entries else
                          '' if _entries is None or p.get('by_paragraph') else
                          f'lines {p["doc_line_start"]}-{p["doc_line_end"]}')
                body.append(
                    f'<div class="page-rule"><span class="page-no">Page {p["page"]}</span>'
                    + (f'<span class="page-lines">{_where}</span>' if _where else '')
                    + '</div>')
            # Two panes: the manuscript image on the left, its own text on the
            # right, so a page and its scan always sit together.
            img = scans.get((r['unit'], lid, p['page']), '')
            body.append('<div class="pane-pair' + ('' if img else ' no-scan') + '">')
            if img:
                body.append('<div class="pane-scan">')
                body.append(
                    f'<a class="scan-link" href="{{{{ \'/assets/scans/{img}\' | relative_url }}}}" '
                    f'target="_blank" rel="noopener">'
                    f'<img class="scan" loading="lazy" '
                    f'src="{{{{ \'/assets/scans/{img}\' | relative_url }}}}" '
                    f'alt="Manuscript page {p["page"]} of letter {lid}">'
                    f'<span class="scan-cap" data-i18n="open_full">Open full size</span></a>')
                body.append('</div>')
            # A page with no image (an entry of a printed edition, a page not yet
            # matched) has no scan pane and says nothing about it: the text takes
            # the width.

            body.append('<div class="pane-text">')
            # The leaf of the book this page is, as the transcription files mark it ("[p. 585v]"),
            # above every view: transcription, reading text and translation alike.
            if p is pages[0]:
                _sh = sitting_heading_html(r['unit'], lid)
                if _sh:
                    body.append(_sh)
            _leaf = leaf_of(r['unit'], p.get('page_id'))
            if _leaf:
                body.append(f'<p class="leaf-mark">[p. {html.escape(_leaf)}]</p>')
            # view 1 - the transcription: manuscript line breaks kept, line-end
            # marks resolved per the recorded decisions. Numbered to the
            # archival line so it can still be cited line by line.
            body.append('<div class="text-view" data-view="diplomatic">')
            if _table:
                body.append(_table)
            else:
                # Numbered from 1 in each document, contiguously. The unit-absolute
                # line is internal and is not published; dataset/index/ carries the
                # mapping for anyone who needs to resolve a citation.
                # Text written sideways on the page gets a list of its own under
                # a label, so it does not read as if it ran on in order. The
                # numbering carries straight through; the lists stay
                # <ol class="dip"> so verify_site reads every line back.
                # Text the receiving office wrote on the letter is set apart
                # the same way, under its own label.
                side = set(p.get('sideways_lines') or [])
                office = set(p.get('office_lines') or [])
                margin = set(p.get('margin_lines') or [])
                hand = set(p.get('hand_lines') or [])
                issuing = set(p.get('issuing_lines') or [])
                # the lines that begin a paragraph of the reading text, marked for
                # the layout editor's German side (2026-11-22)
                pstart = set(p.get('para_lines') or [])
                # A paragraph transcription has no manuscript lines to number:
                # its list is set without numbers (editor, 2026-10-29).
                _para = ' data-para="1"' if p.get('by_paragraph') else ''
                _lines = p.get('transcription', p['diplomatic']).split('\n')
                _run = 'start'
                _voices = p.get('voices') or []
                _vl = p.get('voice_lines') or []
                for k, ln in enumerate(_lines):
                    _kind = _vl[k] if k < len(_vl) else None
                    if _kind != _run:
                        if _run != 'start':
                            body.append('</ol>' + ('</div>' if _run is not None else ''))
                        _run = _kind
                        if _run is not None:
                            body.append(voice_open(_voices[_run]))
                        body.append('<ol class="dip"' + _para + ' start="' + str(p['doc_line_start'] + k) + '">')
                    body.append(('<li class="pstart">' if k in pstart else '<li>')
                                + footnote_html(r['unit'], lid, ln) + '</li>')
                body.append('</ol>' + ('</div>' if _run is not None and _run != 'start' else ''))
            body.append('</div>')
            # view 2 - reading
            body.append('<div class="text-view" data-view="reading" hidden>')
            if _table:
                body.append(_table)
            elif is_reg:
                body.append('<p>' + '<br>\n'.join(
                    html.escape(x.strip()) for x in p['reading'].split('\n') if x.strip()) + '</p>')
            else:
                # One <p> per paragraph. The first carries `runs-on` where the
                # paragraph began on the previous page: the text never crosses a
                # page break, so it would otherwise look like a fresh paragraph
                # every time a page turns. The style drops the indent there.
                paras = p.get('paragraphs') or [p['reading']]
                side = set(p.get('sideways_paragraphs') or [])
                office = set(p.get('office_paragraphs') or [])
                margin = set(p.get('margin_paragraphs') or [])
                hand = set(p.get('hand_paragraphs') or [])
                issuing = set(p.get('issuing_paragraphs') or [])
                _voices = p.get('voices') or []
                _vp = p.get('voice_paras') or []
                _open = None
                for _i, _para in enumerate(paras):
                    if not _para.strip():
                        continue
                    _cls = ' class="runs-on"' if (_i == 0
                                                  and p.get('continues_previous')) else ''
                    _v = _vp[_i] if _i < len(_vp) else None
                    if _v != _open:
                        if _open is not None:
                            body.append('</div>')
                        _open = _v
                        if _v is not None:
                            body.append(voice_open(_voices[_v]))
                    if _v is not None:
                        body.append('<p>' + html.escape(_para) + '</p>')
                    else:
                        body.append(f'<p{_cls}>' + footnote_html(r['unit'], lid, _para) + '</p>')
                if _open is not None:
                    body.append('</div>')
            body.append('</div>')
            # view 3 - translation, filled in from _data/translations later
            body.append(f'<div class="text-view" data-view="translation" hidden '
                        f'data-seg="{p["page"]}"{voices_attr(p.get("voices"))}></div>')
            # The reconstruction of the lost edges (units/<slug>/supplied.yml,
            # docs/CONSISTORY_1882_PLAN.md): a collapsed panel under the text,
            # present only on a page that has proposals. Never part of the
            # transcription, the translation or the summaries.
            _sup = supplied_html(r['unit'], p)
            if _sup:
                body.append(_sup)
            body.append('</div>')     # .pane-text
            body.append('</div>')     # .pane-pair
            body.append('</section>')
        with open(os.path.join(LETTERS_DIR, r['pad'] + '.html'), 'w',
                  encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(fm) + '\n' + '\n'.join(body) + '\n')

    print(f'wrote {len(recs)} pages to site/_letters/')

    # Every address a document has ever had keeps working.
    #
    # There are two legacy shapes now, not one. `/letters/<n>/` predates the
    # archival namespace and only the first unit ever had those. `/letters/
    # <unit>/<n>/` is what every document was published at until the move to
    # /documents/, so every unit needs that one.
    #
    # The stub FILENAMES carry the shape. They were keyed on the pad alone,
    # which is fine for one shape and silently destroys half the redirects the
    # moment there are two - same filename, second write wins, and the build
    # reports a healthy count either way.
    redir_dir = os.path.join(SITE, 'redirects')
    for fn in os.listdir(redir_dir) if os.path.isdir(redir_dir) else []:
        os.remove(os.path.join(redir_dir, fn))

    def legacy_urls(r):
        """Addresses this document used to live at, newest first."""
        out = [('ns', '/letters/' + r['unit'] + '/' + r['letter_id'] + '/')]
        if units_by_slug.get(r['unit'], {}).get('legacy_flat_urls'):
            out.append(('flat', '/letters/' + r['letter_id'] + '/'))
        return [(tag, u) for tag, u in out if u != r['permalink']]

    stubs = [(r, tag, old) for r in recs for tag, old in legacy_urls(r)]
    # A holding whose documents were joined and renumbered (docs/DOCUMENT_MERGE_PLAN.md,
    # 2026-11-23) has intake/merge_map.json, old number -> new. Its legacy
    # /letters/<unit>/<old>/ addresses forward to the document the old one is
    # now in (not to whatever now has that number), and a /documents/<unit>/<old>/
    # address that no document holds any more forwards the same way.
    by_unit_id = {(r['unit'], r['letter_id']): r for r in recs}
    for slug in sorted({r['unit'] for r in recs}):
        mpath = os.path.join(ROOT, 'units', slug, 'intake', 'merge_map.json')
        if not os.path.isfile(mpath):
            continue
        idmap = json.load(open(mpath, encoding='utf-8'))['idmap']
        stubs = [s for s in stubs if not (s[0]['unit'] == slug and s[1] == 'ns')]
        taken = {r['permalink'] for r in recs if r['unit'] == slug}
        for old, new in sorted(idmap.items(), key=lambda kv: (len(kv[0]), kv[0])):
            r = by_unit_id.get((slug, new))
            if r is None:
                continue
            stubs.append((r, 'ns-' + old, '/letters/' + slug + '/' + old + '/'))
            moved = '/documents/' + slug + '/' + old + '/'
            if moved not in taken:
                stubs.append((r, 'moved-' + old, moved))
    if stubs:
        os.makedirs(redir_dir, exist_ok=True)
        for r, tag, old_url in stubs:
            name = r['pad'] + '-' + tag + '.html'
            with open(os.path.join(redir_dir, name), 'w',
                      encoding='utf-8', newline='\n') as f:
                f.write('---\n')
                f.write('permalink: ' + yaml_str(old_url) + '\n')
                f.write('sitemap: false\n')
                f.write('---\n')
                f.write('<link rel="canonical" href="{{ ' + repr(r['permalink'])
                        + ' | relative_url }}">\n')
                f.write('<meta http-equiv="refresh" content="0; url={{ '
                        + repr(r['permalink']) + ' | relative_url }}">\n')
                f.write('<p>This document has moved to '
                        '<a href="{{ ' + repr(r['permalink']) + ' | relative_url }}">'
                        + r['permalink'] + '</a>.</p>\n')
    n_ns = sum(1 for _, t, _ in stubs if t == 'ns' or t.startswith('ns-'))
    print(f'wrote {len(stubs)} redirect stubs '
          f'({n_ns} namespaced, {len(stubs) - n_ns} pre-namespace)')

    # ---------- data files ----------
    # One row per archival unit, so the reader can see where a document came
    # from and the browse page can filter by holding.
    import yaml as _yaml
    with open(os.path.join(ROOT, 'reference', 'unit_types.yml'), encoding='utf-8') as _f:
        _ut = _yaml.safe_load(_f)['types']
    UNIT_TYPES = {x['slug'] for x in _ut}
    with open(os.path.join(ROOT, 'reference', 'languages.yml'), encoding='utf-8') as _f:
        _lg = _yaml.safe_load(_f)['languages']
    UNIT_LANGS = {x['slug'] for x in _lg}
    with open(os.path.join(DATA_DIR, 'languages.yml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py from reference/languages.yml - do not hand-edit.\n')
        for x in _lg:
            f.write(f'- slug: {x["slug"]}\n  en: {yaml_str(x["en"])}\n  de: {yaml_str(x["de"])}\n')
    with open(os.path.join(DATA_DIR, 'unit_types.yml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py from reference/unit_types.yml - do not hand-edit.\n')
        for x in _ut:
            f.write(f'- slug: {x["slug"]}\n  en: {yaml_str(x["en"])}\n  de: {yaml_str(x["de"])}\n')
    with open(os.path.join(DATA_DIR, 'units.yml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        for u in UNITS:
            n = sum(1 for r in recs if r['unit'] == u.slug)
            if not n:
                continue
            pages = sum(r['n_pages'] for r in recs if r['unit'] == u.slug)
            dated = [r['date_iso'] for r in recs if r['unit'] == u.slug and r['date_iso']]
            f.write(f'- slug: {yaml_str(u.slug)}\n')
            f.write(f'  ref: {yaml_str(u["ref"])}\n')
            f.write(f'  archive: {yaml_str(u.get("archive", ""))}\n')
            f.write(f'  title: {yaml_str((u.get("title") or "").strip())}\n')
            f.write(f'  description: {yaml_str((u.get("description") or "").strip())}\n')
            # German where a holding has it, empty where it does not. The
            # sources page printed the English description on /de/quellen/ with
            # nothing to mark it, which reads as a translation that happens to
            # be in the wrong language rather than one not yet made.
            f.write(f'  title_de: {yaml_str((u.get("title_de") or "").strip())}\n')
            # The card's title on the Sources list (unit.yml card_title, and
            # card_title_de where the German differs): the archive's own title,
            # a court book's with the court first. Null where absent (or still
            # a TODO), so the card falls back to the reference.
            # full_title(_de): the whole translated title for the holding's own page
            # (the card's is shortened with [...]); original_title: the archive's
            # title in its own language, original_title_card the shortened form.
            for key in ('card_title', 'card_title_de', 'full_title', 'full_title_de',
                        'original_title', 'original_title_card'):
                val = str(u.get(key) or '').strip()
                f.write(f'  {key}: {yaml_opt(None if not val or val.upper().startswith("TODO") else val)}\n')
            # The kinds of material (reference/unit_types.yml), one or two slugs.
            tys = u.get('types') or []
            if isinstance(tys, str):
                tys = [tys]
            tys = [x for x in tys if str(x).upper() != 'TODO']
            for ty in tys:
                if ty not in UNIT_TYPES:
                    raise SystemExit(f'{u.slug}: unknown type {ty!r} (reference/unit_types.yml)')
            f.write(f'  listed_in: {yaml_opt(u.get("listed_in") or None)}\n')
            f.write(f'  types: [{", ".join(tys)}]\n')
            # The languages of the documents (reference/languages.yml), the
            # main one first; the holding's header lists them.
            lgs = u.get('languages') or []
            if isinstance(lgs, str):
                lgs = [lgs]
            lgs = [x for x in lgs if str(x).upper() != 'TODO']
            for lg in lgs:
                if lg not in UNIT_LANGS:
                    raise SystemExit(f'{u.slug}: unknown language {lg!r} (reference/languages.yml)')
            f.write(f'  languages: [{", ".join(lgs)}]\n')
            # Where the source itself is online (unit.yml `online:`, a URL or {url, label}; the
            # editor, 2026-11-27: "include a link to the original source if it was found online").
            # One place or several (a list, 2026-12-02: the catalogue entry and the scans elsewhere, or
            # the volumes of a printed edition); each a URL or {url, label, scans}.
            onl = u.get('online') or []
            onl = onl if isinstance(onl, list) else [onl]
            links = []
            for o in onl:
                if isinstance(o, dict):
                    o_url, o_label = str(o.get('url') or ''), str(o.get('label') or '')
                    # `scans: false`: the address is a catalogue entry, with no images (2026-12-01);
                    # the page says so.
                    o_scans = bool(o.get('scans', True))
                else:
                    o_url, o_label, o_scans = str(o), '', True
                if not o_url:
                    continue
                if not o_url.startswith(('http://', 'https://')):
                    raise SystemExit(f'{u.slug}: online: is not a web address: {o_url!r}')
                links.append('{url: %s, label: %s, scans: %s}' % (yaml_str(o_url), yaml_str(o_label), str(o_scans).lower()))
            f.write(f'  online_links: [{", ".join(links)}]\n')
            f.write(f'  description_de: {yaml_str((u.get("description_de") or "").strip())}\n')
            f.write(f'  repository: {yaml_str(u.get("repository") or "")}\n')
            f.write(f'  era: {yaml_str(u.get("era") or "")}\n')
            f.write(f'  count: {n}\n')
            f.write(f'  pages: {pages}\n')
            f.write(f'  first: {yaml_str(min(dated) if dated else "")}\n')
            f.write(f'  last: {yaml_str(max(dated) if dated else "")}\n')
            # The span the Sources page shows is the holding's own, from
            # unit.yml: the documents' datelines fall short of it wherever a
            # file is not yet divided (I. HA GR, Rep. 7 C, Nr. 3709 is one
            # placeholder document of 1800 in a file kept to 1802) or its later
            # pieces are not documents of the edition. The datelines are the
            # fallback for a holding that gives none.
            span = str(u.get('date_span') or '').strip()
            if not span or span.upper() == 'TODO':
                yrs = sorted({d[:4] for d in dated})
                span = '-'.join(dict.fromkeys([yrs[0], yrs[-1]])) if yrs else ''
            span = span.replace('-', '\u2013')
            f.write(f'  span: {yaml_str(span)}\n')
            # The list's card picture: the holding's first page - the first
            # document of the archival order, its lowest numbered page with a
            # scan - reduced to a thumb by make_thumbs.py. Written only when
            # the file is there, so the card shows no image the site does
            # not carry.
            first_rec = next((r for r in archival if r['unit'] == u.slug), None)
            first_scan = ''
            if first_rec is not None:
                scanned = sorted(p['page'] for p in (first_rec.get('pages') or [])
                                 if p.get('scan')
                                 and scans.get((u.slug, first_rec['letter_id'], p['page'])))
                if scanned:
                    first_scan = scans[(u.slug, first_rec['letter_id'], scanned[0])]
            thumb = None
            if first_scan and os.path.isfile(os.path.join(SITE, 'assets', 'scans', first_scan)):
                thumb = f'/assets/thumbs/holding-{u.slug}.jpg'
            f.write(f'  thumb: {yaml_opt(thumb)}\n')

    # A page for each holding: its description, its documents, how it was
    # prepared. The texts are hand-written and live with the holding.
    import unit_pages
    unit_pages.write(UNITS, recs, SITE, ROOT, yaml_str)

    # The reader's glossary: which words to mark in each document, and the
    # entries for the glossary page. Sets r['_gl'] for the search index below.
    import glossary_build
    glossary_build.write(glossary_build.load(ROOT), recs, ROOT, SITE, ASSETS_DIR, yaml_str)

    # Keyed by uid: the indexes above collect uids, because an archival number
    # is only unique inside its own holding.
    url_by_uid ={r['uid']: r['permalink'] for r in recs}
    label_by_uid = {r['uid']: r['letter_id'] for r in recs}
    _date_by_uid = {r['uid']: r['date_iso'] for r in recs}
    _pmc_by_uid = {r['uid']: r.get('_pmc') or {} for r in recs}
    _era_by_uid = {r['uid']: (r.get('era') or '') for r in recs}
    # Eras in reference/eras.yml's own order, and the people the editor's
    # list marks relevant (reference/people_relevant.yml; its order is the
    # order the People page shows them in).
    _era_order = [k for k, _e in sorted(unitlib.load_eras().items(),
                                        key=lambda kv: kv[1].get('order', 99))]
    _rel_path = os.path.join(ROOT, 'reference', 'people_relevant.yml')
    RELEVANT = []
    ERA_OF = {}   # the editor's era for a person, over the documents' (2026-12-05)
    if os.path.isfile(_rel_path):
        import yaml as _yrel
        with open(_rel_path, encoding='utf-8') as _fr:
            _relf = _yrel.safe_load(_fr) or {}
        RELEVANT = _relf.get('relevant') or []
        ERA_OF = _relf.get('eras') or {}
        for _s, _es in ERA_OF.items():
            for _e in _es:
                if _e not in _era_order:
                    raise SystemExit(f'people_relevant.yml: {_s}: no era {_e!r} in reference/eras.yml')
    _plmc_by_uid = {r['uid']: r.get('_plmc') or {} for r in recs}

    # The holding's label for the fallback lists of the doc-list include
    # (docs/PLACES_PLAN.md, section 8): a unit whose ref is a title (the
    # Kodeks) labels with the title; an archival holding with its archive's
    # abbreviation and its reference.
    def _abbrev(archive):
        m = re.search(r"\(([A-Za-zĄ-żą-żŁ-ł .-]+)\)", archive or "")
        return m.group(1).strip() if m else (archive or "").strip()

    _UNIT_LABEL = {}
    for _u in UNITS:
        _ref = (_u.get("ref") or "").strip()
        _ab = _abbrev(_u.get("archive", ""))
        if re.fullmatch(r"[\d/. -]+", _ref) and _ab:
            _UNIT_LABEL[_u.slug] = f"{_ab} {_ref}"    # a signature: name the archive
        elif len(_ref) > 12:
            _UNIT_LABEL[_u.slug] = _ref               # a title in itself (the Kodeks)
        else:
            _UNIT_LABEL[_u.slug] = (_ab + " " + _ref).strip()

    def _unit_label_of(uid):
        return _UNIT_LABEL.get(uid.rsplit('-', 1)[0], "")

    def letters_line(ids, counts=None):
        """The documents of one person or place: number, uid (the key into
        assets/cards.json, for the cards the page draws) and link, and with
        counts, how many times that document names them. Each row also
        carries its holding's label (docs/PLACES_PLAN.md, section 8: the
        fallback list of a place's page states the source, then the
        entries)."""
        def one(i):
            e = '{id: %s, uid: %s, url: %s' % (yaml_str(label_by_uid[i]), yaml_str(i),
                                              yaml_str(url_by_uid[i]))
            e += ', unit_label: %s' % yaml_str(_unit_label_of(i))
            return e + (', n: %d}' % counts.get(i, 0) if counts is not None else '}')
        return '  letters: [' + ', '.join(one(i) for i in ids) + ']\n'

    def span_line(ids):
        """The years the documents run over, for the counts line."""
        ys = sorted(_date_by_uid[i][:4] for i in ids if _date_by_uid.get(i))
        if not ys:
            return ''
        return '  span: %s\n' % yaml_str(ys[0] if ys[0] == ys[-1] else ys[0] + '–' + ys[-1])
    with open(os.path.join(DATA_DIR, 'people.yml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        # A person of the newspapers who names no document (Głowiecki, named
        # only in the Kuryer Polski of 1754 since that item moved out of the
        # corpus, docs/NEWSPAPERS_PLAN.md) is shown all the same, with the
        # newspapers' mentions beside them (the editor, 2026-10-22: the
        # people/places index runs over the items).
        np_people = {}
        _np_path = os.path.join(SITE, '_data', 'newspapers_mentions.yml')
        if os.path.isfile(_np_path):
            import yaml as _yaml
            with open(_np_path, encoding='utf-8') as _f:
                np_people = (_yaml.safe_load(_f) or {}).get('person') or {}
        _shown = [(slug, disp) for slug, disp, _ in PEOPLE
                  if people_index.get(slug) or np_people.get(slug)]
        for slug, _d in _shown:
            if slug not in HEADINGS:
                print(f'  people: no heading for {slug!r} in reference/people_headings.yml')
        # Alphabetical by heading: the order the page shows without script.
        _shown.sort(key=lambda sd: heading_sort_key(person_heading(sd[0], sd[1], 'en')))
        for slug, disp in _shown:
            ids = people_index.get(slug, [])
            f.write(f'- slug: {yaml_str(slug)}\n')
            f.write(f'  name: {yaml_str(disp)}\n')
            f.write(f'  heading: {yaml_str(person_heading(slug, disp, "en"))}\n')
            f.write(f'  heading_de: {yaml_str(person_heading(slug, disp, "de"))}\n')
            # Mentions, not documents: how often the documents name the person
            # (editor, 2026-10-04). docs is the number of documents.
            f.write(f'  count: {sum(_pmc_by_uid[i].get(slug, 0) for i in ids)}\n')
            f.write(f'  docs: {len(ids)}\n')
            _eras = [e for e in _era_order if any(_era_by_uid.get(i) == e for i in ids)]
            if slug in ERA_OF:
                _eras = [e for e in _era_order if e in ERA_OF[slug]]
            if not _eras:
                # The People page has no section for a person without an era
                # (the editor, 2026-12-05): give one in people_relevant.yml.
                print(f'  people: {slug!r} has no era; add it under eras: in reference/people_relevant.yml')
            f.write('  eras: [' + ', '.join(yaml_str(e) for e in _eras) + ']\n')
            if slug in RELEVANT:
                f.write('  relevant: true\n')
                f.write(f'  relevant_rank: {RELEVANT.index(slug)}\n')
            # Who this is, in two or three sentences, and when they lived.
            _b = dict(BIOS.get(slug) or {})
            # No dates known: say in which years the documents name them.
            _yrs = sorted(_date_by_uid[i][:4] for i in ids if _date_by_uid.get(i))
            # Not where the bio already gives those years (the editor, 2026-12-05:
            # "Mikołaj ... documented 1276" over a bio that dates the grant).
            if not _b.get('life') and _yrs and not all(
                    y in str(_b.get('bio') or '') for y in {_yrs[0], _yrs[-1]}):
                _span = _yrs[0] if _yrs[0] == _yrs[-1] else _yrs[0] + '-' + _yrs[-1]
                _b['life'] = 'documented ' + _span
            if _b.get('life') and not _b.get('life_de'):
                _b['life_de'] = life_de(_b['life'])
            for _k in ('life', 'life_de', 'bio', 'bio_de', 'life_note', 'life_note_de'):
                if _b.get(_k):
                    f.write(f'  {_k}: {yaml_str(" ".join(str(_b[_k]).split()))}\n')
            f.write(span_line(ids))
            f.write(letters_line(ids, {i: _pmc_by_uid[i].get(slug, 0) for i in ids}))

    with open(os.path.join(DATA_DIR, 'places.yml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        # "Unknown" sorts last rather than alphabetically among the real places.
        for place in sorted(place_index, key=lambda p: (p == 'Unknown', p)):
            ids = place_index[place]
            f.write(f'- name: {yaml_str(place)}\n')
            f.write(f'  slug: {yaml_str(slugify(place))}\n')
            f.write(f'  count: {len(ids)}\n')
            f.write(osm_lines(place))
            f.write(f'  docs: {len(ids)}\n')
            f.write(span_line(ids))
            f.write(letters_line(ids))

    # Kept in its own file rather than folded into places.yml: that one answers
    # "written here", this one "named here", and a place can score high on one
    # and not appear in the other at all. Summing them would state a number
    # that is true of neither question.
    with open(os.path.join(DATA_DIR, 'places_named.yml'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        for slug in sorted(named_index,
                           key=lambda s: (-len(named_index[s]),
                                          PLACE_DISP.get(s, s))):
            ids = named_index[slug]
            f.write(f'- slug: {yaml_str(slug)}\n')
            f.write(f'  name: {yaml_str(PLACE_DISP.get(slug, slug))}\n')
            f.write(f'  count: {sum(_plmc_by_uid[i].get(slug, 0) for i in ids)}\n')
            f.write(osm_lines(PLACE_DISP.get(slug, slug)))
            f.write(f'  docs: {len(ids)}\n')
            f.write(span_line(ids))
            f.write(letters_line(ids, {i: _plmc_by_uid[i].get(slug, 0) for i in ids}))

    # The medieval spellings of an estate, with their years, shown on its card
    # beside the German form in its name (`medieval` in reference/places.yml;
    # the editor, 2026-10-16: "conveniently grouped").
    import yaml
    with open(os.path.join(ROOT, 'reference', 'places.yml'), encoding='utf-8') as _pf:
        _place_recs = (yaml.safe_load(_pf) or {}).get('places') or {}
    with open(os.path.join(DATA_DIR, 'estates.yml'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        for slug in sorted(estate_index,
                           key=lambda s: (-len(estate_index[s]),
                                          PLACE_DISP.get(s, s))):
            ids = estate_index[slug]
            f.write(f'- slug: {yaml_str(slug)}\n')
            f.write(f'  name: {yaml_str(PLACE_DISP.get(slug, slug))}\n')
            _rec = _place_recs.get(slug) or {}
            if _rec.get('medieval'):
                f.write('  medieval: [' + ', '.join(yaml_str(str(x)) for x in _rec['medieval']) + ']\n')
            # Later official names, each with its source (`renamed` in
            # reference/places.yml; the editor, 2026-10-21: Drommin).
            if _rec.get('renamed'):
                f.write('  renamed:\n')
                for _r in _rec['renamed']:
                    f.write('  - {' + ', '.join(f'{k}: {yaml_str(str(_r.get(k, "")))}'
                            for k in ('name', 'years', 'en', 'de', 'source', 'url')) + '}\n')
            f.write(f'  count: {len(ids)}\n')
            f.write(osm_lines(PLACE_DISP.get(slug, slug)))
            f.write(f'  docs: {len(ids)}\n')
            f.write(span_line(ids))
            f.write(letters_line(ids))

    # The Places page's index of places in two tiers (the editor's rulings of
    # 2026-10-26 and 2026-10-27; docs/PLACES_PLAN.md, sections 7-8): tier 1
    # the places of the Trąbczyn/Zagórów area together with every name of the
    # editor's original list (reference/place_tiers.yml, built from the match
    # run's 112 and the register's area: trabczyn-zagorow places), tier 2
    # everything else — the Hohenlohe estates elsewhere, the places of
    # writing, the register's far list. Every place of the index has its own
    # page (section 8), the estates included; there are no cards.
    # Each row carries the place's kind in both languages, for the index's
    # "name — kind" line and the page's standfirst.
    _gz_dir = os.path.join(ROOT, 'reference', 'gazetteer')
    _gaz = {}
    for _fn in sorted(os.listdir(_gz_dir)):
        if not _fn.endswith('.yml'):
            continue
        with open(os.path.join(_gz_dir, _fn), encoding='utf-8') as _gf:
            _g = yaml.safe_load(_gf) or {}
        _gaz[_g.get('slug') or _fn[:-4]] = _g
    _tiers = yaml.safe_load(io.open(os.path.join(ROOT, 'reference',
                                                 'place_tiers.yml'),
                                    encoding='utf-8'))
    _t1_manifest = set(_tiers['tier1'])
    _t2_manifest = set(_tiers['tier2'])
    _KIND_EN = {'village': 'Village', 'estate': 'Estate', 'town': 'Town',
                'city': 'City', 'country': 'Country', 'region': 'Region',
                'settlement': 'Settlement', 'colony': 'Colony',
                'hamlet': 'Hamlet', 'folwark': 'Folwark',
                'oleder-settlement': 'Olęder settlement',
                'isolated-dwellings': 'Isolated dwellings',
                'forest': 'Forest', 'forest-precinct': 'Forest precinct',
                'tavern': 'Tavern', 'school': 'School', 'water-mill': 'Water mill',
                'mill': 'Mill', 'locale': 'Locale', 'river': 'River',
                'stream': 'Stream', 'mound': 'Mound', 'mounds': 'Mounds',
                'field': 'Field', 'hill': 'Hill', 'windmills': 'Windmills',
                'foresters-house': "Forester's house",
                'cemetery': 'Cemetery', 'unknown': 'Place'}
    _KIND_DE = {'village': 'Dorf', 'estate': 'Gut', 'town': 'Stadt',
                'city': 'Stadt', 'country': 'Land', 'region': 'Region',
                'settlement': 'Siedlung', 'colony': 'Kolonie',
                'hamlet': 'Weiler', 'folwark': 'Vorwerk',
                'oleder-settlement': 'Haulandsiedlung',
                'isolated-dwellings': 'Einzelsiedlung',
                'forest': 'Wald', 'forest-precinct': 'Forstrevier',
                'tavern': 'Kretscham', 'school': 'Schule', 'water-mill': 'Wassermühle',
                'mill': 'Mühle', 'locale': 'Örtlichkeit', 'river': 'Fluss',
                'stream': 'Bach', 'mound': 'Hügel', 'mounds': 'Hügel',
                'field': 'Flur', 'hill': 'Hügel', 'windmills': 'Windmühlen',
                'foresters-house': 'Försterhaus',
                'cemetery': 'Friedhof', 'unknown': 'Ort'}

    def _kind_pair(_slug):
        _g = _gaz.get(_slug)
        _k = (_g.get('kind') if _g else None) or (_place_recs.get(_slug) or {}).get('kind')
        _k = (_k or 'unknown').lower()
        return _KIND_EN.get(_k, _k or 'Place'), _KIND_DE.get(_k, _k or 'Ort')

    _gaz_by_register = {(_gv or {}).get('register'): _gv for _gv in _gaz.values()
                        if (_gv or {}).get('register')}

    def _row(_slug, _name):
        _ken, _kde = _kind_pair(_slug)
        _g = _gaz.get(_slug)
        # The index parenthetical and the page-title pair carry only a
        # colony's renaming German name (the gazetteer's german:, e.g.
        # Sophienthal -> Olechowo). The register's german: is the place's
        # own German name (Klein Althammer): it shows as the German index
        # name, not as a parenthetical.
        _ggr = (_g or {}).get('german')
        _rgr = (_place_recs.get(_slug) or {}).get('german')
        # A place that no longer exists (the gazetteer's status: historical) is
        # set in italics in the lists (the editor, 2026-12-05).
        _ge = _g or _gaz_by_register.get(_slug) or {}
        return {'slug': _slug, 'name': _name,
                'name_de': _rgr or _name,
                'kind_en': _ken, 'kind_de': _kde,
                'german': _ggr or '',
                'historical': _ge.get('status') == 'historical'}

    _tier1, _seen = [], set()
    for _slug in sorted(_t1_manifest):
        _rslug = (_gaz.get(_slug) or {}).get('register') or _slug
        _name = ((_gaz.get(_slug) or {}).get('heading')
                 or (_place_recs.get(_rslug) or {}).get('display') or _rslug)
        _tier1.append(_row(_rslug, _name))
        _seen.update((_rslug, _slug))
    # every gazetteer place belongs to tier 1 as well: the gazetteer is the
    # editor's own index of the Trąbczyn/Zagórów area (as the section-7 rule
    # had it), not every one of its slugs is a register place of area
    # trabczyn-zagorow
    for _gslug, _g in _gaz.items():
        _rslug = _g.get('register') or _gslug
        if _rslug in _seen or _gslug in _seen:
            continue
        _tier1.append(_row(_gslug, _g.get('heading') or _gslug))
        _seen.update((_rslug, _gslug))
    for _slug, _rec in _place_recs.items():
        if _rec.get('area') == 'trabczyn-zagorow' and _slug not in _seen:
            _tier1.append(_row(_slug, _rec.get('display') or _slug))
            _seen.add(_slug)
    # The editor's cross-references ("Ingelfingen, Kolonia - see Anielewo"):
    # the gazetteer keeps them as `aliases` (the import of 2026-10-23 and the
    # editor's ruling of 2026-11-21, "with cross-references to these
    # entries"); each stands in tier 1 as a line pointing to its entry. An
    # alias that is now an entry's own heading, or only the target's heading
    # without its marks (Swiatniki), is left out.
    def _fold(_s):
        _s = (_s or '').replace('ł', 'l').replace('Ł', 'L')
        return ''.join(_c for _c in unicodedata.normalize('NFKD', _s)
                       if not unicodedata.combining(_c)).casefold().strip()
    _headings = {_fold(_g.get('heading')) for _g in _gaz.values()}
    for _gslug, _g in _gaz.items():
        _target = _g.get('register') or _gslug
        for _alias in _g.get('aliases') or []:
            if _fold(_alias) in _headings:
                continue
            _tier1.append({'slug': _target, 'name': _alias, 'name_de': _alias,
                           'see': _g.get('heading') or _gslug, 'kind_en': '', 'kind_de': '',
                           'german': ''})
    # one line per alias name: "Stara Huta Olędry - see Huta Łukomska and Huta
    # Trąbczyńska" (the editor, 2026-11-24), not one line per target
    _joined, _byname = [], {}
    for _r in _tier1:
        if not _r.get('see'):
            _joined.append(_r)
            continue
        _k = _r['name']
        if _k in _byname:
            _t = {'slug': _r['slug'], 'name': _r['see']}
            if _t not in _byname[_k]['sees']:
                _byname[_k]['sees'].append(_t)
            continue
        _r['sees'] = [{'slug': _r['slug'], 'name': _r['see']}]
        _byname[_k] = _r
        _joined.append(_r)
    _tier1 = _joined
    _tier1.sort(key=lambda x: place_sort_key(x['name']))
    _tier2 = []
    for _slug, _rec in _place_recs.items():
        if _slug in _seen or _slug in _t1_manifest:
            continue
        _tier2.append(_row(_slug, _rec.get('display') or _slug))
        _seen.add(_slug)
    # an estate of the edition that the register does not carry still gets
    # its page (section 8: every place of the edition)
    for _e in estate_index:
        if _e not in _seen:
            _tier2.append(_row(_e, (_place_recs.get(_e) or {}).get('display')
                               or _e.replace('-', ' ').title()))
    _tier2.sort(key=lambda x: place_sort_key(x['name']))
    with open(os.path.join(DATA_DIR, 'places_index.yml'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        f.write('# The Places page index of places in two tiers\n')
        f.write('# (docs/PLACES_PLAN.md, sections 7-8, the ruling of\n')
        f.write("# 2026-10-27). Tier 1: the editor's list of 112 and the\n")
        f.write('# register places marked area: trabczyn-zagorow.\n')
        f.write('# Tier 2: everything else. Every place has its own page;\n')
        f.write('# each row carries its kind in both languages.\n')
        yaml.safe_dump({'tier1': _tier1, 'tier2': _tier2}, f,
                       allow_unicode=True, default_flow_style=False,
                       sort_keys=False, width=100)

    # ---------- eras and themes ----------
    # The vocabularies are authored in reference/; the COUNTS AND SPANS are
    # computed here, every time, from the documents actually assigned. That is
    # the whole point: an era's dates are a fact about its contents, so adding a
    # holding corrects them instead of leaving a hand-typed range to rot.
    # reference/eras.yml states no date at all.
    for fname, key, vocab in (('eras.yml', 'era', unitlib.load_eras()),
                              ('themes.yml', 'themes', unitlib.load_themes())):
        rows = []
        for slug, e in sorted(vocab.items(), key=lambda kv: kv[1].get('order', 99)):
            if key == 'era':
                mine = [r for r in recs if (r.get('era') or '') == slug]
            else:
                mine = [r for r in recs if slug in (r.get('themes') or [])]
            yrs = sorted(r['date_iso'][:4] for r in mine if r.get('date_iso'))
            rows.append((slug, e, mine, yrs))
        with open(os.path.join(DATA_DIR, fname), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# Generated by build_site_data.py - do not hand-edit.\n')
            f.write('# Labels and blurbs come from reference/%s; counts and spans\n' % fname)
            f.write('# are computed from the documents assigned to each.\n')
            for slug, e, mine, yrs in rows:
                f.write('- slug: %s\n' % yaml_str(slug))
                f.write('  order: %d\n' % e.get('order', 99))
                f.write('  status: %s\n' % yaml_str(e.get('status') or 'draft'))
                f.write('  count: %d\n' % len(mine))
                f.write('  first: %s\n' % yaml_str(yrs[0] if yrs else ''))
                f.write('  last: %s\n' % yaml_str(yrs[-1] if yrs else ''))
                for k in ('label_en', 'label_de', 'blurb_en', 'blurb_de',
                          'ownership_en', 'ownership_de',
                          'intro_en', 'intro_de'):
                    if e.get(k):
                        f.write('  %s: %s\n' % (k, yaml_str(' '.join(str(e[k]).split()))))
                for k in ('page_en', 'page_de'):
                    if e.get(k):
                        f.write('  %s: true\n' % k)

    years = Counter(r['date_iso'][:4] for r in recs if r['date_iso'])
    with open(os.path.join(DATA_DIR, 'stats.yml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Generated by build_site_data.py - do not hand-edit.\n')
        f.write(f'total: {len(recs)}\n')
        f.write(f'letters: {sum(1 for r in recs if r["doc_type"] == "letter")}\n')
        f.write(f'undated: {sum(1 for r in recs if not r["date_iso"])}\n')
        # The span on the home page: the first and last year a dated document
        # bears. It was typed into the page as 1798-1816 and went stale when
        # the holdings of 1794 and of 1818 to 1832 came in.
        f.write(f'first_year: {min(years) if years else ""}\n')
        f.write(f'last_year: {max(years) if years else ""}\n')
        f.write(f'people: {len([s for s in people_index if people_index[s]])}\n')
        f.write(f'places: {len(place_index)}\n')
        f.write(f'places_named: {len(named_index)}\n')
        f.write('years:\n')
        for y in sorted(years):
            f.write(f'  - year: {y}\n    count: {years[y]}\n')

    # ---------- search / filter index ----------
    # Summaries are a finding aid written from the English translations by
    # summarise.py. They live in site/_data/summaries.yml, are not generated
    # here, and are simply carried into the index so the browse list can show
    # them without a second fetch. Absent file, absent key: the list falls back
    # to a text snippet exactly as before.
    summaries, summaries_de = {}, {}
    import yaml as _yaml
    for fn, into in (('summaries.yml', 'en'), ('summaries_de.yml', 'de')):
        sp = os.path.join(DATA_DIR, fn)
        if os.path.isfile(sp):
            loaded = _yaml.safe_load(open(sp, encoding='utf-8')) or {}
            if into == 'en':
                summaries = loaded
            else:
                summaries_de = loaded

    index = []
    for r in recs:
        index.append({
            'id': r['letter_id'],
            'uid': r['uid'],
            'unit': r['unit'],
            'url': r['permalink'],
            'pad': r['pad'],
            'date': r['date_iso'],
            'label': date_label(r),
            'label_de': date_label(r, 'de'),
            'year': r['date_iso'][:4] if r['date_iso'] else '',
            'place': r['_place'],
            'people': r['_people'],
            'themes': r.get('themes') or [],
            'era': r.get('era') or '',
            'precision': r['date_precision'],
            'source': r['date_source'],
            'damage': bool(r['has_damage']),
            'unc': r['uncertainty_count'],
            'dup': r['duplicate_of'],
            'parent': r['parent_letter'],
            'type': r['doc_type'],
            'n': r['n_lines'],
            'from': correspondent(r.get('sender', ''), 'en', False),
            'to': correspondent(r.get('recipient', ''), 'en', False),
            'from_de': correspondent(r.get('sender', ''), 'de', False),
            'to_de': correspondent(r.get('recipient', ''), 'de', False),
            'summary': summaries.get(r['pad'], ''),
            'summary_de': summaries_de.get(r['pad'], ''),
            # glossary entries found in the document: /documents/?term=<id>
            'gl': r.get('_gl') or [],
            # normalised text for search: hyphens resolved so wrapped words are findable
            'text': re.sub(r'\s+', ' ', r['text'].replace('¬\n', '').replace('¬', '')),
        })
    with open(os.path.join(ASSETS_DIR, 'search-index.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))
    size = os.path.getsize(os.path.join(ASSETS_DIR, 'search-index.json'))
    print(f'wrote search index ({size/1024:.0f} KB)')
    # The same rows without the full text, for the document cards on the
    # People and Places pages (assets/doc-cards.js draws them exactly as
    # Browse does): a tenth of the size, fetched when a list is first opened.
    # fields the card does not draw
    CARD_DROP = ('text', 'gl', 'pad', 'year', 'themes', 'era', 'precision', 'n')
    with open(os.path.join(ASSETS_DIR, 'cards.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump([{k: v for k, v in row.items() if k not in CARD_DROP} for row in index],
                  f, ensure_ascii=False, separators=(',', ':'))
    size = os.path.getsize(os.path.join(ASSETS_DIR, 'cards.json'))
    print(f'wrote cards ({size/1024:.0f} KB)')

    verify(recs)


def verify(recs):
    """
    Round-trip every archival line out of the generated pages.

    The diplomatic view is rendered as one <li> per manuscript line, so pulling
    those back out must reproduce the corpus's non-blank lines exactly, in order.
    A document transcribed as a table is checked cell by cell instead.
    """
    print('\n--- verification ---')
    _tables = {(u.slug, lid): t for u in UNITS for lid, t in unitlib.load_tables(u).items()}
    # Keyed by uid, not letter_id: an archival number is unique only inside its
    # own holding, so two units both having a document 7 would collide here and
    # this check would silently compare one against the other's text.
    by_uid = {r['uid']: r for r in recs}
    checked = mismatch = 0
    total_pages = 0
    for fn in os.listdir(LETTERS_DIR):
        with open(os.path.join(LETTERS_DIR, fn), encoding='utf-8') as f:
            content = f.read()
        uid = re.search(r'^uid: "(.+?)"$', content, re.M).group(1)
        total_pages += len(re.findall(r'<section class="ms-page"', content))
        checked += 1
        # A tabulated document's transcription is its table: check it against
        # the corpus cell by cell, since each of its lines is a table row.
        _rec = by_uid[uid]
        _tbl = _tables.get((_rec['unit'], _rec['letter_id']))
        if _tbl:
            if unitlib.table_rows_in_page(content) != unitlib.table_expected_rows(_tbl):
                mismatch += 1
                print(f'  MISMATCH {uid}: table differs from the corpus')
            if not _tbl.get('table_pages'):
                continue
        _tpages = (_tbl or {}).get('table_pages') or set()
        # The diplomatic view is one <li> per manuscript line, inside
        # <ol class="dip">. Scope the extraction to those lists: the page also
        # carries other <li> - the typed relations to other documents - and a
        # bare <li> match would read them back as if they were transcription.
        # read through the footnote markup of a printed edition (footnote_html)
        recovered = [html.unescape(re.sub(r'<sup class="fn">|</sup>|<span class="fn-note">|</span>', '', x))
                     for blk in re.findall(r'<ol class="dip"[^>]*>(.*?)</ol>', content, re.S)
                     for x in re.findall(r'<li(?: class="pstart")?>(.*?)</li>', blk, re.S)]
        # The rendered view is the transcription layer, which build_db.py has
        # already proven differs from the archival text only where a recorded
        # decision says so.
        expected = [l for p in by_uid[uid]['pages'] if p['page'] not in _tpages
                    for l in p.get('transcription', p['diplomatic']).split('\n')
                    if l.strip()]
        if recovered != expected:
            mismatch += 1
            print(f'  MISMATCH {uid}: {len(recovered)} lines vs {len(expected)}')
    print(f'letter pages checked    : {checked}')
    print(f'manuscript pages        : {total_pages}')
    print(f'archival lines exact    : {mismatch == 0}')
    assert checked == len(recs), f'page count {checked} != record count {len(recs)}'
    assert mismatch == 0, 'archival text was altered - refusing to continue'
    print('VERIFIED: every archival line reproduced character-for-character')


if __name__ == '__main__':
    main()
