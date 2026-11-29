# -*- coding: utf-8 -*-
"""The spot sheet of a first-pass transcription made in session, for the editor to find errors in.

    python pipeline/review/first_pass_sheet.py --unit <slug>            # serve, http://127.0.0.1:4103/
    python pipeline/review/first_pass_sheet.py --unit <slug> --read     # print the answers
    python pipeline/review/first_pass_sheet.py --unit <slug> --check    # the spec and its images, nothing served

queries.py asks about single words of a holding that is already built. This is for a text that is
not in the edition yet, and has two parts on one page:

  1. the questions: a picture of the place, the words, the readings to choose from;
  2. the whole text, page by page: a picture of four or five lines with the same lines under it, each in
     a box the editor can simply correct, and a "read through" tick for each picture.

Every answer is saved at once to review/<slug>/first_pass_answers.json. Nothing is written to the
unit: the answers are applied afterwards, by the holding's intake script. The sheet is described by
review/<slug>/first_pass.json:

    {"title": ..., "intro": [paragraphs],
     "pages": {"<page>": {"label": "105a verso", "image": "pages/105av.jpg"}},       # images below review/<slug>/
     "questions": [{"id", "group", "page", "box": [x0, y0, x1, y1], "text", "ask", "options": [...]}],
     "text": [{"page", "doc", "blocks": [{"box": [...], "lines": [["105a.1", "Actum in Sylva ..."], ...]}]}]}

The first option of a question is what the transcription has now. Pictures are cut from the page images
as they are asked for, so a box can be corrected in the spec while the sheet is open.
"""
import argparse
import html
import io
import json
import os
import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

CSS = """
:root{--bg:#fbfaf7;--fg:#222;--mute:#666;--line:#ddd;--ok:#2a6b2a;--hi:#ffe08a;--hifg:#000;--card:#fff;--ch:#b35900}
@media (prefers-color-scheme:dark){:root{--bg:#1b1a18;--fg:#e8e6e1;--mute:#9a968e;--line:#3a3834;--ok:#7fc27f;--hi:#8a6400;--hifg:#fff;--card:#242320;--ch:#ffb366}}
body{font:16px/1.5 Georgia,serif;max-width:68rem;margin:1.5em auto;padding:0 16px;background:var(--bg);color:var(--fg)}
.row,.block{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--line);border-radius:6px;padding:12px 14px;margin:14px 0}
.row.done,.block.done{border-left-color:var(--ok)}
img{max-width:100%;border:1px solid var(--line);display:block;margin:.4em 0}
mark{background:var(--hi);color:var(--hifg);padding:0 2px;border-radius:2px}
small,.mute{color:var(--mute)}a{color:inherit}
button{font:inherit;padding:4px 12px;margin:0 6px 6px 0;cursor:pointer;border-radius:4px;border:1px solid var(--line);background:var(--bg);color:var(--fg);text-align:left}
button.on{background:var(--fg);color:var(--bg)}
input[type=text]{font:inherit;width:100%;box-sizing:border-box;margin-top:4px;padding:4px 6px;background:var(--bg);color:var(--fg);border:1px solid var(--line)}
.ln{display:flex;gap:8px;align-items:center}.ln span{width:2.2em;text-align:right;color:var(--mute);font-size:13px;flex:none}
.ln input[type=text]{font-family:Georgia,serif;font-size:17px;margin:2px 0}.ln.ch input[type=text]{border-color:var(--ch);color:var(--ch)}
.ln .undo{display:none;font-size:13px;padding:2px 8px;margin:0}.ln.ch .undo{display:block}
#status{position:sticky;top:0;background:var(--bg);padding:6px 0;color:var(--mute);z-index:2}
h2{margin-top:2.4rem;border-bottom:1px solid var(--line)}h3{margin:1.6rem 0 .2rem}nav a{margin-right:14px}
"""

JS = """
const st=document.getElementById('status');
function count(){const q=[...document.querySelectorAll('.row')],b=[...document.querySelectorAll('.block')];
 st.textContent=q.filter(x=>x.dataset.v).length+' of '+q.length+' questions answered; '+b.filter(x=>x.classList.contains('done')).length+' of '+b.length+' pictures read through; '+document.querySelectorAll('.ln.ch').length+' lines corrected';}
async function save(body){try{const r=await fetch('/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
 if(!r.ok)throw 0;count();}catch(e){st.textContent='NOT SAVED - is the sheet still being served?';}}
document.querySelectorAll('.row').forEach(row=>{
 const bs=[...row.querySelectorAll('button')],[other,note]=row.querySelectorAll('input');
 const send=()=>save({kind:'q',key:row.dataset.key,reading:row.dataset.v||'',other:other.value,note:note.value});
 function set(v){row.dataset.v=v;row.classList.toggle('done',!!v);bs.forEach(b=>b.classList.toggle('on',b.dataset.v===v));
  other.hidden=v!=='__other__';if(v==='__other__')other.focus();}
 if(row.dataset.v)set(row.dataset.v);
 bs.forEach(b=>b.onclick=()=>{set(row.dataset.v===b.dataset.v?'':b.dataset.v);send();});
 let t;[other,note].forEach(i=>i.oninput=()=>{clearTimeout(t);t=setTimeout(send,400);});});
document.querySelectorAll('.ln').forEach(l=>{const i=l.querySelector('input');let t;
 const go=()=>{l.classList.toggle('ch',i.value!==i.dataset.orig);save({kind:'line',key:l.dataset.key,text:i.value===i.dataset.orig?null:i.value});};
 i.oninput=()=>{clearTimeout(t);t=setTimeout(go,400);};l.querySelector('.undo').onclick=()=>{i.value=i.dataset.orig;go();};});
document.querySelectorAll('.block').forEach(b=>{const c=b.querySelector('.read'),n=b.querySelector('.bnote');let t;
 const go=()=>save({kind:'block',key:b.dataset.key,read:c.checked,note:n.value});
 c.onchange=()=>{b.classList.toggle('done',c.checked);go();};n.oninput=()=>{clearTimeout(t);t=setTimeout(go,400);};});
count();
"""


def h(s):
    return html.escape(str(s), True)


def marked(s):
    return h(s).replace('{{', '<mark>').replace('}}', '</mark>')


class Sheet:
    def __init__(self, slug):
        self.dir = os.path.join(ROOT, 'review', slug)
        self.slug = slug
        self.store = os.path.join(self.dir, 'first_pass_answers.json')
        self.a = {'q': {}, 'line': {}, 'block': {}}
        if os.path.exists(self.store):
            self.a.update(json.load(io.open(self.store, encoding='utf-8')))
        self.load()

    def load(self):
        self.spec = json.load(io.open(os.path.join(self.dir, 'first_pass.json'), encoding='utf-8'))

    def img(self, page, box):
        return '/crop/%s/%s' % (page, ','.join(str(int(x)) for x in box))

    def crop(self, page, box):
        from PIL import Image
        im = Image.open(os.path.join(self.dir, self.spec['pages'][page]['image'])).convert('RGB')
        x0, y0, x1, y1 = box
        c = im.crop((max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)))
        w = 1800 if c.width >= 1500 else min(1800, int(c.width * 1.8))
        c = c.resize((w, max(1, c.height * w // c.width)), Image.LANCZOS)
        b = io.BytesIO()
        c.save(b, 'JPEG', quality=86)
        return b.getvalue()

    def page(self):
        self.load()
        s, pages = self.spec, self.spec['pages']
        out = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
               '<title>%s</title><style>%s</style>' % (h(s['title']), CSS), '<h1>%s</h1>' % h(s['title'])]
        out += ['<p>%s</p>' % marked(p) for p in s['intro']]
        out.append('<nav><a href="#questions">Part 1: questions</a>'
                   + ''.join('<a href="#p-%s">%s</a>' % (h(t['page']), h(pages[t['page']]['label'])) for t in s['text']) + '</nav>')
        out.append('<div id="status"></div><h2 id="questions">Part 1: %d questions</h2>' % len(s['questions']))
        group = None
        for n, q in enumerate(s['questions'], 1):
            if q.get('group') != group:
                group = q.get('group')
                out.append('<h3>%s</h3>' % h(group))
            a = self.a['q'].get(q['id'], {})
            btn = ''.join('<button data-v="%s">%s</button>' % (h(o), h(o)) for o in q['options'])
            btn += '<button data-v="__unsure__">Can\'t tell</button><button data-v="__other__">Something else</button>'
            pics = ''
            for pg, box in q.get('pictures') or [[q['page'], q['box']]]:
                pics += '<small>%s (<a href="/whole/%s" target="_blank">whole page</a>)</small><img src="%s" alt="part of the page" loading="lazy">' % (
                    h(pages[pg]['label']), h(pg), self.img(pg, box))
            out.append('<div class="row" data-key="%s" data-v="%s"><b>%d.</b> %s<p>%s</p><p>%s</p><div>%s</div>'
                       '<input type="text" placeholder="Something else: type the reading" value="%s" %s>'
                       '<input type="text" placeholder="Note (optional)" value="%s"></div>' % (
                           h(q['id']), h(a.get('reading', '')), n, pics, marked(q['text']), marked(q['ask']), btn, h(a.get('other', '')),
                           '' if a.get('reading') == '__other__' else 'hidden', h(a.get('note', ''))))
        out.append('<h2>Part 2: the whole text</h2><p>Correct a line in its box; a corrected line turns orange and can be undone. '
                   'Tick a picture when you have read it through. A line can stand a little above or below the place you expect: '
                   'the pictures overlap.</p>')
        doc = None
        for t in s['text']:
            if t['doc'] != doc:
                doc = t['doc']
                out.append('<h2>%s</h2>' % h(doc))
            pg = t['page']
            out.append('<h3 id="p-%s">[p. %s] <small><a href="/whole/%s" target="_blank">whole page</a></small></h3>' % (h(pg), h(pages[pg]['label']), h(pg)))
            for k, b in enumerate(t['blocks'], 1):
                key = '%s#%d' % (pg, k)
                ba = self.a['block'].get(key, {})
                out.append('<div class="block%s" data-key="%s">%s<img src="%s" alt="lines of the page" loading="lazy">' % (
                    ' done' if ba.get('read') else '', h(key), '<small>%s</small>' % h(b['label']) if b.get('label') else '', self.img(pg, b['box'])))
                for lk, txt in b['lines']:
                    now = self.a['line'].get(lk)
                    out.append('<div class="ln%s" data-key="%s"><span>%s</span><input type="text" spellcheck="false" data-orig="%s" value="%s">'
                               '<button class="undo">undo</button></div>' % (' ch' if now is not None else '', h(lk), h(lk.split('.')[-1]), h(txt),
                                                                            h(txt if now is None else now)))
                out.append('<label><input type="checkbox" class="read" %s> read through</label><input type="text" class="bnote" '
                           'placeholder="Note on this picture (optional): a missed line, a word that is struck out ..." value="%s"></div>' % (
                               'checked' if ba.get('read') else '', h(ba.get('note', ''))))
        out.append('<script>%s</script></html>' % JS)
        return '\n'.join(out)

    def save(self, d):
        if d['kind'] == 'q':
            self.a['q'][d['key']] = {k: d.get(k, '') for k in ('reading', 'other', 'note')}
        elif d['kind'] == 'line':
            if d.get('text') is None:
                self.a['line'].pop(d['key'], None)
            else:
                self.a['line'][d['key']] = d['text']
        else:
            self.a['block'][d['key']] = {'read': bool(d.get('read')), 'note': d.get('note', '')}
        tmp = self.store + '.tmp'
        with io.open(tmp, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(self.a, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.store)

    def read(self):
        qs = {q['id']: q for q in self.spec['questions']}
        lines = {lk: txt for t in self.spec['text'] for b in t['blocks'] for lk, txt in b['lines']}
        print('%d of %d questions answered' % (sum(1 for v in self.a['q'].values() if v.get('reading')), len(qs)))
        for qid, q in qs.items():
            v = self.a['q'].get(qid, {})
            if not v.get('reading') and not v.get('note'):
                continue
            got = {'__other__': 'other: ' + v.get('other', ''), '__unsure__': "can't tell"}.get(v['reading'], v['reading'])
            print('  %s  %s -> %s%s' % (qid, q['text'].replace('{{', '').replace('}}', '')[:70], got, '  [%s]' % v['note'] if v.get('note') else ''))
        print('%d lines corrected' % len(self.a['line']))
        for lk, txt in self.a['line'].items():
            print('  %s\n    was %s\n    now %s' % (lk, lines.get(lk, '(gone from the sheet)'), txt))
        print('%d of %d pictures read through' % (sum(1 for v in self.a['block'].values() if v.get('read')), sum(len(t['blocks']) for t in self.spec['text'])))
        for k, v in self.a['block'].items():
            if v.get('note'):
                print('  %s: %s' % (k, v['note']))

    def check(self):
        seen = set()
        for q in self.spec['questions']:
            assert q['id'] not in seen, 'twice: ' + q['id']
            seen.add(q['id'])
            for pg, box in q.get('pictures') or [[q['page'], q['box']]]:
                assert len(self.crop(pg, box)) > 2000, q['id']
        for t in self.spec['text']:
            for b in t['blocks']:
                assert len(self.crop(t['page'], b['box'])) > 2000
                for lk, _ in b['lines']:
                    assert lk not in seen, 'twice: ' + lk
                    seen.add(lk)
        print('spec in order: %d questions, %d lines' % (len(self.spec['questions']), len(seen) - len(self.spec['questions'])))


def serve(sheet, port):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def send(self, body, ctype):
            self.send_response(200)
            self.send_header('Content-Type', ctype)
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            try:
                if self.path.startswith('/crop/'):
                    _, _, page, box = self.path.split('/')
                    return self.send(sheet.crop(page, [int(x) for x in box.split(',')]), 'image/jpeg')
                if self.path.startswith('/whole/'):
                    p = os.path.join(sheet.dir, sheet.spec['pages'][self.path.split('/')[2]]['image'])
                    return self.send(open(p, 'rb').read(), 'image/jpeg')
                if self.path.split('#')[0] == '/':
                    return self.send(sheet.page().encode('utf-8'), 'text/html; charset=utf-8')
            except (KeyError, ValueError, OSError):
                pass
            self.send_error(404)

        def do_POST(self):
            sheet.save(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
            self.send_response(204)
            self.end_headers()

    print('the sheet is at http://127.0.0.1:%d/  -  answers go to %s' % (port, sheet.store), flush=True)
    HTTPServer(('127.0.0.1', port), H).serve_forever()


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--unit', required=True)
    p.add_argument('--port', type=int, default=4103)
    p.add_argument('--read', action='store_true')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    sh = Sheet(a.unit)
    if a.read:
        sh.read()
    elif a.check:
        sh.check()
    else:
        serve(sh, a.port)
