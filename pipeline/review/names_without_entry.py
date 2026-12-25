"""Persons named in the documents that have no entry on the People page.

    python pipeline/review/names_without_entry.py [--unit <slug>] [--min 2] [--context]

Reads the name pairs (kind: person) the translations record for each page, keeps those no entry of reference/people.yml
and no long-list name finds, groups the spellings that belong together (same surname after titles, endings and
diacritics are taken off, or one letter apart) and lists each group with its documents; --context prints the English
around each name. A group is a proposal: two men may share a surname, and one man may be spelled in two ways the
grouping does not see. The editor's rule (2026-12-25): a person named in more than one document gets an entry.
The holdings whose translations record no name pairs (most of the court books) are not covered.
"""
import argparse, collections, difflib, glob, io, os, re, sys, unicodedata
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
sys.path[:0] = ['pipeline/build', 'pipeline', '.']
import entities  # noqa: E402

TITLE = re.compile(r"^(?:the|der|die|dem|den|des|dH\w*|H\w{0,3}|Herrn?|Frau|Mrs?|Miss|Mad\w*|Mons\w*|p|von|van|v|de|zu|Gr|Graf\w*|Count\w*|Gener\w*|Gen|Gl|Obrist\w*|Col\w*|Capt\w*|"
                   r"Haupt\w*|Lieut\w*|Maj\w*|Min\w*|Rath\w*|Hof\w*|Court|Council\w*|Geh\w*|Privy|Dire\w*|Cammer|Chamber|Ober|Chief|Post|Kanzler|Chancellor|Justiz\w*|Prof\w*|Baron\w*|"
                   r"Jude\w*|Jew|Prinz\w*|Prince\w*|F|M|Ass\w*|Kriegs\w*|War|of|Se\w{0,2}|Sr|My|Mein|Er|Lord)\W+", re.I)
SKIP = re.compile(r'^(?:\W*|k[öo]nig\w*|kai[sſ]\w*|kayser\w*|f[üu]rst\w*|durchl\w*|majest\w*|gott|god|erben|herr|general|'
                  r'minister|kanzler|prinz|herzog\w*|.{1,3})$', re.I)


def key(s):
    s = re.sub(r'\[uncertain:? ?([^\]]*)\]', r'\1', s).replace('ſ', 's')
    s = re.sub(r'[\[\]?]', '', s).strip()
    while TITLE.match(s):
        s = TITLE.sub('', s, count=1)
    s = s.split(',')[0].split()[-1] if s.split() else ''
    s = unicodedata.normalize('NFD', s.replace('ł', 'l').replace('Ł', 'L').replace('ß', 'ss'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    s = re.sub(r'(?:ische?[rnms]?|sche?[rnms]?|ens|en|es|s|n)$', '', s) if len(s) > 6 else s
    return re.sub(r'[^a-z]', '', s)


def collect(unit=''):
    """{key: (documents, spellings, contexts)} of the persons no entry finds."""
    people = entities.load_people()
    out = collections.defaultdict(lambda: (set(), collections.Counter(), []))
    for f in sorted(glob.glob('site/_data/translations/*.yml')):
        u, no = os.path.basename(f)[:-4].rsplit('-', 1)
        if unit and u != unit:
            continue
        uid = u + '-' + (no.lstrip('0') or '0')
        rx_here = [rx for _, _, rx in people if entities._applies(rx, {'uid': uid})]
        for s in yaml.safe_load(io.open(f, encoding='utf-8')).get('segments') or []:
            body = ' '.join(str(s.get('en') or '').split())
            for x in s.get('names') or []:
                if x.get('kind') != 'person':
                    continue
                de, en = str(x.get('de') or ''), str(x.get('en') or '')
                forms = {t for n in (de, en) for t in (n, entities._flatten(n.replace('ſ', 's'))[0])}
                if any(rx.search(t) for rx in rx_here for t in forms):
                    continue
                k = key(de)
                if SKIP.match(k):
                    continue
                at = body.find(en)
                out[k][0].add(uid)
                out[k][1][de] += 1
                out[k][2].append('%s p%s: %s' % (uid, s.get('page'), body[max(0, at - 120):at + 120] if at >= 0 else '(' + en + ')'))
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit', default='')
    ap.add_argument('--min', type=int, default=2)
    ap.add_argument('--context', action='store_true')
    a = ap.parse_args()
    G = collect(a.unit)
    seen = set()
    for k in sorted(G):
        if k in seen:
            continue
        grp = {k} | {o for o in G if o[0] == k[0] and len(k) > 4 and difflib.SequenceMatcher(None, k, o).ratio() > .84}
        docs = set().union(*(G[x][0] for x in grp))
        if len(docs) < a.min:
            continue
        seen |= grp
        spell = sum((G[x][1] for x in grp), collections.Counter())
        print('%-14s %2d  %s | %s' % (k, len(docs), '; '.join(spell), ' '.join(sorted(docs))))
        if a.context:
            for x in sorted(grp):
                for c in dict.fromkeys(G[x][2]):
                    print('      ' + c)
