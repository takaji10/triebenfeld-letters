# -*- coding: utf-8 -*-
"""Spot sheet "Wąsicki (1953), the Poznań table: points to confirm" (to-do t930).

    python literature/wasicki1953/intake/table_sheet.py           # serve on port 4111
    python literature/wasicki1953/intake/table_sheet.py --read    # print the answers

The table of pp. 162-167 is transcribed in poznan_table.csv / .xlsx (two blind
readers, 7 of 1764 cells differing, settled by Claude). These are the places
where the print itself does not add up or a figure could be read two ways:
each row shows the line of the table close up, cut from the PDF's own page
images (the editor's file on J:). Answers go to
review/wasicki1953/table_answers.json; nothing is changed until they are applied.
"""
import argparse
import io
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
PDF = ('J:/Documents/Archive/Genealogy/References/Books/'
       'Kolonizacja niemicka w okresie Prus południowych 1793-1806 (Wąsicki).pdf')
REV = os.path.join(ROOT, 'review', 'wasicki1953')
IMG = os.path.join(REV, 'spot_img')
STORE = os.path.join(REV, 'table_answers.json')
PORT = 4111
# the three sideways spreads: PDF page index -> (left page, right page), each turned upright
SPREADS = {25: (162, 163), 26: (164, 165), 27: (166, 167)}

# (key, printed page, crop box on the upright page (about 2760 x 1840 px), question, options, note)
ROWS = [
    ('galezewo', 162, (600, 1350, 2620, 1520),
     'Nowe Gałęzewo, column "łany 2-3": 35?',
     '35 as printed|3|Something else on the page',
     'The colony has 25 families; its land figures 11 (morgi 3-6) + 11 (łany 1-1,5) + 35 make 57. '
     'A 3 would make the 25. Both readers read 35.'),
    ('lone52', 162, (600, 1500, 2620, 1680),
     'The "52" alone in column "łany 2-3", below Górka (Neuberg): whose is it?',
     "Górka's|Kleszczewo's (the next entry)|The whole Ciążyń office's|Can't tell",
     'It stands on no entry\'s line, at the level of "Dziedzice". Górka has 3 families and "2 (1 vacat)"; '
     'Kleszczewo (10 families) has no land figure at all. 52 is far more than either.'),
    ('kleszczewo', 162, (400, 1650, 2620, 1841),
     'Kleszczewo (Wilhelmshorst): one colony with two lines of figures, or two colonies?',
     'One colony, two lines|Two colonies|The page is cut: there is more below',
     'Two lines: 5 families, 32 persons, 11 łany; and 5, 28, 21 łany 3 morgi. No land-class figures. '
     'The spreadsheet has the second line as "(same)".'),
    ('klecko', 163, (600, 270, 2620, 500),
     'Kłecko: do the "1" (łany 1-1,5) and "8" (łany 2-3) belong to Piastowice?',
     'Piastowice (the colony above)|The domain office line, as printed|Can\'t tell',
     'Piastowice (Springberg) has 9 families and no land figures; the domain office line below has 4 '
     'families and 4 (morgi 3-6) already. 1 + 8 = 9. Printed on the office line.'),
    ('oborka', 163, (600, 110, 2620, 270),
     'Oborka, column "łany 1-1,5": 13 or 15?',
     '13|15|Can\'t tell',
     'Readers differed. 4 (morgi 3-6) + 13 = the 17 families; the spreadsheet has 13.'),
    ('duszniki', 162, (600, 1250, 1700, 1360),
     'Koło wsi Duszniki, persons: 13?',
     '13|15|Can\'t tell',
     'An ink blot on the first digit; both readers 13.'),
    ('heading', 162, (1450, 480, 2620, 640),
     'The fourth "morgi" column: 15-20?',
     '15-20|10-15|Something else',
     'Both readers 15-20 on every page; there is no 10-15 column, which looks odd in the run 1-3, 3-6, '
     '6-10, ..., 20-30.'),
    ('razem', 167, (600, 1470, 2620, 1600),
     'The totals ("Razem"): as printed?',
     'As printed (the rows simply do not add up)|A total is misprinted (say which)|Can\'t tell',
     'Rows against the printed totals: families 520 / 524, persons 2315 / 2305, morgi 3-6 193 / 189, '
     'łany 1-1,5 124 / 123, łany 2-3 154 / 77 (exactly double), ponad 3 8 / 13. The printed land '
     'totals agree with each other (they add up to the 524 families). No figure is corrected in the edition.'),
]

PAGE = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#fbfaf7;--fg:#222;--mute:#666;--line:#ddd;--ok:#2a6b2a;--hi:#8a5a00;--card:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#1b1a18;--fg:#e8e6e1;--mute:#9a968e;--line:#3a3834;--ok:#7fc27f;--hi:#e0b060;--card:#242320}}
body{font:16px/1.5 Georgia,serif;max-width:1100px;margin:2em auto;padding:0 16px;background:var(--bg);color:var(--fg)}
.row{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:12px 14px;margin:12px 0}
.row.done{border-left:5px solid var(--ok)}
.w{color:var(--hi);font-weight:bold}
small{color:var(--mute)}button{font:inherit;padding:4px 12px;margin:0 6px 6px 0;cursor:pointer;border-radius:4px;border:1px solid var(--line);background:var(--bg);color:var(--fg)}
button.on{background:var(--fg);color:var(--bg)}input{font:inherit;width:100%;box-sizing:border-box;margin-top:4px;padding:4px 6px;background:var(--bg);color:var(--fg);border:1px solid var(--line)}
#status{position:sticky;top:0;background:var(--bg);padding:6px 0;color:var(--mute)}
img{max-width:100%;border:1px solid var(--line);margin:.3em 0;background:#fff}
</style>
<h1>__TITLE__: __N__ items</h1>
<p>The table of the colonies of the Poznań department up to 1804 (pp. 162-167) is transcribed in
<code>literature/wasicki1953/intake/poznan_table.xlsx</code>. These are the points to confirm. Each row
shows the line of the table close up; the full pages are at the foot. Pick an answer, type another under
"Something else", or add a note. Answers save as you go.</p>
<div id="status"></div>
__ROWS__
<h2>The pages</h2>
__PAGES__
<script>
const st=document.getElementById('status');
function count(){const r=document.querySelectorAll('.row'),d=[...r].filter(x=>x.dataset.v).length;st.textContent=d+' of '+r.length+' answered';}
async function save(row){
  const [other,note]=row.querySelectorAll('input');
  const body={key:row.dataset.key,reading:row.dataset.v||'',other:other.value,note:note.value};
  try{const r=await fetch('/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
      if(!r.ok)throw 0;count();}catch(e){st.textContent='Not saved - is table_sheet.py still running?';}
}
document.querySelectorAll('.row').forEach(row=>{
  const bs=[...row.querySelectorAll('button')],[other,note]=row.querySelectorAll('input');
  function set(v){row.dataset.v=v;row.classList.toggle('done',!!v);
    bs.forEach(b=>b.classList.toggle('on',b.textContent===v));save(row);}
  bs.forEach(b=>b.onclick=()=>set(b.textContent));
  other.oninput=()=>{if(other.value){row.dataset.v=other.value;row.classList.add('done');
    bs.forEach(b=>b.classList.remove('on'));save(row);}};
  note.oninput=()=>save(row);
  const a=(window.ANS||{})[row.dataset.key];
  if(a){if(a.reading){row.dataset.v=a.reading;row.classList.add('done');bs.forEach(b=>b.classList.toggle('on',b.textContent===a.reading));}
        other.value=a.other||'';note.value=a.note||'';}
});
count();
</script>
"""


def pages():
    import fitz
    from PIL import Image
    os.makedirs(IMG, exist_ok=True)
    out = {}
    d = fitz.open(PDF)
    for i, (a, b) in SPREADS.items():
        x = d.extract_image(d[i].get_images()[0][0])
        im = Image.open(io.BytesIO(x['image'])).convert('L')
        w, h = im.size
        for pg, box in ((a, (0, 0, w // 2, h)), (b, (w // 2, 0, w, h))):
            out[pg] = im.crop(box).rotate(-90, expand=True)
    return out


def crops():
    pp = pages()
    for pg, im in pp.items():
        im.resize((im.width // 2, im.height // 2)).save(os.path.join(IMG, 'p%d.jpg' % pg), quality=85)
    for key, pg, box, *_ in ROWS:
        pp[pg].crop(box).save(os.path.join(IMG, key + '.jpg'), quality=90)


def answers():
    return json.load(io.open(STORE, encoding='utf-8')) if os.path.isfile(STORE) else {}


def html():
    import html as H
    rows = []
    for key, pg, box, q, opts, note in ROWS:
        btns = ''.join('<button>%s</button>' % H.escape(o) for o in opts.split('|'))
        rows.append('<div class="row" data-key="%s"><p><span class="w">%s</span> <small>(p. %d)</small></p>'
                    '<img src="/img/%s.jpg"><p><small>%s</small></p><div>%s</div>'
                    '<input placeholder="Something else"><input placeholder="Note (optional)"></div>'
                    % (key, H.escape(q), pg, key, H.escape(note), btns))
    pages_html = ''.join('<p>p. %d</p><img src="/img/p%d.jpg">' % (p, p) for p in range(162, 168))
    t = 'Wąsicki (1953), the Poznań table: points to confirm'
    return (PAGE.replace('__TITLE__', t).replace('__N__', str(len(ROWS))).replace('__ROWS__', '\n'.join(rows))
            .replace('__PAGES__', pages_html)
            .replace('<script>', '<script>window.ANS=%s;' % json.dumps(answers(), ensure_ascii=False), 1))


class S(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        if self.path.startswith('/img/'):
            p = os.path.join(IMG, os.path.basename(self.path))
            if not os.path.isfile(p):
                return self.send_error(404)
            self.send_response(200)
            self.send_header('Content-Type', 'image/jpeg')
            self.end_headers()
            self.wfile.write(open(p, 'rb').read())
            return
        body = html().encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != '/save':
            return self.send_error(404)
        n = int(self.headers.get('Content-Length', 0))
        rec = json.loads(self.rfile.read(n).decode('utf-8'))
        a = answers()
        a[rec['key']] = {k: rec.get(k, '') for k in ('reading', 'other', 'note')}
        os.makedirs(REV, exist_ok=True)
        io.open(STORE, 'w', encoding='utf-8', newline='\n').write(json.dumps(a, ensure_ascii=False, indent=1))
        self.send_response(204)
        self.end_headers()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--read', action='store_true')
    a = ap.parse_args()
    if a.read:
        for k, v in answers().items():
            print(k, '|', v)
    else:
        crops()
        print('http://127.0.0.1:%d/' % PORT)
        HTTPServer(('127.0.0.1', PORT), S).serve_forever()
