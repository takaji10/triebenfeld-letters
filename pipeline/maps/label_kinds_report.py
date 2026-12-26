"""The map labels whose type differs from their place's kind in the gazetteer,
and the gazetteer's kinds that look wrong or are missing
(docs/EDITOR_NOTES_2026-12-05_PLAN.md, section 6: "a report shows every label
whose type differs from its place's kind, for the editor to rule on, not to be
changed silently").

    python pipeline/maps/label_kinds_report.py

Writes review/maps/label_kinds.html (served with the labelling pages) and
an answerable sheet (buttons, answers kept in the browser, "Copy answers"). Changes nothing else.
"""
import glob
import html
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))

# As in label_page.py and import_labels.py.
KIND2SHOWS = {'cemetery': 'cemetery', 'mill': 'mill', 'village': 'village', 'town': 'town', 'city': 'town', 'hamlet': 'hamlet', 'settlement': 'settlement',
              'isolated-dwellings': 'hamlet', 'oleder-settlement': 'oleder-settlement', 'folwark': 'folwark',
              'tavern': 'tavern', 'school': 'school', 'water-mill': 'mill', 'windmill': 'mill', 'windmills': 'mill', 'forest': 'forest',
              'forest-precinct': 'forest', 'foresters-house': 'foresters-house', 'river': 'water', 'stream': 'water', 'field': 'field', 'hill': 'hill',
              'mound': 'hill', 'mounds': 'hill', 'unknown': 'unknown'}
LEGACY_SHOWS = {'water-mill': 'mill', 'windmill': 'mill', 'city': 'town',
                'road': 'other', 'church': 'other', 'unsure': 'unknown'}


def load(p):
    with open(p, encoding='utf-8') as f:
        return yaml.safe_load(f)


def kinds_of(g):
    """All the kinds a place has had: `kind` and the optional `kinds:` list
    (each {kind, from, until, note}), for a place that changed over time."""
    ks = [g.get('kind')] + [(k or {}).get('kind') for k in g.get('kinds') or []]
    return [k for i, k in enumerate(ks) if k and k not in ks[:i]]


def main():
    gaz, by_register = {}, {}
    for p in sorted(glob.glob(str(ROOT / 'reference/gazetteer/*.yml'))):
        g = load(p) or {}
        slug = Path(p).stem
        gaz[slug] = g
        if g.get('register'):
            by_register[g['register']] = slug
    rows = []
    for p in sorted(glob.glob(str(ROOT / 'maps/*/labels.yml'))):
        key = Path(p).parent.name
        d = load(p) or {}
        labels = d.get('labels', d) if isinstance(d, dict) else d
        for lb in labels or []:
            if (lb.get('role') or 'place') != 'place' or not lb.get('place') or lb.get('feature'):
                continue
            slug = lb['place'] if lb['place'] in gaz else by_register.get(lb['place'], lb['place'])
            g = gaz.get(slug)
            if not g:
                continue
            ks = kinds_of(g)
            kind = ' / '.join(ks) if ks else g.get('kind')
            shows = LEGACY_SHOWS.get(lb.get('shows'), lb.get('shows'))
            expects = [KIND2SHOWS.get(k) for k in ks]
            if shows not in expects:
                rows.append((key, lb.get('id'), g.get('heading') or slug, slug, lb.get('form') or '', shows, kind,
                             ' / '.join(x for x in expects if x) or None))
    odd = []
    for slug, g in gaz.items():
        kind = g.get('kind')
        if kind in (None, 'unknown'):
            odd.append((slug, g.get('heading') or slug, kind, 'no kind given'))
        elif kind == 'village' and len(kinds_of(g)) == 1 and any(w in (g.get('heading') or '') + ' ' + slug for w in ('Olędr', 'Holendr', 'Hauland', 'oledry', 'holendry')):
            odd.append((slug, g.get('heading') or slug, kind, 'the name says an Olęder settlement'))
        elif kind in ('mounds', 'windmills'):
            odd.append((slug, g.get('heading') or slug, kind, 'plural beside the singular kind'))
    out = ROOT / 'review/maps/label_kinds.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    e = html.escape
    pairs = {}
    for r in rows:
        pairs.setdefault((r[5], r[6]), []).append(r)
    ordered = sorted(pairs.items(), key=lambda kv: -len(kv[1]))

    def row_html(key, title, body, options, extra=''):
        btns = ''.join(f'<button data-v="{e(v)}">{e(t)}</button>' for v, t in options)
        return (f'<div class="row" data-key="{e(key)}"><div class="q">{title}</div>{body}'
                f'<div class="opts">{btns}<button data-v="__other__">Something else</button>'
                f'<button data-v="__cant__">Can\'t tell</button></div>'
                f'<input class="other" placeholder="Your answer" hidden>'
                f'<input class="note" placeholder="Note (optional)">{extra}</div>')

    parts = []
    # Part 1: the pairs of label type and gazetteer kind.
    for (shows, kind), rs in ordered:
        expect = rs[0][7]
        listing = ('<details><summary>The %d label%s</summary><table><tr><th>Map</th><th>Label</th><th>Place</th>'
                   '<th>Form on the map</th></tr>' % (len(rs), '' if len(rs) == 1 else 's')
                   + ''.join(f'<tr><td>{e(r[0])}</td><td><code>{e(str(r[1]))}</code></td><td>{e(r[2])}</td>'
                             f'<td>{e(r[4])}</td></tr>' for r in sorted(rs, key=lambda r: (r[2], r[0])))
                   + '</table></details>')
        opts = []
        if expect:
            opts.append(('labels', f'Change the labels to “{expect}” (the gazetteer is right)'))
        opts.append(('gazetteer', f'Change the gazetteer’s kind to “{shows}” (the labels are right)'))
        opts.append(('several', 'Both: a place with several kinds over time (name them under “Something else”)'))
        opts.append(('leave', 'Leave both for now'))
        later = ''
        if shows == 'oleder-settlement' and kind in ('village', 'hamlet'):
            later = ' <span class="later">You said on 2026-12-09 to leave the Olęder settlements for now.</span>'
        parts.append(row_html(
            f'pair:{shows}|{kind}',
            f'{len(rs)} label{"" if len(rs) == 1 else "s"} typed <b>{e(str(shows))}</b> on a place the gazetteer '
            f'calls <b>{e(str(kind))}</b>{later}', listing, opts))
    # Part 2: the gazetteer kinds to look at.
    kind_opts = [('village', 'Village'), ('hamlet', 'Hamlet'), ('oleder-settlement', 'Olęder settlement'),
                 ('folwark', 'Folwark'), ('mill', 'Mill'), ('forest', 'Forest'), ('water', 'Water'),
                 ('field', 'Field'), ('hill', 'Hill or mound'), ('other', 'Other')]
    odd_html = []
    for slug, head, kind, why in sorted(odd, key=lambda r: r[1]):
        g = gaz[slug]
        opts = list(kind_opts)
        if why == 'the name says an Olęder settlement':
            opts = [('oleder-settlement', 'Olęder settlement'), ('village', 'Village (as now)'),
                    ('several', 'Olęder settlement, later a village (a list of kinds)')] + kind_opts[1:2] + kind_opts[3:]
        if why == 'plural beside the singular kind':
            opts = [('hill' if kind == 'mounds' else 'mill',
                     'Mound (one kind, “hill or mound” on the map)' if kind == 'mounds' else 'Windmill (one kind, “mill” on the map)'),
                    ('leave', 'Leave the plural as it is')]
        odd_html.append(row_html(
            f'kind:{slug}', f'<a href="https://takaji10.github.io/triebenfeld-letters/places/{e(slug)}/" target="_blank">'
            f'{e(head)}</a> <code>{e(slug)}</code>: kind now <b>{e(str(kind))}</b> ({e(why)})', '', opts))
    several = row_html(
        'several-kinds', 'Which places changed kind over time? (an Olęder settlement that became a village, and the like)',
        '<p class="hint">Name each place and its kinds in order, for example “Lazinsk: Olęder settlement, then village”. '
        'Claude adds them to the gazetteer as a list of kinds; nothing is written to your gazetteer text without your word.</p>',
        [('none', 'None; the single kinds are right')])
    css = ('body{font:16px/1.5 Georgia,serif;max-width:860px;margin:2em auto;padding:0 16px;background:#fbfaf7;color:#222}'
           '.row{background:#fff;border:1px solid #ddd;border-radius:6px;padding:12px 14px;margin:12px 0}'
           '.row.done{border-left:5px solid #2a6b2a}.q{margin-bottom:.5em}.later{color:#8a5a00}.hint{color:#666;margin:.3em 0}'
           'button{font:inherit;padding:4px 12px;margin:0 6px 6px 0;cursor:pointer;border-radius:4px;border:1px solid #ccc;background:#fbfaf7}'
           'button.on{background:#222;color:#fbfaf7}input{font:inherit;width:100%;box-sizing:border-box;margin-top:4px;padding:4px 6px;border:1px solid #ccc}'
           '#status{position:sticky;top:0;background:#fbfaf7;padding:6px 0;color:#666}table{border-collapse:collapse;width:100%;margin:.5em 0}'
           'td,th{border-bottom:1px solid #eee;padding:.2rem .4rem;text-align:left;font-size:14px}code{font-size:.85em}'
           'details{margin:.4em 0}textarea{width:100%;height:8em;font:12px ui-monospace,Consolas,monospace}')
    js = '''
const KEY="label_kinds_answers", st=document.getElementById("status");
let A=JSON.parse(localStorage.getItem(KEY)||"{}");
function count(){const r=document.querySelectorAll(".row");st.textContent=[...r].filter(x=>A[x.dataset.key]&&A[x.dataset.key].v).length+" of "+r.length+" answered";}
document.querySelectorAll(".row").forEach(row=>{
  const k=row.dataset.key, bs=[...row.querySelectorAll("button")], other=row.querySelector(".other"), note=row.querySelector(".note");
  function show(){const a=A[k]||{};row.classList.toggle("done",!!a.v);bs.forEach(b=>b.classList.toggle("on",b.dataset.v===a.v));
    other.hidden=a.v!=="__other__"&&!a.other;other.value=a.other||"";note.value=a.note||"";}
  function save(){localStorage.setItem(KEY,JSON.stringify(A));count();}
  bs.forEach(b=>b.onclick=()=>{const cur=(A[k]||{}).v;if(cur===b.dataset.v){A[k]=Object.assign(A[k]||{},{v:""});}else{A[k]=Object.assign(A[k]||{},{v:b.dataset.v});if(b.dataset.v==="__other__")other.hidden=false;}show();save();});
  other.oninput=()=>{A[k]=Object.assign(A[k]||{},{other:other.value});save();};
  note.oninput=()=>{A[k]=Object.assign(A[k]||{},{note:note.value});save();};
  show();
});
count();
document.getElementById("copy").onclick=()=>{const t=document.getElementById("out");t.value=JSON.stringify(A,null,1);t.select();document.execCommand("copy");};
'''
    h = ['<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
         '<title>Label types against the gazetteer</title>', f'<style>{css}</style>',
         '<h1>Map label types against the gazetteer</h1>',
         f'<p>The label list has no separate type for isolated dwellings (it counts them as hamlet), so those groups also ask whether to add them. '
         f'<b>{len(rows)} labels</b> differ from the gazetteer’s kind, in '
         f'{len(pairs)} groups below, and <b>{len(odd)} gazetteer entries</b> have a kind that is missing or looks wrong. '
         'Nothing is changed in your gazetteer or your labels without your answer. Answers save in this browser as you go; '
         'click a chosen button again to clear it; at the end press “Copy answers” and paste them into the chat.</p>',
         '<div id="status"></div>', f'<h2>1. Label type against the gazetteer’s kind ({len(pairs)} groups)</h2>']
    h += parts
    h.append(f'<h2>2. Gazetteer kinds to look at ({len(odd)})</h2>')
    h += odd_html
    h.append('<h2>3. Places with several kinds</h2>')
    h.append(several)
    h.append('<p><button id="copy">Copy answers</button></p><textarea id="out" placeholder="The answers appear here"></textarea>')
    h.append(f'<script>{js}</script>')
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(h) + '\n')
    print(f'{len(rows)} labels differ in {len(pairs)} groups; {len(odd)} gazetteer kinds to look at -> {out.relative_to(ROOT)}')


if __name__ == '__main__':
    main()
