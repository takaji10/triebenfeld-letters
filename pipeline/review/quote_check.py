"""Every quotation on the prose pages (eras, timeline, connections, links, a holding's page, summaries) that
stands in no document of the edition, German or English. Run after a scan check: a corrected word leaves an old
quotation behind. The list also holds quoted titles and phrases that never were quotations; it is read, not a gate.

    python pipeline/review/quote_check.py
"""
import io, re, glob, yaml


def flat(s):
    s = re.sub(r'\[\[.*?\]\]|\{\{.*?\}\}', '', s).replace('\\', '').replace('ſ', 's').replace('¬\n', '')
    s = re.sub(r'\[uncertain: ([^\]]*)\]', r'\1', s)
    s = re.sub(r'[\[\]]', '', s)
    return ' ' + re.sub(r'\W+', ' ', s).lower().strip() + ' '


hay = ''
for f in glob.glob('dataset/text/*.txt'):
    t = io.open(f, encoding='utf-8').read()
    hay += flat(t)
for f in glob.glob('site/_data/translations/*.yml'):
    hay += flat(' '.join(s['en'] or '' for s in yaml.safe_load(io.open(f, encoding='utf-8'))['segments']))
F = glob.glob('site/eras/*.md') + glob.glob('site/de/epochen/*.md') + ['site/_data/timeline.yml', 'site/_data/connections.yml',
     'reference/connections.yml', 'literature/links.yml', 'units/oe1bu9454/about.md', 'units/oe1bu9454/about_de.md', 'site/_data/summaries.yml', 'site/_data/summaries_de.yml']
for f in F:
    try:
        t = io.open(f, encoding='utf-8').read()
    except OSError:
        continue
    t = re.sub(r'\n>\s?', '\n> ', t)
    block = re.findall(r'(?m)(?:^> (?!<cite).*\n)+', t)
    qs = re.findall(r'["„“]([^"“”„\n]{0,200}\n?[^"“”„\n]{4,200})["“”]', t) + [b.replace('> ', ' ') for b in block]
    seen = set()
    for q in qs:
        k = flat(q)
        if len(k) < 14 or k in seen or 'relative_url' in q or '/documents/' in q:
            continue
        seen.add(k)
        if k not in hay:
            print(f.replace('\\', '/').split('/')[-1], '|', ' '.join(q.split())[:230])
