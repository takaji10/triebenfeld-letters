# -*- coding: utf-8 -*-
"""
The persons named in the documents who have no entry on the People page, for that page's search
(the editor, 2026-12-25: a person named in more than one document gets an entry, but "it should be
possible to search for all names").

Reads  : site/_data/translations/*.yml   the person names recorded for each page (`names:`, kind: person)
         dataset/index/people.json       what the entries find, so that nobody with an entry is listed again
         dataset/letters.json            the text: a recorded name that no longer stands in it is left out
Writes : site/assets/search-names.json   {"others": [[name in English, [other spellings], [uid, ...]], ...],
                                          "forms": {entry: [spellings its documents have]}}

Called by search_indexes.py. The holdings whose translations record no names (most of the court books)
are not in the list; the page's link to the full-text search of the documents covers them.
"""
import collections, glob, io, json, os, re, sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [p for p in (os.path.join(ROOT, 'pipeline', 'build'), os.path.join(ROOT, 'pipeline'), ROOT) if p not in sys.path]
import entities  # noqa: E402

# Words before a name that are not part of it; what is left must hold a word with a capital letter.
TITLE = re.compile(r"^(?:the|der|die|dem|den|des|Herrn?|Hr|H|Frau|Fr|Mrs?|Mr|Messrs|Miss|Madame|Mad|Monsieur|Mons|M|Sr|Sieur)(?:\.|\b)[\s:]*", re.I)
RANK = re.compile(r"\b(?:the|der|die|das|dem|den|des|of|von|van|de|zu|zum|und|and|Herrn?|Frau|Mr|Mrs|king|könig\w*|emperor|empress|kaiser\w*|kayser\w*|tsar|prince\w*|prinz\w*|fürst\w*|duke|duchess|herzog\w*|"
                  r"grand|gross\w*|groß\w*|crown|kron\w*|hereditary|erb\w*|count|countess|graf\w*|gräfin|baron\w*|freiherr\w*|general\w*|gen|minister\w*|president|präsident\w*|chancellor|kanzler\w*|state|staats\w*|"
                  r"councillor|rat\w*|rath\w*|court|hof\w*|privy|geheim\w*|director|direktor|colonel|obrist\w*|major|captain|hauptmann\w*|lieutenant\w*|widow|wittwe|witwe|heirs|erben|god|gott|lord|lady|"
                  r"serene|highness|durchlaucht\w*|majesty|majestät\w*|excellency|exzellenz|elector|kurfürst\w*|landgrave|landgraf\w*|bishop|bischof\w*|pope|abbot|starost\w*|sultan|jew\w*|jude\w*)\b\.?", re.I)


def bare(s):
    s = re.sub(r'\[uncertain:? ?([^\]]*)\]', r'\1', s).replace('ſ', 's').replace('¬', '')
    s = re.sub(r'.illegible.', '…', s)
    s = ' '.join(re.sub(r'[\[\]?]', '', s).split()).strip(' ,.;:')
    while TITLE.match(s):
        s = TITLE.sub('', s, count=1)
    return s.strip()


# Forms of address, peoples and a sovereign's own given names: recorded as persons, but no name to look for.
NOT = re.compile(r"\b(?:your|his|her|our|my|sir|most|gracious|poles|russians|french\w*|courlanders|lordship|royal|queen|pole|courland|curische[nr]?|man|russias|justiz|über|austria|prussia|preu[sß]+en|fri?e?d[re]+i?ch|will?helm|ludewig|ludwig)\b", re.I)


def squash(s):
    """Letters only: a name broken over a line or holding an expansion bracket still agrees."""
    return re.sub(r'[\W_]', '', s.replace('ſ', 's')).lower()


def collect():
    os.chdir(ROOT)
    people = entities.load_people()
    with io.open('dataset/letters.json', encoding='utf-8') as f:
        text = {r['uid']: squash(' '.join(p['diplomatic'] for p in r['pages'])) for r in json.load(f)}
    with io.open('dataset/index/people.json', encoding='utf-8') as f:
        index = json.load(f)
    forms = collections.defaultdict(set)
    found = collections.defaultdict(set)         # uid -> what the entries' patterns match there
    for e in index:
        for m in e['mentions']:
            found[m['uid']].add(squash(m['surface']))
            w = bare(m['surface'])
            if len(w) > 2 and '\n' not in w:
                forms[e['entity']].add(w)
    rows = {}
    for f in sorted(glob.glob('site/_data/translations/*.yml')):
        u, no = os.path.basename(f)[:-4].rsplit('-', 1)
        uid = u + '-' + (re.sub(r'^0+(?=\d)', '', no))
        if uid not in text:
            continue
        rxs = [rx for _, _, rx in people if entities._applies(rx, {'uid': uid})]
        with io.open(f, encoding='utf-8') as fh:
            segs = yaml.safe_load(fh).get('segments') or []
        for s in segs:
            for x in s.get('names') or []:
                if x.get('kind') != 'person':
                    continue
                de, en = bare(str(x.get('de') or '')), bare(str(x.get('en') or ''))
                if not en or not de or not re.search(r'[A-ZÀ-ÞĄĆĘŁŃÓŚŹŻ][a-zà-ÿąćęłńóśźż]{2}', NOT.sub('', RANK.sub('', en))):
                    continue
                if squash(de) not in text[uid]:
                    continue
                if any(rx.search(t) for rx in rxs for t in (de, en)):
                    continue
                if any(w and w in squash(de) for w in found[uid] if len(w) > 3):
                    continue
                r = rows.setdefault(en, [set(), set()])
                if de != en:
                    r[0].add(de)
                r[1].add(uid)
    return {'others': [[en, sorted(o), sorted(d)] for en, (o, d) in sorted(rows.items(), key=lambda k: k[0].lower())],
            'forms': {k: sorted(v) for k, v in sorted(forms.items())}}


if __name__ == '__main__':
    for en, o, d in collect()['others']:
        print('%s | %s | %s' % (en, '; '.join(o), ' '.join(d)))
