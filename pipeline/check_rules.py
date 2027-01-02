# -*- coding: utf-8 -*-
"""
The content ruleset check. Run this before committing a change that adds or
changes anything on the site.

    python pipeline/check_rules.py           # rules + every read-only gate
    python pipeline/check_rules.py --fast    # rules + the fast gates
    python pipeline/check_rules.py --ci      # rules + all gates except verify_site
    python pipeline/check_rules.py --list    # the rules and the manual list

The short rule sheet is docs/RULESET.md. The checks here do not repeat the
built-site gates: the default run calls those too (verify_site, the pipeline
self-check, the indexes, the glossary, the gazetteer and the holdings'
descriptions). Automated checks cannot judge a reading, a sentence or an
identification; the script therefore ends by printing the short manual list.

What is checked here:
  R01  every authored YAML file parses, with no duplicate mapping keys.
       PyYAML's safe_load silently keeps the last of duplicate keys; that is
       how a pasted duplicate block shadowed a ruled name for two months.
  R02  every holding's unit.yml is complete, names only known languages,
       types, eras and prepared keys, has no TODO, and has its two about
       pages once it holds text.
  R03  the built site carries no TODO/FIXME/PLACEHOLDER, unrendered Liquid,
       Windows drive path or file:// address.
  R04  published English (translations, summaries, reader-facing prose) has no
       unconditional forbidden render from reference/translation_glossary.yml.
"""
import argparse
import glob
import io
import os
import re
import subprocess
import sys
import time

try:
    import yaml
except ImportError:
    sys.exit('PyYAML is required: python -m pip install pyyaml')

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AUTHORED_YAML_ROOTS = (
    'reference', 'literature', 'newspapers', 'places', 'cemeteries',
    'photographs', 'place_photos', 'maps',
)

# Read-only gates that together hold the standing rules (docs/RULESET.md).
FAST_GATES = (
    ('pipeline/check_pipeline.py', ()),
    ('pipeline/review/check_mentions_join.py', ()),
    ('pipeline/review/uncanonical_names.py', ()),
    ('pipeline/review/check_place_descriptors.py', ('--check',)),
    ('pipeline/gazetteer/gazetteer.py', ('--check',)),
    ('pipeline/places/place_history.py', ('--check',)),
)
GATES = (
    ('pipeline/check_pipeline.py', ()),
    ('pipeline/literature/literature_index.py', ('--check',)),
    ('pipeline/newspapers/newspapers_index.py', ('--check',)),
    ('pipeline/places/places_index.py', ('--check',)),
    ('pipeline/review/check_mentions_join.py', ()),
    ('pipeline/review/uncanonical_names.py', ()),
    ('pipeline/review/check_place_descriptors.py', ('--check',)),
    ('pipeline/gazetteer/gazetteer.py', ('--check',)),
    ('pipeline/places/place_history.py', ('--check',)),
    ('pipeline/review/check_unit_text.py', ()),
    ('pipeline/review/glossary_candidates.py', ('--check',)),
    ('pipeline/verify_site.py', ()),
)

class DuplicateKeyError(ValueError):
    pass


class UniqueLoader(yaml.SafeLoader):
    """SafeLoader that refuses a duplicate key instead of keeping the last."""


def _construct_mapping(loader, node, deep=False):
    loader.flatten_mapping(node)
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in mapping:
            raise DuplicateKeyError(
                f'duplicate key {key!r} at line {key_node.start_mark.line + 1}')
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def load_yaml(path):
    with io.open(path, encoding='utf-8') as f:
        return yaml.load(f, Loader=UniqueLoader)


def authored_yaml():
    """The YAML files people author, not generated site data or review sheets.

    units/*/intake/ is excluded: a few claim_check.yml there are notes kept by
    hand in another shape, not data the pipeline reads.
    """
    out = []
    for d in AUTHORED_YAML_ROOTS:
        top = os.path.join(ROOT, d)
        if not os.path.isdir(top):
            continue
        for base, dirs, names in os.walk(top):
            dirs[:] = sorted(x for x in dirs if x not in ('__pycache__', '.git'))
            for n in sorted(names):
                if n.endswith(('.yml', '.yaml')):
                    out.append(os.path.join(base, n))
    units = os.path.join(ROOT, 'units')
    for slug in sorted(os.listdir(units)):
        ud = os.path.join(units, slug)
        if not os.path.isdir(ud):
            continue
        for base, dirs, names in os.walk(ud):
            dirs[:] = sorted(x for x in dirs if x not in ('__pycache__', '.git'))
            if os.path.basename(base) == 'intake':
                dirs[:] = []
                continue
            for n in sorted(names):
                if n.endswith(('.yml', '.yaml')):
                    out.append(os.path.join(base, n))
    return sorted(set(out))


def values(v):
    """Every scalar in a nested YAML value, for the placeholder test."""
    if isinstance(v, dict):
        for x in v.values():
            yield from values(x)
    elif isinstance(v, list):
        for x in v:
            yield from values(x)
    elif isinstance(v, str):
        yield v


def check_yml_unique():
    files = authored_yaml()
    problems = []
    for path in files:
        rel = os.path.relpath(path, ROOT)
        try:
            load_yaml(path)
        except DuplicateKeyError as e:
            problems.append(f'{rel}: {e}')
        except Exception as e:
            first = (str(e).splitlines() or [repr(e)])[0]
            problems.append(f'{rel}: {first}')
    return len(files), problems


def check_units():
    """R02: unit.yml is complete and its references resolve."""
    problems = []
    try:
        langs = {x['slug'] for x in load_yaml(os.path.join(
            ROOT, 'reference', 'languages.yml'))['languages']}
        types = {x['slug'] for x in load_yaml(os.path.join(
            ROOT, 'reference', 'unit_types.yml'))['types']}
        eras = set(load_yaml(os.path.join(
            ROOT, 'reference', 'eras.yml'))['eras'])
        prepared = load_yaml(os.path.join(
            ROOT, 'reference', 'prepared.yml')).get('sentences', {})
    except Exception as e:
        return 0, [f'reference files: {e}']
    units_dir = os.path.join(ROOT, 'units')
    slugs = sorted(d for d in os.listdir(units_dir)
                   if os.path.isfile(os.path.join(units_dir, d, 'unit.yml')))
    for slug in slugs:
        p = os.path.join(units_dir, slug, 'unit.yml')
        rel = os.path.relpath(p, ROOT)
        try:
            u = load_yaml(p)
        except Exception as e:
            problems.append(f'{rel}: {e}')
            continue
        if not isinstance(u, dict):
            problems.append(f'{rel}: not a mapping')
            continue
        for k in ('slug', 'ref', 'archive', 'title', 'title_de', 'languages',
                  'status'):
            if not u.get(k):
                problems.append(f'{rel}: missing or empty {k}')
        if 'date_span' not in u:
            problems.append(f'{rel}: missing date_span (may be an empty string)')
        if u.get('slug') and u.get('slug') != slug:
            problems.append(f'{rel}: slug {u.get("slug")!r} does not match folder {slug!r}')
        if u.get('status') not in ('draft', 'transcribed', 'translated', 'published'):
            problems.append(f'{rel}: unknown status {u.get("status")!r}')
        for t in (u.get('types') or []):
            if t not in types:
                problems.append(f'{rel}: unknown type {t!r}')
        for l in (u.get('languages') or []):
            if l not in langs:
                problems.append(f'{rel}: unknown language {l!r}')
        if u.get('era') and u.get('era') not in eras:
            problems.append(f'{rel}: unknown era {u.get("era")!r}')
        prep = u.get('prepared') or {}
        for section in ('transcription', 'translation'):
            for item in prep.get(section) or []:
                if isinstance(item, str):
                    if item not in prepared:
                        problems.append(f'{rel}: prepared.{section} names unknown {item!r}')
                elif isinstance(item, dict):
                    if not item.get('en') or not item.get('de'):
                        problems.append(f'{rel}: prepared.{section} hand entry lacks en or de')
                else:
                    problems.append(f'{rel}: prepared.{section} entry is not a string or mapping')
        for s in values(u):
            if re.search(r'\b(?:TODO|FIXME)\b', s):
                problems.append(f'{rel}: placeholder text: {s[:80]!r}')
        corpus = os.path.join(units_dir, slug, 'corpus.txt')
        has_text = os.path.isfile(corpus) and os.path.getsize(corpus) > 0
        if has_text:
            if not u.get('types') and not u.get('listed_in'):
                problems.append(f'{rel}: missing types')
            for fn in ('about.md', 'about_de.md'):
                if not os.path.isfile(os.path.join(units_dir, slug, fn)):
                    problems.append(f'{rel}: missing {fn}')
    return len(slugs), problems


def check_site_clean():
    """R03: no placeholder, unrendered Liquid or private path in the built site."""
    site = os.path.join(ROOT, 'site', '_site')
    if not os.path.isdir(site):
        return 0, ['site/_site is missing: build the site before running this check']
    pats = {
        'placeholder': re.compile(r'\b(?:TODO|FIXME|PLACEHOLDER)\b'),
        'unrendered Liquid': re.compile(r'\{\{|\{%'),
        'Windows drive path': re.compile(
            r'(?<![A-Za-z0-9])[A-Za-z]:[\\/](?:Users|Documents|Projects|Media|Downloads)'),
        'file:// address': re.compile(r'file://', re.I),
    }
    n = 0
    problems = []
    for base, dirs, names in os.walk(site):
        for name in names:
            if not name.endswith(('.html', '.json', '.xml', '.txt', '.yml')):
                continue
            p = os.path.join(base, name)
            n += 1
            try:
                s = io.open(p, encoding='utf-8', errors='ignore').read()
            except OSError:
                continue
            for label, rx in pats.items():
                seen = 0
                for m in rx.finditer(s):
                    snippet = s[max(0, m.start() - 50):m.end() + 50].replace('\n', ' ')
                    problems.append(
                        f'{os.path.relpath(p, site)}: {label} {m.group(0)!r}: …{snippet.strip()}…')
                    seen += 1
                    if seen >= 3:
                        break
    return n, problems


def _flatten_en(value, out):
    """Yield English strings from nested YAML: keys ending _en, bio, heading."""
    if isinstance(value, dict):
        for k, v in value.items():
            if isinstance(v, str) and (str(k).endswith('_en') or k in ('bio', 'heading')):
                out.append(v)
            elif isinstance(v, (dict, list)):
                _flatten_en(v, out)
    elif isinstance(value, list):
        for v in value:
            _flatten_en(v, out)


def check_forbidden_english():
    """R04: no unconditional forbidden render in published English text.

    Scans the English translations and summaries, the English reader-facing
    prose and the English fields of the source records. Conditional rules
    (`when:` without an `english:` overlay) need the source page and are left
    to check_translations; the German pages are not English and are not scanned.
    """
    try:
        g = load_yaml(os.path.join(ROOT, 'reference', 'translation_glossary.yml'))
    except Exception as e:
        return 0, [f'reference/translation_glossary.yml: {e}']
    pats = []
    for e in g.get('forbidden_renders') or []:
        if isinstance(e, str):
            e = {'render': e}
        render = e.get('render') or ''
        if not render:
            continue
        when = e.get('when')
        eng = e.get('english')
        if when and not eng:
            continue
        rx = re.compile(eng if eng else r'\b' + re.escape(render) + r'\w*', re.I)
        pats.append((render, rx))
    hits = []
    checked = 0

    def scan(where, text):
        nonlocal checked
        if not isinstance(text, str):
            return
        checked += 1
        for label, rx in pats:
            m = rx.search(text)
            if m:
                lo = max(0, m.start() - 50)
                hi = min(len(text), m.end() + 50)
                hits.append(f'{where}: {label!r}: …{text[lo:hi]}…')

    tdir = os.path.join(ROOT, 'site', '_data', 'translations')
    if os.path.isdir(tdir):
        for fn in sorted(os.listdir(tdir)):
            if fn.endswith('.yml'):
                try:
                    d = load_yaml(os.path.join(tdir, fn)) or {}
                except Exception as e:
                    hits.append(f'site/_data/translations/{fn}: {e}')
                    continue
                for s in d.get('segments') or []:
                    scan(f'translations/{fn}:p{s.get("page")}', s.get('en'))
    sp = os.path.join(ROOT, 'site', '_data', 'summaries.yml')
    if os.path.isfile(sp):
        try:
            d = load_yaml(sp) or {}
            for k, v in d.items():
                if isinstance(v, str):
                    scan(f'summaries.yml:{k}', v)
        except Exception as e:
            hits.append(f'site/_data/summaries.yml: {e}')
    for pat in ('units/*/about.md', 'site/*.md', 'site/eras/*.md'):
        for path in sorted(glob.glob(os.path.join(ROOT, pat))):
            try:
                scan(os.path.relpath(path, ROOT).replace('\\', '/'),
                     io.open(path, encoding='utf-8').read())
            except OSError:
                pass
    for pat in ('literature/*/work.yml', 'newspapers/*/item.yml',
                'places/*/place.yml'):
        for path in sorted(glob.glob(os.path.join(ROOT, pat))):
            try:
                texts = []
                _flatten_en(load_yaml(path) or {}, texts)
                for t in texts:
                    scan(os.path.relpath(path, ROOT).replace('\\', '/'), t)
            except Exception as e:
                hits.append(f'{os.path.relpath(path, ROOT)}: {e}')
    for rel in ('reference/eras.yml', 'reference/people_bios.yml',
                'reference/genealogy.yml'):
        try:
            texts = []
            _flatten_en(load_yaml(os.path.join(ROOT, rel)) or {}, texts)
            for t in texts:
                scan(rel, t)
        except Exception as e:
            hits.append(f'{rel}: {e}')
    return checked, hits


def run_gates(gates):
    failures = []
    for script, args in gates:
        t = time.time()
        cmd = [sys.executable, os.path.join(ROOT, script), *args]
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8', errors='replace')
        label = os.path.relpath(os.path.join(ROOT, script), ROOT)
        if args:
            label += ' ' + ' '.join(args)
        if p.returncode == 0:
            print(f'  ok   {label} ({time.time() - t:.1f}s)')
        else:
            print(f'  FAIL {label} (exit {p.returncode})')
            out = ((p.stdout or '') + '\n' + (p.stderr or '')).strip().splitlines()
            for line in out[-40:]:
                print('       ' + line)
            failures.append(label)
    return failures


def manual_checks():
    """Read the manual list from docs/RULESET.md, its one source of truth."""
    path = os.path.join(ROOT, 'docs', 'RULESET.md')
    if not os.path.isfile(path):
        return []
    text = io.open(path, encoding='utf-8').read()
    rx = re.compile(r'^- \*\*(M\d+) — (.*?)\*\*(.*?)(?=^- \*\*M\d+ — |^## |\Z)',
                    re.M | re.S)
    out = []
    for m in rx.finditer(text):
        body = re.sub(r'\s+', ' ', m.group(3)).strip()
        out.append((m.group(1), m.group(2).strip(), body))
    return out


def print_manual():
    checks = manual_checks()
    print('\nManual review for this change (docs/RULESET.md):')
    if not checks:
        print('  read the manual list in docs/RULESET.md (sections M1-M7)')
        return
    for rid, title, text in checks:
        print(f'  {rid} — {title} {text}')


def main():
    ap = argparse.ArgumentParser(description='Check the content ruleset.')
    ap.add_argument('--fast', action='store_true',
                    help='only the checks in this script and the fast gates')
    ap.add_argument('--ci', action='store_true',
                    help='the checks plus every read-only gate except verify_site '
                         '(the deploy workflow runs verify_site first)')
    ap.add_argument('--list', action='store_true',
                    help='print the manual checklist and exit')
    args = ap.parse_args()
    if args.list:
        print_manual()
        return 0

    print('Rule checks added by pipeline/check_rules.py:')
    failed = []
    for rid, fn, label in (
            ('R01', check_yml_unique, 'authored YAML parses, no duplicate keys'),
            ('R02', check_units, 'holding metadata complete and valid'),
            ('R03', check_site_clean, 'built site has no placeholders or private paths'),
            ('R04', check_forbidden_english, 'published English has no forbidden render')):
        try:
            n, problems = fn()
        except Exception as e:
            n, problems = 0, [f'check crashed: {e}']
        if problems:
            print(f'  FAIL {rid} {label} ({len(problems)} problem(s))')
            for x in problems[:30]:
                print('       ' + x)
            if len(problems) > 30:
                print(f'       … and {len(problems) - 30} more')
            failed.append(rid)
        else:
            print(f'  ok   {rid} {label} ({n} checked)')

    if args.fast:
        gates = FAST_GATES
        print('\nFast gates:')
    elif args.ci:
        gates = tuple(g for g in GATES if g[0] != 'pipeline/verify_site.py')
        print('\nContent gates (verify_site runs separately):')
    else:
        gates = GATES
        print('\nExisting gates:')
    failed += run_gates(gates)

    print_manual()
    print()
    if failed:
        print(f'RULE CHECKS FAILED: {", ".join(failed)}')
        return 1
    print('ALL RULE CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
