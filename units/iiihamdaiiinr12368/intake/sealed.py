# -*- coding: utf-8 -*-
"""The integrity check of III. HA MdA, III. Nr. 12368: a blind reading with proof of sight.

    python units/iiihamdaiiinr12368/intake/sealed.py make 0005_a2 ...      # coded images
    python units/iiihamdaiiinr12368/intake/sealed.py check                 # codes, page by page
    python units/iiihamdaiiinr12368/intake/sealed.py compare 0005_a2 ...   # against the settled text
    python units/iiihamdaiiinr12368/intake/sealed.py audit EVENTS.jsonl    # what each reader opened

The image tool can report success and show nothing, and the session log does not
record the difference, so a reader's word that a page was seen proves nothing.
Here every image carries a random code, half in a band above the page and half
in a band below it. The reader gives the codes at the head of its file; without
the picture they cannot be known. A page whose codes are wrong is rejected.

The images are in review/<slug>/sealed/, the readings in intake/sealed/. The
codes are kept outside the repository, in the file named by NR12368_KEYS, so
that a reader looking round the project does not meet them.
"""
import collections
import difflib
import io
import json
import os
import re
import secrets
import sys

import holding
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGES = os.path.join(holding.ROOT, 'review', holding.SLUG, 'sealed')
READINGS = os.path.join(HERE, 'sealed')
SETTLED = os.path.join(os.path.dirname(HERE), 'transcriptions')
KEYS = os.environ.get('NR12368_KEYS', '')
LETTERS = 'ACDEFHJKLMNPRTUVWXY34679'
HIGH, OVERLAP, WIDE, BAND = 2350, 200, 1500, 70


def keys():
    if not KEYS:
        sys.exit('set NR12368_KEYS to the file of the codes')
    return json.load(io.open(KEYS, encoding='utf-8')) if os.path.isfile(KEYS) else {}


def make(pages):
    os.makedirs(IMAGES, exist_ok=True)
    os.makedirs(READINGS, exist_ok=True)
    known = keys()
    font = ImageFont.truetype('arialbd.ttf', 48)
    for page in pages:
        im = Image.open(os.path.join(holding.RAW, 'processed', holding.PREFIX + page + '.jpg')).convert('RGB')
        codes, top = [], 0
        while top < im.height - OVERLAP:
            part = im.crop((0, top, im.width, min(im.height, top + HIGH)))
            part = part.resize((WIDE, round(part.height * WIDE / part.width)), Image.LANCZOS)
            code = ''.join(secrets.choice(LETTERS) for _ in range(6))
            sheet = Image.new('RGB', (WIDE, part.height + 2 * BAND), (255, 255, 255))
            sheet.paste(part, (0, BAND))
            draw = ImageDraw.Draw(sheet)
            draw.text((600, 8), code[:3], fill=(200, 0, 0), font=font)
            draw.text((600, BAND + part.height + 8), code[3:], fill=(200, 0, 0), font=font)
            codes.append(code)
            sheet.save(os.path.join(IMAGES, '%s_%d.jpg' % (page, len(codes))), quality=90)
            top += HIGH - OVERLAP
        known[page] = codes
    with io.open(KEYS, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(known, f, indent=1)
    print(len(pages), 'page(s) made')


def reading(page):
    with io.open(os.path.join(READINGS, page + '.txt'), encoding='utf-8-sig') as f:
        lines = f.read().replace('\r', '').split('\n')
    m = re.match(r'\{codes\}\s*(.*)', lines[0])
    return (re.findall(r'[A-Z0-9]{6}', m.group(1)) if m else []), lines[1:]


def check():
    good = 0
    for page, codes in sorted(keys().items()):
        if not os.path.isfile(os.path.join(READINGS, page + '.txt')):
            print(page, 'NOT READ')
            continue
        given = reading(page)[0]
        if given == codes:
            good += 1
        else:
            print(page, 'REJECTED: gave', given, 'the images carry', codes)
    print(good, 'of', len(keys()), 'pages proved seen')


def words(lines):
    """The running text and the set-apart blocks as word lists, spelling kept, layout ignored."""
    out, carry = [], ''
    for n, line in enumerate(lines, 1):
        line = re.sub(r'^\{[^}]*\}\s*', '', line.strip())
        line = re.sub(r'¬\s*/\s*', '', line).replace(' / ', ' ').replace('|', ' ').replace('ÿ', 'y')
        toks = [t for t in line.split() if re.search(r'\w|\?', t)]
        if carry and toks:
            toks[0] = carry + toks[0]
            carry = ''
        if toks and toks[-1].endswith('¬'):
            carry = toks.pop()[:-1]
        out.extend((t, n) for t in toks)
    return out


def plain(word):
    """A word without what two careful readers write differently: points, brackets, case, ß, c/k."""
    w = re.sub(r'[^\w]', '', word.lower()).replace('ß', 'ss').replace('rthlr', 'rt').replace('rtl', 'rt')
    return w.replace('c', 'k').replace('ę', 'e').replace('ą', 'a').replace('ń', 'n').replace('ł', 'l')


def compare(pages):
    total = collections.Counter()
    for page in pages:
        codes, lines = reading(page)
        if codes != keys().get(page):
            print('==', page, 'rejected, not compared')
            continue
        with io.open(os.path.join(SETTLED, page + '.txt'), encoding='utf-8') as f:
            a = words(f.read().split('\n'))
        b = words(lines)
        pa, pb = [plain(t) for t, _ in a], [plain(t) for t, _ in b]
        diffs = [o for o in difflib.SequenceMatcher(None, pa, pb, autojunk=False).get_opcodes()
                 if o[0] != 'equal' and ''.join(pa[o[1]:o[2]]) != ''.join(pb[o[3]:o[4]])]
        total['words'] += len(a)
        total['differences'] += len(diffs)
        print('== %s: %d words, %d differences' % (page, len(a), len(diffs)))
        for _, i1, i2, j1, j2 in diffs:
            print('  l%-3d %s [%s | %s] %s' % (
                a[min(i1, len(a) - 1)][1], ' '.join(t for t, _ in a[max(0, i1 - 2):i1]),
                ' '.join(t for t, _ in a[i1:i2]), ' '.join(t for t, _ in b[j1:j2]),
                ' '.join(t for t, _ in a[i2:i2 + 2])))
    print(dict(total))


def audit(events):
    """Every file the readers of the sealed images touched, other than those images and their own readings."""
    calls = collections.defaultdict(list)
    for line in io.open(events, encoding='utf-8'):
        e = json.loads(line)
        if e.get('type') == 'tool.execution_start' and e.get('agentId'):
            calls[e['agentId']].append((e['data'].get('toolName'), json.dumps(e['data'].get('arguments'), ensure_ascii=False)))
    for agent, did in calls.items():
        if not any('sealed' in args and '.jpg' in args for _, args in did):
            continue
        views = sum(1 for tool, args in did if tool == 'view' and '.jpg' in args)
        other = [(tool, args[:300]) for tool, args in did
                 if not (tool == 'view' and re.search(r'review.{1,4}iiihamdaiiinr12368.{1,4}sealed', args))
                 and not (tool == 'create' and re.search(r'intake.{1,4}sealed', args))]
        print('==', agent, views, 'image views;', len(other), 'other calls')
        for o in other:
            print('    ', *o)


if __name__ == '__main__':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    command, rest = sys.argv[1], sys.argv[2:]
    {'make': lambda: make(rest), 'check': check, 'compare': lambda: compare(rest),
     'audit': lambda: audit(rest[0])}[command]()
