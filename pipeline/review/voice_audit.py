#!/usr/bin/env python3
"""Audit of the manuscript holdings for unmarked second voices and for catchwords.

Free check: reads files only, no images, no model. It lists CANDIDATES for a
person to look at; it settles nothing. Run from anywhere:

    python3 pipeline/review/voice_audit.py            # report + CSV in review/voice_audit/
    python3 pipeline/review/voice_audit.py --unit ihagrrep7cnr1413

Checks (the `check` column of findings.csv):

  voice-pattern     a corpus line that looks like an office or filing mark, a
                    decree formula or a postage note, and lies in no block of
                    office_notes / hand_notes / margin_notes / sideways.yml.
  reading-tag       a page tagged [left margin], [decree beside ...] and so on
                    in intake/reading/ with no voice block on that page.
  note-file         a page with an intake/reading/<page>_note.txt (marks the
                    readers set apart) and no voice block on that page.
  stale-block       a voice-file block whose first line is no longer found.
  label-missing     fewer English labels ("Written in another hand:" ...) in a
                    unit's translations than blocks in its voice files.
  catchword         the last word of a page is the start of the next page's
                    first word and no catchwords.yml entry or catchword
                    decision covers it.
  english-join      an English page ends with the word the next English page
                    begins with (a catchword translated, or a repeated word).

Heuristics: false positives are expected, and misses too. Voice-pattern lines
inside a block, and a page break at a hyphen, are never flagged.
"""
import argparse
import csv
import glob
import os
import re
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
UNITS = os.path.join(ROOT, 'units')
TRANS = os.path.join(ROOT, 'site', '_data', 'translations')
OUT = os.path.join(ROOT, 'review', 'voice_audit')

PAGE_RE = re.compile(r'^\[PAGE ([^\]]+)\]\s*$')
DOC_RE = re.compile(r'^\[DOC ([^\]]+)\]\s*$')

VOICE_FILES = {
    'office_notes.yml': 'office',
    'hand_notes.yml': 'hand',
    'margin_notes.yml': 'margin',
    'sideways.yml': 'sideways',
    'issuing_notes.yml': 'issuing',
}
LABELS = {
    'office': 'Written by the receiving office',
    'hand': 'Written in another hand',
    'margin': 'Written in the margin',
    'issuing': 'Written by the issuing office',
}
# Sideways text has no English label line (translate.py gives the translator
# marks for office, margin and other-hand blocks only), so it is not checked.

# Lines that usually belong to an office, a filing clerk or a decree.
# (name, pattern, longest line in words that still counts; None = any length).
# Short lines only for the words that are also common in a document's own text.
PATTERNS = [
    ('file number', re.compile(r'^\s*S\.\s*\d{2,5}\.?\s*$'), None),
    ('presentation', re.compile(r'\b(pr[aä]e?s(?:entatum)?[.:]|pr[aä]s\.|recepi|eingegangen|exped(?:iert|\.)|expedirt)', re.I), 8),
    ('decree formula', re.compile(r'(\bcum mandato\b|\bDetur der\b|\bComm[.:]? der\b|\bsind auf die Verfügung\b)', re.I), None),
    ('decree formula', re.compile(r'(\bad mand(?:at|atum)?\.?\s*$|\bz\. d\. A\.|\bad acta\b)', re.I), 6),
    ('postage/fee', re.compile(r'\b(porto|portto|Postgeld|Stpl\.)', re.I), 10),
    ('note mark', re.compile(r'^\s*(N\.? ?B\.?|Nota)\s', re.I), None),
]

TAG_RE = re.compile(
    r'^\[(?:[^\]]*\b(?:margin|beside|beneath|below|above|sideways|stamp|decree|note|top|bottom|left|right)\b[^\]]*)\]\s*$',
    re.I)
DASHES = '\u00ac=-\u2010\u2011\u2013'
STOP_EN = {'the', 'and', 'of', 'to', 'a', 'in', 'that', 'was', 'for', 'is', 'his', 'her', 'with', 'be', 'by', 'as', 'it', 'on'}


def read_corpus(unit_dir):
    """Pages of a unit: a list of dicts {doc, page, lines}, in order."""
    path = os.path.join(unit_dir, 'corpus.txt')
    if not os.path.isfile(path):
        return []
    pages, doc, cur = [], None, None
    for raw in open(path, encoding='utf-8').read().split('\n'):
        line = raw.rstrip()
        m = DOC_RE.match(line.strip())
        if m:
            doc = m.group(1)
            cur = None
            continue
        m = PAGE_RE.match(line.strip())
        if m:
            cur = {'doc': doc, 'page': m.group(1), 'lines': []}
            pages.append(cur)
            continue
        if cur is not None:
            cur['lines'].append(line)
    return pages


def load_blocks(unit_dir):
    """{(kind): [block, ...]} from the unit's voice files."""
    out = {}
    for fn, kind in VOICE_FILES.items():
        p = os.path.join(unit_dir, fn)
        if not os.path.isfile(p):
            continue
        data = yaml.safe_load(open(p, encoding='utf-8')) or {}
        blocks = data.get('blocks') if isinstance(data, dict) else data
        out[kind] = blocks or []
    return out


def covered_lines(pages, blocks):
    """Set of (page_id, line_index) inside voice blocks; list of stale blocks."""
    cov, stale, by_page = set(), [], {}
    for p in pages:
        by_page.setdefault(p['page'], []).append(p)
    for kind, bl in blocks.items():
        for b in bl:
            pid = str(b.get('page', ''))
            first = str(b.get('first', '')).strip()
            n = int(b.get('lines', 1) or 1)
            found = False
            for p in by_page.get(pid, []):
                for i, t in enumerate(p['lines']):
                    if t.strip() == first and first:
                        for k in range(i, min(i + n, len(p['lines']))):
                            cov.add((pid, k))
                        found = True
                        break
                if found:
                    break
            if not found:
                stale.append((kind, pid, first))
    return cov, stale


def norm(w):
    return re.sub(r'[^\w]', '', w.lower())


def last_word(line):
    toks = line.split()
    return toks[-1] if toks else ''


def hyphen_end(line):
    s = line.rstrip()
    return bool(s) and s[-1] in DASHES


def nonblank(lines):
    return [(i, t) for i, t in enumerate(lines) if t.strip()]


def catchword_handled(unit_dir, text_tail):
    """Approximate: is this line covered by catchwords.yml or a catchword decision?"""
    p = os.path.join(unit_dir, 'catchwords.yml')
    if os.path.isfile(p):
        for e in yaml.safe_load(open(p, encoding='utf-8')) or []:
            t = str(e.get('text', ''))
            if t and (t.strip() == text_tail.strip() or text_tail.strip().endswith(t.strip())):
                return True
    d = os.path.join(unit_dir, 'linebreak_decisions.csv')
    if os.path.isfile(d):
        with open(d, encoding='utf-8-sig', newline='') as f:
            for row in csv.DictReader(f):
                if (row.get('decision') or '').startswith('catchword'):
                    ctx = row.get('context') or ''
                    if text_tail.strip()[-30:] and text_tail.strip()[-30:] in ctx:
                        return True
    return False


def ignored(unit_dir, check, page=None):
    """True if units/<slug>/voice_audit_ignore.yml settles this kind of row (an entry with `check:`, and
    `page:` for a catchword)."""
    ig = os.path.join(unit_dir, 'voice_audit_ignore.yml')
    if not os.path.isfile(ig):
        return False
    for e in yaml.safe_load(open(ig, encoding='utf-8')) or []:
        if e.get('check') == check and (page is None or 'page' not in e or str(e['page']) == str(page)):
            return True
    return False


def unit_findings(slug):
    unit_dir = os.path.join(UNITS, slug)
    pages = read_corpus(unit_dir)
    if not pages:
        return None
    rows = []
    blocks = load_blocks(unit_dir)
    n_blocks = {k: len(v) for k, v in blocks.items()}
    cov, stale = covered_lines(pages, blocks)
    voice_pages = {str(b.get('page', '')) for bl in blocks.values() for b in bl}

    for kind, pid, first in stale:
        rows.append(dict(check='stale-block', doc='', page=pid, detail='%s block: %r' % (kind, first[:60])))

    # voice-pattern. Lines already looked at and found to be the document's own
    # text are listed in units/<slug>/voice_audit_ignore.yml ({page, text, why}).
    ignore = set()
    ig = os.path.join(unit_dir, 'voice_audit_ignore.yml')
    if os.path.isfile(ig):
        for e in yaml.safe_load(open(ig, encoding='utf-8')) or []:
            if 'page' in e and 'text' in e:
                ignore.add((str(e['page']), str(e['text']).strip()))
    for p in pages:
        for i, t in enumerate(p['lines']):
            if not t.strip() or (p['page'], i) in cov or any(p['page'] == ip and t.strip().startswith(it) for ip, it in ignore):
                continue
            for name, rx, maxw in PATTERNS:
                if rx.search(t) and (maxw is None or len(t.split()) <= maxw):
                    rows.append(dict(check='voice-pattern', doc=p['doc'] or '', page=p['page'],
                                     detail='%s: %s' % (name, t.strip()[:90])))
                    break

    # reading tags and note files
    for p in pages:
        pid = p['page']
        found = glob.glob(os.path.join(unit_dir, 'intake', 'reading*', pid + '*.txt')) + \
            glob.glob(os.path.join(unit_dir, 'intake', 'reading*', pid + '_note*'))
        if not found:
            continue
        has_note = any(os.path.basename(f).startswith(pid + '_note') for f in found)
        tags = 0
        for f in found:
            if '_note' in os.path.basename(f):
                continue
            for t in open(f, encoding='utf-8', errors='replace').read().split('\n'):
                if TAG_RE.match(t.strip()):
                    tags += 1
        if tags and pid not in voice_pages:
            rows.append(dict(check='reading-tag', doc=p['doc'] or '', page=pid, detail='%d tag line(s), no voice block' % tags))
        if has_note and pid not in voice_pages and not ignored(unit_dir, 'note-file'):
            rows.append(dict(check='note-file', doc=p['doc'] or '', page=pid, detail='readers set marks apart, no voice block'))

    # catchwords: page to page within one document
    for a, b in zip(pages, pages[1:]):
        if a['doc'] != b['doc'] or a['doc'] is None:
            continue
        la, lb = nonblank(a['lines']), nonblank(b['lines'])
        if not la or not lb:
            continue
        # skip a trailing voice block: look at the last line outside blocks
        la = [(i, t) for i, t in la if (a['page'], i) not in cov] or la
        text = la[-1][1]
        if hyphen_end(text):
            continue
        w = norm(last_word(text))
        w2 = norm(lb[0][1].split()[0]) if lb[0][1].split() else ''
        if len(w) >= 2 and w2.startswith(w) and not text.strip().startswith('['):
            if catchword_handled(unit_dir, text):
                continue
            if ignored(unit_dir, 'catchword', a['page']):
                continue
            rows.append(dict(check='catchword', doc=a['doc'] or '', page=a['page'],
                             detail='"%s" ends, "%s" begins the next page' % (text.strip()[-40:], lb[0][1].strip()[:40])))

    # translations
    docs = []
    for p in pages:
        if p['doc'] is not None and p['doc'] not in docs:
            docs.append(p['doc'])
    labels_found = {k: 0 for k in LABELS}
    for n, doc in enumerate(docs, 1):
        m_ = re.match(r'(\d+)([a-z]*)$', str(doc))
        tf = os.path.join(TRANS, '%s-%03d%s.yml' % (slug, int(m_.group(1)), m_.group(2)) if m_ else '%s-%03d.yml' % (slug, n))
        if not os.path.isfile(tf):
            continue
        data = yaml.safe_load(open(tf, encoding='utf-8')) or {}
        segs = data.get('segments') or data.get('pages') or []
        ens = [str(s.get('en', '')) for s in segs]
        for kind, lab in LABELS.items():
            labels_found[kind] += sum(e.count(lab) for e in ens)
        for k, (x, y) in enumerate(zip(ens, ens[1:])):
            wx = re.findall(r"[A-Za-z\u00c0-\u017f']+", x)
            wy = re.findall(r"[A-Za-z\u00c0-\u017f']+", y)
            if wx and wy and wx[-1].lower() == wy[0].lower() and len(wx[-1]) >= 3 and wx[-1].lower() not in STOP_EN:
                if ignored(unit_dir, 'english-join'):
                    continue
                rows.append(dict(check='english-join', doc=doc, page='doc page %d|%d' % (k + 1, k + 2),
                                 detail='"...%s" || "%s..."' % (' '.join(wx[-3:]), ' '.join(wy[:3]))))
    skip_labels = False
    ig = os.path.join(unit_dir, 'voice_audit_ignore.yml')
    if os.path.isfile(ig):
        skip_labels = any(e.get('check') == 'label-missing' for e in (yaml.safe_load(open(ig, encoding='utf-8')) or []))
    for kind, nb in n_blocks.items():
        if skip_labels:
            break
        if nb and kind in labels_found and labels_found[kind] < nb:
            rows.append(dict(check='label-missing', doc='', page='',
                             detail='%d %s block(s) in the voice file, %d English label(s)' % (nb, kind, labels_found[kind])))
    return rows, n_blocks, len(pages)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit')
    a = ap.parse_args()
    slugs = [a.unit] if a.unit else sorted(os.path.basename(d) for d in glob.glob(os.path.join(UNITS, '*')) if os.path.isdir(d))
    os.makedirs(OUT, exist_ok=True)
    allrows, summary = [], []
    for s in slugs:
        r = unit_findings(s)
        if r is None:
            continue
        rows, nb, npg = r
        for x in rows:
            x['unit'] = s
        allrows += rows
        cnt = {}
        for x in rows:
            cnt[x['check']] = cnt.get(x['check'], 0) + 1
        summary.append((s, npg, sum(nb.values()), cnt))
    with open(os.path.join(OUT, 'findings.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['unit', 'check', 'doc', 'page', 'detail'], lineterminator='\n')
        w.writeheader()
        for x in allrows:
            w.writerow({k: x.get(k, '') for k in w.fieldnames})
    checks = ['voice-pattern', 'reading-tag', 'note-file', 'stale-block', 'label-missing', 'catchword', 'english-join']
    summary.sort(key=lambda t: -sum(t[3].values()))
    lines = ['# Voice and catchword audit (candidates, not findings)', '',
             '| unit | pages | voice blocks | ' + ' | '.join(checks) + ' | total |',
             '|---|---|---|' + '---|' * (len(checks) + 1)]
    for s, npg, nb, cnt in summary:
        lines.append('| %s | %d | %d | %s | %d |' % (s, npg, nb, ' | '.join(str(cnt.get(c, 0)) for c in checks), sum(cnt.values())))
    tot = {c: sum(t[3].get(c, 0) for t in summary) for c in checks}
    lines.append('| **all** | | | ' + ' | '.join(str(tot[c]) for c in checks) + ' | %d |' % sum(tot.values()))
    open(os.path.join(OUT, 'summary.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    print('\n%d unit(s) with a corpus; %d candidate rows in %s' % (len(summary), len(allrows), os.path.join(OUT, 'findings.csv')))


if __name__ == '__main__':
    sys.exit(main())
