# -*- coding: utf-8 -*-
"""Open questions about the transcription, answered in the browser.

    python pipeline/review/queries.py --unit oe1bu9454          # serve
    python pipeline/review/queries.py --unit oe1bu9454 --read   # print the answers

The spot check asks whether an applied change is right. This asks the other kind
of question: a word left as written because the right reading could not be pinned
down without the page. Each row of review/<slug>/open_queries.csv names the word
(its corpus line), the candidate readings, and why it is in doubt. The editor
picks a reading, or types another, and every answer is saved at once to
review/<slug>/query_answers.json. Nothing here touches the corpus: answers are
applied afterwards, through apply_transcription_fixes.py, like any other ruling.
"""
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.dirname(
    _os.path.abspath(__file__)))))
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'pipeline'))

import unitlib
import io, sys, os, re, csv, json, html, argparse
from http.server import HTTPServer, BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spotcheck import letter_lines, SITE   # also sets stdout to UTF-8

PAGE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#fbfaf7;--fg:#222;--mute:#666;--line:#ddd;--ok:#2a6b2a;--hi:#8a5a00;--card:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#1b1a18;--fg:#e8e6e1;--mute:#9a968e;--line:#3a3834;--ok:#7fc27f;--hi:#e0b060;--card:#242320}}
body{font:16px/1.5 Georgia,serif;max-width:860px;margin:2em auto;padding:0 16px;background:var(--bg);color:var(--fg)}
.row{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:12px 14px;margin:12px 0}
.row.done{border-left:5px solid var(--ok)}
.w{color:var(--hi);font-weight:bold}
.line{font-family:ui-monospace,Consolas,monospace;font-size:14px;margin:.4em 0;overflow-wrap:anywhere}
small{color:var(--mute)}button{font:inherit;padding:4px 12px;margin:0 6px 6px 0;cursor:pointer;border-radius:4px;border:1px solid var(--line);background:var(--bg);color:var(--fg)}
button.on{background:var(--fg);color:var(--bg)}input{font:inherit;width:100%;box-sizing:border-box;margin-top:4px;padding:4px 6px;background:var(--bg);color:var(--fg);border:1px solid var(--line)}
#status{position:sticky;top:0;background:var(--bg);padding:6px 0;color:var(--mute)}a{color:inherit}
</style>
<h1>__TITLE__: __N__ items</h1>
<p>__INTRO__ Open the letter,
find the line on the scan, and pick what the page says, or type it under "Something else".
"Can't tell" is a fine answer. Answers save as you go.</p>
<div id="status"></div>
__ROWS__
<script>
const st=document.getElementById('status');
function count(){const r=document.querySelectorAll('.row'),d=[...r].filter(x=>x.dataset.v).length;st.textContent=d+' of '+r.length+' answered';}
async function save(row){
  const [other,note]=row.querySelectorAll('input');
  const body={key:row.dataset.key,reading:row.dataset.v||'',other:other.value,note:note.value};
  try{const r=await fetch('/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
      if(!r.ok)throw 0;count();}catch(e){st.textContent='Not saved - is queries.py still running?';}
}
document.querySelectorAll('.row').forEach(row=>{
  const bs=[...row.querySelectorAll('button')],[other,note]=row.querySelectorAll('input');
  function set(v){row.dataset.v=v;row.classList.toggle('done',!!v);
    bs.forEach(b=>b.classList.toggle('on',b.dataset.v===v));other.hidden=v!=='__other__';if(v==='__other__')other.focus();}
  if(row.dataset.v)set(row.dataset.v);
  bs.forEach(b=>b.onclick=()=>{set(b.dataset.v);save(row);});
  let t;[other,note].forEach(i=>i.oninput=()=>{clearTimeout(t);t=setTimeout(()=>save(row),400);});
});
count();
</script></html>"""


def pages(corpus):
    """Corpus line -> the page number within its document (1 for the first)."""
    out, n = {}, 0
    for i, l in enumerate(corpus, 1):
        s = l.strip()
        if s.startswith('[DOC '):
            n = 0
        elif s.startswith('[PAGE '):
            n += 1
        out[i] = n
    return out


_OTHER = {}


def other_unit(slug):
    """The corpus of another holding, for a row that names it in a `unit` column.

    A sheet belongs to one holding, but a list of things to settle before
    publishing runs across several (2026-10-07). Such a row carries the slug
    of its own holding; its line number is a line of that holding's corpus.
    """
    if slug not in _OTHER:
        u = unitlib.one_unit(slug)
        c = io.open(os.path.join(u.dir, u.get('corpus') or 'corpus.txt'), encoding='utf-8').read().split('\n')
        _OTHER[slug] = (c, letter_lines(c), pages(c), str(u.get('ref') or slug))
    return _OTHER[slug]


def build(rows, answers, corpus, slug, stem='open_queries'):
    shown0, pg0, slug0, corpus0 = letter_lines(corpus), pages(corpus), slug, corpus
    out, group = [], None
    for i, r in enumerate(rows, 1):
        n = int(r['line'])
        corpus, shown, pg, slug, where = corpus0, shown0, pg0, slug0, 'Letter'
        if r.get('unit'):
            slug = r['unit']
            corpus, shown, pg, ref = other_unit(slug)
            where = ref + ', document'
        a = answers.get(r['key'], {})
        v = a.get('reading', '')
        # A `context` column replaces the corpus line, where the line is a whole paragraph (Poznań Gr.1181).
        text = html.escape(r.get('context') or corpus[n - 1])
        w = html.escape(r['word'])
        # With a context of several lines, mark the word in the row's own line, not in the line before.
        own = html.escape(corpus[n - 1])
        if r.get('context') and own in text:
            text = text.replace(own, own.replace(w, f'<span class=w>{w}</span>', 1), 1)
        else:
            text = text.replace(w, f'<span class=w>{w}</span>', 1)
        if r.get('group') and r['group'] != group:
            group = r['group']
            out.append(f"<h2>{html.escape(group)}</h2>")
        if r.get('summary'):
            # a summary to judge, not a word: show the paragraph itself
            text = f"<p style='font:16px/1.5 Georgia,serif'>{html.escape(r['summary'])}</p>"
        opts = [o for o in r['options'].split('|') if o]
        buttons = ''.join(
            f"<button data-v='{html.escape(o, quote=True)}'>"
            f"{html.escape(o)}{' (as written)' if o == r['word'] else ''}</button>"
            for o in opts)
        buttons += ("<button data-v='__other__'>Something else</button>"
                    "<button data-v='__unsure__'>Can't tell</button>")
        url = f"{SITE}/documents/{slug}/{r['letter']}/#p{pg.get(n, 1)}"
        out.append(
            f"<div class='row' data-key='{r['key']}' data-v='{html.escape(v, quote=True)}'>"
            f"<div>{i}. <a href='{url}' target='_blank'>{html.escape(where)} {html.escape(r['letter'])}, "
            f"page {pg.get(n, 1)}</a>, <b>line {shown.get(n, '?')}</b>"
            # The whole page from site/assets/scans, where the row names it (a `page` column). Whole
            # pages, not crops (the editor, 2026-11-27).
            + (f" &middot; <a href='/page/{html.escape(r['page'])}' target='_blank'><b>whole page</b></a>"
               if r.get('page') else '') + "</div>"
            f"<div class=line style='white-space:pre-wrap'>{text}</div>"
            # A picture of the line itself, where the row names one (an `image` column: a file in
            # review/<slug>/spot_img/). The editor could not find four lines by their numbers (2026-10-08).
            + (f"<a href='/img/{html.escape(r['image'])}' target='_blank'><img src='/img/{html.escape(r['image'])}' "
               f"style='max-width:100%;border:1px solid var(--line);margin:.3em 0'></a>" if r.get('image') else '') +
            f"<small>{html.escape(r['note'])}</small><div style='margin-top:8px'>{buttons}"
            f"<input placeholder='What the page says' "
            f"value='{html.escape(a.get('other', ''), quote=True)}'"
            f"{'' if v == '__other__' else ' hidden'}>"
            f"<input placeholder='Note (optional)' "
            f"value='{html.escape(a.get('note', ''), quote=True)}'></div></div>")
    title, intro = {
        'doubt_queries': ('Doubt marks', 'Each word carries your [?]. The context suggests a '
                          'reading; keeping it as written keeps the [?].'),
        'abbr_queries': ('Abbreviations', 'Each abbreviation was left unexpanded because '
                         'the text does not decide it. Pick the expansion the page supports.'),
        'trial_251': ('Trial reading, letter 251', 'Each row is a word where the trial '
                      'reading from the original scan differs from the current text. Pick '
                      'what the page says.'),
        'trial_144': ('Trial reading, letter 144', 'Each row is a word where the trial '
                      'reading from the original scan differs from the current text. Pick '
                      'what the page says.'),
        'garbled_sample': ('Garbled letters, sample of fixes', 'Twenty fixes drawn at random from the 220 made in the garbled letters. '
                           'The highlighted word is the new reading; the second button is what stood before.'),
        'break_queries': ('Line-break marks', 'Each row is a word at a line end marked ¬ where the next line does not complete it. Keep the break as written, mark it as two separate words, take the suggested reading, or type what the page says (for example a lost ending).'),
        'break_queries_left': ('Line-break marks, the rest', 'The line ends I could not settle from the scan or the sentence. Keep as written, mark two separate words, take the suggestion, or type what the page says.'),
        'johann_queries': ('Johann or Johanni', 'The three places where Johann was left as written. Pick what the page says.'),
        'open_questions_2': ('Open questions', 'Readings I would change but need you to confirm on the page.'),
        'brzechsta_queries': ('Brzechsta', 'His own signatures. Pick what the page shows and the spelling the edition should standardise to.'),
        'brzechffa_initial': ('Brzechffa, the initial', 'His initial in the signature of letter 72e.'),
        'watch_queries': ('Watch-list: the doubtful ones', 'Stray French words and similar that the sentence does not settle.'),
        'letter205': ('Letter 205', 'One interlinear word.'),
        'niedz_queries': ('Niedziewiecki', 'His own signatures, and the spelling to standardise to.'),
        'initial_queries': ('Initials I was not sure of', 'Single-letter name abbreviations I did not expand. Pick an expansion or keep as written.'),
        'pohl_queries': ('Pohlen: the unclear ones', 'Forms of Pohlen and lookalikes the sentence did not settle.'),
        'trial_245': ('Trial reading, letter 245', 'Each row is a word where my reading of the original scan differs from the current text. Pick what the page says.'),
        'rescan_choice': ('Pages to request from the archive', 'One row per page on the shortlist, worst first. Open the letter, look at the scan, and choose Request or Skip.'),
        'date_queries': ('Dates: yours against the page', 'Where the new transcription reads a date differently from the date you supplied. Pick the date the letter should carry.'),
        'pilot_summaries': ('Pilot: ten letters read', 'English renderings of the German summaries for ten letters. Their accuracy has been checked against the letters claim by claim, so you are not asked to judge that. Say only whether each picks out what you want: the right focus, something missing, too much detail, or the wrong emphasis.'),
        'before_publishing': ('Before publishing', 'What still wants your word across the Prusimski-era holdings: readings to '
                              'settle on the page, and a few decisions. For a decision, pick a button or type under "Something else". '
                              'Every row is built on the first button already, so nothing here holds up publishing but the last two rows.'),
        'rescan_245_289': ('Letters 245 and 289', 'The archive\'s new scans are in and the text is corrected against them. These are '
                           'the few words the scans did not let me settle; each stands in the text as the first button has it.'),
        'pen_marks': ('Pen marks on the summons', 'Where the court messenger changed the printed list, or wrote '
                      'by hand, on this copy of the summons of 1860. Each row has a picture of the place on the scan; '
                      'the first button is what the text has now. Pick what the page shows.'),
        'readings': ('Readings in Breyer\'s notebook', 'The readings in the notebook of 1936 that a name, a date or a '
                     'number rests on, each with a picture of its place on the page. The first button is what the text '
                     'has now; a word followed by [?] is read with doubt. Pick what the page shows.'),
        'readings2': ('More readings in Breyer\'s notebook', 'The most uncertain of the readings still marked in the '
                      'notebook: names, places and field names, each with a picture of its line (the line is in the '
                      'middle of the picture or a little below). The first button is what the text has now; [?] alone '
                      'is a word not read. Pick what the page shows, type it under "Something else", or say you '
                      'cannot tell.'),
        'readings3': ('Sm or Sw in Breyer\'s notebook', 'Three readings that rest on the same letters as two you '
                      'corrected on the last sheet ("Swięcer", "St[?]pin"). The first button is what the text has '
                      'now. Pick what the page shows.'),
        'readings4': ('Readings in Breyer\'s second notebook', 'The doubtful readings of the notebook "V. Grodziec '
                      'Juli 1936" that a name, a place or the sense of a note rests on, each with a picture of its line '
                      'from your photographs. The first button is what the text has now. Pick what the page shows, '
                      'type it under "Something else", or say you cannot tell.'),
        'readings5': ('Three more in Breyer\'s second notebook', 'Two rows you could not read because the picture cut '
                      'the line off, asked again, and the line under the word you read "Firstgugge". The first button '
                      'is what the text has now.'),
        'scan_check_g12': ('The scan check, groups 1 and 2', 'The places the scans did not settle in '
                           'groups 1 and 2 of the scan check (to-do t955 and t956), across six holdings, each with '
                           'a picture of its place on the scan. The first button is what the text has now. Pick '
                           'what the page shows, type it under "Something else", or say you cannot tell. The last '
                           'row is a decision, not a reading.'),
        'four_words': ('Four words of Oe 1 Bü 9454', 'The words the sweep of the English left for the scans (to-do t946): '
                       'one still open, three settled by two readers on 2026-11-22 for you to confirm. Each picture is cut '
                       "from the archive's scan at its best resolution; the first button is what the text has now."),
        'doubts': ('Doubtful readings of Oe 1 Bü 9454', 'What the scan check of the whole correspondence could '
                   'not settle, in four groups: dates first, then figures, names and other words. The first '
                   'button is what the text has now; each row links to the whole page. You need not finish it '
                   'in one sitting or answer every row: anything unanswered stays as it is.'),
        'unknown_names': ('Unidentified names', 'None of these could be identified from the '
                          'letters. Where the context suggests a reading it is offered; '
                          'otherwise say what the page reads, or who or where it is.'),
    }.get(stem, ('Open questions', 'Each word was left as written because the right '
                 'reading needs the page.'))
    return (PAGE.replace('__TITLE__', title).replace('__INTRO__', intro)
                .replace('__N__', str(len(rows))).replace('__ROWS__', '\n'.join(out)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit')
    ap.add_argument('--port', type=int, default=4101)
    ap.add_argument('--read', action='store_true', help='print the answers and exit')
    ap.add_argument('--sheet', default='open_queries.csv',
                    help='a question sheet in review/<slug>/; its answers go to '
                         '<sheet>_answers.json (open_queries.csv keeps query_answers.json)')
    ap.add_argument('--dir', help='serve a sheet kept in this folder (its pictures in <dir>/spot_img/, its '
                                  'answers beside it) instead of review/<slug>/: a sheet committed to the '
                                  'repository, its rows naming their holding in a `unit` column (2026-12-04)')
    a = ap.parse_args()
    slug = unitlib.resolve_unit(a.unit)
    unit = unitlib.one_unit(slug)
    rev = os.path.abspath(a.dir) if a.dir else unitlib.review_dir(slug)
    sheet = os.path.join(rev, a.sheet)
    stem = os.path.splitext(a.sheet)[0]
    store = os.path.join(rev, 'query_answers.json' if stem == 'open_queries'
                         else stem + '_answers.json')

    rows = list(csv.DictReader(io.open(sheet, encoding='utf-8-sig')))
    answers = json.load(io.open(store, encoding='utf-8')) if os.path.isfile(store) else {}

    if a.read:
        done = [r for r in rows if answers.get(r['key'], {}).get('reading')]
        print(f'{len(done)} of {len(rows)} answered')
        for r in done:
            x = answers[r['key']]
            got = {'__other__': f"other: {x.get('other') or '(not given)'}",
                   '__unsure__': "can't tell"}.get(x['reading'], x['reading'])
            note = f"  [{x['note']}]" if x.get('note') else ''
            print(f"  {r['key']} L{r['letter']} line {r['line']}: {r['word']} -> {got}{note}")
        return

    corpus = io.open(os.path.join(unit.dir, unit.get('corpus') or 'corpus.txt'),
                     encoding='utf-8').read().split('\n')

    class H(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            if self.path.startswith('/page/'):
                p = os.path.join(_os.path.dirname(os.path.abspath(__file__)), '..', '..', 'site', 'assets',
                                 'scans', os.path.basename(self.path))
                if not os.path.isfile(p):
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header('Content-Type', 'image/jpeg')
                self.end_headers()
                self.wfile.write(open(p, 'rb').read())
                return
            if self.path.startswith('/img/'):
                p = os.path.join(rev, 'spot_img', os.path.basename(self.path))
                if not os.path.isfile(p):
                    self.send_error(404)
                    return
                self.send_response(200)
                self.send_header('Content-Type', 'image/jpeg')
                self.end_headers()
                self.wfile.write(open(p, 'rb').read())
                return
            body = build(rows, answers, corpus, slug, stem).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            d = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            answers[d['key']] = {'reading': d.get('reading', ''),
                                 'other': d.get('other', ''), 'note': d.get('note', '')}
            with io.open(store, 'w', encoding='utf-8') as f:
                json.dump(answers, f, ensure_ascii=False, indent=1)
            self.send_response(204)
            self.end_headers()

    print(f'open questions at http://127.0.0.1:{a.port}/  -  answers go to {store}')
    HTTPServer(('127.0.0.1', a.port), H).serve_forever()


if __name__ == '__main__':
    main()
