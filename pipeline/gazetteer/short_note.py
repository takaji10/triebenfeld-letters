# -*- coding: utf-8 -*-
"""
The visible citation of a place page's footnote, written out as a short note from the footnote's references
(docs/CITATION_STYLE.md: author or archive, short title, locator; no "Ibid"; the editor, 2026-12-20).

A footnote of a place entry (reference/gazetteer/<slug>.yml) has its text as the editor wrote it and its `refs`
(source key, locator). Where every reference of a footnote belongs to a source that has a `short:` form in
reference/gazetteer_sources.yml and its locator can be read, the citation is made from them; otherwise the editor's
text stands as it is. The commentary after the citation ("Ibid No. 672. The document names ...") is never touched.

Source fields used: `short` (the short title in the note, *asterisks* for italics), `loc` (what the locator counts):
  lit      a page of a printed work: "p. 70" -> "70"
  pages    a page of a manuscript or a register: "p. 543", "25-26" -> "p. 543", "pp. 25-26"
  leaf     a leaf: "692", "leaf 34a", "668v-669", "leaves 200-203" -> "fol. 692", "fols. 668v-669"
  entry    an entry of a table: "entry 283" -> "entry 283"
  doc      a document or letter of a file: "document 3" -> "doc. 3"
  dict     a dictionary: "t. XV, p. 8" -> "15:8"; '"Garbin", p. 484' -> "“Garbin,” 2:484"
  kdw      the Kodeks: "vol. 10, no. 1520" -> "vol. 10, no. 1520"; two numbers of a volume: "nos. 1520 and 1532"
  register a parish register: "Page 25/Image 357", "1808/#44 Page 16/Image 249" -> "p. 25 (image 357)", "1808, no. 44, p. 16 (image 249)"
"""
import re

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11,
         'XII': 12, 'XIII': 13, 'XIV': 14, 'XV': 15, 'XVI': 16}
# pipeline-check: dictionary entry counts of the gazetteer places; ruling data, not a holding fact
DICT_ENTRIES = {'Dziadolina': 2, 'Garbin': 2, 'Łukom': 5, 'Noga': 7, 'Pietrzyków': 8, 'Siergiejewo': 10, 'Trąbczyn': 12}
EN = '–'


def lead(short):
    """The short title followed by its comma: the comma goes inside a closing quotation mark."""
    return short[:-1] + ',”' + ' ' if short.endswith('”') else short + ', '


def dash(s):
    return re.sub(r'(?<=\w)-(?=\w)', EN, s)


def _unit(loc, default):
    """(unit, value) of an archive locator."""
    loc = loc.strip()
    m = re.match(r'^(?:p|pp)\. (.+)$', loc)
    if m:
        return 'pages', dash(m.group(1))
    m = re.match(r'^(?:leaf|leaves) (.+)$', loc)
    if m:
        return 'leaf', dash(m.group(1))
    if re.match(r'^\d+[rv]?([ab])?(-\d+[rv]?)?$', loc) or re.match(r'^\d+[ab]$', loc):
        return default, dash(loc)
    return None


def _pages(vals):
    """"32", "33" -> "32–33" (consecutive numbers are a range); the rest as listed."""
    nums = [int(v) if v.isdigit() else None for v in vals]
    if len(vals) == 2 and None not in nums and nums[1] == nums[0] + 1:
        return f'{vals[0]}{EN}{vals[1]}'
    return ', '.join(vals)


def _join(items):
    """[(unit, value)] -> "fols. 667v, 675v, 678v" (one unit named once when all are alike)."""
    units = {u for u, _ in items}
    label = {'leaf': ('fol.', 'fols.'), 'pages': ('p.', 'pp.')}
    if len(units) == 1:
        u = items[0][0]
        vals = [v for _, v in items]
        plural = len(vals) > 1 or EN in vals[0] or ',' in vals[0]
        return f'{label[u][1 if plural else 0]} ' + ', '.join(vals)
    return ', '.join(f'{label[u][1 if (EN in v or ",") else 0]} {v}' for u, v in items)


def one_source(key, src, refs, head=None):
    """The note of consecutive references to one source, or None."""
    short, loc = src.get('short'), src.get('loc')
    if not short or not loc:
        return None
    locs = [r.get('locator') for r in refs]
    if any(l is None for l in locs):
        return None
    if loc == 'lit':
        vals = []
        for l in locs:
            m = re.match(r'^pp?\. (.+)$', l.strip())
            if not m:
                return None
            vals.append(dash(m.group(1)).replace(', notes ', ', nn. ').replace(', note ', ', n. '))
        return lead(short) + _pages(vals)
    if loc in ('leaf', 'pages'):
        items = []
        for l in locs:
            u = _unit(l, loc)
            if not u:
                return None
            items.append(u)
        return lead(short) + _join(items)
    if loc == 'entry':
        vals = []
        for l in locs:
            m = re.match(r'^entry (\d+)$', l.strip())
            if not m:
                return None
            vals.append(m.group(1))
        return lead(short) + 'entry' + ('s ' if len(vals) > 1 else ' ') + ', '.join(vals)
    if loc == 'doc':
        vals = []
        for l in locs:
            m = re.match(r'^document (\d+)$', l.strip())
            if not m:
                return None
            vals.append(m.group(1))
        return lead(short) + 'doc' + ('s. ' if len(vals) > 1 else '. ') + ', '.join(vals)
    if loc == 'dict':
        l = locs[0].strip()
        if len(locs) != 1:
            return None
        m = re.match(r'^t\. ([IVX]+|\d+), p\. (\d+)(, sub \d+)?$', l)
        if m:
            v = ROMAN.get(m.group(1)) or int(m.group(1))
            return lead(short) + f'{v}:{m.group(2)}{m.group(3) or ""}'
        m = re.match(r'^"([^"]+)", pp?\. (\d+)(?:-(\d+))?$', l)
        if m and m.group(1) in DICT_ENTRIES:
            pages = m.group(2) + (EN + m.group(3) if m.group(3) else '')
            return f'“{m.group(1)},” ' + lead(short) + f'{DICT_ENTRIES[m.group(1)]}:{pages}'
        return None
    if loc == 'kdw':
        by_vol = []
        for l in locs:
            m = re.match(r'^vol\. (\d+), no\. (\d+)$', l.strip())
            if not m:
                return None
            if by_vol and by_vol[-1][0] == m.group(1):
                by_vol[-1][1].append(m.group(2))
            else:
                by_vol.append((m.group(1), [m.group(2)]))
        parts = []
        for vol, nums in by_vol:
            n = (f'nos. {nums[0]} and {nums[1]}' if len(nums) == 2 else
                 f'nos. {", ".join(nums[:-1])}, and {nums[-1]}' if len(nums) > 2 else f'no. {nums[0]}')
            parts.append(f'vol. {vol}, {n}')
        return lead(short) + '; '.join(parts)
    if loc == 'register':
        out = []
        for l in locs:
            m = re.match(r'^(?:(\d{4})/)?(?:#(\d+) )?Page (\d+)/Image (\d+)$', l.strip())
            if not m:
                return None
            bits = []
            if m.group(1):
                bits.append(m.group(1))
            if m.group(2):
                bits.append(f'no. {m.group(2)}')
            bits.append(f'p. {m.group(3)} (image {m.group(4)})')
            out.append(', '.join(bits))
        return lead(short) + '; '.join(out)
    return None


def short_cite(refs, sources, head=None):
    """The citation of a footnote from its refs, or None when any part cannot be made."""
    if not refs:
        return None
    groups = []
    for r in refs:
        if groups and groups[-1][0] == r.get('source'):
            groups[-1][1].append(r)
        else:
            groups.append((r.get('source'), [r]))
    parts = []
    for key, rs in groups:
        src = sources.get(key) or {}
        if src.get('loc') == 'dict':       # each entry its own citation
            for r in rs:
                p = one_source(key, src, [r], head)
                if not p:
                    return None
                parts.append(p)
            continue
        p = one_source(key, src, rs, head)
        if not p:
            return None
        parts.append(p)
    return '; '.join(parts)
