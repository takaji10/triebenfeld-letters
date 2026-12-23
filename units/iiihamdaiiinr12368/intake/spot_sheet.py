# -*- coding: utf-8 -*-
"""The spot sheet of doubtful readings of III. HA MdA, III. Nr. 12368 (2026-12-23).

    python units/iiihamdaiiinr12368/intake/spot_sheet.py            # serve
    python units/iiihamdaiiinr12368/intake/spot_sheet.py --read     # print the answers

Only the readings a name or a figure rests on; the rest are in unresolved.md.
The holding is not built yet, so each row links to its whole page from the
scan folder instead of to the site. Answers are saved to
review/iiihamdaiiinr12368/spot_answers.json.

Answered by the editor on 2026-12-23; the answers are applied in settle.py
(LATER). The ROWS below are the questions as asked.
"""
import html
import io
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from PIL import Image

import holding

sys.path.insert(0, os.path.join(holding.ROOT, 'pipeline', 'review'))
from queries import PAGE  # noqa: E402  (also sets stdout to UTF-8)

PORT = 4117
REV = os.path.join(holding.ROOT, 'review', holding.SLUG)
STORE = os.path.join(REV, 'spot_answers.json')

# (key, page, (x0, y0, x1, y1) of the picture, what stands now, other options, note)
ROWS = [
    ('s1', '0061_a1', (0, .205, .95, .275), 'Grottawsky', ['Grotkowsky', 'Grotowsky'],
     'Creditor no. 20, the wife of a Captain, of Althoff, owed 20,000 thalers. Her surname is split '
     'over two lines.'),
    ('s2', '0062_a1', (0, .75, .95, .82), 'Sinne', ['Linne'],
     'Creditor no. 46, a widow in Breslau, owed 1,625 thalers. The first letter. The Prince\'s own list '
     'of creditors (Oe 1 Bü 9454) has the same sum under “Linne”.'),
    ('s3', '0062_a2', (0, .465, .95, .525), '2220', ['2820', '2320'],
     'Creditor no. 52, the Treasury acting for an army accounts commission: the sum in thalers. The '
     'second figure is written over another.'),
    ('s4', '0064_a2', (0, .19, .95, .255), 'Ottenfohrer', ['Ottenfosser', 'Ottensoser'],
     'Creditor no. 87, a banker. The Prince\'s list has a banker “Ottensoser”.'),
    ('s5', '0065_a1', (0, .48, .95, .545), 'Wegl', ['Weyl', 'Vogl'],
     'Creditor no. 104, a merchant.'),
    ('s6', '0065_a2', (0, .705, .95, .79), '26791', ['76791'],
     'Creditor no. 120, the Danish consul general Hoppe: the sum in thalers. The first figure. The '
     'Prince\'s list has 76,791, under another creditor.'),
    ('s7', '0068_a1', (.25, .37, .8, .46), '[Mu…?]', ['Mussow', 'Müller', 'Mühler'],
     'The name after “signed” at the foot of the copied court account of 18 February 1836.'),
    ('s8', '0042_a2', (.05, .305, .95, .37), '[?]', ['1', '5', '8'],
     'The day in May on which the Prussian consul wrote his letter No. 980: the figure before “May”, '
     'second line of the picture.'),
    ('s9', '0045_a2', (.45, .48, .9, .57), 'Altmann', [],
     'The signature under a letter from Berlin of 22 December 1835 about the 20,000 thalers on '
     'Trąbczyn.'),
    ('s10', '0005_a2', (.55, .11, .9, .155), '10', ['1'],
     'The day in January 1834 on which the ministry received the report. The report is dated 3 January, '
     'so it cannot have arrived on the 1st; the raised mark after the 1 seems to be a small zero.'),
]


def page_path(pid):
    return os.path.join(holding.RAW, 'processed', holding.PREFIX + pid + '.jpg')


def pictures():
    img = os.path.join(REV, 'spot_img')
    os.makedirs(img, exist_ok=True)
    for key, pid, (x0, y0, x1, y1), *_ in ROWS:
        im = Image.open(page_path(pid)).convert('RGB')
        w, h = im.size
        c = im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))
        if c.width > 1400:
            c = c.resize((1400, round(c.height * 1400 / c.width)), Image.LANCZOS)
        c.save(os.path.join(img, key + '.jpg'), quality=90)


def build(answers):
    out = []
    for i, (key, pid, _, word, others, note) in enumerate(ROWS, 1):
        a = answers.get(key, {})
        v = a.get('reading', '')
        buttons = ''.join(
            "<button data-v='%s'>%s%s</button>" % (html.escape(o), html.escape(o), ' (as it stands)' if o == word else '')
            for o in [word] + others)
        buttons += ("<button data-v='__other__'>Something else</button>"
                    "<button data-v='__unsure__'>Can't tell</button>")
        out.append(
            "<div class='row' data-key='%s' data-v='%s'><div>%d. <a href='/page/%s' target='_blank'>"
            "page %s, whole</a></div><a href='/page/%s' target='_blank'><img src='/img/%s.jpg' "
            "style='max-width:100%%;border:1px solid var(--line);margin:.3em 0'></a><br><small>%s</small>"
            "<div style='margin-top:8px'>%s<input placeholder='What the page says' value='%s'%s>"
            "<input placeholder='Note (optional)' value='%s'></div></div>"
            % (key, html.escape(v), i, pid, pid, pid, key, html.escape(note), buttons,
               html.escape(a.get('other', '')), '' if v == '__other__' else ' hidden',
               html.escape(a.get('note', ''))))
    intro = 'Ten readings in Nr. 12368 that a name, a date or a figure depends on. Click a picture for the whole page.'
    page = PAGE.replace('__TITLE__', 'Nr. 12368: doubtful readings').replace('__N__', str(len(ROWS)))
    start, end = page.index('<p>__INTRO__'), page.index('<div id="status">')
    page = page[:start] + '<p>' + intro + ' Answers save as you go.</p>\n' + page[end:]
    return page.replace('__ROWS__', '\n'.join(out))


def load():
    return json.load(io.open(STORE, encoding='utf-8')) if os.path.isfile(STORE) else {}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def send(self, body, kind):
        self.send_response(200)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        name = os.path.basename(self.path)
        if self.path.startswith('/img/'):
            p = os.path.join(REV, 'spot_img', name)
        elif self.path.startswith('/page/'):
            p = page_path(name)
        else:
            return self.send(build(load()).encode('utf-8'), 'text/html; charset=utf-8')
        if not os.path.isfile(p):
            return self.send_error(404)
        with open(p, 'rb') as f:
            self.send(f.read(), 'image/jpeg')

    def do_POST(self):
        d = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        answers = load()
        answers[d['key']] = {k: d.get(k, '') for k in ('reading', 'other', 'note')}
        with io.open(STORE, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(answers, f, ensure_ascii=False, indent=1)
        self.send_response(204)
        self.end_headers()


def main():
    if '--read' in sys.argv:
        answers = load()
        for key, pid, _, word, _, _ in ROWS:
            a = answers.get(key, {})
            print(key, pid, word, '->', a.get('reading', ''), a.get('other', ''), a.get('note', ''))
        return
    pictures()
    print('http://127.0.0.1:%d/' % PORT)
    ThreadingHTTPServer.allow_reuse_address = False
    ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()


if __name__ == '__main__':
    main()
