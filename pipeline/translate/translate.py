# -*- coding: utf-8 -*-
"""English translation of the letters, one letter per request, page by page out.

    python translate.py --check                 # validate key/model, ~4 tokens
    python translate.py --pilot                 # the 12-letter convention sample, live
    python translate.py --letters 48,302,136    # named letters, live
    python translate.py --all --batch           # everything outstanding, at half price
    python translate.py --collect               # merge finished batches
    python translate.py --rerun-flagged --tag B # second witness, flagged pages only

Why the unit of work is a LETTER and not a page, unlike retranscribe.py: there
each page was an independent image and context would have been contamination.
Here sentences run across page breaks, pronouns point back several pages, and
half the business of a letter is only intelligible from its opening. So the
whole letter goes in and per-page segments come back, keyed (letter_id, page) -
the one join key that survives a corpus edit, since line numbers do not.

The standing instruction, and the reason this script exists in this shape:
translation is a fluency machine. Handed a corrupt German sentence a model will
produce a smooth English one, silently turning a transcription error into a
fluent falsehood no reader can catch. So the model is required to report what it
could not parse instead of inventing sense, and its guesses at what the German
*should* say are kept in a separate field where they cannot leak into the text
the site displays. check_translations.py then verifies mechanically that every
numeral, every settled name and every mark of doubt survived the crossing.

Nothing here writes to the corpus, letters.json, or anything pipeline/regenerate.py
rebuilds. Output goes to translation-raw/, and only publish_translations.py
moves it into site/_data/translations/.
"""
import os as _os, sys as _sys
# pipeline scripts are run directly from two levels down; make the project
# root importable so `import unitlib` and the sibling modules resolve
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.dirname(
    _os.path.abspath(__file__)))))
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'pipeline'))

import io, os, re, sys, csv, json, time, argparse

import yaml
import hashlib
import anthropic
import unitlib
import termbase
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UNIT = unitlib.one_unit(unitlib.unit_arg())
LETTERS = os.path.join(ROOT, 'dataset', 'letters.json')
GLOSSARY = os.path.join(ROOT, 'reference', 'translation_glossary.yml')
CORRESPONDENTS = os.path.join(UNIT.dir, 'correspondents.json')
# The whole-document reading (read_letters.py), where the unit has one: what
# each document is about, how legible it is, and the words suspected of being
# misread. Given to the translator as context, so a garbled passage is marked
# rather than smoothed into fluent English.
READING = os.path.join(UNIT.dir, 'reading.json')

MODEL = 'claude-opus-5'
MAX_TOKENS = 16000       # floor: enough for any letter in the correspondence
MAX_TOKENS_CEILING = 32000
ATTEMPTS = 3           # a refused result is retried; see run_live()

# $ per million tokens (input, output), for the run's own cost readout.
PRICES = {'claude-opus-5': (5, 25), 'claude-fable-5-1': (10, 50),
          'claude-sonnet-5': (2, 10), 'claude-opus-4-8': (5, 25)}

# Language and pilot sample are properties of the holding, not of the
# translator, and used to sit here as constants naming one unit's documents.
# They now come from units/<slug>/rulings.yml and units/<slug>/unit.yml.
LANG_NAME = {'pl': 'Polish', 'fr': 'French', 'la': 'Latin', 'de': 'German', 'ru': 'Russian',
             'la,pl': 'Latin and Polish'}


def _lang_map(unit):
    """{letter_id: 'Polish'} for documents not in German."""
    codes = unitlib.load_rulings(unit)['DOC_LANGUAGE']
    return {k: LANG_NAME.get(v, v) for k, v in codes.items() if v and v != 'de'}


def _pilot(unit):
    """The holding's convention-setting sample, or empty if it declares none."""
    return [str(x) for x in (unit.get('translation_pilot') or [])]


LANG = _lang_map(UNIT)
PILOT = _pilot(UNIT)


# ----------------------------------------------------------------- prompt --

_GLOSSARY = []


def load_glossary():
    if not _GLOSSARY:
        _GLOSSARY.append(termbase.load())
    return _GLOSSARY[0]


def glossary_table(g):
    """The termbase, flattened into the form the model actually needs."""
    out = []
    for sect, head in termbase.SECTIONS:
        if not g.get(sect):
            continue
        out.append(f'\n{head}')
        for e in g[sect]:
            if not (e.get('render') or '').strip():
                # An entry with no fixed rendering: the term names a CLASS whose
                # English is whatever the page says - a settlement name, for one.
                # Printing "keep as ``" told the model nothing at all.
                rule = 'keep exactly as the page spells it'
            elif e['policy'] == 'keep':
                rule = f"keep as `{e['render']}`"
            else:
                rule = f"render as `{e['render']}`"
            line = f"  {e['term']} -> {rule}"
            if e.get('gloss'):
                line += f"   ({e['gloss']})"
            out.append(line)
    nm = g.get('never_merge') or []
    if nm:
        out.append('\nNEVER MERGE THESE - they are DIFFERENT places or people,'
                   ' however alike they look.')
        out.append('  The canonical table above resolves misspellings. These are'
                   ' not misspellings of each other, and folding one into the'
                   ' other is a factual error, not a tidy-up:')
        for name, others in nm:
            out.append(f'  {name} is NOT {" and NOT ".join(others)}')
    out.append('\nRARE CONFUSION PAIRS - flag EVERY occurrence, without exception:')
    for e in g['rare_pairs']:
        out.append(f"  {e['pair'][0]} / {e['pair'][1]}: {e['note']}")
    out.append('\nWATCH-LIST - common, so flag only where genuinely ambiguous in context:')
    for e in g['watchlist']:
        out.append(f"  {e['pair'][0]} / {e['pair'][1]}: {e['note']}")
    return '\n'.join(out)


def unit_preamble(unit):
    """What this holding is, in its own words.

    The prompt used to open by describing one holding - letters, 1798-1816, one
    estate agent - and every holding got that description whatever it actually
    contained. A volume of title deeds from 1766 is not a letter file, and
    telling the translator it is invites it to render deeds as correspondence.
    """
    title = ' '.join((unit.get('title') or '').split())
    desc = ' '.join((unit.get('description') or '').split())
    span = unit.get('date_span') or ''
    ref = unit.get('ref') or unit.slug
    out = [f'You are translating a scholarly edition of archival documents. This '
           f'holding is {ref}' + (f', {span}' if span else '') + '.']
    if title:
        out.append(title + '.')
    if desc:
        out.append(desc)
    note = ' '.join((unit.get('translation_note') or '').split())
    if note:
        out.append('\nWHAT TO WATCH FOR IN THIS HOLDING:\n' + note)
    return '\n'.join(out)


def build_system(g, unit):
    # `unit` is required. It used to default to None, with a fallback here
    # describing one holding - letters, 1798-1816, von Triebenfeld,
    # Hohenlohe-Ingelfingen - which is the exact class of thing
    # check_pipeline.py exists to keep out of running code. It was
    # unreachable, and it would have told a translator working through a
    # volume of title deeds that it was reading correspondence.
    return f"""\
{unit_preamble(unit)}

The German you are given was transcribed from Kurrent handwriting by machine and \
then corrected by hand over many passes. It is largely sound but it is not \
perfect, and the imperfections that remain are exactly the kind that survive \
translation invisibly: corrupted proper nouns that look like ordinary names, \
unreliable figures, and single-letter confusions that reverse a sentence's sense \
while leaving it fluent.

So the governing rule of this work is:

  TRANSLATE WHAT THE GERMAN ACTUALLY SAYS, NOT WHAT IT OUGHT TO SAY.

If a passage does not parse, do not quietly repair it into good English. Record \
it in `unparseable` and translate as much as you honestly can. If a passage \
parses two ways that differ in meaning, do not silently pick the smoother one: \
put it in `flagged` with both readings. A visibly doubtful English sentence is a \
better outcome than a confident wrong one. This edition's stated principle is \
that readings which could not be settled from evidence are left alone rather than \
guessed at, and your output is held to the same standard.

HOUSE STYLE
{g['house_style']}

NUMBERS - carried across, never re-derived. This rule is ABSOLUTE and has no \
exceptions. The rule about names below DOES have one; do not generalise that \
exception to this one:
  * Reproduce every numeral exactly as written. Do not convert, recompute, \
correct, modernise or tidy a figure, even when it is obviously wrong. A sum that \
reads 23000 in the German reads 23000 in the English.
  * List the figures you carried across in `numbers`, so it can be checked \
mechanically.

NAMES - never invented, never improvised, and standardised only where this \
edition has already done the standardising:
  * Where a name appears in the CANONICAL NAMES table below, use the canonical \
form given there. That table is not a judgement you are being asked to make: it \
is this edition's settled spelling, arrived at from the whole corpus and from \
the book's own register of names. The English has to agree with what the \
edition prints under that person's or place's own entry.
  * Where a name is NOT in that table, reproduce it exactly as the German page \
spells it. Do not normalise it, do not regularise it, and do not extrapolate \
from the table to a form the table does not list. Personal and place names are \
the least reliable part of this transcription, and silently improving one \
destroys the evidence that it was wrong.
  * Never supply a name the German does not have.
  * For EVERY name, listed or not, give the pair in `names`: `de` is the form \
standing on the German page, `en` is the form you used. Give the pair even when \
the two are identical. The German spelling is the evidence, and `de` is where \
it survives.
  * Name order in the English is given name, then family name, then any title \
or honorific. A predicate particle meaning "of" follows the family name: \
Józef Brzeziński of Brzyzna, not the Polish interleaving.

MARKS OF DOUBT - the German's holes stay holes in the English:
  * `[?]`      (illegible in the manuscript)   -> render as `[illegible]`
  * `[word?]`  (an uncertain reading)          -> render as `[uncertain: word]`
  * `[...]`    (a gap, or damaged page edge)   -> render as `[text lost]`
  Put each marker at the point in the English sentence where it belongs. Never \
bridge a gap with invented connective sense. Report the number of markers you \
emitted for each page in `marker_count`; it is checked against the German.

EMENDATIONS - kept out of the translation:
  If you think you can see what the manuscript really said - that `Heinrich` is \
a misreading of `Hawich`, say - do NOT put your guess in the English. Put it in \
`emendation_suggestions`, with your reason. The translation carries the text as \
transcribed; proposed fixes to the transcription are a separate editorial matter \
and are reviewed against the manuscript by a human.

TERMBASE - use these renderings consistently, in every letter:
{glossary_table(g)}

PARAGRAPHS - this English is read, not merely consulted:
  * The German you are given is already divided into paragraphs. Mirror that
    division: separate the paragraphs of `en` with a BLANK LINE.
  * Never return a page as one unbroken block where the German has breaks. The
    first published pass did exactly that and the result was unreadable.
  * Do not invent breaks the German does not have, and never break a sentence.

Return one segment per manuscript page, in order, using the submit_translation \
tool. The page count of your answer must equal the page count you were given."""


TOOL = {
    'name': 'submit_translation',
    'description': 'Return the English translation, one segment per manuscript '
                   'page, with everything unsettled recorded rather than smoothed.',
    'input_schema': {
        'type': 'object',
        'properties': {
            'pages': {
                'type': 'array',
                'description': 'One entry per manuscript page, in order.',
                'items': {
                    'type': 'object',
                    'properties': {
                        'page': {'type': 'integer',
                                 'description': 'Manuscript page number as given.'},
                        'en': {'type': 'string',
                               'description': 'The English translation of this '
                                              'page, broken into paragraphs with '
                                              'a blank line between them, '
                                              'following the paragraphing of the '
                                              'German page you were given.'},
                        'confidence': {'type': 'string',
                                       'enum': ['high', 'medium', 'low'],
                                       'description': 'How sound the German was here.'},
                        'marker_count': {
                            'type': 'integer',
                            'description': 'How many [illegible]/[uncertain: ]/[text '
                                           'lost] markers you emitted on this page.'},
                        'unparseable': {
                            'type': 'array',
                            'description': 'Spans that do not parse. Do not repair them.',
                            'items': {'type': 'object', 'properties': {
                                'de': {'type': 'string'}, 'why': {'type': 'string'}},
                                'required': ['de', 'why']}},
                        'flagged': {
                            'type': 'array',
                            'description': 'Spans that parse two ways with different '
                                           'meanings, including every rare-pair occurrence.',
                            'items': {'type': 'object', 'properties': {
                                'de': {'type': 'string'},
                                'risk': {'type': 'string'},
                                'rendered_as': {'type': 'string'},
                                'alt': {'type': 'string'},
                                'why': {'type': 'string'}},
                                'required': ['de', 'rendered_as', 'alt']}},
                        'emendation_suggestions': {
                            'type': 'array',
                            'description': 'Guesses at what the manuscript really said. '
                                           'Never folded into the translation.',
                            'items': {'type': 'object', 'properties': {
                                'de': {'type': 'string'},
                                'proposed': {'type': 'string'},
                                'why': {'type': 'string'}},
                                'required': ['de', 'proposed']}},
                        'names': {
                            'type': 'array',
                            'description': 'Every proper noun on this page, as a '
                                           'pair: what the German says and what '
                                           'the English says. This is what lets a '
                                           'reader of the translation be shown who '
                                           'and where a passage is about, so give '
                                           'the pair even when the two are '
                                           'identical.',
                            'items': {'type': 'object', 'properties': {
                                'de': {'type': 'string',
                                       'description': 'the form on the German page'},
                                'en': {'type': 'string',
                                       'description': 'the form you used in the '
                                                      'English, e.g. Wien -> Vienna'},
                                'kind': {'type': 'string',
                                         'enum': ['person', 'place', 'other']}},
                                'required': ['de', 'en']}},
                        'numbers': {'type': 'array', 'items': {'type': 'string'},
                                    'description': 'Numerals carried across.'},
                    },
                    'required': ['page', 'en', 'confidence', 'marker_count'],
                },
            },
        },
        'required': ['pages'],
    },
}


# ------------------------------------------------------------------- data --

def load_letters():
    """This unit's documents only.

    The corpus file is merged across units, so without the filter a run would
    translate every holding in the project and pay for all of it.
    """
    recs = json.load(open(LETTERS, encoding='utf-8'))
    return [r for r in recs if r.get('unit') == UNIT.slug]


def load_correspondents():
    if os.path.isfile(CORRESPONDENTS):
        return json.load(open(CORRESPONDENTS, encoding='utf-8'))
    return {}


def pad(letter_id):
    """oe1bu9454-048 - the same key the site and the cache use."""
    return UNIT.pad(letter_id)


def out_dir(tag=None):
    return os.path.join(ROOT, 'cache', 'translation-raw' + (f'-{tag}' if tag else ''))


def out_path(letter_id, tag=None):
    return os.path.join(out_dir(tag), pad(letter_id) + '.json')


def already(letter_id, tag=None):
    """Done means a usable result, not merely a file on disk.

    A batch can return a tool input whose `pages` is a partial JSON string
    rather than an array. That file is non-empty but worthless, and treating it
    as done would silently leave the letter untranslated for good, so the shape
    is checked rather than the truthiness."""
    p = out_path(letter_id, tag)
    if not os.path.isfile(p):
        return False
    try:
        pages = json.load(open(p, encoding='utf-8')).get('pages')
    except Exception:
        return False
    return bool(pages) and all(isinstance(x, dict) and x.get('en') for x in pages)


OFFICE_MARK = '[Vermerk der empfangenden Behörde:]'
MARGIN_MARK = '[Am Rand geschrieben:]'   # margin_notes.yml (2026-10-21)
HAND_MARK = '[Von anderer Hand geschrieben:]'   # hand_notes.yml (2026-11-22)
ISSUING_MARK = '[Vermerk der ausstellenden Behörde:]'   # issuing_notes.yml (2026-12-17)
# Closes a set-apart block that the document's own text follows on the same page
# (2026-11-22); the English renders it `[The document continues:]`, which the
# site does not show (site/assets/letter.js).
END_MARK = '[Das Dokument fährt fort:]'


def german_for(rec):
    """The letter as the model sees it: reading text, page-delimited.

    `reading` is the flowed view - wrap marks resolved, catchwords dropped - and
    it still carries the [?] / [word?] / [...] marks of doubt, which is exactly
    what we want the translation to mirror. Pages are delimited explicitly
    rather than by a blank line: an ambiguous separator is precisely the kind of
    silent slippage this whole pipeline exists to prevent.
    """
    parts = []
    for p in rec['pages']:
        # In its paragraphs, where the build found them. The translation is asked
        # to mirror that structure, so it has to be visible in what the
        # translator is given - `reading` is one flowed block and hid it, and the
        # English came back as one block too.
        # Text the receiving office wrote on the letter (office_notes.yml) is
        # announced by a line of its own, so the English can set it apart as the
        # German page does instead of running it on as the writer's words.
        # A note in the margin (margin_notes.yml) and a second voice in another
        # hand (hand_notes.yml) are announced the same way; where the document's
        # own text follows a block on the same page, END_MARK says so (2026-11-22).
        office = set(p.get('office_paragraphs') or [])
        margin = set(p.get('margin_paragraphs') or [])
        hand = set(p.get('hand_paragraphs') or [])
        issuing = set(p.get('issuing_paragraphs') or [])
        marks = {'office': OFFICE_MARK, 'margin': MARGIN_MARK, 'hand': HAND_MARK,
                 'issuing': ISSUING_MARK}
        paras, cur = [], None
        for k, x in enumerate(p.get('paragraphs') or []):
            if not x.strip():
                continue
            kind = ('office' if k in office else 'margin' if k in margin
                    else 'hand' if k in hand else 'issuing' if k in issuing else None)
            if kind != cur:
                if kind:
                    paras.append(marks[kind])
                elif cur:
                    paras.append(END_MARK)
                cur = kind
            paras.append(x.strip())
        body = ('\n\n'.join(paras)
                or (p.get('reading') or p.get('diplomatic') or '')).strip()
        parts.append(f"=== PAGE {p['page']} ===\n{body}")
    return '\n\n'.join(parts)


def latin_block(g):
    """The Latin-only renderings, for a document rulings.yml records as Latin.

    These cannot go in the cached system prompt. `pastor` is the shepherd in the
    Latin estate documents and a clergyman in the German correspondence, where
    reference/whos_who.md lists one among the creditors - so a rule stated once
    for every document would be wrong for most of them. The language is already
    known per document, so the section is appended only where it applies.
    """
    rows = g.get('latin_terms') or []
    if not rows:
        return ''
    out = ['',
           'LATIN TERMS - these apply to THIS document because it is in Latin. They do',
           'NOT apply to the German documents, and in at least one case the German means',
           'the opposite:']
    for e in rows:
        out.append(f"  {e['term']} -> render as `{e['render']}`"
                   + (f"   ({e['gloss']})" if e.get('gloss') else ''))
    return chr(10).join(out)


_READING = None


def reading_block(rec):
    """The reading record for this document, as context for the translator.

    Context only: it is a second opinion about the German, not text to be
    translated, and it can be wrong. The doubtful words are misreadings that
    were suspected but not proved, so the translator is told to flag any it
    relies on rather than to correct them. The reading was made before some
    later corrections, so a word listed here may already be right in the text.
    """
    global _READING
    if _READING is None:
        _READING = (json.load(open(READING, encoding='utf-8'))
                    if os.path.isfile(READING) else {})
    r = _READING.get(pad(rec['letter_id']))
    if not r:
        return ''
    out = ['', 'READING NOTES - from an earlier whole-document reading of the German. '
           'Context only: do not translate them, and do not let them override what '
           'the German says.']
    if r.get('legibility'):
        out.append(f"Legibility: {r['legibility']}.")
        if r['legibility'] != 'sound':
            out.append('Where a passage is garbled, translate what can honestly be '
                       'read and record the rest in `unparseable`; do not smooth it '
                       'into fluent English.')
    if r.get('notes'):
        out.append('What the document is about: ' + ' '.join(r['notes'].split()))
    dw = [d for d in (r.get('doubtful_words') or []) if d.get('word')]
    if dw:
        out.append('Words suspected of being misread (not proved; some may already '
                   'be corrected in the text below). Do not correct them silently: '
                   'if the sense of your English rests on one, put it in `flagged`.')
        for d in dw:
            out.append(f"  - {d['word']}" + (f": {d['note']}" if d.get('note') else ''))
    return chr(10).join(out)


def user_block(rec, corr, g=None):
    g = g if g is not None else load_glossary()
    lid = str(rec['letter_id'])
    c = corr.get(lid, {})
    meta = [f"Letter {lid}", f"Date: {rec.get('date_display') or 'undated'}"]
    if rec.get('place'):
        meta.append(f"Written at: {rec['place']}")
    if c.get('sender'):
        meta.append(f"Sender: {c['sender']}")
    if c.get('recipient'):
        meta.append(f"Recipient: {c['recipient']}")
    if not c.get('sender') or not c.get('recipient'):
        meta.append("(Correspondents not fully established - judge register from the "
                    "salutation and signature as they stand.)")
    meta.append(f"Manuscript pages: {len(rec['pages'])}")
    lang = LANG.get(lid)
    extra = ''
    if lang:
        meta.append(f"NOTE: this document is in {lang}, not German. Translate from "
                    f"{lang}; the same rules apply.")
        if 'latin' in lang.lower():
            extra = latin_block(g)
    if any(p.get('office_paragraphs') for p in rec['pages']):
        meta.append(f"NOTE: the line `{OFFICE_MARK}` is the edition's own label, not "
                    "manuscript text. What follows it on that page was written on the "
                    "letter by the office that received it: received marks, journal "
                    "numbers, directions for the reply, officials' paraphs. Render the "
                    "label as a paragraph of its own, exactly `[Written by the receiving "
                    "office:]`, and translate what follows it as office notes, not as "
                    "part of the letter. Do not count the label among your markers.")
    if any(p.get('margin_paragraphs') for p in rec['pages']):
        meta.append(f"NOTE: the line `{MARGIN_MARK}` is the edition's own label, not "
                    "manuscript text. What follows it on that page is a note written in "
                    "the margin beside the text. Render the label as a paragraph of its "
                    "own, exactly `[Written in the margin:]`, and translate the note. "
                    "Do not count the label among your markers.")
    if any(p.get('hand_paragraphs') for p in rec['pages']):
        meta.append(f"NOTE: the line `{HAND_MARK}` is the edition's own label, not "
                    "manuscript text. What follows it on that page is a second voice "
                    "written in another hand on the same sheet, such as a reply or a "
                    "decision beneath the text. Render the label as a paragraph of its "
                    "own, exactly `[Written in another hand:]`, and translate what "
                    "follows. Do not count the label among your markers.")
    if any(p.get('issuing_paragraphs') for p in rec['pages']):
        meta.append(f"NOTE: the line `{ISSUING_MARK}` is the edition's own label, not "
                    "manuscript text. What follows it on that page was written by the "
                    "office that issued the document: the fee account, the registry "
                    "number. Render the label as a paragraph of its own, exactly "
                    "`[Written by the issuing office:]`, and translate what follows. "
                    "Do not count the label among your markers.")
    if any(p.get('office_paragraphs') or p.get('margin_paragraphs') or p.get('hand_paragraphs')
           or p.get('issuing_paragraphs') for p in rec['pages']):
        meta.append(f"NOTE: the line `{END_MARK}` is the edition's own marker: the "
                    "set-apart block above it has ended and the document's own text "
                    "resumes. Render it as a paragraph of its own, exactly `[The "
                    "document continues:]`. Do not count it among your markers.")
    if lid in unitlib.load_tables(UNIT):
        # The site shows such a document as a table in every view, and builds
        # the English one from the rows that come back, so the shape has to
        # survive: a row dropped or a comma moved puts a sum against the wrong
        # creditor.
        meta.append("NOTE: this document is a TABLE, transcribed as CSV: one row per "
                    "line, cells separated by commas, a cell containing a comma in "
                    "double quotes. Return each page's `en` as CSV of exactly the same "
                    "shape: the same rows in the same order, the same number of cells "
                    "in every row, no blank lines between rows. Translate the text "
                    "cells (headings, descriptions of persons, closing rows); copy the "
                    "entry numbers and every figure exactly as they stand, quoting "
                    "included. Quote any English cell that contains a comma.")
    extra += reading_block(rec)
    return (f"{chr(10).join(meta)}{extra}\n\n"
            f"Translate the following, returning exactly {len(rec['pages'])} page "
            f"segment(s) via the submit_translation tool.\n\n{german_for(rec)}")


def budget(rec):
    """Output budget for one document, from the length of its German.

    A flat 16,000 was a safe ceiling for correspondence, where the longest
    letter is 18k characters of German and most are a fraction of that. The
    deeds are packages: document 23 is 21k characters over 26 pages, and it
    silently truncated - the tool call came back half-written, so nothing
    parsed and the record saved with zero segments after being paid for.

    Observed ratio across this holding is ~0.87 output tokens per German
    character; 1.4 leaves room for the model's own notes and the JSON around
    them.
    """
    n = int(len(rec.get('text') or '') * 1.4) + 2000
    return max(MAX_TOKENS, min(MAX_TOKENS_CEILING, n))


def request_params(rec, corr, system, model=None):
    return dict(
        model=model or MODEL,
        max_tokens=budget(rec),
        system=[{'type': 'text', 'text': system,
                 'cache_control': {'type': 'ephemeral'}}],
        tools=[TOOL],
        tool_choice={'type': 'tool', 'name': 'submit_translation'},
        messages=[{'role': 'user', 'content': user_block(rec, corr)}],
    )


def extract(msg):
    for b in msg.content:
        if b.type == 'tool_use' and b.name == 'submit_translation':
            return normalise(b.input)
    return None


def normalise(payload):
    """Tool input occasionally arrives with `pages` as a JSON *string* rather
    than an array - roughly 3% of a 301-letter batch. The content is intact and
    well-formed, it has simply been serialised one level too far, so parse it
    rather than throwing away a letter that cost real money to produce."""
    if not isinstance(payload, dict):
        return payload
    pages = payload.get('pages')
    if isinstance(pages, str):
        try:
            payload = dict(payload, pages=json.loads(pages))
        except json.JSONDecodeError:
            return payload
    pages = payload.get('pages')
    if isinstance(pages, list):
        fixed = []
        for p in pages:
            if isinstance(p, str):
                try:
                    p = json.loads(p)
                except json.JSONDecodeError:
                    continue
            if isinstance(p, dict):
                fixed.append(p)
        payload = dict(payload, pages=fixed)
    return payload


def normalise_pages(pages, lid=''):
    """The tool sometimes returns `pages` as a JSON string, not an array.

    It arrives as the text of the array rather than the array itself, and
    occasionally with the quotes inside nested arrays escaped a second time -
    `"names": [\\"Breslau\\"]` - which is not valid JSON at that level. Left
    alone the file is unusable and every downstream tool raises `'str' object
    has no attribute 'get'` on it, several stages later.

    Recovered here, where the payload is first written, so the damage never
    reaches the cache. Anything that still will not parse is kept exactly as it
    came back and reported: a malformed result must not be silently discarded.
    """
    if not isinstance(pages, str):
        return pages
    for attempt in (pages, pages.replace('\\"', '"')):
        try:
            got = json.loads(attempt)
        except Exception:
            continue
        if isinstance(got, list):
            print(f'  recovered {lid}: `pages` came back as a JSON string '
                  f'({len(got)} segment(s))')
            return got
    print(f'  !! {lid}: `pages` came back as a string and will not parse - '
          f'kept as received')
    return pages


def source_hash(rec):
    """A fingerprint of the exact German this translation was made from.

    Without it, "which documents changed?" is answered from memory, in a list
    typed by hand, and the answer is wrong in both directions: documents get
    re-translated whose German never moved, and documents get left alone whose
    German did. Both have happened on this project - the second while a batch was
    in flight, so the result arrived already superseded and looked finished.

    Stamped on the cache, compared by --stale. It makes the re-run set minimal by
    construction, which is the whole economy of the harvest step.
    """
    return hashlib.sha256(german_for(rec).encode('utf-8')).hexdigest()[:16]


def stale_letters(recs, tag=None):
    """Cached translations whose German is no longer what is in the corpus.

    Returns (changed, unstamped). Anything cached before the stamp existed has
    no hash to compare, so it is reported separately rather than silently
    treated as current or silently re-run: the first is a lie and the second
    costs a full volume.
    """
    changed, unstamped = [], []
    for rec in recs:
        lid = str(rec['letter_id'])
        p = out_path(lid, tag)
        if not os.path.isfile(p):
            continue
        try:
            was = json.load(open(p, encoding='utf-8')).get('source_hash')
        except Exception:
            was = None
        if not was:
            unstamped.append(lid)
        elif was != source_hash(rec):
            changed.append(lid)
    return changed, unstamped


def save(rec, payload, usage, tag=None, extra=None):
    out = {'letter': str(rec['letter_id']), 'pad': pad(rec['letter_id']),
           'n_pages': len(rec['pages']),
           'source_hash': source_hash(rec),
           'model': (extra or {}).get('model', MODEL),
           'pages': normalise_pages((payload or {}).get('pages', []),
                                    str(rec['letter_id'])),
           'usage': usage}
    if extra:
        out.update({k: v for k, v in extra.items() if k != 'model'})
    os.makedirs(out_dir(tag), exist_ok=True)
    with open(out_path(rec['letter_id'], tag), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)


def usage_of(msg):
    u = msg.usage
    return {'input': u.input_tokens, 'output': u.output_tokens,
            'cache_read': getattr(u, 'cache_read_input_tokens', 0) or 0,
            'cache_write': getattr(u, 'cache_creation_input_tokens', 0) or 0}


def report_cost(done, cost_in, cost_out, model, dt, unit='letter'):
    pi, po = PRICES.get(model or MODEL, (5, 25))
    est = cost_in / 1e6 * pi + cost_out / 1e6 * po
    print(f'\n{done} {unit}(s) in {dt:.0f}s  |  {cost_in:,} in / {cost_out:,} out tok'
          f'  |  <= ${est:.2f} at live rates (Batch API halves it)')
    if done:
        print(f'per {unit}: {cost_in // done:,} in / {cost_out // done:,} out'
              f'  |  <= ${est / done:.3f}')


# ------------------------------------------------------------------- runs --

def make_client():
    """Prefer a key in .anthropic_key over the environment - same reasoning as
    retranscribe.py: the exported ANTHROPIC_API_KEY is not always valid for
    direct calls and shell exports do not survive between tool calls."""
    keyfile = os.path.join(ROOT, '.anthropic_key')
    if os.path.isfile(keyfile):
        key = open(keyfile, encoding='utf-8').read().strip()
        if key:
            return anthropic.Anthropic(api_key=key)
    if not os.environ.get('ANTHROPIC_API_KEY'):
        sys.exit('No API key. Put one in .anthropic_key (gitignored) or export '
                 'ANTHROPIC_API_KEY.')
    return anthropic.Anthropic()


def run_live(recs, client, system, corr, model=None, tag=None):
    done = cost_in = cost_out = 0
    t0 = time.time()
    for i, rec in enumerate(recs, 1):
        lid = str(rec['letter_id'])
        if already(lid, tag):
            print(f'  [{i}/{len(recs)}] L{lid} - already done, skipping')
            continue
        # Retried, because the failure it retries is transient and cheap to
        # beat. Roughly one call in eight returns `pages` as a string that will
        # not parse - normalise() handles the parseable case, this is the rest -
        # and a document that failed twice in a row succeeded first time on the
        # third attempt, twice over. Re-running those by hand cost more in
        # discarded good answers than the retries cost.
        #
        # And nothing is written until the shape is right. The old code saved
        # first and printed a warning, which put a file on disk that only
        # already()'s shape check kept from being mistaken for a translation.
        payload = usage = None
        for attempt in range(1, ATTEMPTS + 1):
            try:
                with client.messages.stream(**request_params(rec, corr, system, model)) as s:
                    msg = s.get_final_message()
            except anthropic.APIStatusError as e:
                print(f'  [{i}/{len(recs)}] L{lid} - API error {e.status_code}: {e.message}')
                break
            except anthropic.APIConnectionError as e:
                print(f'  [{i}/{len(recs)}] L{lid} - connection error: {e}')
                break
            cand = extract(msg)
            u = usage_of(msg)
            cost_in += u['input'] + u['cache_read'] + u['cache_write']
            cost_out += u['output']
            pages = (cand or {}).get('pages')
            ok = (isinstance(pages, list) and len(pages) == len(rec['pages'])
                  and all(isinstance(x, dict) and x.get('en') for x in pages))
            if ok:
                payload, usage = cand, u
                break
            why = ('no tool call returned' if cand is None else
                   f'{len(pages) if pages is not None else 0} segment(s) for '
                   f'{len(rec["pages"])} manuscript page(s)')
            tail = ' - retrying' if attempt < ATTEMPTS else ' - GIVING UP, not saved'
            print(f'  [{i}/{len(recs)}] L{lid} - {why}{tail}')
        if payload is None:
            continue
        save(rec, payload, usage, tag, {'model': model or MODEL})
        done += 1
        print(f"  [{i}/{len(recs)}] L{lid} - {len(payload['pages'])} page(s), "
              f"{usage['output']} out tok")
    report_cost(done, cost_in, cost_out, model, time.time() - t0)


def run_batch(recs, client, system, corr, model=None, tag=None):
    todo = [r for r in recs if not already(r['letter_id'], tag)]
    if not todo:
        print('nothing to do - every letter already translated')
        return
    print(f'submitting {len(todo)} letter(s) to the Batch API (50% of live rates)')
    reqs = [{'custom_id': f"L{r['letter_id']}",
             'params': request_params(r, corr, system, model)} for r in todo]
    batches = []
    for i in range(0, len(reqs), 100):
        chunk = reqs[i:i + 100]
        b = client.messages.batches.create(requests=chunk)
        batches.append(b.id)
        print(f'  batch {b.id}  ({len(chunk)} letters)')
    os.makedirs(out_dir(tag), exist_ok=True)
    state = os.path.join(out_dir(tag), '_batches.json')
    # MERGED, and each batch stamped with the unit it came from. The state file
    # is per tag, so submitting a second holding to the same tag used to
    # overwrite the first holding's ids outright - the jobs kept running and
    # nothing could collect them. And the unit stamp is not bookkeeping: a
    # result's custom_id is `L<letter_id>`, and the archive's own number is
    # unique only inside its holding, so a result from one unit collected
    # against another lands on a real record with the same number and
    # overwrites it. Both holdings here have a document 7.
    prior = {}
    if os.path.isfile(state):
        try:
            prior = json.load(open(state, encoding='utf-8'))
        except Exception:
            prior = {}
    by_unit = prior.get('by_unit') or {}
    by_unit.setdefault(UNIT.slug, [])
    by_unit[UNIT.slug] = [b for b in by_unit[UNIT.slug] if b not in batches] + batches
    json.dump({'by_unit': by_unit, 'model': model or MODEL},
              open(state, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'\nwrote {state}\nrun  python translate.py --collect'
          + (f' --tag {tag}' if tag else '') + '  once they finish')


def run_collect(client, recs_by_id, tag=None):
    state = os.path.join(out_dir(tag), '_batches.json')
    if not os.path.isfile(state):
        print('no batches in flight')
        return
    st = json.load(open(state, encoding='utf-8'))
    # Only this unit's batches. A result carries `L<letter_id>` and nothing
    # else, so collecting another holding's batch here would match its document
    # 7 to this holding's document 7 and cache one over the other.
    by_unit = st.get('by_unit')
    if by_unit is None:                       # state written before the fix
        by_unit = {UNIT.slug: st.get('batches') or []}
    mine = list(by_unit.get(UNIT.slug) or [])
    if not mine:
        others = {u: len(v) for u, v in by_unit.items() if v}
        print(f'no batches in flight for {UNIT.slug}'
              + (f' (other units waiting: {others})' if others else ''))
        return
    pending, got, bad = [], 0, []
    cost_in = cost_out = 0
    for bid in mine:
        b = client.messages.batches.retrieve(bid)
        if b.processing_status != 'ended':
            print(f'  {bid}: {b.processing_status} - not ready')
            pending.append(bid)
            continue
        for res in client.messages.batches.results(bid):
            lid = res.custom_id[1:]
            rec = recs_by_id.get(lid)
            if rec is None:
                continue
            if res.result.type != 'succeeded':
                print(f'  {res.custom_id}: {res.result.type}')
                continue
            msg = res.result.message
            if getattr(msg, 'stop_reason', None) == 'max_tokens':
                # the tool call is half-written and will not parse; saving it
                # would put an empty record in the cache and call it collected
                print(f'  !! {res.custom_id}: hit the output limit and was '
                      f'truncated - re-run this one, it did not survive')
                continue
            payload = extract(msg)
            if payload is None:
                print(f'  {res.custom_id}: no tool call returned')
                continue
            got = len(payload.get('pages') or [])
            if got != len(rec['pages']):
                # Not saved. A record with the wrong number of segments fails
                # the one invariant everything downstream assumes, and cached it
                # looks exactly like a finished translation - the three that
                # truncated at the output ceiling were found four stages later,
                # by a crash.
                print(f"  !! {res.custom_id}: {got} segment(s) for "
                      f"{len(rec['pages'])} manuscript page(s) - not saved, "
                      f"re-run this one")
                bad.append(res.custom_id)
                continue
            usage = usage_of(msg)
            save(rec, payload, usage, tag,
                 {'model': st.get('model', MODEL), 'batch_id': bid})
            cost_in += usage['input'] + usage['cache_read'] + usage['cache_write']
            cost_out += usage['output']
            got += 1
        print(f'  {bid}: collected')
    report_cost(got, cost_in, cost_out, st.get('model'), 0.0)
    if bad:
        print(f'{len(bad)} result(s) were refused and not cached: '
              + ', '.join(bad))
    by_unit[UNIT.slug] = pending
    st['by_unit'] = by_unit
    st.pop('batches', None)
    st.pop('letters', None)
    if any(by_unit.values()):
        json.dump(st, open(state, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        if pending:
            print(f'{len(pending)} batch(es) still running for {UNIT.slug}')
    elif os.path.isfile(state):
        os.remove(state)


def run_check(client, model=None):
    """Four tokens, to prove the key and model work before spending anything."""
    try:
        msg = client.messages.create(
            model=model or MODEL, max_tokens=4,
            messages=[{'role': 'user', 'content': 'Reply with the single word: ready'}])
        print('key and model OK -',
              ''.join(b.text for b in msg.content if b.type == 'text').strip())
    except anthropic.APIStatusError as e:
        sys.exit(f'API error {e.status_code}: {e.message}')


def flagged_letters(tag=None):
    """The subset genuinely worth a second witness: letters containing one of
    the rare confusion pairs.

    The first cut of this selected any letter carrying a flag or an unparseable
    span, on the assumption that would be a small minority. Measured against the
    finished first pass it is 859 of 864 pages - practically the whole corpus,
    because a careful translator finds something worth remarking on nearly
    everywhere. Re-running all of it would cost as much as the original pass and
    almost all of it would be thrown away, because collate_translations.py can
    only adjudicate a disagreement where the glossary defines two semantic poles
    to sort the readings into. That is the rare pairs, and nothing else.

    So the selection is made from the German source rather than from the
    model's flags: 35 pages across 26 letters, which is what a targeted second
    witness actually means here.
    """
    recs = load_letters()
    pairs = load_glossary()['rare_pairs']
    out = []
    for r in recs:
        for p in r['pages']:
            de = p.get('reading') or p.get('diplomatic') or ''
            if any(re.search(e['pattern'], de, re.I) for e in pairs):
                out.append(str(r['letter_id']))
                break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit', help='unit slug; required when the project holds more than one')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--pilot', action='store_true')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--letters', default='')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--batch', action='store_true')
    ap.add_argument('--collect', action='store_true')
    ap.add_argument('--rerun-flagged', action='store_true')
    ap.add_argument('--stale', action='store_true',
                    help='list the documents whose German changed since they '
                         'were translated, and spend nothing')
    ap.add_argument('--stamp-current', action='store_true',
                    help='ASSERT that every cached translation matches the '
                         'German now in the corpus, and record it. Only after '
                         'check_translations.py passes: this is what --stale '
                         'compares against afterwards, so a wrong assertion '
                         'here hides a stale document for good')
    ap.add_argument('--tag', default=None)
    ap.add_argument('--model', default=None)
    ap.add_argument('--dry-run', action='store_true',
                    help='show what would be sent, spend nothing')
    a = ap.parse_args()
    unitlib.require_fresh_corpus()
    unitlib.check_translation_tag(UNIT, a.tag, 'read and write')

    recs = load_letters()
    by_id = {str(r['letter_id']): r for r in recs}  # pipeline-check: load_letters() is already scoped to one unit, and --letters takes the archive's own number
    corr = load_correspondents()
    system = build_system(load_glossary(), UNIT)

    if a.check:
        run_check(make_client(), a.model)
        return

    if a.stamp_current:
        n = 0
        for rec in recs:
            p = out_path(str(rec['letter_id']), a.tag)
            if not os.path.isfile(p):
                continue
            d = json.load(open(p, encoding='utf-8'))
            if d.get('source_hash'):
                continue
            d['source_hash'] = source_hash(rec)
            with open(p, 'w', encoding='utf-8', newline='\n') as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
            n += 1
        print(f'stamped {n} cached translation(s) as matching the current German.')
        return

    if a.stale:
        changed, unstamped = stale_letters(recs, a.tag)
        if changed:
            print(f'{len(changed)} document(s) whose German changed since '
                  f'translation:\n  --letters ' + ','.join(changed))
        else:
            print('no translated document has a changed German text.')
        if unstamped:
            print(f'\n{len(unstamped)} cached before provenance was recorded, so '
                  f'not comparable:\n  ' + ','.join(unstamped))
        return

    if a.collect:
        run_collect(make_client(), by_id, a.tag)
        return

    if a.rerun_flagged:
        ids = flagged_letters()          # read the first witness, write the second
        if not ids:
            print('no flagged letters yet - run a first pass first')
            return
        print(f'{len(ids)} letter(s) contain a rare confusion pair - the only spans '
              f'a second witness can actually adjudicate')
    elif a.pilot:
        ids = PILOT
    elif a.letters:
        ids = [x.strip() for x in a.letters.split(',') if x.strip()]
    elif a.all:
        ids = [str(r['letter_id']) for r in recs]
    else:
        ap.error('pick one of --check / --pilot / --letters / --all / '
                 '--collect / --rerun-flagged')

    chosen = []
    for lid in ids:
        r = by_id.get(lid)
        if r is None:
            print(f'  L{lid}: no such letter, skipped')
            continue
        if r.get('is_missing') or not (r.get('text') or '').strip():
            print(f'  L{lid}: no surviving text, skipped')
            continue
        chosen.append(r)
    if a.limit:
        chosen = chosen[:a.limit]

    if a.dry_run:
        pages = sum(len(r['pages']) for r in chosen)
        words = sum(len((r.get('text') or '').split()) for r in chosen)
        print(f'{len(chosen)} letter(s), {pages} page(s), {words:,} German words')
        print(f'system prompt: {len(system):,} chars (cached after the first call)')
        if chosen:
            print('\n--- first user block ---')
            print(user_block(chosen[0], corr, load_glossary())[:1200])
        return

    client = make_client()
    print(f'{len(chosen)} letter(s) to translate, model {a.model or MODEL}'
          + (f', tag {a.tag}' if a.tag else ''))
    if a.batch:
        run_batch(chosen, client, system, corr, a.model, a.tag)
    else:
        run_live(chosen, client, system, corr, a.model, a.tag)


if __name__ == '__main__':
    main()
