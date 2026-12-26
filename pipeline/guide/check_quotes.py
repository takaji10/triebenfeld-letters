# -*- coding: utf-8 -*-
"""Check the reading guide's Latin quotations against the transcriptions.

    python3 pipeline/guide/check_quotes.py            # report, exit 1 on a miss
    python3 pipeline/guide/check_quotes.py --verbose  # also list every quotation found

docs/COURT_RECORDS_GUIDE_PLAN.md, section 4, step 5; WORKING_NOTES, "The reading guide, chapter 3".
Every quotation in site/guide/court-books/*.md that is

  - a blockquote line set wholly in italics (> *...*), or
  - an inline italic stretch of four words or more,

must stand in the Latin (or Polish) text of a document of dataset/letters.json, or in the original
text of a work of the literature (literature/<slug>/original.md). Before comparing,
both sides lose everything in square brackets (the guide's added expansions and the transcription's
own supplied letters and expansions, so "Cit[at]os" reads "Citos"; a quotation is also tried with the
bracketed letters kept, for a word the transcription writes out in full) and the tilde, and runs of space are made one; a quotation with "..." is split
there and each piece looked up on its own. A piece of fewer than three words is not checked. The
documents looked in are those the chapter links to first; failing them, any document of the
edition (a formula quoted from one named document must be found in that document: the report says
where a piece was found when it is not in a linked one). Free; no model.
"""
import io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
GUIDE = os.path.join(ROOT, 'site', 'guide', 'court-books')

LINK = re.compile(r"/documents/([a-z0-9]+)/(\d+)/")
LITLINK = re.compile(r"/literature/([a-z0-9]+)/")
BQ = re.compile(r"^>\s*\*(.+)\*\s*$")
INLINE = re.compile(r"(?<![\*\w])\*([^*\n]+?)\*(?![\*\w])")


def norm(t, keep=False):
    """keep: the bracketed letters stay (a guide expansion of a word the transcription writes out)."""
    # | marks a line's end in the guide; the transcription's ¬ breaks a word
    t = re.sub(r"¬\s*", "", t)
    t = t.replace('\\|', '|')
    t = re.sub(r"\s\|\s", " ", t).replace('|', '')
    t = t.replace('æ', 'ae').replace('Æ', 'Ae').replace('ij', 'ii')
    t = re.sub(r"[\[\]]" if keep else r"\[[^\]]*\]", "", t)
    t = t.replace('~', '')
    t = re.sub(r"[,.;:]", " ", t)
    # the doubled consonant of the plural and the participle is the abbreviation's own sign, and the
    # Latin audit expands it written once ("Cittos~" stands in the text as "Cit[at]os"): compare with
    # every doubled letter made single
    t = re.sub(r"(\w)\1", r"\1", t)
    return re.sub(r"\s+", " ", t).strip()


def main():
    verbose = '--verbose' in sys.argv
    docs = json.load(io.open(os.path.join(ROOT, 'dataset', 'letters.json'), encoding='utf-8'))
    texts = {}
    for d in docs:
        texts[d['uid']] = ' ' + norm(d.get('text') or '') + ' \n ' + norm(d.get('text') or '', keep=True) + ' '
    # the literature the guide cites directly (Paciorkowski on boundary procedure: the editor,
    # 2026-11-29): its original text, by work, page marks and all
    lit = os.path.join(ROOT, 'literature')
    for w in sorted(os.listdir(lit)):
        f = os.path.join(lit, w, 'original.md')
        if os.path.isfile(f):
            raw = re.sub(r"^\[p\. [^\]]+\]\s*$", " ", io.open(f, encoding='utf-8').read(), flags=re.M)
            texts['lit:' + w] = ' ' + norm(raw) + ' '
    misses = 0
    for fn in sorted(os.listdir(GUIDE)):
        if not fn.endswith('.md'):
            continue
        src = io.open(os.path.join(GUIDE, fn), encoding='utf-8').read()
        linked = list(dict.fromkeys(['%s-%s' % m for m in LINK.findall(src)] + ['lit:' + w for w in LITLINK.findall(src)]))
        quotes = []
        for line in src.splitlines():
            m = BQ.match(line)
            if m:
                quotes.append(m.group(1))
                continue
            for m in INLINE.finditer(line):
                if len(m.group(1).split()) >= 4:
                    quotes.append(m.group(1))
        for q in quotes:
            # an English placeholder ("[the plaintiff]") is a gap, like "..."; other brackets are
            # dropped before the split, so a "..." inside them does not split the quotation
            q = re.sub(r"\[(?:the|a|an) [^\]]*\]", " ... ", q)
            for piece in re.split(r"\s*\.\.\.\s*|\s*…\s*", q):
                p = norm(piece)
                if len(p.split()) < 3:
                    continue
                # each bracketed part may stand in the transcription or not, one by one
                marked = norm(piece.replace('[', '\x01').replace(']', '\x02'))
                rx = re.escape(marked).replace('\x01', '(?:').replace('\x02', ')?')
                rx = re.compile(r'(?<!\w)' + rx.replace('\\(?:', '(?:').replace('\\)?', ')?') + r'(?!\w)')
                where = [u for u in linked if rx.search(texts.get(u, ''))]
                if not where:
                    where = [u for u, t in texts.items() if rx.search(t)][:3]
                    tag = 'elsewhere' if where else 'MISSING'
                else:
                    tag = 'linked'
                if tag == 'MISSING':
                    misses += 1
                    print('%s: MISSING: %s' % (fn, p))
                elif verbose:
                    print('%s: %s (%s): %s' % (fn, tag, ', '.join(where), p[:70]))
    print('%d quotation piece(s) not found' % misses)
    return 1 if misses else 0


if __name__ == '__main__':
    sys.exit(main())
