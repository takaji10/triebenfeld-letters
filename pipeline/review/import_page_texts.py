"""Bring home the texts the editor changed on person and place pages in Edit
mode (site/assets/page-text-editor.js; docs/EDITOR_NOTES_2026-12-05_PLAN.md,
section 5).

    python pipeline/review/import_page_texts.py page_texts_<date>.json          # check
    python pipeline/review/import_page_texts.py page_texts_<date>.json --write  # write

Each changed paragraph carries its original text ("old") and, where the page
knows it, where the text lives ("src": file|key|key..., set by the layout's
data-origin). The script finds that value and replaces it; without a src, or when
the value there is not the original, it looks for the original text as a whole
value in the reference files and the place texts, and replaces it only where it
stands exactly once. The rest of each file is left byte for byte: only the
one value's span is rewritten (as a one-line YAML scalar, or a Markdown
paragraph as one line).

Nothing is written without --write. Every paragraph not placed is reported
(not found, found more than once, or already changed) for Claude to place by
hand. After --write: read the diff, rebuild the site, verify, commit.
"""
import argparse
import glob
import json
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SEARCH = ['reference/people_bios.yml', 'reference/genealogy.yml', 'reference/people.yml',
          'reference/places.yml', 'reference/gazetteer/**/*.yml', 'places/**/*.yml',
          'places/**/*.md', 'cemeteries/**/*.yml', 'cemeteries/**/*.md']


def norm(s):
    return ' '.join(unicodedata.normalize('NFC', str(s)).split())


def scalar(v):
    s = yaml.safe_dump(v, allow_unicode=True, width=10 ** 9, default_flow_style=True, sort_keys=False).strip()
    return s[:-4].rstrip() if s.endswith('\n...') else s.removesuffix('...').rstrip()


class Files:
    def __init__(self):
        self.text = {}

    def get(self, rel):
        if rel not in self.text:
            with open(ROOT / rel, encoding='utf-8') as f:
                self.text[rel] = f.read()
        return self.text[rel]

    def candidates(self):
        out = []
        for pat in SEARCH:
            out += sorted(Path(p).relative_to(ROOT).as_posix() for p in glob.glob(str(ROOT / pat), recursive=True))
        return list(dict.fromkeys(out))


def scalars(node):
    """Every scalar value node under a YAML node."""
    if isinstance(node, yaml.ScalarNode):
        yield node
    elif isinstance(node, yaml.MappingNode):
        for _k, v in node.value:
            yield from scalars(v)
    elif isinstance(node, yaml.SequenceNode):
        for v in node.value:
            yield from scalars(v)


def at_path(node, keys):
    for k in keys:
        if isinstance(node, yaml.MappingNode):
            node = next((v for kk, v in node.value if kk.value == k), None)
        elif isinstance(node, yaml.SequenceNode) and k.isdigit() and int(k) < len(node.value):
            node = node.value[int(k)]
        else:
            return None
        if node is None:
            return None
    return node if isinstance(node, yaml.ScalarNode) else None


def yaml_span(text, node):
    """The span of a scalar node, without the line breaks a block scalar ends with."""
    a, b = node.start_mark.index, node.end_mark.index
    while b > a and text[b - 1] in '\n\r':
        b -= 1
    return a, b


def md_paragraphs(text):
    """(start, end) of each paragraph (lines between blank lines) of a Markdown text."""
    out, pos, start = [], 0, None
    for line in text.split('\n'):
        end = pos + len(line)
        if line.strip():
            if start is None:
                start = pos
            last = end
        elif start is not None:
            out.append((start, last))
            start = None
        pos = end + 1
    if start is not None:
        out.append((start, last))
    return out


def find(files, rel, old):
    """Spans in one file whose value is the old text: [(a, b, kind)]."""
    text = files.get(rel)
    hits = []
    if rel.endswith('.md'):
        for a, b in md_paragraphs(text):
            if norm(text[a:b]) == old:
                hits.append((a, b, 'md'))
        return hits
    root = yaml.compose(text)
    for n in scalars(root) if root is not None else []:
        if norm(n.value) == old:
            a, b = yaml_span(text, n)
            hits.append((a, b, 'yaml'))
    return hits


def place(files, edit):
    old, src = norm(edit['old']), edit.get('src') or ''
    if src:
        rel, *keys = src.split('|')
        if (ROOT / rel).exists():
            text = files.get(rel)
            n = at_path(yaml.compose(text), keys)
            if n is not None and norm(n.value) == old:
                a, b = yaml_span(text, n)
                return 'ok', rel, (a, b, 'yaml')
            if n is not None and norm(n.value) == norm(edit['new']):
                return 'already', rel, None
    hits = []
    for rel in files.candidates():
        for h in find(files, rel, old):
            hits.append((rel, h))
    if len(hits) == 1:
        return 'ok', hits[0][0], hits[0][1]
    if len(hits) > 1:
        return 'many', ', '.join(sorted({r for r, _ in hits})), None
    return 'none', '', None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('export')
    ap.add_argument('--write', action='store_true')
    args = ap.parse_args()
    with open(args.export, encoding='utf-8') as f:
        data = json.load(f)
    if data.get('kind') != 'page_texts':
        sys.exit('not a page_texts export')
    files, changed, left = Files(), set(), 0
    for page in data.get('pages') or []:
        for pid, e in (page.get('edits') or {}).items():
            if norm(e['old']) == norm(e['new']):
                continue
            state, rel, span = place(files, e)
            label = f"{page.get('path')} [{page.get('lang')}] {pid}"
            if state == 'ok':
                a, b, kind = span
                text = files.get(rel)
                new = norm(e['new'])
                rep = new if kind == 'md' else scalar(new)
                files.text[rel] = text[:a] + rep + text[b:]
                if kind == 'yaml':
                    yaml.safe_load(files.text[rel])          # still parses
                changed.add(rel)
                print(f'PLACED   {label} -> {rel}')
                print(f'   old: {norm(e["old"])}')
                print(f'   new: {new}')
            else:
                left += 1
                why = {'already': 'already reads so', 'many': f'found more than once ({rel})',
                       'none': 'not found as a whole value'}[state]
                print(f'NOT PLACED ({why})   {label}')
                print(f'   old: {norm(e["old"])}')
                print(f'   new: {norm(e["new"])}')
    if args.write:
        for rel in sorted(changed):
            with open(ROOT / rel, 'w', encoding='utf-8', newline='\n') as f:
                f.write(files.text[rel])
        print(f'written: {", ".join(sorted(changed)) or "nothing"}')
    else:
        print(f'check only: {len(changed)} file(s) would change; run with --write')
    print(f'not placed: {left}')


if __name__ == '__main__':
    main()
