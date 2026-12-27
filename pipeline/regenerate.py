# -*- coding: utf-8 -*-
"""
Rebuild everything from the transcriptions, in dependency order.

    python pipeline/regenerate.py                     every transcribed unit
    python pipeline/regenerate.py --unit oe1bu9454    one unit, then re-merge
    python pipeline/regenerate.py --site              also build and verify the website

Editing a unit's corpus.txt shifts its line numbers, which invalidates that
unit's line-break decisions (they are keyed by line number), which changes the
page structure, which changes the scan mapping. So the per-unit order below is
not optional.

Nothing here writes to a corpus.txt or to the images: both are read-only inputs.
"""
import io
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unitlib

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# run once per unit, in this order
PER_UNIT = [
    ('pipeline/build/resolve_linebreaks.py', 'line-break decisions',
     're-derived because line numbers move when the corpus is edited'),
    # Where the paragraphs fall. This was a manual step, run once for the deeds
    # and never for the correspondence, so 869 of its pages reached the website
    # as a single unbroken block of prose - and so did their translations, which
    # mirror the German's structure. A step that has to be remembered is a step
    # that will be forgotten.
    ('pipeline/build/resolve_paragraphs.py', 'paragraph decisions',
     'units/<slug>/paragraph_decisions.csv - re-derived, rulings carried over'),
    ('pipeline/build/build_db.py', 'database, pages and reading copy',
     'dataset/units/<slug>/ - letters, pages, reading and chronological text'),
    ('pipeline/build/match_scans.py', 'scan mapping and reviewer',
     'page_scan_map.csv / scan_inventory.md / scan_review.html'),
]

# then once for the whole corpus
MERGED = [
    ('pipeline/build/merge_corpus.py', 'merge units',
     'dataset/letters.json and friends, every unit together'),
    # The dataset is built first: it writes the per-document files, and the
    # website and the verifier both read those rather than the merged array.
    ('pipeline/build/build_dataset.py', 'queryable dataset',
     'dataset/index/ and dataset/documents/ - what a research agent reads'),
    # The literature (docs/LITERATURE_PLAN.md): books about the sources, kept
    # apart from them, cut into pages in both languages for questions.
    ('pipeline/literature/build_literature.py --quiet', 'literature',
     'dataset/literature/ - each work page by page, original and English'),
    # The four lists' card pictures (holdings, newspapers, literature, maps),
    # reduced copies of the pages and maps the lists point at. Before the
    # *_site steps, which write `thumb:` into the data only when the file
    # is here.
    ('pipeline/build/make_thumbs.py', 'card thumbnails',
     'site/assets/thumbs/ - the materials lists\' cards\' first-page pictures'),
    ('pipeline/literature/literature_site.py', 'literature pages',
     'site/_literature*/ - the visible works, original and English side by side'),
    # Who and which estates the books name, for the "In the literature" lists
    # on /people/ and /places/. Fails on a hit nobody has read and ruled in
    # literature/index.yml (a new or corrected text).
    ('pipeline/literature/literature_index.py --check', 'literature index',
     'site/_data/literature_mentions.yml - the passages naming a person or estate'),
    # The newspapers (docs/NEWSPAPERS_PLAN.md): items from the press, neither
    # holdings nor literature, the editor's section of 2026-10-22.
    ('pipeline/newspapers/newspapers_site.py', 'newspapers pages',
     'site/_newspapers*/ - the press items, original and English side by side'),
    # Who and which estates the items name, for the "In the newspapers" lists
    # on /people/ and /places/. Fails on a hit nobody has read and ruled in
    # newspapers/index.yml (a new item).
    ('pipeline/newspapers/newspapers_index.py --check', 'newspapers index',
     'site/_data/newspapers_mentions.yml - the items naming a person or estate'),
    # The photographs (docs/PHOTOGRAPHS_PLAN.md): archival photographs, their
    # own section beside the newspapers, not counted among the documents.
    ('pipeline/photographs/photographs_site.py', 'photograph pages',
     'site/_photographs*/ and site/_data/photographs.yml'),
    # The places section (docs/PLACES_PLAN.md): sources about one place,
    # neither holdings nor literature nor newspapers, run over by the same
    # people and places index (the editor's ruling of 2026-12-01, to-do
    # t052). Fails on a hit nobody has read and ruled in places/index.yml (a
    # new source).
    ('pipeline/places/places_index.py --check', 'places index',
     'site/_data/places_mentions.yml - the place sources naming a person or '
     'estate'),
    # The gazetteer (reference/gazetteer/): its checker holds every footnote
    # marker, source key and link to what the edition holds
    # (docs/GAZETTEER_PLAN.md).
    ('pipeline/gazetteer/gazetteer.py --check', 'gazetteer checker',
     'every footnote and link resolved to the edition'),
    # The slugs the ruled indexes name must be people or places of the
    # edition: a mis-spelt slug would make every connection it carries
    # vanish without a trace, undetected (there is no page to fail on).
    ('pipeline/review/check_mentions_join.py', 'mention joining',
     'the literature\'s, the newspapers\' and the places\' mention slugs '
     'join to the edition'),
    # The connections between documents of different holdings
    # (reference/connections.yml, docs/CONNECTIONS.md): checked and written
    # into site/_data/connections.yml, from which a document's page shows its
    # own entry beside the others.
    ('pipeline/build/connections_site.py', 'connections',
     'site/_data/connections.yml - the cross-holding connections, by document'),
    # Every link from a document to another part of the site, for the "Related
    # documents" list of its page. After the connections and the literature.
    ('pipeline/build/related_site.py', 'related documents',
     'site/_data/related.yml - the "Related documents" list of each document'),
    ('pipeline/build/build_site_data.py', 'website data',
     'site/_letters/ and the search index'),
    # A person's references in the one standard form (the editor, 2026-12-05):
    # after the website data (the people, the cards) and the three indexes.
    ('pipeline/build/references_site.py', 'references',
     'site/_data/references.yml - each person\'s "References (n)", by kind'),
    # The people who have their own page (docs/LITERATURE_PLAN.md, section
    # 22). After the website data (the people) and the index (the "In the
    # literature" lists it carries).
    ('pipeline/build/person_pages.py --quiet', 'person pages',
     'site/_people*/ - the page of each person in reference/genealogy.yml'),
    # The places that have their own page (docs/PLACES_PLAN.md). After the
    # website data too: the page hangs on the Places page - an estate's card
    # or the place's item in the page's index of places - and the build fails
    # loudly if its slug is neither.
    ('pipeline/places/place_pages.py --quiet', 'place pages',
     'site/_places*/ - the page of each place in places/'),
    # The maps in the edition (docs/MAPS_SITE_PLAN.md): the Maps page's
    # cards, each map's viewer page, and the places' map appearances. After
    # the place pages, whose layout reads the places' appearances.
    ('pipeline/maps/map_pages.py --quiet', 'map pages',
     'site/_maps*/ - the page of each map in the edition'),
    # The search bar's other indexes (the newspapers, the literature's passages,
    # the maps, the documents' English) and the year range's limits in
    # stats.yml. After everything whose output it reads: the website data (the
    # documents, stats.yml), the literature and newspapers pages (their data),
    # the map pages (maps.yml); verify_site.py fails if the limits are stale.
    # Every place's position for the Places page's map and distance search
    # (docs/PLACES_PEOPLE_GLOSSARY_PLAN.md, A1). After the website data (it
    # reads places_index.yml); fails on a place with no position and no
    # reason in reference/place_coords_unplaced.yml.
    ('pipeline/places/coords.py', 'place coordinates',
     'site/_data/place_coords.yml'),
    # The bibliography page (the editor, 2026-12-19): every source the Sources pages hold, in Chicago form,
    # from the records and reference/bibliography.yml. Stops on a source with no entry.
    ('pipeline/build/bibliography.py --quiet', 'bibliography',
     'site/sources/bibliography.md'),
    ('pipeline/build/search_indexes.py', 'search indexes',
     'site/assets/search-*.json and year_min / year_max in site/_data/stats.yml'),
    # The cemeteries (docs/CEMETERIES_PLAN.md): the editor's survey of the
    # Evangelical cemeteries of the area. Since 2026-12-16 a cemetery is a
    # section of its place's page (place_pages.py writes it, from
    # cemetery_section.py); this step writes the data the Places page's
    # map markers and the checks read.
    ('pipeline/cemeteries/cemetery_pages.py --quiet', 'cemetery data',
     'site/_data/cemeteries.yml and cemeteries_list.yml'),
    # Each holding's description cites the documents it rests on; this holds
    # every year and sum in it to those documents.
    ('pipeline/review/check_unit_text.py', "holdings' descriptions",
     'each statement held to the documents it cites'),
    # The reader's glossary keeps up with the holdings: a translated holding's
    # abbreviations, Latin and termbase words are each an entry or ruled out.
    # A new holding brings new words; this is where that is noticed.
    ('pipeline/review/glossary_candidates.py --check', 'glossary candidates',
     'every qualifying word in a translated holding ruled on (reference/glossary.yml)'),
    # The documents that carry no tagged people, as a report the editor
    # works through in the weeks after a holding lands (Latin and Slavonic
    # naming in particular). Not a gate: an empty record is a fine thing to
    # be; what the report prevents is BLANKS nobody ever looked at.
    ('pipeline/review/zero_mentions.py --quiet', 'zero-mention report',
     'review/zero_mentions.md - the documents that name a person of no '
     'record'),
]

# after the mapping is rebuilt: the label in each scan filename is derived from
# it, so it goes stale whenever pages move. Reporting is enough here - renaming
# is left as a deliberate act (relabel_scans.py --apply).
POST_UNIT = [('pipeline/build/relabel_scans.py', 'scan filename labels',
              'checks the -L<letter>_<page> labels still match the mapping')]

KEEP = ('documents/', 'text/', 'people ', 'places ', 'dates ', 'relations ',
        'uncertainty ', 'pages:', 'records:', 'VERIFY', 'transcript pages', 'images assigned',
        'images unassigned', 'accounting', 'no image used twice',
        'capture order', 'pages with no image', 'decisions:', 'confidence:',
        'captures ', 'wrote ', 'letter pages checked', 'manuscript pages',
        'archival lines exact', 'VERIFIED', 'MISMATCH', 'WARNING',
        'labels to update', 'nothing to do', 'merged:', 'skipped ', 'documents',
        'FAIL', 'ALL CHECKS', 'words to look at', 'internal links', 'external resources',
        'glossary candidates', "  '", 'thumbs ', 'mention joins', 'zero mentions')


def run(script, label, detail, unit=None):
    print(f'\n=== {label}{" - " + unit if unit else ""} ===')
    print(f'    {detail}')
    t = time.time()
    script, *args = script.split()
    cmd = [sys.executable, '-u', os.path.join(ROOT, script)] + args
    if unit:
        cmd += ['--unit', unit]
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    out = (p.stdout or '') + (p.stderr or '')
    for line in out.splitlines():
        if any(k in line for k in KEEP):
            print('   ', line.strip())
    if p.returncode != 0:
        print(f'\n!! {script} failed (exit {p.returncode}). Full output:\n')
        print(out)
        sys.exit(p.returncode)
    print(f'    done in {time.time() - t:.0f}s')


def transcribed(u):
    """A unit with no text yet is scaffolding, not an error."""
    try:
        return os.path.getsize(u.corpus_path) > 0
    except OSError:
        return False


def main():
    only = unitlib.unit_arg()
    units = unitlib.load_units(only)

    ready = [u for u in units if transcribed(u)]
    waiting = [u for u in units if not transcribed(u)]
    for u in waiting:
        print(f'skipping {u.slug}: units/{u.slug}/corpus.txt is empty '
              f'(status: {u.get("status", "draft")})')
    if not ready:
        raise SystemExit('no transcribed unit to build')

    print('Regenerating: ' + ', '.join(u.slug for u in ready))
    # The pipeline's own checks run first: both mistakes they look for are
    # invisible until the output is wrong, and by then a build has already
    # written the wrong thing everywhere.
    run('pipeline/check_pipeline.py', 'pipeline self-check',
        'no holding named in code, no record keyed by the archive number')
    for u in ready:
        for script, label, detail in PER_UNIT:
            run(script, label, detail, unit=u.slug)

    for script, label, detail in MERGED:
        run(script, label, detail)

    for u in ready:
        for script, label, detail in POST_UNIT:
            run(script, label, detail, unit=u.slug)

    if '--site' in sys.argv:
        print('\n=== website ===')
        p = subprocess.run(['bundle', 'exec', 'jekyll', 'build'],
                           cwd=os.path.join(ROOT, 'site'), capture_output=True,
                           text=True, encoding='utf-8', errors='replace', shell=True)
        if p.returncode != 0:
            print((p.stdout or '') + (p.stderr or ''))
            sys.exit(p.returncode)
        print('    jekyll build ok')
        run('pipeline/verify_site.py', 'website verification',
            'text fidelity and link integrity')

    print('\nAll done.')
    print('Review sheets are in review/<slug>/; open scan_review.html to check pairings.')


if __name__ == '__main__':
    main()
