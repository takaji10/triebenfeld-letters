# -*- coding: utf-8 -*-
"""
The queryable dataset: per-document files and standing indexes.

dataset/letters.json is a single array of every document in the project. To ask
what one holding says about Trąbczyn between 1804 and 1806 you have to load all
of it and rebuild the joins by hand. This writes the same content in a shape you
can scope a question against before opening anything:

    dataset/index/documents.json     the manifest - one compact row per document
    dataset/index/people.json        entity -> every mention, with its location
    dataset/index/places.json        place  -> the documents written there
    dataset/index/place_mentions.json place -> every document that NAMES it
    dataset/index/estates.json       estate -> the documents ABOUT it
    dataset/index/dates.json         year and month -> uids
    dataset/index/relations.json     document -> document, with the kind of link
    dataset/index/uncertainties.json every surviving marker, with its context
    dataset/documents/<uid>.json     one document, whole
    dataset/text/<uid>.txt           the same as plain text, for grepping

index/documents.json is the entry point: it carries only the fields worth
narrowing on, so an agent reaches a working set without opening a document file.

Nothing here is authored. Every value comes from dataset/letters.json, which is
itself derived from the units' corpus.txt, so a rebuild reproduces the lot.
letters.json is left in place: the site and the verifier still read it.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.dirname(
    _os.path.abspath(__file__)))))
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'pipeline'))
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))

import io, sys, os, json, re
from collections import defaultdict, Counter
from entities import (load_people, load_places, mentions,
                      place_authority, place_mentions)
import unitlib
import yaml


def load_translations():
    """Published English, keyed by pad.

    It lives in site/_data/translations/ because that is where the website
    reads it, but it is not a site artefact: it is part of the edition. Kept
    out of the dataset it was searchable by nothing except the website.
    """
    d = os.path.join(ROOT, 'site', '_data', 'translations')
    out = {}
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.yml'):
            continue
        with open(os.path.join(d, fn), encoding='utf-8') as f:
            y = yaml.safe_load(f) or {}
        out[fn[:-4]] = y
    return out


def load_summaries():
    """English and German summaries, keyed by pad."""
    out = {}
    for lang, fn in (('en', 'summaries.yml'), ('de', 'summaries_de.yml')):
        p = os.path.join(ROOT, 'site', '_data', fn)
        if not os.path.isfile(p):
            continue
        with open(p, encoding='utf-8') as f:
            out[lang] = yaml.safe_load(f) or {}
    return out

def load_readings():
    """The whole-letter reading of each document, keyed by pad.

    units/<slug>/reading.json, where a holding has been read letter by letter
    (pipeline/review/read_letters.py): who writes to whom about what, how
    legible it is, every statement of the summary with the lines it rests on,
    and the words suspected but not proven to be misread. Authored once and
    paid for; carried into the dataset so a question can use it without
    re-reading the German.
    """
    out = {}
    for u in unitlib.load_units():
        p = os.path.join(u.dir, 'reading.json')
        if os.path.isfile(p):
            with open(p, encoding='utf-8') as f:
                out.update(json.load(f))
    return out

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CORPUS = os.path.join(ROOT, 'dataset')
INDEX = os.path.join(CORPUS, 'index')
DOCS = os.path.join(CORPUS, 'documents')
TEXT = os.path.join(CORPUS, 'text')

# Every marker the transcription uses to admit doubt or damage.
MARKER = re.compile(r'\[[^\]]*(?:\?|\.\.\.)[^\]]*\]')


def write_json(path, obj):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1, sort_keys=False)


def main():
    for d in (INDEX, DOCS, TEXT):
        os.makedirs(d, exist_ok=True)
    with open(os.path.join(CORPUS, 'letters.json'), encoding='utf-8') as f:
        recs = json.load(f)
    people = load_people()
    canon = load_places()
    places = place_authority()
    trans = load_translations()
    summaries = load_summaries()
    readings = load_readings()
    print(f'{len(recs)} documents, {len(people)} people in the authority')

    manifest, people_idx, place_idx = [], defaultdict(list), defaultdict(list)
    named_idx = defaultdict(list)
    estate_idx = defaultdict(list)
    date_idx, rel_idx, unc_idx = defaultdict(list), [], []
    n_mentions = n_named = 0
    _REPO_OF = {u.slug: (u.get('repository') or '') for u in unitlib.load_units()}

    for r in recs:
        uid = r['uid']
        ms = mentions(r, people)
        n_mentions += len(ms)
        # Where a document was WRITTEN and what it NAMES are two questions, and
        # for most of this project the second is the one worth asking. A grant
        # of the Kamionna estates issued from Berlin is about Kamionna; the
        # dateline says Berlin and nothing else. Kept in separate indexes
        # because no single number for such a place is true on its own.
        pms = place_mentions(r, places)
        n_named += len(pms)
        place = canon.get(r['place'], r['place']) or 'Unknown'

        # --- the document, whole -------------------------------------------
        tr = trans.get(r['pad']) or {}
        segs = tr.get('segments') or []
        en = '\n\n'.join((x.get('en') or '').strip() for x in segs
                         if (x.get('en') or '').strip())
        sum_en = (summaries.get('en', {}) or {}).get(r['pad']) or ''
        sum_de = (summaries.get('de', {}) or {}).get(r['pad']) or ''

        # Who and where the ENGLISH names, tied to the same entity slugs as the
        # German. Without this the translation is a flat string: a reader of the
        # English cannot be shown who a passage is about, and the dataset cannot
        # be asked the question either - the forms differ (Wien -> Vienna), so
        # grepping the English is not a substitute.
        en_mentions, en_names = [], []
        for seg in segs:
            for n in (seg.get('names') or []):
                de_form = (n.get('de') or '').strip()
                en_form = (n.get('en') or '').strip()
                if not en_form:
                    continue
                hit = next((m for m in ms if m['surface'] == de_form
                            or m['display'] == de_form), None)
                en_mentions.append({
                    'entity': hit['entity'] if hit else '',
                    'display': hit['display'] if hit else en_form,
                    'kind': (hit or {}).get('kind') or n.get('kind') or '',
                    'surface_de': de_form, 'surface_en': en_form,
                    'page': seg.get('page'),
                })
                en_names.append(en_form)

        doc = dict(r)
        doc['mentions'] = ms
        doc['mentions_english'] = en_mentions
        doc['place_canonical'] = place
        doc['place_mentions'] = pms
        doc['translation_status'] = tr.get('status') or 'untranslated'
        doc['translation'] = segs
        doc['text_english'] = en
        doc['summary_en'] = sum_en
        doc['summary_de'] = sum_de
        doc['reading'] = readings.get(r['pad']) or {}
        write_json(os.path.join(DOCS, uid + '.json'), doc)

        # --- the plain-text mirror -----------------------------------------
        # Without a full-text index, grep is the search; grepping JSON gives
        # hits nobody can read. This gives a hit that can be quoted and cited.
        head = [f'# {uid}  {r["letter_id"]}  {r.get("doc_type") or "document"}',
                f'# {r.get("date_iso") or "undated"}  {place or ""}'.rstrip(),
                f'# {r["permalink"]}', '']
        # German first, then the summary and the English under their own
        # headings, so a grep hit says which language it was found in.
        body = ['\n'.join(head), r['text']]
        # Text written sideways on the page stands in the text above like any
        # other line; this says which lines those are (document line numbers).
        side = []
        for p in (r.get('pages') or []):
            ks = p.get('sideways_lines') or []
            runs = []
            for k in ks:
                if runs and k == runs[-1][1] + 1:
                    runs[-1][1] = k
                else:
                    runs.append([k, k])
            for a, b in runs:
                side.append(f'page {p["page"]}, lines {p["doc_line_start"] + a}'
                            f'-{p["doc_line_start"] + b}')
        if side:
            body.append('\n--- WRITTEN SIDEWAYS ON THE PAGE ---\n' + '\n'.join(side))
        # The same for text the receiving office wrote on the letter.
        office = []
        for p in (r.get('pages') or []):
            ks = p.get('office_lines') or []
            if ks:
                office.append(f'page {p["page"]}, lines {p["doc_line_start"] + ks[0]}'
                              f'-{p["doc_line_start"] + ks[-1]}')
        if office:
            body.append('\n--- WRITTEN BY THE RECEIVING OFFICE ---\n' + '\n'.join(office))
        # And for a note written in the margin.
        margin = []
        for p in (r.get('pages') or []):
            ks = p.get('margin_lines') or []
            if ks:
                margin.append(f'page {p["page"]}, lines {p["doc_line_start"] + ks[0]}'
                              f'-{p["doc_line_start"] + ks[-1]}')
        if margin:
            body.append('\n--- WRITTEN IN THE MARGIN ---\n' + '\n'.join(margin))
        # And for a second voice in another hand (hand_notes.yml).
        hand = []
        for p in (r.get('pages') or []):
            ks = p.get('hand_lines') or []
            if ks:
                hand.append(f'page {p["page"]}, lines {p["doc_line_start"] + ks[0]}'
                            f'-{p["doc_line_start"] + ks[-1]}')
        if hand:
            body.append('\n--- WRITTEN IN ANOTHER HAND ---\n' + '\n'.join(hand))
        # And for the notes of the issuing office (issuing_notes.yml).
        issuing = []
        for p in (r.get('pages') or []):
            ks = p.get('issuing_lines') or []
            if ks:
                issuing.append(f'page {p["page"]}, lines {p["doc_line_start"] + ks[0]}'
                               f'-{p["doc_line_start"] + ks[-1]}')
        if issuing:
            body.append('\n--- WRITTEN BY THE ISSUING OFFICE ---\n' + '\n'.join(issuing))
        if sum_de:
            body.append('\n--- SUMMARY (German) ---\n' + sum_de)
        if sum_en:
            body.append('\n--- SUMMARY (English) ---\n' + sum_en)
        if en:
            body.append('\n--- ENGLISH TRANSLATION (%s) ---\n%s'
                        % (doc['translation_status'], en))
        with open(os.path.join(TEXT, uid + '.txt'), 'w',
                  encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(body) + '\n')

        # --- indexes --------------------------------------------------------
        marks = MARKER.findall(r['text'])
        manifest.append({
            'uid': uid, 'unit': r['unit'], 'letter_id': r['letter_id'],
            'doc_type': r.get('doc_type') or '', 'language': r.get('language') or 'de',
            # era and themes travel with the document; repository is a property
            # of the holding, joined from the unit record rather than repeated
            # on every row of build_db's flat table.
            'era': r.get('era') or '', 'themes': r.get('themes') or [],
            'repository': _REPO_OF.get(r['unit'], ''),
            'date_iso': r.get('date_iso') or '', 'date_precision': r.get('date_precision') or '',
            'date_source': r.get('date_source') or '', 'place': place,
            'sender': r.get('sender') or '', 'recipient': r.get('recipient') or '',
            'n_pages': len(r.get('pages') or []), 'n_lines': r.get('n_lines') or 0,
            'scans': [{'page': p['page'], 'page_id': p.get('page_id', ''),
                       'image': p.get('scan', '')} for p in (r.get('pages') or [])],
            'uncertainty_count': len(marks), 'has_damage': bool(r.get('has_damage')),
            'rough_transcription': bool(r.get('rough_transcription')),
            'mentions': len({m['entity'] for m in ms}),
            'places_named': len({m['entity'] for m in pms}),
            # Authored: what the document is about, not what it mentions.
            'estates': r.get('estates') or [],
            'translation_status': doc['translation_status'],
            'has_summary': bool(sum_en), 'has_summary_de': bool(sum_de),
            'legibility': (readings.get(r['pad']) or {}).get('legibility') or '',
            'title': f'{(r.get("doc_type") or "document").replace("_", " ")} {r["letter_id"]}',
            'path': f'documents/{uid}.json', 'text_path': f'text/{uid}.txt',
            'permalink': r['permalink'],
        })
        # A name as the ENGLISH gives it. There is no line number: the
        # translation is prose and does not preserve the manuscript's lines. It
        # does know its page, so page_id and the image come from the record
        # rather than being left blank - a reader who finds a name in the
        # English can still be shown the page it was read from.
        _pg = {p['page']: p for p in (r.get('pages') or [])}
        for m in en_mentions:
            if m['entity']:
                src = _pg.get(m['page']) or {}
                people_idx[m['entity']].append({
                    'uid': uid, 'surface': m['surface_en'], 'page': m['page'],
                    'page_id': src.get('page_id', ''), 'scan': src.get('scan', ''),
                    'line': 0, 'language': 'en',
                })
        for m in ms:
            # Both numbers. `line` is the unit-absolute one every tool and every
            # transcription decision is keyed to; `doc_line` is what the site
            # shows, numbered from 1 in each document. The published page
            # carries only the second, so this index is where a citation in one
            # scheme is turned into the other.
            people_idx[m['entity']].append({
                'uid': uid, 'surface': m['surface'], 'page': m['page'],
                'page_id': m['page_id'], 'scan': m.get('scan', ''),
                'line': m['line'], 'doc_line': m.get('doc_line'),
            })
        place_idx[place].append(uid)
        for m in pms:
            named_idx[m['entity']].append({
                'uid': uid, 'surface': m['surface'], 'page': m['page'],
                'page_id': m['page_id'], 'scan': m.get('scan', ''),
                'line': m['line'], 'doc_line': m.get('doc_line'),
            })
        for slug in (r.get('estates') or []):
            estate_idx[slug].append(uid)
        if r.get('date_iso'):
            date_idx[r['date_iso'][:4]].append(uid)
        for rel in (r.get('relations') or []):
            rel_idx.append({'from': uid, 'kind': rel.get('kind', ''),
                            'to': f'{r["unit"]}-{rel.get("target", "")}',
                            'note': rel.get('note', '')})
        if r.get('duplicate_of'):
            rel_idx.append({'from': uid, 'kind': 'duplicate_of',
                            'to': f'{r["unit"]}-{r["duplicate_of"]}', 'note': ''})
        # every surviving marker, with the line it sits on
        for p in (r.get('pages') or []):
            for i, line in enumerate(p['diplomatic'].split('\n')):
                for mk in MARKER.findall(line):
                    unc_idx.append({
                        'uid': uid, 'marker': mk, 'page': p['page'],
                        'page_id': p.get('page_id', ''), 'scan': p.get('scan', ''),
                        'line': p['line_start'] + i,
                        'doc_line': p['doc_line_start'] + i,
                        'context': line.strip()[:120],
                    })

    disp = {slug: d for slug, d, _ in people}
    pdisp = {slug: d for slug, d, _ in places}
    write_json(os.path.join(INDEX, 'documents.json'), manifest)
    write_json(os.path.join(INDEX, 'people.json'),
               [{'entity': k, 'display': disp.get(k, k), 'count': len(v),
                 'documents': sorted({m['uid'] for m in v}), 'mentions': v}
                for k, v in sorted(people_idx.items(), key=lambda kv: -len(kv[1]))])
    write_json(os.path.join(INDEX, 'places.json'),
               [{'place': k, 'count': len(v), 'documents': v}
                for k, v in sorted(place_idx.items(),
                                   key=lambda kv: (kv[0] == 'Unknown', -len(kv[1])))])
    write_json(os.path.join(INDEX, 'place_mentions.json'),
               [{'entity': k, 'display': pdisp.get(k, k), 'count': len(v),
                 'documents': sorted({m['uid'] for m in v}), 'mentions': v}
                for k, v in sorted(named_idx.items(), key=lambda kv: -len(kv[1]))])
    # The third question about a place, and the only one a reading settles:
    # which estate the document is FOR. Kept apart from both the others.
    write_json(os.path.join(INDEX, 'estates.json'),
               [{'entity': k, 'display': pdisp.get(k, k), 'count': len(v),
                 'documents': sorted(v)}
                for k, v in sorted(estate_idx.items(), key=lambda kv: -len(kv[1]))])
    write_json(os.path.join(INDEX, 'dates.json'),
               [{'year': k, 'count': len(v), 'documents': sorted(v)}
                for k, v in sorted(date_idx.items())])
    write_json(os.path.join(INDEX, 'relations.json'), rel_idx)
    write_json(os.path.join(INDEX, 'uncertainties.json'), unc_idx)

    # The manifest's uncertainty_count must equal the rows in the uncertainty
    # index, or one of the two is lying about where the evidence is weak.
    a = sum(d['uncertainty_count'] for d in manifest)
    b = len(unc_idx)
    print(f'  documents/  {len(manifest)} files')
    print(f'  text/       {len(manifest)} files')
    print(f'  people      {len(people_idx)} entities, {n_mentions} mentions')
    print(f'  places      {len(place_idx)} datelines, '
          f'{len(named_idx)} named, {n_named} mentions')
    print(f'  estates     {len(estate_idx)} in focus across '
          f'{len({u for v in estate_idx.values() for u in v})} documents')
    print(f'  dates       {len(date_idx)} years')
    print(f'  relations   {len(rel_idx)}')
    print(f'  uncertainty {b} markers')
    print(f'VERIFY manifest uncertainty total == index rows : {a == b} ({a} vs {b})')
    assert a == b, 'uncertainty counts disagree'
    missing = [d['uid'] for d in manifest
               if not os.path.isfile(os.path.join(CORPUS, d['path']))]
    print(f'VERIFY every manifest row has its document file  : {not missing}')
    assert not missing
    uids = {d['uid'] for d in manifest}
    bad = [r for r in rel_idx if r['to'] not in uids]
    print(f'VERIFY every relation names a document that exists: {not bad}'
          + (f'  {bad[:3]}' if bad else ''))


if __name__ == '__main__':
    main()
